# taks-catalog

Public, versioned catalog of Estonian household electricity packages
(energy component only, prices VAT-exclusive, in euro cents per kWh).
Consumed by the Taks Android app as static JSON; git history doubles as
a free price archive.

## How it works
A daily cron job runs `scripts/update.sh`: the tests, then `scraper/main.py`:
site parsers (`scraper/parsers/`) + manual `overrides.json` -> `catalog.json`,
committed and pushed as `taks-catalog-bot`. A broken parser keeps the
supplier's previous data marked `"stale": true` without breaking the
published file.

GitHub Actions (`check.yml`) does not build anything. Once a day it runs the
tests and `scraper/freshness.py` against the committed file, and goes red
(email notification) when a supplier is stale or when `generated_at` is more
than 24 h old, i.e. the host did not publish.

## Where it runs
On a self-managed host in Estonia, not on GitHub-hosted runners: since
2026-12-24 `minu.elektrum.ee` drops connections from them (four runs out of
four, Azure and AWS, all in the US), while it answers from Estonian networks.
A self-hosted GitHub runner was ruled out because the repository is public.

Setup, once (Linux, Python 3.12+, git):

    ssh-keygen -t ed25519 -N "" -C "taks-catalog host" -f ~/.ssh/taks_catalog_deploy
    # GitHub: Settings -> Deploy keys -> Add deploy key, paste the .pub file,
    # tick "Allow write access". The key can write to this repository only.
    export GIT_SSH_COMMAND="ssh -i ~/.ssh/taks_catalog_deploy -o IdentitiesOnly=yes"
    git clone git@github.com:AlexEST/taks-catalog.git ~/taks-catalog
    cd ~/taks-catalog
    git config core.sshCommand "$GIT_SSH_COMMAND"
    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    scripts/update.sh        # first run by hand; exit 0 = published, nothing stale

Then `crontab -e`, host local time, any time that ends before 06:17 UTC:

    43 5 * * * $HOME/taks-catalog/scripts/update.sh >> $HOME/taks-catalog-update.log 2>&1

The clone belongs to the job: every run starts with `git reset --hard
origin/main`, so do not develop in it. After a change to `requirements.txt`,
repeat the `pip install` line.

## Supplier status (recon 2026-08)
| Supplier | Method | Notes |
|---|---|---|
| Alexela | parser (`alexela.py`) | server-rendered Drupal, text-level labeled parsing, verified. Reads the ET page: until 2026-08 it read `/en/` and published English package names, so the ids changed with the locale (`alexela-exchange-rate-electricity` -> `alexela-borsihinnaga-elekter`, and so on for all five). Prices were unaffected |
| Enefit | parser (`enefit.py`) | anonymous self-service API `iseteenindus.enefit.ee/api/v2/retail-products` discovered via XHR inspection 2026-08; VAT-inclusive, confirmed against the ET page; API ships no product names, so `BASE_NAMES` maps codes to the page's own labels |
| Elektrum | parser (`elektrum.py`) | public calculator API `minu.elektrum.ee/api/products`, found 2026-08 in the package page's `data-api-endpoints`; Smart-ID gates signing, not prices; ships VAT-exclusive values; quarterly Kaljukindel price rolls over on its own |
| Viru Elektrivõrgud (ex-VKG) | parser (`viru.py`) | server-rendered WordPress, ET labeled parsing, VAT-incl stated on page; sells nationwide despite Narva DSO roots |
| Elenger | parser (`elenger.py`) | spot margin public in HTML; fixed packages are quote-only ("from X") and intentionally not catalogued |
| 220 Energia | — merged into Alexela | invoices issued as AS Alexela; covered by the Alexela parser |

Non-backtestable package types (volume plans, virtual battery,
monthly-changing base rates, price-ceiling products, and packages whose green
surcharge is priced outside the energy component) are intentionally excluded.

## Package types (`schema_version: 2`)
Every package carries the full field set in a fixed order; fields that do not
apply are `null`. Cost of one kWh, given the hour's exchange price `spot`:

| `type` | cost per kWh | fields that matter |
|---|---|---|
| `fixed` | `rate` | `rate_cents_kwh` |
| `day_night` | `day` or `night` by hour | `day_rate_cents_kwh`, `night_rate_cents_kwh` |
| `spot` | `spot + margin` | `margin_cents_kwh` |
| `mixed` | `share * rate + (1 - share) * (spot + margin)` | `rate_cents_kwh`, `margin_cents_kwh`, `fixed_share` |
| `seasonal` | `spot + margin` in `spot_months`, `rate` otherwise | `rate_cents_kwh`, `margin_cents_kwh`, `spot_months` |

`mixed` and `spot_months` arrived with schema 2 (2026-08), for Elektrum's
Paindlik Klõps and Enefit's Hooajakindel. Version 1 consumers see no change to
the three original types, but will meet `type` values they do not know.

`seasonal` has no live entry yet: Enefit had not published Hooajakindel's winter
rate as of 2026-08-02 (re-checked against the API that day), so the package is
withheld rather than published half-priced — see `SEASONAL_FIXED_ROW_KEYS` in
`enefit.py`. The day a price row the parser cannot place shows up on that
product, the run fails and names the row key instead of going on withholding
quietly; Enefit's other packages hold their previous values as `stale` until
the key is added. The first record it then publishes is worth reading by eye.

## Good-citizen rules
robots.txt respected; identifying User-Agent linking here; one run per day;
every entry carries `source_url` + `fetched_at`; prices are public facts,
always verify current terms with the supplier before signing anything.

One exception to the User-Agent rule: `minu.elektrum.ee` answers 451 to any
User-Agent carrying a contact URL or e-mail, so `elektrum.py` sends the bare
product token `TaksCatalog/1.0` instead. Its robots.txt forbids nothing.
