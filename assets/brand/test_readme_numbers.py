# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers of the five README files and their pictures to the results.

Purpose
-------
Checks the numbers in the picture descriptions against ``output/results.json``, the parity of the
numeric tokens among the five languages, and the presence of the language selector and of the
pictures in every README.

How to run
----------
``python -m pytest assets/brand`` from the repository root.

Status
------
Presentation checks outside the sealed chain.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/blast-radius-containment
"""

import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
FILES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
ISOLATES = dict.fromkeys(map(ord, "\u2066\u2067\u2068\u2069\u200e\u200f"))


def _text(lang: str) -> str:
    """Return one README with the bidirectional isolates removed."""
    return (ROOT / FILES[lang]).read_text(encoding="utf-8").translate(ISOLATES)


def _numbers(lang: str) -> set[str]:
    """Return the numeric tokens of one README (link targets removed, point as decimal)."""
    t = re.sub(r"\]\([^)]*\)", "](x)", _text(lang))
    t = re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", t)
    if lang not in ("en", "he"):
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    return set(re.findall(r"\d+(?:\.\d+)?", t))


def _balanced(segments: int, epochs: int, trials: int, seed: int) -> float:
    """Return the mean blast radius with the remainder hosts spread over the segments."""
    n, deg, p, cross, f = 1200, 6, 0.5, 0.5, 0.05
    rng = np.random.default_rng(seed)
    m = np.full(segments, n // segments)
    m[: n % segments] += 1
    inf = np.zeros((trials, segments), dtype=np.int64)
    inf[:, 0] = 1
    for _ in range(epochs):
        out = inf.sum(1, keepdims=True) - inf
        pressure = inf * deg / m * p + out * deg * cross * f * p / np.maximum(n - m, 1)
        inf = inf + rng.binomial(
            np.maximum(m - inf, 0), np.clip(1 - np.exp(-pressure), 0, 1)
        )
    return float(inf.sum(1).mean() / n)


def test_picture_descriptions_and_tables_state_the_results_numbers() -> None:
    """The English text prints the figures of ``results.json`` (grid cells and 400,000 runs)."""
    r = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    hm, sc = r["detection_heatmap"]["values"], r["main_scenarios"]
    raw = _text("en")
    t = re.sub(r"\s*\n(?:> )?\s*", " ", raw)
    cells = [round(hm[k] * 100, 1) for k in ("1|9", "16|9", "1|3", "16|3")]
    assert cells == [100.0, 70.1, 5.1, 3.4]
    assert (
        "| Flat network | 100.0% | 5.1% |" in raw
        and "| 16 segments | 70.1% | 3.4% |" in raw
    )
    assert "16 segments lose 70.1% of hosts when the spread runs 9 epochs and 3.4% when it stops after 3" in t
    assert "from 100.0% to **5.1%**, against 100.0% to **70.1%**" in t
    assert (
        "100.0% of hosts compromised on a flat network when the spread runs 9 epochs"
        in t
    )
    big = [
        round(sc[k]["mean"] * 100, 1) for k in ("flat_slow", "micro_slow", "micro_fast")
    ]
    assert big == [100.0, 70.2, 3.5]
    assert "give 100.0%, 70.2% and 3.5%" in t and "0.001, 0.043 and 0.004 points" in t
    hw = [
        round(sc[k]["ci95_halfwidth"] * 100, 3)
        for k in ("flat_slow", "micro_slow", "micro_fast")
    ]
    assert hw == [0.001, 0.043, 0.004]
    assert round(hm["1|2"] * 100, 1) == 1.3 and "ends at 1.3%" in t
    drop = {w: 100 * (hm[f"1|{w}"] - hm[f"16|{w}"]) for w in (2, 3, 4, 6, 9, 12)}
    assert max(drop, key=drop.get) == 6 and "most at 6 epochs, from 85.6% to 17.1%" in t
    assert [round(hm[k] * 100, 1) for k in ("1|6", "16|6")] == [85.6, 17.1]
    assert abs(drop[9] - 30) < 0.5 and round(drop[3], 1) == 1.7 and drop[12] < 1


def test_limits_stated_in_the_readme_hold() -> None:
    """The fan-out overshoot and the balanced-size cross-check of the README."""
    import blast_radius as br

    a = br.simulate(16, 1, trials=40_000, seed=513) * 1200
    assert round(float((a > 7).mean()) * 100, 1) == 3.1
    sweep = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))[
        "segment_sweep"
    ]
    assert [round(sweep[s]["mean"] * 100, 1) for s in ("32", "64")] == [40.4, 17.6]
    for segs, want in ((32, 40.4), (64, 17.6)):
        assert abs(_balanced(segs, 9, 20_000, 513) * 100 - want) < 0.3
    lo = [
        x
        for x in json.loads((ROOT / "output" / "results.json").read_text())[
            "sensitivity"
        ]["rows"]
    ]
    micro_slow = [x["micro_slow"] for x in lo]
    micro_fast = [x["micro_fast"] for x in lo]
    assert (round(min(micro_slow) * 100, 1), round(max(micro_slow) * 100, 1)) == (
        24.4,
        95.4,
    )
    assert (round(min(micro_fast) * 100, 1), round(max(micro_fast) * 100, 1)) == (
        1.6,
        5.3,
    )
    assert len(lo) == 9 and all(x["ordering_ok"] for x in lo)


def test_the_five_languages_carry_the_same_numbers() -> None:
    """Same numeric tokens in every README (decimal marks normalised)."""
    base = _numbers("en")
    for lang in ("pt-BR", "es", "it", "he"):
        other = _numbers(lang)
        assert not base - other, (lang, sorted(base - other))
        assert not other - base, (lang, sorted(other - base))


def test_every_readme_has_the_selector_and_the_pictures() -> None:
    """Language selector, banner, cards, chart, recording and lockup in each README."""
    for lang, name in FILES.items():
        t = (ROOT / name).read_text(encoding="utf-8")
        for target in FILES.values():
            if target != name:
                assert f"]({target})" in t, (lang, target)
        for kind in ("banner", "cards", "chart"):
            for theme in ("light", "dark"):
                assert f"assets/brand/{kind}-{lang}-{theme}.svg" in t, (
                    lang,
                    kind,
                    theme,
                )
        assert (
            "assets/demo/verify-light.gif" in t and "assets/demo/verify-dark.gif" in t
        ), lang
        assert "assets/brand/lab-lockup-light.png" in t, lang


def test_every_referenced_picture_exists() -> None:
    """Each ``assets/`` path that a README names is a file of the repository."""
    for name in FILES.values():
        t = (ROOT / name).read_text(encoding="utf-8")
        for rel in set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', t)):
            assert (ROOT / rel).is_file(), (name, rel)
