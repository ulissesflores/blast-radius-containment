<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img src="assets/brand/banner-en-light.svg" alt="Blast-radius containment: In an illustrative 1,200-host model, 16 segments lose 70.1% of hosts when the spread runs 9 epochs and 3.4% when it stops after 3." width="900">
</picture>

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**A reproducible Monte Carlo model of ransomware lateral propagation, and how much a Zero Trust microsegmentation and a shorter containment window each change the share of hosts compromised, under assumed parameters.**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20769939-blue.svg)](https://doi.org/10.5281/zenodo.20769939)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](https://opensource.org/licenses/Apache-2.0)
[![Docs: CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?logo=python&logoColor=white)](pyproject.toml)
[![CI](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml)
[![Reproducible](https://img.shields.io/badge/reproducible-SHA--256_manifest-success.svg)](./output/hash-chain.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/blast-radius-containment/blob/main/colab/replication.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18566/badge)](https://www.bestpractices.dev/projects/18566)

</div>

> [!IMPORTANT]
> **Finding.** In this illustrative model, shortening the containment window from 9 to 3 epochs lowers the mean share
> of compromised hosts more than splitting the network into 16 segments: from 100.0% to **5.1%**, against 100.0% to
> **70.1%**. The window is an assumed input, not a measured one, and the model has no detector: it only stops the
> spread after `D` epochs.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img src="assets/brand/cards-en-light.svg" alt="Four cells: 100.0% of hosts compromised on a flat network when the spread runs 9 epochs; 70.1% with 16 segments and 9 epochs; 5.1% on a flat network stopped after 3 epochs; 3.4% with 16 segments and 3 epochs" width="900">
</picture>
</p>

This repository is **motivated by** public reporting on the 2024 ransomware attack on Change
Healthcare. It does not represent that network, uses none of its data and does not estimate the
impact of that incident: it is an **illustrative** stochastic model whose parameters are all
assumptions. It is a small, deterministic model that can be read in full. Its results regenerate from a fixed seed, and
a manifest lists the hashes of the source and of the result files.

## What this contributes

1. **A transparent propagation model**: a segment-level susceptible-infected contact process with
   default-deny east-west leakage (`blast_radius.py`; specification in
   [`docs/algorithm.md`](docs/algorithm.md)).
2. **Results that separate the two controls**: 400,000 replicates for three main scenarios, a
   detection grid over segments and containment windows, and a one-at-a-time sensitivity run
   ([`docs/findings.md`](docs/findings.md)). The grid shows that the effect of each control
   depends on the value of the other.
3. **A reproducibility check anyone can run**: a SHA-256 manifest binding the source and the
   numeric results ([`output/hash-chain.md`](output/hash-chain.md); see *Integrity* below).

## Model at a glance

```mermaid
flowchart LR
    A["1 infected host<br/>(assumed foothold)"] --> B["each infected host<br/>makes lateral attempts<br/>(intensity deg per epoch)"]
    B --> C{"target in the<br/>same segment?"}
    C -- "intra" --> D["compromise w.p. p"]
    C -- "inter (default-deny)" --> E["crossing allowed w.p. f<br/>then compromise w.p. p"]
    D --> F["update infected counts"]
    E --> F
    F -- "epoch &lt; D" --> B
    F -- "epoch = D (spread stopped)" --> G["blast radius = infected / N"]
```

`N` = hosts, `S` = segments, `deg` = lateral contact intensity, `p` = compromise-on-reach, `f` =
permitted east-west fraction, `D` = epochs before the spread is stopped. An **epoch** is a
dimensionless propagation round, not a calendar day. `deg` is an intensity, not a hard budget:
each segment draws its compromises independently, so one infected host can compromise more than
`deg` hosts in an epoch (3.1% of 40,000 one-epoch runs exceeded 6).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img src="assets/brand/chart-en-light.svg" alt="16 segments: mean blast radius by epochs before containment is 1.2% at 2 epochs, 3.4% at 3, 6.5% at 4, 17.1% at 6, 70.1% at 9 and 99.1% at 12" width="900">
</picture>
</p>

## Quick start

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Terminal recording: the tests pass, and the SHA-256 of blast_radius.py and run_all.py equal the ones listed in output/hash-chain.md" width="900">
</picture>

**Google Colab (no setup):** open the badge above or
[`colab/replication.ipynb`](colab/replication.ipynb). It embeds the model and re-runs the four
cells of the finding at 400,000 replicates with seeds 513 to 516, so the means agree with the
committed ones to about a tenth of a point, not byte for byte.

**Local (Python 3.11 or newer, the pinned NumPy needs it):**

```bash
git clone https://github.com/ulissesflores/blast-radius-containment
cd blast-radius-containment
pip install -r requirements.txt
python -m pytest -q          # model tests + the README pictures and numbers
python run_all.py            # ~20 s -> output/results.json + figures
python make_provenance.py    # -> output/provenance.json + hash-chain.md
```

**Docker:**

```bash
docker build -t blast-radius .
docker run --rm blast-radius   # runs tests, the experiment and the provenance step
```

## Five-step replication protocol

1. **Check the source**: `shasum -a 256 blast_radius.py run_all.py` and compare with
   [`output/hash-chain.md`](output/hash-chain.md).
2. **Run the tests**: `python -m pytest -q`.
3. **Run the experiment**: `python run_all.py` (deterministic, seed 513).
4. **Rebuild the manifest**: `python make_provenance.py`.
5. **Compare**: `chain_hash` must be unchanged; only the "Informational" section (platform,
   library versions, commit, figure hashes) may differ between machines.

> [!WARNING]
> If a source or numeric file covered by the chain changes, `chain_hash` changes. A mismatch means that at least one hashed input differs; compare the
> individual hashes in the manifest to find which one.

## Integrity

`make_provenance.py` computes one **`chain_hash`**, a SHA-256 over a canonical JSON of the
parameters, the SHA-256 of four source files (`blast_radius.py`, `run_all.py`,
`make_provenance.py`, `tests/test_blast_radius.py`) and the SHA-256 of two numeric outputs
(`results.json`, `raw_replicas.jsonl`). The numeric results are bit-reproducible from the seed
with the pinned NumPy, so a re-run should give the same
hash; other line endings would change the bytes. This is a **content manifest**, not a
proof of execution: it does not cover the README, the documents, the notebook, the Dockerfile or
the metadata; figure hashes, platform and commit are recorded but left out of the hash because
they vary between machines; and there is no external anchor or timestamp for the published hash.
A reader who wants an independent reference should keep a copy of the released hash.

## Results

Four cells from the same detection grid (40,000 replicates each; master seed 513):

| Mean blast radius | 9 epochs | 3 epochs |
|---|---|---|
| Flat network | 100.0% | 5.1% |
| 16 segments | 70.1% | 3.4% |

The 400,000-replicate runs of three of these cells give 100.0%, 70.2% and 3.5%, with 95%
confidence half-widths of 0.001, 0.043 and 0.004 points. Those intervals describe Monte Carlo
error of the simulated mean, conditional on the parameters; they say nothing about model or
parameter uncertainty. The full grid (2 to 12 epochs, 1 to 64 segments) is in
[`output/results.json`](output/results.json); [`docs/findings.md`](docs/findings.md) has selected rows and the other tables.

Reading the grid: a flat network stopped after 2 epochs ends at 1.3%, below the 3.4% of 16
segments stopped after 3. Splitting into 16 segments lowers the mean most at 6 epochs, from
85.6% to 17.1%. The drop is about 30 points at 9 epochs, 1.7 at 3 and less than 1 at 12, when almost every host has already fallen.

> [!NOTE]
> More replicates narrow the interval around the simulated mean; they do not bring the model closer to a real network.
> That takes another model or measured parameters. [`ROADMAP.md`](ROADMAP.md) plans an explicit host graph.

## What is and isn't claimed

**Claimed.** Under the assumed parameters, in this mean-field model, the means of the cells above;
that the ordering flat, 16 segments at 9 epochs, 16 segments at 3 epochs holds in each of the
nine rows of the one-at-a-time sensitivity run (six perturbations and three copies of the baseline); and that the published numbers regenerate from the seed.

**Not claimed.**

- Anything about a real network or incident: no parameter is calibrated to data, and the model has
  no detector, response delay or isolation failure. "3 epochs" is the assumption that something
  stops the spread after 3 rounds. Labels such as behavioral detection or EDR describe the
  motivation, not a component of the model.
- That the two controls reinforce each other: in the grid, what one adds depends on the value of the other,
  and with a window of 3 epochs segmentation adds little.
- Independence from the parameters: only the ordering survives the sensitivity run. At 9 epochs the
  mean of 16 segments ranges from 24.4% to 95.4%, and at 3 epochs from 1.6% to 5.3%. Joint
  perturbations and changes of the window ratio were not run.
- That `cross` and `f` are separately identified: only their product enters the dynamics.

**Known limits that need a new version** (the source and results are sealed by the manifest, see
[ADR 4](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- Unequal segment sizes (when the segment count does not divide 1,200): the inter-segment pressure divides by the destination segment's complement, whereas a uniform choice among hosts outside the source segment would use the source segment's size; the difference is at most one host per segment. The outbreak starts in segment 0, which is one host larger when there is a remainder.
- `raw_replicas.jsonl` holds three aggregated records (summary and a 50-bin histogram), not the raw
  replicates.
- The eight tests of `tests/` check determinism, bounds and monotonicity, not the published means;
  `assets/brand/` tests selected numbers of the English README and of the
  pictures against `output/results.json`, and that the five editions carry the same set of numbers.
- The heatmap cells (1 segment, 9 epochs) and (2 segments, 2 epochs) share the seed 529.

## Layout

```text
blast-radius-containment/
├── blast_radius.py        # core model and experiments
├── run_all.py             # runs everything -> output/
├── make_provenance.py     # SHA-256 manifest
├── tests/                 # model tests (determinism, bounds, monotonicity)
├── assets/brand/          # README pictures drawn from output/results.json, with their tests
├── assets/demo/           # terminal recordings (vhs)
├── colab/                 # notebook that re-runs the four cells
├── docs/                  # algorithm.md, findings.md, ADRs, community files in 5 languages
├── output/                # results and figures (committed for audit)
├── Dockerfile · requirements.txt · pyproject.toml
└── CITATION.cff · .zenodo.json · codemeta.json
```

Figure file names in `output/` are in Portuguese (`fig1_blast_distribuicao.png`, ...) and are kept as they are. The
manifest records the figure hashes as information, outside `chain_hash`.

## Documentation

- [`docs/algorithm.md`](docs/algorithm.md): model specification, pseudocode, parameters, limitations.
- [`docs/findings.md`](docs/findings.md): results tables, sensitivity, curve.
- [`output/hash-chain.md`](output/hash-chain.md): the manifest.
- [`ROADMAP.md`](ROADMAP.md): planned v2.0 (explicit host-graph topology).

## Author

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Page of this repository](https://ulissesflores.com/en/repositorios/blast-radius-containment)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

> [!NOTE]
> The badge uses the **concept DOI** (`10.5281/zenodo.20769939`), which resolves to the latest archived version. The
> **version DOI** below (`10.5281/zenodo.20769940`) is version 1.0.0, archived before the segment-size correction; to cite
> the corrected results, give the commit as well. Machine-readable metadata: [`CITATION.cff`](CITATION.cff).

```bibtex
@software{flores_blast_radius_containment_2026,
  author       = {Flores, Carlos Ulisses},
  title        = {{Blast-Radius Containment: a reproducible Monte Carlo
                   model of ransomware lateral propagation under Zero
                   Trust microsegmentation}},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {1.0.0},
  doi          = {10.5281/zenodo.20769940},
  url          = {https://doi.org/10.5281/zenodo.20769940},
  orcid        = {0000-0002-6034-7765}
}
```

## License

Code (`blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/`, `assets/brand/*.py`) under
**Apache-2.0** ([`LICENSE`](LICENSE)); documentation, figures and the numeric results under
**CC BY 4.0** ([`LICENSES/`](LICENSES)). The laboratory mark is outside both licences
([`NOTICE`](NOTICE)).

## Anchor references

- Rose, S., Borchert, O., Mitchell, S. & Connelly, S. (2020). *Zero Trust Architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207
- Rais, R., Morillo, C., Gilman, E. & Barth, D. (2024). *Zero Trust Networks* (2nd ed.). O'Reilly.
- Anderson, R. J. (2020). *Security Engineering* (3rd ed.). Wiley.

These ground the architectural idea (default-deny east-west, credential reuse); none of them
supports a numeric value of the model.

## Correction note

**2026-12-22.** Version 1.0.0 computed segment sizes as `1200 // S`, so 32 and 64 segments left out 16 and 48 hosts. With the correction, the means at 9 epochs go from 39.0% to 40.4% and from 15.6% to 17.6%. The cells with 1 and 16 segments do not change. The archived version keeps the error. See [`ERRATA.md`](ERRATA.md).
