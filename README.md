# garbanzos.org

Website for **Garbanzos.org** — the global garbanzo (chickpea) market in one place.
Plain HTML/CSS, no framework. Published by GitHub Pages from `main` → `/docs`.

- `docs/` — the live site (what visitors see).
- `build/build.py` — regenerates `docs/` (`python3 -I build/build.py`). Market News summaries are defined at the top.
- `build/report.json` — the original 2024–25 Kabuli market report.
- `capture/INVENTORY.md` — what the old GoDaddy site contained (captured 2026-11-27).
- `STATUS.md` — current state and open items.

Preview locally: `python3 -m http.server 8731 --directory docs`.
