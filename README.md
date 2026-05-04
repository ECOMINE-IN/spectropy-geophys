# spectropy-geophys

> GSI Bhukosh ingestion + magnetic, gravity, radiometric processing for the Spectropy MVP.

[![Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

## Why this matters

Per Implementation Plan §3.5: GSI Bhukosh is **not an API** — we scrape WMS layers, then re-host the result as Cloud-Optimized GeoTIFFs on GCS. Inversion (SimPEG) is **deferred past MVP**; we only do reduction-to-pole, derivatives, and upward continuation.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spectropy_geophys.cli pull-bhukosh --aoi marlagalla --layer magnetic
python -m spectropy_geophys.cli rtp --input data/raw/marlagalla_mag.tif --output data/processed/marlagalla_mag_rtp.tif
```

## Pipeline

```
GSI Bhukosh WMS  ──►  scraped tiles  ──►  georeference + mosaic  ──►  raw COG
                                                                       │
                              ┌────────────────────────────────────────┤
                              ▼                                        ▼
                       harmonica RTP                              upward continuation
                              │                                        │
                              ▼                                        ▼
                       1st / 2nd vertical derivatives             tilt derivative
                              │                                        │
                              └────────────────┬───────────────────────┘
                                               ▼
                                       processed COGs (GCS)
```

## Project layout

```
src/spectropy_geophys/
├── __init__.py
├── bhukosh.py          # WMS scraper + tile mosaic
├── processing.py       # RTP, derivatives, upward continuation (harmonica)
├── grid.py             # verde gridding for scattered point data
└── cli.py
data/
├── raw/                # not committed
└── processed/          # not committed
docs/
└── BHUKOSH_LAYERS.md   # layer name catalogue from GSI portal
tests/
```

## External tools

- [`fatiando/harmonica`](https://github.com/fatiando/harmonica) — gravity & magnetic processing
- [`fatiando/verde`](https://github.com/fatiando/verde) — gridding scattered points
- `OWSLib` — WMS client

## Out of scope for MVP

- **SimPEG inversion** — deferred to v2. Inversion needs ground constraints we don't have.
- **Radiometric deconvolution** — deferred. K/U/Th channel ratios only at MVP level.

## Contact

Spectropy · enquiry@spectropy.space
