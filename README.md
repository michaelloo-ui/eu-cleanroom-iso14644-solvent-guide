# European Industrial Cleanroom (ISO 14644-1) & Process Solvent Compatibility Reference

> Open-data engineering reference tables, CSV/JSON metric specification datasets, multilingual industrial terminology (EN / DE / ES / FR), and a zero-dependency Python verification CLI — maintained by **[EuroCleanroom](https://eurocleanroom.eu/en/)** (industrial supply desk of **TCS NEXUS, S.L.**, Valencia, Spain · EU VIES `ESB27533330`).

## What Is Included

- `data/flagship_metric_specifications.csv` & `.json` — Structured metric technical specifications (`18` industrial reference configurations, zero pricing, strictly technical engineering fields).
- `tools/cleanroom_solvent_checker.py` — Zero-dependency Python 3 engineering calculator for quick bench/workshop verification.
- `docs/multilingual_glossary_en_de_es_fr.md` — Verified English, German, Spanish, and French industrial terminology across all product families and standards.
- Interactive web calculators, vector engineering drawings, and printable single-page A4 technical datasheets are hosted live at **[https://eurocleanroom.eu/en/](https://eurocleanroom.eu/en/)** (also in [Deutsch](https://eurocleanroom.eu/de/), [Español](https://eurocleanroom.eu/es/), and [Français](https://eurocleanroom.eu/fr/)).

## Quick CLI Usage

```bash
python3 tools/cleanroom_solvent_checker.py --help
python3 tools/cleanroom_solvent_checker.py
```

## ISO 14644-1 Class & Process Solvent Compatibility Summary

| Reference | ISO Classes | IPA | Acetone/MEK | DI Water | Dry/ESD | Dimensions / Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `EC-SWB-714-LP` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | caution | L 127.5 mm (±3.5) · Head 25.7 × 12.7 × 4.2 mm |
| `EC-SWB-761-LG` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | caution | L 162.5 mm (±3.0) · Head 16.8 × 6.8 × 3.2 mm · Ø3.2 mm Rod |
| `EC-SWB-743-PT` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | caution | L 70.0 mm (±3.0) · Head 12.0 × 4.0 × 3.5 mm |
| `EC-SWB-712-FM` | ISO 5, ISO 6, ISO 7 | ok | avoid | ok | caution | L 128.0 mm (±4.0) · Head 25.0 × 12.7 × 6.5–7.8 mm |
| `EC-SWB-757-FM` | ISO 5, ISO 6, ISO 7 | ok | avoid | ok | caution | L 70.0 mm (±3.0) · Head 10.5 × 3.5 × 3.5 mm |
| `EC-SWB-ESD-758` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | caution | ok | ok | L 71.0 mm (90.5 mm opt.) · Head 11.0 × 3.8 mm · 10⁶–10⁹ Ω |
| `EC-SWB-MF-68` | ISO 4, ISO 5, ISO 6 | ok | ok | ok | caution | L 68.0 mm · Head 10.5 × 3.5 × 2.8 mm |
| `EC-WIP-909-LS` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | caution | 228 × 228 mm (9 × 9") · 140 gsm · Laser-Sealed |
| `EC-WIP-404-LS` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | caution | 102 × 102 mm (4 × 4") · 120 gsm · Laser-Sealed |
| `EC-WIP-909-NW` | ISO 5, ISO 6, ISO 7 | ok | caution | ok | caution | 228 × 228 mm (9 × 9") · 68 gsm · 55/45 Non-Woven |
| `EC-WIP-IPA-70` | ISO 5, ISO 6, ISO 7 | ok | avoid | avoid | avoid | 228 × 228 mm (9 × 9") · 68 gsm 55/45 · 70% IPA |
| `EC-MAT-2436-BL` | ISO 5, ISO 6, ISO 7 | avoid | avoid | avoid | avoid | 600 × 900 mm (24 × 36") · 30 Layers · Blue |
| `EC-MAT-1836-WH` | ISO 5, ISO 6, ISO 7 | avoid | avoid | avoid | avoid | 450 × 900 mm (18 × 36") · 30 Layers · White |
| `EC-ESD-GLV-300` | ISO 5, ISO 6, ISO 7 | caution | avoid | caution | caution | L 300 mm (12") · 0.12 mm Palm · Sizes S–XL |
| `EC-ESD-TWZ-CF` | ISO 4, ISO 5, ISO 6, ISO 7 | ok | ok | ok | ok | L 130 mm · Replaceable CF Tips · 10⁶–10⁸ Ω |
| `EC-ESD-BMT-600` | ISO 5, ISO 6, ISO 7 | ok | avoid | ok | ok | 600 × 1200 × 2.0 mm · 2×10 mm Snaps · Green/Grey |
| `EC-SMT-DEK-520` | ISO 6, ISO 7 | ok | caution | ok | caution | Paper 520 mm × 10 m · Core 530 mm · ID 19.5 mm · OD ≈ 60 mm (max 62 mm) |
| `EC-PAP-A4-72G` | ISO 5, ISO 6, ISO 7 | caution | avoid | caution | caution | 210 × 297 mm (A4) · 72 gsm · White / Blue |


## Deep Engineering Guides (EN / DE / ES / FR)

- [Knitted Polyester vs. Polyurethane Foam Swabs: Solvent Compatibility (IPA, Acetone, MEK)](https://eurocleanroom.eu/en/guides/polyester-vs-polyurethane-foam-swabs-solvent-compatibility/)
- [ISO 14644-1 Cleanroom Classes (ISO 4 to ISO 7): Matching Wiper Edge-Sealing Technologies](https://eurocleanroom.eu/en/guides/iso-14644-1-cleanroom-classes-wiper-edge-sealing/)
- [Reading a Cleanroom Batch COA: Liquid Particle Count (LPC), NVR & Ion Chromatography](https://eurocleanroom.eu/en/guides/reading-cleanroom-coa-lpc-nvr-ion-chromatography/)
- [ESD Control in Electronics Cleanrooms: Surface Resistance (10⁶–10⁹ Ω) & Grounding](https://eurocleanroom.eu/en/guides/esd-control-cleanrooms-surface-resistance-grounding/)
- [SMT Stencil Underwipe Paper vs. Poly-Cellulose Rolls: Reducing Solder Bridging & Stops](https://eurocleanroom.eu/en/guides/smt-stencil-underwipe-rolls-reducing-solder-bridging/)
- [Double-Bagged Neutral & Private-Label Cleanroom Packaging for European Distributors](https://eurocleanroom.eu/en/guides/double-bagged-neutral-private-label-cleanroom-packaging/)

## Open Technical Resources

- **Live Web Reference & Calculators**: https://eurocleanroom.eu/en/
- **Machine-Readable Knowledge Base (`llms.txt`)**: https://eurocleanroom.eu/llms.txt
- **Full Technical Specification Dump (`llms-full.txt`)**: https://eurocleanroom.eu/llms-full.txt
- **European B2B Supply & Ordering Documentation**: https://eurocleanroom.eu/en/eu-b2b-ordering/

---

*Maintained by EuroCleanroom — TCS NEXUS, S.L., Calle Turia 53, Bajo Izquierda, 46008 Valencia, Spain (EU VIES: `ESB27533330` · Technical Desk: `info@eurocleanroom.eu`). All third-party OEM names or standard references are cited strictly for dimensional and engineering compatibility identification.*
