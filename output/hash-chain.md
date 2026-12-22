# Hash chain — chain of truth

- **chain_hash** (over source + numeric results): `d938c8ea7cbd61ba5b92451a8647660a8db5e41f8688b252dc77af2f688a8eaf`
- master_seed: `513`
- Re-running `python run_all.py && python make_provenance.py` on any machine
  with a compatible numpy reproduces this `chain_hash` (numeric results are
  bit-reproducible from the seed).

## Source (SHA-256) — hashed
- `6f6d3d8611ece498aea21715dfca137f24794d21eeee75fb83314a9ed1041e86`  blast_radius.py
- `9c1f1154e5903606f3fe9ff208edcb1c44b75bf21eb6551b465be4954f30c2fa`  run_all.py
- `5569dc94bab5dffd81dfc6399d60c6c38e709bb9078d6d1be9cd225091a0fc86`  make_provenance.py
- `9354ebdb33a09f64aa441e79bc3b2ec56b81e0a2bbfb4d29ec3112b5ba649f59`  tests/test_blast_radius.py

## Numeric results (SHA-256) — hashed
- `7c94ad0828bc2334d1d97552eca8699e0e40b8433bff841287c470d0337a2340`  results.json
- `5d8ff91c6ae127d87a135750a88d2ae348abb7e6e58b2de04d1e4d0938178d6d`  raw_replicas.jsonl

## Informational (NOT hashed)
- git_commit: `7b4936405c8ef2a0881dc3e11a4c1e00780ac99a`
- environment: `{'python': '3.15.3', 'numpy': 'n/a', 'matplotlib': 'n/a', 'platform': 'macOS-26.7.5-arm64-arm-64bit-Mach-O'}`
- figure PNG hashes: see provenance.json (toolchain-dependent).
