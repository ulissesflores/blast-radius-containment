# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``output/results.json``; no number is typed by hand. Claim map ("no picture without a claim"): cards 1 to 3 are the means of the three main scenarios (flat network with slow detection, 16 segments with slow detection, 16 segments with fast behavioral detection; 400,000 replicates each); card 4 is the reduction of the defense-in-depth scenario against the flat one (``_reductions``); the chart is the segment sweep under slow detection (``segment_sweep``, 100,000 replicates per point); the banner states the second and third cards. All values are means of an illustrative stochastic model with the parameters of ``params``; the confidence intervals are Monte Carlo error only, not model uncertainty, and nothing here is a reconstruction of any real incident.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/blast-radius-containment
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>'
        )
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts)
    )
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(
        f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>'
    )
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang))
            if "vars" in spec
            else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(
        f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True)
    )
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [
        (r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]
    ]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get(
            "zero_stub", True
        )  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(
                text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end")
            )
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(
                text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start")
            )
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(
        f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows
    )
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
WINDOWS = (2, 3, 4, 6, 9, 12)


def measure() -> dict:
    """Read every number the pictures show from the committed results.

    Returns
    -------
    dict
        Mean blast radius (percent of hosts) of the four cells flat or 16 segments by 3 or 9
        epochs, taken from the detection grid (same replicates per cell), the host count, the
        replicate count per cell and the mean of each window for 16 segments; also written to ``facts.json`` and locked by
        ``test_brand_numbers.py``.
    """
    r = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    hm = r["detection_heatmap"]["values"]
    out = {
        "flat_slow": round(100 * hm["1|9"], 1),
        "micro_slow": round(100 * hm["16|9"], 1),
        "flat_fast": round(100 * hm["1|3"], 1),
        "micro_fast": round(100 * hm["16|3"], 1),
        "hosts": r["params"]["n_hosts"],
        "trials": r["trials"]["heatmap_per_cell"],
        "seed": r["master_seed"],
    }
    for w in WINDOWS:
        out[f"w{w}"] = round(100 * hm[f"16|{w}"], 1)
    return out


def _vars(f: dict, lang: str) -> dict:
    """Return the numbers substituted into the texts of ``lang``; isolated left to right in Hebrew."""
    v = {
        "h": fmt(f["hosts"], lang, 0),
        "t": fmt(f["trials"], lang, 0),
        "s": fmt(f["seed"], lang, 0),
        "a": fmt(f["flat_slow"], lang, 1) + "%",
        "b": fmt(f["micro_slow"], lang, 1) + "%",
        "c": fmt(f["micro_fast"], lang, 1) + "%",
        "d": fmt(f["flat_fast"], lang, 1) + "%",
    }
    if MARKS[lang]["rtl"]:
        v = {k: "\u2066" + x + "\u2069" for k, x in v.items()}
    return v


def _iso(lang: str, s: str) -> str:
    """Wrap ``s`` as a left-to-right isolate when ``lang`` is written right to left."""
    return "\u2066" + s + "\u2069" if MARKS[lang]["rtl"] else s


def _rows(word: str) -> list[str]:
    """Return the six chart labels: the number of epochs before containment, with ``word``."""
    return [f"{w} {word}" for w in WINDOWS]


