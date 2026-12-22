<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README and picture files outside the manifest; claims narrowed to what the results support

- Status: accepted
- Date: 2026-12-22

## Context

The README had one language and no pictures, and an independent read of the repository (run offline, with the
code executed) found sentences that went further than the results: facts about the 2024 Change Healthcare network
(entry point, flat topology, most hosts compromised) with no source; "microsegmentation and behavioral detection
reinforce each other" although the detection grid shows the containment window carrying most of the effect; a
"bounded fan-out" that the equations do not enforce; a headline built from the combined scenario only; a Colab
cell that printed a SHA-256 of a fixed string and called it verification; "raw replicates" for a file with three
aggregated records; and Python 3.9 as supported while the pinned numpy needs 3.11. The manifest (`chain_hash`)
covers `blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/test_blast_radius.py`, `output/results.json`
and `output/raw_replicas.jsonl`; the README, `docs/`, the notebook, the Dockerfile, the metadata and `assets/` are
outside it.

## Decision

1. The README is rewritten in English, Portuguese (Brazil), Spanish, Italian and Hebrew with a banner, four
   cards, a chart of the 16-segment row of the detection grid and a terminal recording. The pictures are drawn by
   `assets/brand/make_brand.py` from `output/results.json`; no number is typed by hand.
2. The finding is the four cells of one detection grid (flat or 16 segments, 9 or 3 epochs), with the 400,000
   replicate runs as a precision check. The incident is named only as motivation; every parameter is labelled an
   assumption; the Colab notebook states that it re-runs the headline cells with its own seeds; the Python
   requirement is 3.11; `NOTICE` carries the laboratory mark and the Contributor Covenant text.
3. `docs/findings.md` and `docs/algorithm.md` are corrected in the same way, including the segment-size
   remainder and the one-at-a-time scope of the sensitivity run.
4. Tests outside the manifest lock the presentation: `assets/brand/test_brand_numbers.py` recomputes each drawn
   number; `assets/brand/test_readme_numbers.py` checks the README figures against `output/results.json` (and
   re-derives the overshoot and the balanced-size diagnostic), the numeric parity of the five languages and the
   pictures each README embeds. `pyproject.toml` lists `assets/brand` in `testpaths`.
5. No file under the manifest changed: the `chain_hash` line of `output/hash-chain.md` is the same before and after.

## Points that need a new version (files under the manifest, not edited)

- `blast_radius.py`: segment size `N // S` drops the remainder hosts (32 and 64 segments simulate 1,184 and 1,152
  of 1,200) and the blast radius is still divided by 1,200; distribute the remainder or restrict `S` to divisors.
  The comments still say "bounded fan-out", name the Citrix portal and an "immersion scenario", and use
  "victim-like"; the equations give an intensity, not a budget, so one host can compromise more than `deg` hosts.
- `blast_radius.py` and `output/results.json`: the heatmap seeds `MASTER_SEED + 7 * s + d` coincide for (1, 9) and
  (2, 2); the segment sweep and the frontier inherit the omitted hosts.
- `run_all.py` and `output/raw_replicas.jsonl`: the file is three aggregated records, not replicates; rename it or
  publish exact frequencies with parameters and seeds. The figure file names are in Portuguese.
- `make_provenance.py`: the `if exists()` filters let a missing declared input pass silently; no external anchor
  or timestamp of the published hash.
- `tests/test_blast_radius.py`: no test locks the headline means, the interval or the replicate count.

## Alternatives considered

- Editing the sealed files now: rejected, the manifest and the published record (with a DOI) would no longer
  describe the same files; a new version can carry these changes with a new manifest.
- Keeping the old headline and adding caveats: rejected, the grid contradicts the "two controls reinforce each
  other" reading, so the sentence had to change.
- Putting the new tests in `tests/`: rejected, the listed test file is inside the chain and a new file changes it.
