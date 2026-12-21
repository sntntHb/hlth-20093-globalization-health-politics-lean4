# HLTH-20093: Pure Lean 4 Formal Resolution of HLTH-20093: Globalization and Health: Political Grand Challenges

[![Verify Lean 4](https://github.com/sntntHb/hlth-20093-globalization-health-politics-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20093-globalization-health-politics-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25494917.svg)](https://doi.org/10.5281/zenodo.25494917)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20093** (Ted Schrecker, *"Globalization and health: political grand challenges"*, *Review of International Political Economy*, 2019/2020, `doi:10.1080/09692290.2019.1607768`).

## Verification
```bash
lean -o GlobalizationHealthPoliticsResolution.olean GlobalizationHealthPoliticsResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25494917`](https://doi.org/10.5281/zenodo.25494917)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25494916`](https://doi.org/10.5281/zenodo.25494916)