SPEC = {
    "repo": "blast-radius-containment",
    "mark": "wave",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Blast-radius containment",
            tag="In an illustrative {h}-host model the containment window decides most of it: 16 segments lose {b} of hosts after 9 epochs, {c} after 3.",
            chips="Monte Carlo model  ·  assumed parameters  ·  not a reconstruction of any incident  ·  hashed results",
            cards=[
                "of hosts compromised on a flat network when the spread runs 9 epochs",
                "with 16 segments and 9 epochs: segmentation alone helps, most hosts still fall",
                "on a flat network stopped after 3 epochs: the window alone does most of the work",
                "with 16 segments and 3 epochs: segmentation adds a little more on top",
            ],
            chart_title="16 segments: mean blast radius by epochs before containment",
            note="Share of {h} hosts compromised when the spread is stopped; {t} replicates per bar. An epoch is a dimensionless round, not a unit of time.",
            rows=_rows("epochs"),
        ),
        "pt-BR": dict(
            title="Contenção do raio de explosão",
            tag="Num modelo ilustrativo de {h} hosts, a janela de contenção decide a maior parte: com 16 segmentos, {b} dos hosts caem em 9 épocas; {c}, em 3.",
            chips="modelo de Monte Carlo  ·  parâmetros assumidos  ·  não reconstrói incidente algum  ·  resultados com hash",
            cards=[
                "dos hosts comprometidos numa rede plana quando a propagação dura 9 épocas",
                "com 16 segmentos e 9 épocas: só a segmentação ajuda, mas a maioria dos hosts cai",
                "numa rede plana contida após 3 épocas: só a janela já faz a maior parte do trabalho",
                "com 16 segmentos e 3 épocas: a segmentação acrescenta um pouco mais",
            ],
            chart_title="16 segmentos: raio de explosão médio por épocas até a contenção",
            note="Parcela dos {h} hosts comprometidos quando a propagação é contida; {t} réplicas por barra. Época é um passo de propagação sem dimensão, não uma unidade de tempo.",
            rows=_rows("épocas"),
        ),
        "es": dict(
            title="Contención del radio de explosión",
            tag="En un modelo ilustrativo de {h} hosts, la ventana de contención decide la mayor parte: con 16 segmentos caen {b} en 9 épocas y {c} en 3.",
            chips="modelo de Monte Carlo  ·  parámetros asumidos  ·  no reconstruye ningún incidente  ·  resultados con hash",
            cards=[
                "de los hosts comprometidos en una red plana cuando la propagación dura 9 épocas",
                "con 16 segmentos y 9 épocas: la segmentación sola ayuda, pero la mayoría de los hosts cae",
                "en una red plana contenida tras 3 épocas: la ventana sola hace la mayor parte del trabajo",
                "con 16 segmentos y 3 épocas: la segmentación añade un poco más",
            ],
            chart_title="16 segmentos: radio de explosión medio según las épocas hasta la contención",
            note="Parte de los {h} hosts comprometidos cuando se detiene la propagación; {t} réplicas por barra. Una época es una ronda sin dimensión, no una unidad de tiempo.",
            rows=_rows("épocas"),
        ),
        "it": dict(
            title="Contenimento del raggio d'azione",
            tag="In un modello illustrativo di {h} host, la finestra di contenimento decide gran parte: con 16 segmenti cadono {b} in 9 epoche, {c} in 3.",
            chips="modello Monte Carlo  ·  parametri assunti  ·  non ricostruisce alcun incidente  ·  risultati con hash",
            cards=[
                "degli host compromessi in una rete piatta quando la propagazione dura 9 epoche",
                "con 16 segmenti e 9 epoche: la sola segmentazione aiuta, ma la maggior parte degli host cade",
                "in una rete piatta contenuta dopo 3 epoche: la sola finestra fa gran parte del lavoro",
                "con 16 segmenti e 3 epoche: la segmentazione aggiunge ancora un poco",
            ],
            chart_title="16 segmenti: raggio d'azione medio per epoche fino al contenimento",
            note="Quota dei {h} host compromessi quando la propagazione viene fermata; {t} repliche per barra. Un'epoca è un turno senza dimensione, non un'unità di tempo.",
            rows=_rows("epoche"),
        ),
        "he": dict(
            title="הכלת רדיוס הפגיעה",
            tag="במודל המחשה של {h} מארחים, חלון ההכלה קובע את רוב התוצאה: עם 16 מקטעים נופלים {b} מהמארחים אחרי 9 תקופות ו-{c} אחרי 3.",
            chips="מודל מונטה קרלו  ·  פרמטרים מניחים  ·  לא משחזר אירוע כלשהו  ·  תוצאות עם גיבוב",
            cards=[
                "מהמארחים נפגעים ברשת שטוחה כשההתפשטות נמשכת 9 תקופות",
                "עם 16 מקטעים ו-9 תקופות: הפרדה לבדה עוזרת, אך רוב המארחים עדיין נופלים",
                "ברשת שטוחה שנעצרת אחרי 3 תקופות: החלון לבדו עושה את רוב העבודה",
                "עם 16 מקטעים ו-3 תקופות: ההפרדה מוסיפה עוד מעט",
            ],
            chart_title="16 מקטעים: רדיוס פגיעה ממוצע לפי תקופות עד ההכלה",
            note="חלק מ-{h} המארחים שנפגעו כשההתפשטות נעצרת; {t} חזרות לכל עמודה. תקופה היא סבב חסר ממד, לא יחידת זמן.",
            rows=_rows("תקופות"),
        ),
    },
    "cards": [
        {
            "value": lambda f, lang: _iso(lang, fmt(f["flat_slow"], lang, 1) + "%"),
            "tone": "neg",
        },
        {
            "value": lambda f, lang: _iso(lang, fmt(f["micro_slow"], lang, 1) + "%"),
            "tone": "acc",
        },
        {
            "value": lambda f, lang: _iso(lang, fmt(f["flat_fast"], lang, 1) + "%"),
            "tone": "ink",
        },
        {
            "value": lambda f, lang: _iso(lang, fmt(f["micro_fast"], lang, 1) + "%"),
            "tone": "acc",
        },
    ],
    "chart": {"decimals": 1, "rows": []},
}

for _i, _w in enumerate(WINDOWS):
    SPEC["chart"]["rows"].append(
        {
            "label": {lang: t["rows"][_i] for lang, t in SPEC["text"].items()},
            "value": (lambda w: lambda f: f[f"w{w}"])(_w),
            "tone": "acc" if _w in (3, 9) else "flat",
        }
    )


def _fill_notes(facts: dict) -> None:
    """Put the chart note of each language into the chart spec."""
    for lang, t in SPEC["text"].items():
        SPEC["chart"].setdefault("note", {})[lang] = t["note"].format(
            **_vars(facts, lang)
        )


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    _fill_notes(facts)
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2) + "\n", encoding="utf-8"
    )
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
