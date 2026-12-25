# Taks — Privacy Policy

Eesti keeles: [privacy-policy.et.md](privacy-policy.et.md) · На русском: [privacy-policy.ru.md](privacy-policy.ru.md)

Effective date: 25 December 2026

Developer: Alexander Chelpanov. Contact: alexander.chelpanov@proton.me.

Taks is an Android app that compares electricity packages against your own hourly
consumption. This policy describes what the app does with your data.

## In short

- Taks has no account, no server of its own, no analytics and no advertising.
- Your consumption, packages, contract and settings are stored only on your device.
- The developer does not receive any of your data.

## Data stored on your device

The app keeps the following on your device and nowhere else:

- your hourly electricity consumption — imported from a CSV file you choose, or downloaded
  from Elering's Estfeed portal with your own API key;
- the code of your metering point (EIC);
- day-ahead exchange prices and the list of supplier packages;
- your current contract: the package, its start and end dates;
- app settings: language, theme, alert thresholds;
- whether Taks Pro has been purchased;
- your Estfeed API key (client ID and client secret), if you enter one. It is stored
  encrypted; the encryption key is held in Android Keystore and does not leave the device.

The app's data is excluded from Android cloud backup and from device-to-device transfer.

## When the app uses the network

The app contacts four services, and only these:

1. **Elering price service** (`dashboard.elering.ee`) — to download public day-ahead
   electricity prices. The request contains a date range and nothing about you.
2. **Elering Estfeed portal** (`kc.elering.ee`, `estfeed.elering.ee`) — only if you enter
   your own API key. The app sends your key to Elering to sign in and downloads the
   consumption readings of your metering point to your device. Elering handles these
   requests under its own terms. The developer of Taks never receives your key or your
   readings.
3. **GitHub** (`raw.githubusercontent.com`) — to download the public list of supplier
   packages. The request contains nothing about you.
4. **Google Play** — when you buy or restore Taks Pro. The purchase is handled by Google
   Play under Google's terms; the developer does not receive your payment details. The
   Google Play Billing library included in the app may send Google technical information
   about its own operation.

As with any internet connection, each of these services sees the IP address your device
connects from.

## What the developer receives

Nothing from the app. Taks contains no analytics, crash-reporting or advertising
components. Google Play may show the developer aggregated statistics and crash reports
about the app, depending on the settings of your device and Google account.

## Notifications

Alerts and contract reminders are created on your device from the data stored there. No
push service is involved.

## Deleting your data

- **Settings → Delete all data** removes your consumption, prices, current contract and
  API key from the device.
- Uninstalling the app removes everything it stored.

Because the developer holds none of your data, there is nothing to delete on the
developer's side.

## Children

The app is not directed at children and collects no data from anyone.

## Changes to this policy

If the app's behaviour changes, this page will be updated and the effective date above
will change with it.
