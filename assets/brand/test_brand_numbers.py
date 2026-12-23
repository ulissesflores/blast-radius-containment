# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the committed results.

Purpose
-------
``assets/brand/make_brand.py`` reads ``output/results.json`` and draws the banner, the cards and
the chart. This test recomputes each drawn number from the same file by an independent route and
checks that every picture prints it.

How to run
----------
``python -m pytest assets/brand`` from the repository root.

Status
------
Presentation checks outside the sealed chain; the manifest hashes the numeric results.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/blast-radius-containment
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402


def _results() -> dict:
    """Return the committed ``output/results.json``."""
    return json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))


def test_card_numbers_come_from_the_results() -> None:
    """The four cards are the cells flat or 16 segments by 9 or 3 epochs of the detection grid."""
    f = make_brand.measure()
    hm = _results()["detection_heatmap"]["values"]
    assert f["flat_slow"] == round(hm["1|9"] * 100, 1) == 100.0
    assert f["micro_slow"] == round(hm["16|9"] * 100, 1) == 70.1
    assert f["flat_fast"] == round(hm["1|3"] * 100, 1) == 5.1
    assert f["micro_fast"] == round(hm["16|3"] * 100, 1) == 3.4
    r = _results()
    assert (f["hosts"], f["trials"], f["seed"]) == (1200, 40000, 513)
    assert r["trials"]["heatmap_per_cell"] == 40000


def test_chart_rows_are_the_detection_grid_for_16_segments() -> None:
    """The six bars are the means of the 16-segment row of the grid, in percent of hosts."""
    f = make_brand.measure()
    hm = _results()["detection_heatmap"]["values"]
    want = [round(hm[f"16|{w}"] * 100, 1) for w in make_brand.WINDOWS]
    assert [f[f"w{w}"] for w in make_brand.WINDOWS] == want
    assert want == [1.2, 3.4, 6.5, 17.1, 70.1, 99.1]


def test_committed_facts_are_current() -> None:
    """``facts.json`` equals what ``measure()`` returns now."""
    committed = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    assert committed == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Every card and chart row, in every language and theme, prints the number it claims."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for card in make_brand.SPEC["cards"]:
                assert card["value"](f, lang) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for w in make_brand.WINDOWS:
                assert make_brand.fmt(f[f"w{w}"], lang, 1) in chart


def test_committed_images_match_the_generator(tmp_path: Path) -> None:
    """Every committed SVG is byte-identical to what ``make_brand.py`` draws from the results."""
    facts = make_brand.measure()
    make_brand.fill_notes(facts)
    names = make_brand.write_all(make_brand.SPEC, tmp_path, facts)
    assert sorted(names) == sorted(p.name for p in HERE.glob("*.svg"))
    for name in names:
        assert (HERE / name).read_bytes() == (tmp_path / name).read_bytes(), name
