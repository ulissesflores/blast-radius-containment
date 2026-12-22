# Algorithm specification

## Purpose

Quantify the **blast radius** of ransomware lateral propagation and the marginal
value of two architectural controls — **microsegmentation** (default-deny
east-west) and **faster detection** (shorter containment window) — as a function
of network granularity and detection speed.

## State and dynamics

Let `N` be the number of hosts partitioned into `S` segments of size
`m_s` (`N/S` when it divides, otherwise `N // S` or one more; see below). State is the per-segment infected count `I_s` (vectorized over
`trials` Monte Carlo replicates). The seed of the outbreak is one infected host
in segment 0 (an assumed initial foothold).

At each **epoch** (a dimensionless propagation round), a susceptible host in
segment `s` is compromised with probability

```
intra = I_s            * deg / m_s            * p
inter = (I_total - I_s) * deg * cross * f / (N - m_s) * p
P(compromise) = 1 - exp(-(intra + inter))
new_infected_s ~ Binomial(susceptible_s, P(compromise))
```

where
- `deg` — lateral move attempts per infected host per epoch (credential reuse). It scales the
  contact intensity; it is not a hard budget of `deg` contacts: each segment draws its
  compromises independently from the mean-field probability, so one infected host can compromise
  more than `deg` hosts in one epoch (about 3% of 40,000 one-epoch runs exceeded 6),
- `p` — probability a *reached* host is compromised (high under valid credentials),
- `cross` — share of attempts aimed outside the host's own segment,
- `f` — fraction of boundary-crossing attempts permitted (default-deny east-west).

Propagation halts after `D` epochs (the **detection window**). The blast radius
of a replicate is `I_total / N` at halt.

### Pseudocode

```
function simulate(S, D, trials, seed):
    rng <- default_rng(seed)
    m <- balanced sizes (N // S, plus one for the first N mod S segments)
    I[t, s] <- 0 for all trials t, segments s ; I[t, 0] <- 1
    repeat D times:
        Iout  <- rowsum(I) - I
        susc  <- m - I      # per segment
        intra <- I    * deg / m_s            * p
        inter <- Iout * deg * cross * f / (N - m_s) * p
        Ph    <- 1 - exp(-(intra + inter))
        I     <- I + Binomial(max(susc,0), clip(Ph,0,1))
    return rowsum(I) / N            # blast radius per replicate
```

Segment sizes are `N // S` or one more: the first `N mod S` segments get the extra host, so the sizes sum to
`N` for every `S` (32 and 64 segments of 1,200 hosts included). The pressure formulas use each
segment's own size.

## Why "epoch" is dimensionless

An epoch is one synchronous round of lateral-movement attempts, **not** a
calendar day. The slow/fast detection windows are reported as a **ratio**
(fast = 3× faster). The windows 9 and 3 are assumptions: nothing in the model detects or
responds, it simply stops the spread after `D` epochs. Results depend strongly on `D`
([`findings.md`](findings.md)); no epoch→time calibration is claimed.

## Parameters (assumed values)

None of these values is calibrated to data or to any incident; the references ground the
architecture (default-deny east-west, credential reuse), not the numbers.

| Symbol | Default | Rationale |
|---|---|---|
| `N` | 1200 | assumed fleet size |
| `deg` | 6 | assumed lateral contact intensity per host per epoch |
| `p` | 0.5 | assumed high compromise-on-reach (valid credentials make lateral movement look legitimate; Anderson, 2020) |
| `cross` | 0.5 | assumed: half of attempts aim outside the home segment (only the product `cross·f` matters: 0.5·0.05 and 0.25·0.10 give the same dynamics) |
| `f` | 0.05 | assumed small share of east-west crossings permitted under default-deny (the principle is in NIST SP 800-207; the value is not) |
| `D_slow` | 9 | assumed long containment window |
| `D_fast` | 3 | assumed window three times shorter |

## Experiments

1. **Main scenarios** (400k replicates): flat+slow, micro(16)+slow, micro(16)+fast; means with 95% CIs.
2. **Segment sweep** (100k): blast radius vs `S ∈ {1,2,4,8,16,32,64}` at `D_slow`.
3. **Detection heatmap** (40k/cell): blast radius over `S × D`.
4. **Sensitivity** (100k/cell): perturb `deg, p, f` one at a time; the ordering flat ≥ micro-slow ≥ micro-fast holds in every cell, while the magnitudes vary widely.
5. **Security×performance curve** (illustrative): blast radius vs the algebraic east-west PDP/PEP latency `(1 - 1/S)·δ`.

## Limitations

Mean-field at segment level (no explicit host graph); homogeneous segment sizes; no detector,
response delay or isolation failure; no heterogeneous connectivity. The results are
conditional on assumed parameters and show how the model behaves, not how any real network would.
