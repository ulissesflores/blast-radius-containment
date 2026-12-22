# Hash chain — chain of truth

- **chain_hash** (over source + numeric results): `566fda12a86679431e7bfd872d58fa9909bd0c527b16a33b98e2f27e117d1721`
- master_seed: `513`
- Re-running `python run_all.py && python make_provenance.py` on any machine
  with a compatible numpy reproduces this `chain_hash` (numeric results are
  bit-reproducible from the seed).

## Source (SHA-256) — hashed
- `621d0c8f2ea65d05386990be4cc97fdb7e39c9f51199e028dd5a9fc0c09a9d33`  blast_radius.py
- `9c1f1154e5903606f3fe9ff208edcb1c44b75bf21eb6551b465be4954f30c2fa`  run_all.py
- `5569dc94bab5dffd81dfc6399d60c6c38e709bb9078d6d1be9cd225091a0fc86`  make_provenance.py
- `d86825974326049bb12ad358623178c37dd4c2535b535469860be59da686885d`  tests/test_blast_radius.py

## Numeric results (SHA-256) — hashed
- `7c94ad0828bc2334d1d97552eca8699e0e40b8433bff841287c470d0337a2340`  results.json
- `5d8ff91c6ae127d87a135750a88d2ae348abb7e6e58b2de04d1e4d0938178d6d`  raw_replicas.jsonl

## Informational (NOT hashed)
- git_commit: `ca4d00282f404e402543b551bd2effde3ab43129`
- environment: `{'python': '3.15.3', 'numpy': 'n/a', 'matplotlib': 'n/a', 'platform': 'macOS-26.7.5-arm64-arm-64bit-Mach-O'}`
- figure PNG hashes: see provenance.json (toolchain-dependent).
