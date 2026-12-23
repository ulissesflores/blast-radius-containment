# Findings

All numbers come from `output/results.json` (master seed 513). The 95% intervals describe
Monte Carlo error of the simulated mean only, conditional on the parameters; they say nothing
about model or parameter uncertainty. Every parameter of the model is an assumption (see
[`algorithm.md`](algorithm.md)), and the model does not reconstruct any real incident.

## 1. Main scenarios (400,000 replicates each)

| Configuration | Mean blast radius | 95% CI half-width | P10–P90 |
|---|---|---|---|
| Flat network, 9 epochs before containment | 99.99% | ±0.001 pp | 100–100% |
| 16 segments, 9 epochs | 70.22% | ±0.043 pp | 51.6–87.0% |
| 16 segments, 3 epochs | 3.46% | ±0.004 pp | 1.8–4.9% |

The fourth cell, a flat network stopped after 3 epochs, was not run at 400,000 replicates; it
is in the detection grid of section 3.

## 2. The four cells together (detection grid, 40,000 replicates per cell)

| Mean blast radius | 9 epochs | 3 epochs |
|---|---|---|
| Flat network | 100.0% | 5.1% |
| 16 segments | 70.1% | 3.4% |

**Reading.** In these four cells, shortening the window from 9 to 3 epochs lowers the mean more than
splitting into 16 segments. The effect of each control depends on the value of the other (section 3). On a flat network, stopping the spread after 3 epochs instead of 9 takes the mean from 100.0% to 5.1%
(94.9 points). Segmentation into 16 segments at 9 epochs takes it to 70.1% (about 30 points), and
adding segmentation at 3 epochs takes 5.1% to 3.4% (1.7 points). A flat network stopped after 2
epochs ends at 1.3%, below the 3.4% of 16 segments stopped after 3. The earlier reading of the
two controls as reinforcing each other is therefore not supported by these cells: the
effect of segmentation is large at 6 and 9 epochs and small at 2, 3 and 12, and the window is an
assumed input, not a measured one. The model has no detector, response delay or isolation failure; "3
epochs" is the assumption that something stops the spread after 3 rounds.

## 3. Detection grid, flat and 16 segments (40,000 per cell)

| Epochs before containment | 2 | 3 | 4 | 6 | 9 | 12 |
|---|---|---|---|---|---|---|
| Flat network | 1.3% | 5.1% | 18.4% | 85.6% | 100.0% | 100.0% |
| 16 segments | 1.2% | 3.4% | 6.5% | 17.1% | 70.1% | 99.1% |

## 4. Segment-granularity sweep (100,000 replicates, 9 epochs)

| Segments | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| Mean blast radius | 100.0% | 99.8% | 98.3% | 91.3% | 70.2% | 40.4% | 17.6% |

Segment sizes differ by at most one host and always sum to the 1,200 hosts, so 32 and 64 segments
simulate the whole fleet. Version 1.0.0 computed `1200 // S`, which dropped 16 and 48 hosts and capped
the two means at 98.67% and 96%; its published values were 39.0% and 15.6%. The headline cells (1
and 16 segments) are identical in both versions, to the last bit.

## 5. Sensitivity (one parameter at a time)

Each of `deg ∈ {4, 6, 8}`, `p ∈ {0.3, 0.5, 0.7}` and `f ∈ {0.02, 0.05, 0.10}` is perturbed alone
(seven distinct configurations; the baseline appears three times in the nine rows). In all of them
flat ≥ 16 segments at 9 epochs ≥ 16 segments at 3 epochs, but that ordering is largely built into
the scenarios, which also differ in the window. The magnitudes move a lot: 16 segments at 9
epochs ranges from 24.4% to 95.4%, and at 3 epochs from 1.6% to 5.3%. The numbers are not
independent of the parameters; only the ordering is, under one-at-a-time changes. Joint
perturbations and changes of the window ratio were not run.

## 6. Security and performance curve (illustrative)

The expected per-call east-west latency `(1 - 1/S)·δ`, with δ = 0.8 ms, is algebraic: it
rises from 0 to 0.7875 ms as the segments go from 1 to 64. It is plotted next to the blast
radius for illustration. It does not identify an optimal architecture: between 16 and 32 segments the sweep gains
29.9 points for 0.025 ms more, and between 32 and 64 it gains 22.8 points for 0.0125 ms more.
