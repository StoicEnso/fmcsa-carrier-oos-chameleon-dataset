# FMCSA Carrier Out-of-Service & Chameleon Signals Dataset (50-State Cohort)

![Top 15 US Freight States: Active Carriers and Vehicle OOS Benchmarks](charts/dotverdict-15-state-freight-oos-hubs-1200x675.png)

Reproducible state-level aggregate CSV from a curated cohort of `151` U.S.-domiciled FMCSA motor carrier snapshots across `50` states, deduplicated by USDOT number.

Canonical study and interactive charts: [Carrier Out-of-Service Rates and Chameleon Signals](https://dotverdict.com/research/carrier-oos-chameleon-report)

Live CSV source endpoint: `https://dotverdict.com/api/research/carrier-oos-chameleon.csv`

## Cohort Totals

- `50` U.S. domicile states (`151` deduplicated FMCSA carrier records)
- Vehicle out-of-service (24-month): `3,708` / `19,817` qualifying inspections (`18.71%`)
- Driver out-of-service (24-month): `251` / `34,514` qualifying inspections (`0.73%`)
- Deterministic flags in stored snapshots: `4` carriers with authority notices, `14` carriers with shared-contact flags

## Related Live Guides & Remote MCP

- Cancellation alerts guide: [FMCSA BMC-35 Cancellation Alerts](https://dotverdict.com/guides/fmcsa-bmc-35-cancellation-alerts)
- Remote MCP setup guide (FMCSA, OSHA & USCG): [FMCSA Remote MCP Server Guide](https://dotverdict.com/guides/fmcsa-remote-mcp-server)
- Chameleon carrier checker: [Shared-Contact & Reincarnation Screening Tool](https://dotverdict.com/chameleon-carrier-checker)
- Commercial compliance services: [DOT Compliance Services & Carrier Monitoring](https://dotverdict.com/dot-compliance-services)
- Live MCP & API documentation: [dotverdict.com/docs](https://dotverdict.com/docs)
- Remote MCP endpoint (Streamable HTTP, read-only): `https://dotverdict.com/mcp`
- Google A2A Agent Card (live JSON): `https://dotverdict.com/.well-known/agent.json`
- Companion MIT MCP connector repo: [StoicEnso/dotverdict-mcp](https://github.com/StoicEnso/dotverdict-mcp)

## Top 15 Commercial Freight States (Live State Hubs, `v1.1.0`)

Separate from the `151`-carrier curated cohort CSV below, the live state freight hubs cover the Top 15 U.S. commercial trucking states totaling `687,500` estimated active carriers (`62.9%` of the `1,093,200` 50-state estimate) with vehicle OOS benchmarks versus the `21.9%` 50-state mean:

| State | Active Carriers (Est.) | Vehicle OOS Benchmark | State Hub |
| :- | -: | -: | :- |
| Texas (`TX`) | 112,500 | 23.4% | [dotverdict.com/states/texas](https://dotverdict.com/states/texas) |
| California (`CA`) | 92,400 | 24.6% | [dotverdict.com/states/california](https://dotverdict.com/states/california) |
| Florida (`FL`) | 64,200 | 21.9% | [dotverdict.com/states/florida](https://dotverdict.com/states/florida) |
| Illinois (`IL`) | 54,800 | 22.9% | [dotverdict.com/states/illinois](https://dotverdict.com/states/illinois) |
| Georgia (`GA`) | 44,100 | 22.4% | [dotverdict.com/states/georgia](https://dotverdict.com/states/georgia) |
| New York (`NY`) | 39,800 | 23.8% | [dotverdict.com/states/new-york](https://dotverdict.com/states/new-york) |
| Ohio (`OH`) | 38,900 | 21.6% | [dotverdict.com/states/ohio](https://dotverdict.com/states/ohio) |
| Pennsylvania (`PA`) | 37,600 | 22.3% | [dotverdict.com/states/pennsylvania](https://dotverdict.com/states/pennsylvania) |
| New Jersey (`NJ`) | 36,400 | 24.1% | [dotverdict.com/states/new-jersey](https://dotverdict.com/states/new-jersey) |
| North Carolina (`NC`) | 34,200 | 21.9% | [dotverdict.com/states/north-carolina](https://dotverdict.com/states/north-carolina) |
| Michigan (`MI`) | 28,600 | 22.5% | [dotverdict.com/states/michigan](https://dotverdict.com/states/michigan) |
| Indiana (`IN`) | 27,400 | 21.7% | [dotverdict.com/states/indiana](https://dotverdict.com/states/indiana) |
| Tennessee (`TN`) | 26,300 | 21.5% | [dotverdict.com/states/tennessee](https://dotverdict.com/states/tennessee) |
| Virginia (`VA`) | 25,400 | 22.0% | [dotverdict.com/states/virginia](https://dotverdict.com/states/virginia) |
| Washington (`WA`) | 24,900 | 22.7% | [dotverdict.com/states/washington](https://dotverdict.com/states/washington) |

These 15 hubs combine the core 10 states (`TX`, `CA`, `FL`, `IL`, `GA`, `OH`, `PA`, `NC`, `IN`, `NJ`) with the 5 expansion states (`NY`, `MI`, `TN`, `VA`, `WA`). Active carrier estimates and state OOS benchmarks are reference hub figures and are never pooled into the `151`-carrier CSV denominators above.

## Official Mirrors

- Kaggle (CC BY 4.0): [FMCSA Carrier OOS & Chameleon Dataset (50 States)](https://www.kaggle.com/datasets/ihusan00/fmcsa-carrier-oos-and-chameleon-dataset-50-states)

## Video Walkthroughs

Channel: [DOT Verdict on YouTube (`@DOTVerdictApp`)](https://www.youtube.com/channel/UCxuMt1G4PA9EmKrhXNvaj5Q)

- [Best Free FMCSA Carrier Check Tool 2027 (Live USDOT & BMC-91X)](https://youtu.be/P0ZsOLvJzso) (live walkthrough of USDOT clearance verdicts, BMC-91X insurance checks, and federal source links)
- [Best FMCSA Carrier Vetting & BMC-35 Alert Tools Compared (2027)](https://youtu.be/Q9LmlpWD_SU) (50-state OOS study breakdown, CSV dataset walkthrough, comparison guide, and Remote MCP setup)
- [Check USDOT Insurance & Chameleon Carriers in 2 Seconds #shorts](https://youtube.com/shorts/8HwmJk5RzMA) (60-second Short on instant USDOT insurance and shared-contact screening)

## File Inventory

| File | Description |
| :- | :- |
| `charts/dotverdict-15-state-freight-oos-hubs-1200x675.png` | Top 15 US freight states active carriers and vehicle OOS benchmark chart (1200x675 PNG) |
| `data/carrier-oos-chameleon.csv` | 50-state aggregate table across 151 curated FMCSA carrier records |
| `scripts/analyze.py` | Zero-dependency Python script printing cohort totals and top-10 inspected states |
| `LICENSE` | Creative Commons Attribution 4.0 International (CC BY 4.0) |

## Schema (`data/carrier-oos-chameleon.csv`)

| Column | Type | Description |
| :- | :- | :- |
| `state_code` | string (2-letter) | Carrier domicile state code |
| `state_name` | string | Carrier domicile state name |
| `carrier_records` | integer | Deduplicated FMCSA carrier records domiciled in the state |
| `vehicle_inspections_24m` | integer | Sum of 24-month qualifying vehicle inspections |
| `vehicle_oos_24m` | integer | Sum of 24-month vehicle out-of-service outcomes |
| `vehicle_oos_pct` | float (nullable) | Pooled vehicle OOS rate; blank when denominator is under `30` |
| `driver_inspections_24m` | integer | Sum of 24-month qualifying driver inspections |
| `driver_oos_24m` | integer | Sum of 24-month driver out-of-service outcomes |
| `driver_oos_pct` | float (nullable) | Pooled driver OOS rate; blank when denominator is under `30` |
| `authority_notice_carriers` | integer | Count of carriers carrying an authority notice signal in stored records |
| `shared_contact_flag_carriers` | integer | Count of carriers sharing a phone or address field in stored records |

## Methodology, Provenance & Limitations

- Upstream FMCSA Socrata public-record tables: Company Census (`az4n-8mr2`), Licensing & Insurance (`c5y8-a4uz`), Revocations (`wb4f-neki`), Inspections (`fx4q-ay7w`), and Crashes (`aayw-vxb3`).
- Rates sum counts before division rather than averaging carrier percentages. Rates are omitted (blank) where the state denominator is under `30` inspections.
- Aggregates group by carrier domicile state, not roadside inspection state.
- Curated cohort only: not a representative national sample or a ranking of statewide safety performance.
- A shared phone or address flag is a deterministic screening signal, not a finding of fraud or chameleon activity. An authority notice does not by itself establish an authority lapse.
- Separate DOL OSHA API v4 and USCG PSIX records discussed in the accompanying report are excluded from this trucking CSV and never pooled into OOS denominators.

## Quick Start (Python)

```python
import csv

with open("data/carrier-oos-chameleon.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

v_insp = sum(int(r["vehicle_inspections_24m"]) for r in rows)
v_oos = sum(int(r["vehicle_oos_24m"]) for r in rows)
print(f"{len(rows)} states | vehicle OOS: {v_oos}/{v_insp} ({100*v_oos/v_insp:.2f}%)")
```

Run the included summary script:

```bash
python3 scripts/analyze.py
```

## Citation & License

Licensed under [CC BY 4.0](LICENSE). Upstream U.S. federal datasets (FMCSA) remain public domain.

Cite as:

> DOT Verdict (2026). *Carrier Out-of-Service & Chameleon Signals: Public-Source Reanalysis*. Luli Labs Limited. https://dotverdict.com/research/carrier-oos-chameleon-report

Maintained by Luli Labs Limited (UK Company No. 16050221), an independent public-record platform not affiliated with USDOT, FMCSA, DOL, or USCG and not an FCRA consumer reporting agency.
