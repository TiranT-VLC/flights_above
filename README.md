# Flights Above

**What is flying over you right now?** Flights Above turns the Kode Dot into a pocket plane spotter. It lists the aircraft around you, live, nearest first, draws them on a radar, and tells you where each one comes from, where it is going, when it should land and what the weather is like there.

[Leer en espanol](README.es.md)

*The code and the documentation of this app were written by Claude, an AI model made by Anthropic (Claude Opus 5.5), at the request and under the direction of the repository's owner.*

## Features

- **Live flights around you**, refreshed every 15 seconds: callsign, distance, altitude, route and direction.
- **Radar view**: you in the middle, north up, every plane with its track. The current weather at your location sits under the title.
- **Flight card**: airline, origin and destination airports, weather at the destination, estimated arrival time, distance to go, aircraft model, registration, speed, heading, climb or descent rate, and how high in the sky to look.
- **Automatic location** from a GPS module (F*CK or Mesh) on J3, or **by hand**: up to 8 favourite cities, about 50 built-in ones, or type any city name.
- **Two languages**: English (ENG) and Spanish (ESP).
- **Optional LED**: a short green flash each time new data arrives.
- **Search radius** from 5 to 100 km.

## Quick start

1. Make sure the Kode Dot has Wi-Fi: kodeOS Settings > Wi-Fi.
2. Optional: plug an F*CK or a Mesh module into J3 for GPS.
3. Open **Flights Above** from Apps.
4. The first time, pick a language: **ENG** or **ESP**.
5. The app looks for a GPS module for a few seconds:
   - module found: it uses your GPS position and shows the flights overhead;
   - no module: it uses the last city you chose, or opens the menu so you can pick one.

## Manual

### Buttons

| Button | Action |
|---|---|
| Pad up / down | Move through lists and menus; turn the page of a flight card |
| Pad left / right | Change radius, language and LED in the menu; switch between list and radar; previous / next flight on a card |
| **TOP** | Choose / open |
| **BOT**, short press | Back (in the menu: leave the app) |
| **BOT**, held | Home to kodeOS |
| Touch | Tap a row, a key or a plane on the radar; drag a list to scroll |

### Menu

The title shows the app's version (for example `Flights Above v1.0.0`), to tell one release from another.

| Row | What it does |
|---|---|
| Use GPS | Takes your position from the GPS module. The right side shows which module is plugged in (F*CK, Mesh or none). |
| Pick a city and Fav. cities | Your favourite cities first, then the built-in list. |
| Type a city | On-screen keyboard: type a name, press Search, pick the right place from the results (or star it). |
| Radius | 5, 10, 25, 50 or 100 km around you. |
| Language | ENG or ESP. |
| LED | On: the LED flashes green each time the flight data is updated. Off by default. |
| Flights | Back to the flight list; shows the current location. |

The app remembers the last city, the radius, the language and the LED setting.

### Favourite cities

Up to 8 favourite cities, kept on the Kode Dot, are listed first in **Pick a city and Fav. cities**, on a darker band.

- **Add**: in that list or in the search results, press **pad right** on a city, or tap the **+** at the right end of its row. It turns into a yellow **\***.
- **Remove**: press **pad right** on a favourite, or tap its **\***.
- With 8 favourites, the hint says the list is full: remove one first.

### Flight list

The title is the locality, with the city or province and the country under it, as on the radar. The nearest aircraft come first; each row shows:

- first line: callsign and distance;
- second line: route (for example `MAD>BCN`) when known, altitude in metres, and the compass direction where you will find it.

The line above the list says how many flights are in range and how old the data is. Press **TOP** or tap a row to open its card; **left / right** opens the radar.

### Radar

You are the blue dot in the middle, with north up. The rings divide the radius in thirds. Each plane is a dot with a short line showing where it is heading; planes on the ground are dimmed. Use **up / down** or tap a plane to select it (yellow); its callsign, altitude and distance appear at the bottom. Press **TOP**, or tap the selected plane again, to open its card.

### Flight card

Two pages; **up / down** turns the page, **left / right** moves to the previous or next flight.

