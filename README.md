# garmin-stat-tracker

A terminal-based tool for parsing Garmin `.fit` files, storing activity data in a local SQLite database, and exploring your training statistics through a clean TUI (Text User Interface).

Built for athletes and TUI enthusiasts who want more control over their data than Garmin Connect provides.

---

## Features

- Parses `.fit` files using the official Garmin FIT SDK
- Aggregates key metrics per activity: distance, heart rate, speed, altitude, duration
- Persists all data locally in SQLite – no cloud, no account needed
- Interactive TUI built with [Textual](https://textual.textualize.io/):
  - Dashboard with average heart rate, distance and speed across all activities
  - Full activity table with keyboard navigation

---

## Requirements

- Python 3.10+
- [garmin-fit-sdk](https://pypi.org/project/garmin-fit-sdk/)
- [pandas](https://pandas.pydata.org/)
- [textual](https://textual.textualize.io/)

Install dependencies:

```bash
pip install garmin-fit-sdk pandas textual
```

---

## Usage

### 1. Import activities

Place your `.fit` files in the `./data` directory, then run:

```bash
python main.py
```

This will parse all `.fit` files and persist them into `mats.db`.

### 2. Launch the TUI

```bash
python interface.py
```

| Key | Action |
|-----|--------|
| `d` | Open activity table |
| `Escape` | Go back to dashboard |
| `q` | Quit |

---

## Project Structure

```
garmin-stat-tracker/
├── main.py          # Entry point – parses and imports .fit files
├── interface.py     # TUI application
├── loader.py        # Reads .fit files using Garmin SDK
├── aggregator.py    # Extracts and aggregates record data
├── activity.py      # Activity model
├── connector.py     # SQLite database access
├── style.tcss       # Textual CSS styles
└── data/            # Place your .fit files here
```

---

## Roadmap

- Duplicate file detection to avoid re-importing activities
- Multi-user support with separate SQLite databases per user
- USB auto-detection for direct import from Garmin devices
- Cycling and HIIT-specific metric views
