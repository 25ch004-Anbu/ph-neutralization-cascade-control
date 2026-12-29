# `I-05` — Feedforward-Cascade Level/pH Neutralization Control Simulator with Valve Stiction

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Control & Automation | **Tier:** Intermediate | **Priority Score:** 8.06/10 (Rank #36)  
> **Contribution Class:** `Integration + Nonlinear Control Audit` | **Data Provenance:** `deterministic_control_simulation`

## Engineering Problem
Industrial wastewater pH neutralization is notoriously nonlinear (strong S-shaped titration curve with 10,000× gain swing near pH 7!), causing severe limit-cycle oscillations when control valves exhibit **stiction** (stick-slip friction).

## Scope & Implementation Summary
Nonlinear strong-acid/strong-base CSTR pH titration curve simulator with valve stiction hysteresis model comparing standard PID vs feedforward-assisted control against pH setpoint disturbances.

## Mathematical Model & Governing Equations
- Charge balance: $W = [H^+] - [OH^-] = [H^+] - K_w/[H^+] = C_{acid} - C_{base}$
- $\mathrm{pH} = -\log_{10}[H^+]$ (steep titration sensitivity near pH 7)
- Deadband stiction: valve holds position while $|\Delta u| < S_{band}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/ph-neutralization-cascade-control.git
cd ph-neutralization-cascade-control
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m ph_control.cli --out-dir results
```

## Repository Layout
```text
ph-neutralization-cascade-control/
├── src/ph_control/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- McAvoy, T. J., Hsu, E., & Lowenthal, S. (1972). *Ind. Eng. Chem. Process Des. Dev.*, 11(1), 68-70.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/ph-neutralization-cascade-control`.
