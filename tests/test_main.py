import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "scraper"))
import main

spot = main.normalize({"id": "x-spot", "name": "X", "type": "spot",
                       "margin_cents_kwh": 0.5, "monthly_fee_cents": 100,
                       "source_url": "https://example.test"})

# the whole field set, in schema order, whatever the parser bothered to emit
assert list(spot) == list(main.PACKAGE_FIELDS), list(spot)
assert spot["rate_cents_kwh"] is None and spot["fixed_share"] is None
assert spot["spot_months"] is None and spot["fetched_at"] is None
assert spot["margin_cents_kwh"] == 0.5

# the v2 types keep their own fields
mixed = main.normalize({"id": "x-mixed", "type": "mixed", "rate_cents_kwh": 13.367,
                        "margin_cents_kwh": 0.446, "fixed_share": 0.5})
assert mixed["fixed_share"] == 0.5 and mixed["rate_cents_kwh"] == 13.367
seasonal = main.normalize({"id": "x-seasonal", "type": "seasonal",
                           "spot_months": [4, 5, 6, 7, 8, 9]})
assert seasonal["spot_months"] == [4, 5, 6, 7, 8, 9]

# an unknown key is kept and pushed to the end, never silently dropped
odd = main.normalize({"id": "x-odd", "surprise": 42})
assert odd["surprise"] == 42 and list(odd)[-1] == "surprise"

# normalizing twice changes nothing (previous-run data goes through it again)
assert main.normalize(spot) == spot

# One stalled response must not cost a supplier its day: both red runs so far
# (Enefit 2026-10-12, Elektrum 2026-12-24) were a single timeout on a healthy
# site. A real socket rather than a mock, so the retry is the one requests does.
import http.server, threading

release_stalled = threading.Event()
seen_user_agents = []


class StallsOnFirstRequest(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        seen_user_agents.append(self.headers["User-Agent"])
        if len(seen_user_agents) == 1:
            release_stalled.wait()  # outlasts the client's timeout, then hangs up
            return
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), StallsOnFirstRequest)
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    reply = main.make_session().get(f"http://127.0.0.1:{server.server_port}/",
                                    timeout=0.5)
    assert reply.text == "ok"
    assert seen_user_agents == [main.UA, main.UA], seen_user_agents
finally:
    release_stalled.set()
    server.shutdown()

print("ALL TESTS PASSED, schema_version", 2, "fields:", len(main.PACKAGE_FIELDS))