- **Page 1, route**: airline, From, To, weather at the destination airport (temperature in Celsius, wind in km/h and where it blows from), estimated arrival (local time and minutes left), distance to go, aircraft model and its manufacturer (Airbus, Boeing, Embraer...).
- **Page 2, flight**: registration, years in service (see *Aircraft age* below), altitude, speed, heading, climbing or descending, distance from you, and the angle above the horizon to look at.

### Aircraft age

The live flight services send no build year, so the age needs a small file on the Kode Dot, made once on a computer from the [OpenSky Network aircraft database](https://opensky-network.org/datasets/metadata/):

1. Download the newest aircraft database CSV from that page (`aircraft-database-complete-YYYY-MM.csv`, or `aircraftDatabase.csv`; `.zip` and `.gz` work too).
2. Turn it into `aircraft_years.bin` with the script in this repository (Python 3, nothing to install):
   ```bash
   python tools/make_years_db.py aircraft-database-complete-2025-08.csv
   ```
3. Copy it to the Kode Dot, with kodeOS on the screen:
   ```bash
   python KodeOS/tools/kcli.py -p PORT file-put aircraft_years.bin /storage/aircraft_years.bin
   ```
   or to the SD card, `/sdcard/aircraft_years.bin`. The app reads it at start.

The internal storage is small (2 MB shared with kodeOS): when the file would pass 900 KB, the script leaves out the US block (mostly light aircraft). `--keep-us` keeps it, for the SD card. Without the file, Age shows "-". The database has build years for many airliners, not for every aircraft.

### GPS modules

- **F*CK**: detected at start and whenever it is plugged in while the app runs.
- **Mesh**: detected at start, and checked again when you choose Use GPS or every 30 seconds while GPS is wanted.
- A module plugged in takes over automatically, unless you picked a city by hand in that session.
- If the module is removed before it gets a position, the app goes back to your last city.
- A first GPS fix can take a few minutes; it works best outdoors or near a window. Meanwhile the screen shows how many satellites are in use.

## Good to know

- Only aircraft with an ADS-B transponder that the volunteer receiver network can hear appear. Many small private planes and some military flights do not.
- Routes come from a database of scheduled routes by callsign, not from the flight's plan for the day, so a route can occasionally be wrong. When a distant plane is flying away from the destination it is listed for, the arrival time shows "?".
- The arrival time is an estimate: distance to go divided by the current ground speed. It does not include the approach or holding, so the real landing is usually a few minutes later.
- The weather is model data for the airport's (or city's) coordinates, not airport observations.
- If the chosen radius holds too many aircraft, the app narrows it by itself and shows the radius actually used.

## Data sources and credits

- Aircraft positions: [airplanes.live](https://airplanes.live/), with [adsb.lol](https://adsb.lol/) as fallback. Non-commercial use.
- Flight routes: [adsbdb](https://www.adsbdb.com/). The route data is the work of David Taylor, Edinburgh, and Jim Mason, Glasgow.
- Weather and city search: [Open-Meteo](https://open-meteo.com/).
- Build years (optional file): the [OpenSky Network](https://opensky-network.org) aircraft database, for non-commercial use. Matthias Schaefer, Martin Strohmeier, Vincent Lenders, Ivan Martinovic and Matthias Wilhelm, "Bringing Up OpenSky: A Large-scale ADS-B Sensor Network for Research", IPSN 2014.
- Name of the GPS position: [BigDataCloud](https://www.bigdatacloud.com/) free client reverse geocoding, asked only with the device's own current GPS position, again after a move of 1 km.

None of these services needs an account or a key. The app sends them only the coordinates of your location (to BigDataCloud only your GPS position) and the callsigns of nearby flights; it stores nothing beyond the last city, the radius, the language and the LED setting on the Kode Dot.

## Authorship

Flights Above was written by **Claude**, an AI model made by Anthropic (Claude Opus 5.5), working in conversation with the repository's owner, who set what the app should do, tried every version on a real Kode Dot and asked for each change. All the code, the interface texts in both languages, the icon and this documentation were produced by Claude.

## Licence

- The app and the script in `tools/`: GPL-3.0-or-later.
- This manual, the schematics and the STL files: CC BY-NC-SA 4.0. Share them with credit and under the same license, but do not sell them.
