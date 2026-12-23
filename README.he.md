<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" alt="הכלת רדיוס הפגיעה: במודל המחשה של 1,200 מארחים, עם 16 מקטעים נפרצים 70.1% מהמארחים אחרי 9 תקופות ו-3.4% כשההתפשטות נעצרת אחרי 3." width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

**מודל Monte Carlo בר־שחזור המתאר התפשטות רוחבית של תוכנת כופר ובוחן באיזו מידה משתנה שיעור המארחים שנפרצו בעקבות כל אחד משני אמצעים, מיקרו-סגמנטציה בגישת Zero Trust וקיצור חלון ההכלה, בהנחת ערכים נתונים לפרמטרים.**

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
> **ממצא.** במודל ההמחשה הזה, קיצור חלון ההכלה מ-⁦9⁩ ל-⁦3⁩ תקופות מפחית את השיעור הממוצע של המארחים שנפרצו יותר מאשר
> חלוקת הרשת ל-⁦16⁩ מקטעים: מ-⁦100.0%⁩ ל-⁦**5.1%**⁩, לעומת מ-⁦100.0%⁩ ל-⁦**70.1%**⁩. החלון הוא ערך קלט שמניחים מראש ולא ערך
> שנמדד, ובמודל אין גלאי. הוא רק עוצר את ההתפשטות לאחר ⁦`D`⁩ תקופות.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img src="assets/brand/cards-he-light.svg" alt="ארבעה תאים: 100.0% מהמארחים נפרצו ברשת שטוחה כשההתפשטות נמשכה 9 תקופות, 70.1% עם 16 מקטעים ו-9 תקופות, 5.1% ברשת שטוחה כשההתפשטות נעצרה לאחר 3 תקופות, 3.4% עם 16 מקטעים ו-3 תקופות" width="900">
</picture>
</p>

**המניע למאגר הזה** הוא הדיווחים הפומביים על מתקפת הכופר בשנת ⁦2024⁩ על Change
Healthcare. הוא אינו מייצג את הרשת ההיא, אינו משתמש בנתונים כלשהם ממנה ואינו אומד את
השפעת האירוע ההוא. זהו מודל סטוכסטי **להמחשה** שכל הפרמטרים שלו
הם בגדר הנחות. זהו מודל קטן ודטרמיניסטי שאפשר לקרוא במלואו. התוצאות מופקות מחדש מזרע קבוע,
ומניפסט מפרט את ערכי הגיבוב של קוד המקור ושל קובצי התוצאות.

## תרומת המאגר

1. **מודל התפשטות שקוף**: תהליך מגע בין חשופים לנגועים ברמת המקטע, עם
   זליגת תעבורת מזרח-מערב תחת חסימה כברירת מחדל (⁦`blast_radius.py`⁩, מפרט ב-⁦[`docs/algorithm.md`](docs/algorithm.md)⁩).
2. **תוצאות המפרידות בין שני אמצעי הבקרה**: ⁦400,000⁩ חזרות לשלושה תרחישים עיקריים,
   טבלת זיהוי לפי מספר המקטעים וחלונות ההכלה והרצת רגישות שבה משנים גורם אחד בכל פעם
   (⁦[`docs/findings.md`](docs/findings.md)⁩). הטבלה מראה שההשפעה של כל אמצעי תלויה בערך של האחר.
3. **בדיקת שחזור שכל אחד יכול להריץ**: מניפסט ⁦SHA-256⁩ הקושר את קוד המקור
   לתוצאות המספריות (⁦[`output/hash-chain.md`](output/hash-chain.md)⁩, ראו *שלמות הנתונים* להלן).

## המודל במבט אחד

<div dir="ltr">

```mermaid
flowchart LR
    A["1 מארח נגוע<br/>(נקודת אחיזה שהונחה מראש)"] --> B["כל מארח נגוע<br/>מבצע ניסיונות רוחביים<br/>(עוצמה deg לתקופה)"]
    B --> C{"היעד באותו<br/>מקטע?"}
    C -- "בתוך המקטע" --> D["פריצה בהסתברות p"]
    C -- "בין מקטעים (חסימה כברירת מחדל)" --> E["המעבר מותר בהסתברות f<br/>ואז פריצה בהסתברות p"]
    D --> F["עדכון מספרי הנגועים"]
    E --> F
    F -- "תקופה &lt; D" --> B
    F -- "תקופה = D (ההתפשטות נעצרה)" --> G["רדיוס פגיעה = נגועים / N"]
```

</div>

⁦`N`⁩ = מארחים, ⁦`S`⁩ = מקטעים, ⁦`deg`⁩ = עוצמת המגע הרוחבי, ⁦`p`⁩ = הסתברות לפריצה בהגעה ליעד, ⁦`f`⁩ =
שיעור תעבורת מזרח-מערב המותרת, ⁦`D`⁩ = מספר התקופות עד לעצירת ההתפשטות. **תקופה** היא
שלב התפשטות חסר ממד, ולא יום קלנדרי. ⁦`deg`⁩ מציין עוצמה ולא מכסה קשיחה.
כל מקטע מגריל את מספר הפריצות באופן בלתי תלוי, ולכן מארח נגוע אחד יכול לפרוץ ליותר מ-⁦`deg`⁩ מארחים בתקופה אחת (ב-⁦3.1%⁩ מתוך ⁦40,000⁩ הרצות של תקופה אחת המספר עלה על ⁦6⁩).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img src="assets/brand/chart-he-light.svg" alt="16 מקטעים: רדיוס הפגיעה הממוצע לפי מספר התקופות עד להכלה הוא 1.2% לאחר 2 תקופות, 3.4% לאחר 3, 6.5% לאחר 4, 17.1% לאחר 6, 70.1% לאחר 9 ו-99.1% לאחר 12" width="900">
</picture>
</p>

## התחלה מהירה

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="הקלטת מסוף: הבדיקות עוברות בהצלחה וערכי SHA-256 של blast_radius.py ושל run_all.py זהים לאלה המופיעים בקובץ output/hash-chain.md" width="900">
</picture>

**Google Colab (ללא הגדרה מוקדמת):** פתחו את התג למעלה או את
⁦[`colab/replication.ipynb`](colab/replication.ipynb)⁩. המחברת כוללת את המודל ומריצה שוב את ארבעת
התאים שבממצא עם ⁦400,000⁩ חזרות ובזרעים ⁦513⁩ עד ⁦516⁩, ולכן הממוצעים תואמים לאלה
שנשמרו במאגר עד כדי כעשירית נקודה, אך אין זהות ברמת הבתים.

**הרצה מקומית (⁦Python 3.11⁩ ומעלה, כנדרש בגרסת numpy שנקבעה):**

<div dir="ltr">

```bash
git clone https://github.com/ulissesflores/blast-radius-containment
cd blast-radius-containment
pip install -r requirements.txt
python -m pytest -q          # model tests + the README pictures and numbers
python run_all.py            # ~20 s -> output/results.json + figures
python make_provenance.py    # -> output/provenance.json + hash-chain.md
```

</div>

**Docker:**

<div dir="ltr">

```bash
docker build -t blast-radius .
docker run --rm blast-radius   # runs tests, the experiment and the provenance step
```

</div>

## פרוטוקול שחזור בחמישה שלבים

1. **בדקו את קוד המקור**: ⁦`shasum -a 256 blast_radius.py run_all.py`⁩ והשוו עם
   ⁦[`output/hash-chain.md`](output/hash-chain.md)⁩.
2. **הריצו את הבדיקות**: ⁦`python -m pytest -q`⁩.
3. **הריצו את הניסוי**: ⁦`python run_all.py`⁩ (דטרמיניסטי, זרע ⁦513⁩).
4. **צרו מחדש את המניפסט**: ⁦`python make_provenance.py`⁩.
5. **השוו**: ⁦`chain_hash`⁩ חייב להישאר ללא שינוי. רק הסעיף "Informational" (פלטפורמה,
   גרסאות ספריות, commit, ערכי גיבוב של האיורים) עשוי להשתנות בין מחשבים.

> [!WARNING]
> אם משתנה קובץ קוד או קובץ מספרי שהשרשרת מכסה, ⁦`chain_hash`⁩ משתנה. אי-התאמה פירושה שלפחות אחד הקלטים שונה.
> השוו את ערכי הגיבוב הבודדים במניפסט כדי למצוא איזה.

## שלמות הנתונים

⁦`make_provenance.py`⁩ מחשב ערך **⁦`chain_hash`⁩** יחיד, שהוא ⁦SHA-256⁩ של ייצוג JSON קנוני של
הפרמטרים, ערכי ⁦SHA-256⁩ של ארבעה קובצי מקור (⁦`blast_radius.py`⁩, ⁦`run_all.py`⁩,
⁦`make_provenance.py`⁩, ⁦`tests/test_blast_radius.py`⁩) וערכי ⁦SHA-256⁩ של שני פלטים מספריים
(⁦`results.json`⁩, ⁦`raw_replicas.jsonl`⁩). אפשר לשחזר את התוצאות המספריות מהזרע ברמת הסיבית
בגרסת numpy שנקבעה, ולכן הרצה חוזרת אמורה לתת אותו ערך גיבוב; סימון אחר של סוף שורה היה משנה את הבתים. זהו **מניפסט תוכן** ולא
הוכחה לביצוע ההרצה. הוא אינו מכסה את קובץ README, המסמכים, המחברת, קובץ Dockerfile או
המטא-נתונים. ערכי הגיבוב של האיורים, הפלטפורמה וה-commit נרשמים אך אינם נכללים בחישוב הגיבוב כי
הם משתנים בין מחשבים. לערך הגיבוב שפורסם אין עוגן חיצוני או חותמת זמן.
למי שמעוניין בנקודת ייחוס עצמאית מומלץ לשמור עותק של ערך הגיבוב שפורסם עם הגרסה.

## תוצאות

ארבעה תאים מאותה טבלת זיהוי (⁦40,000⁩ חזרות לכל תא, זרע ראשי ⁦513⁩):

| רדיוס פגיעה ממוצע | ⁦9⁩ תקופות | ⁦3⁩ תקופות |
|---|---|---|
| רשת שטוחה | ⁦100.0%⁩ | ⁦5.1%⁩ |
| ⁦16⁩ מקטעים | ⁦70.1%⁩ | ⁦3.4%⁩ |

הרצות של ⁦400,000⁩ חזרות בשלושה מהתאים האלה נותנות ⁦100.0%⁩, ⁦70.2%⁩ ו-⁦3.5%⁩, עם רווחי סמך ברמה של ⁦95%⁩
שחצאי הרוחב שלהם הם ⁦0.001⁩, ⁦0.043⁩ ו-⁦0.004⁩ נקודות. רווחים אלה מתארים את שגיאת Monte Carlo
של הממוצע שהתקבל בסימולציה בהינתן הפרמטרים. אין בהם מידע על אי-הוודאות במודל או
בפרמטרים. הטבלה המלאה (⁦2⁩ עד ⁦12⁩ תקופות, ⁦1⁩ עד ⁦64⁩ מקטעים) נמצאת ב-⁦[`output/results.json`](output/results.json)⁩.
ב-⁦[`docs/findings.md`](docs/findings.md)⁩ מופיעות שורות נבחרות ושאר הטבלאות.

קריאת הטבלה: ברשת שטוחה עצירת ההתפשטות לאחר ⁦2⁩ תקופות נותנת ערך סופי של ⁦1.3%⁩, מתחת ל-⁦3.4%⁩ שמתקבלים עם ⁦16⁩
מקטעים ועצירה לאחר ⁦3⁩. חלוקה ל-⁦16⁩ מקטעים מורידה את הממוצע יותר מכול לאחר
⁦6⁩ תקופות, מ-⁦85.6%⁩ ל-⁦17.1%⁩. הירידה היא כ-⁦30⁩ נקודות לאחר ⁦9⁩ תקופות, ⁦1.7⁩ לאחר ⁦3⁩ ופחות מ-⁦1⁩ לאחר ⁦12⁩, כשכמעט כל המארחים כבר נפרצו.

> [!NOTE]
> חזרות נוספות מצמצמות את הרווח סביב הממוצע שבסימולציה. הן אינן מקרבות את המודל לרשת אמיתית.
> לשם כך דרושים מודל אחר או פרמטרים שנמדדו. ב-⁦[`ROADMAP.md`](ROADMAP.md)⁩ מתוכנן גרף מפורש של מארחים.

## מה נטען ומה לא נטען

**נטען.** בהנחות שנקבעו לפרמטרים, במודל שדה ממוצע זה, הממוצעים הם אלה שבתאים לעיל,
הסדר (רשת שטוחה, ⁦16⁩ מקטעים לאחר ⁦9⁩ תקופות, ⁦16⁩ מקטעים לאחר ⁦3⁩ תקופות) נשמר בכל אחת
מתשע השורות של הרצת הרגישות שבה משנים גורם אחד בכל פעם (שש הפרעות ושלושה עותקים של תרחיש הבסיס), ואפשר להפיק מחדש את המספרים שפורסמו מהזרע.

**לא נטען.**

- דבר על רשת אמיתית או על אירוע אמיתי. אף פרמטר לא כויל לפי נתונים, ובמודל
  אין גלאי, עיכוב בתגובה או כשל בבידוד. "⁦3⁩ תקופות" היא ההנחה שמשהו
  עוצר את ההתפשטות לאחר ⁦3⁩ שלבים. כינויים כמו זיהוי התנהגותי או EDR מתארים את
  המניע ולא רכיב במודל.
- ששני אמצעי הבקרה מחזקים זה את זה: בטבלה, מה שאחד מהם מוסיף תלוי בערך של האחר,
  ובחלון של ⁦3⁩ תקופות החלוקה למקטעים מוסיפה מעט.
- שיש אי-תלות בפרמטרים. רק הסדר נשמר בהרצת הרגישות. לאחר ⁦9⁩ תקופות
  הממוצע עבור ⁦16⁩ מקטעים נע בין ⁦24.4%⁩ ל-⁦95.4%⁩, ולאחר ⁦3⁩ תקופות בין ⁦1.6%⁩ ל-⁦5.3%⁩. לא נבדקו
  הפרעות משותפות או שינויים ביחס בין החלונות.
- ש-⁦`cross`⁩ ו-⁦`f`⁩ ניתנים לזיהוי בנפרד. רק המכפלה שלהם נכנסת לדינמיקה.

**מגבלות ידועות המחייבות גרסה חדשה** (קוד המקור והתוצאות חתומים בחותם המניפסט, ראו
[⁦ADR 4⁩](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- גדלי מקטעים לא שווים (כשמספר המקטעים אינו מחלק את 1,200): הלחץ בין מקטעים מחלק במשלים של מקטע היעד, בעוד שבחירה אחידה בין מארחים מחוץ למקטע המקור הייתה משתמשת בגודל מקטע המקור; ההבדל הוא לכל היותר מארח אחד למקטע. ההתפרצות מתחילה במקטע 0, הגדול במארח אחד כשיש שארית.
- ⁦`raw_replicas.jsonl`⁩ מכיל שלוש רשומות מסוכמות (סיכום והיסטוגרמה עם ⁦50⁩ מחלקות), ולא את
  נתוני החזרות הגולמיים.
- שמונה הבדיקות שב-⁦`tests/`⁩ בודקות דטרמיניזם, גבולות ומונוטוניות, ולא את הממוצעים שפורסמו.
  ⁦`assets/brand/`⁩ בודק מספרים נבחרים מקובץ README באנגלית ומהתמונות מול ⁦`output/results.json`⁩, וכן שחמש המהדורות כוללות אותה קבוצת מספרים.
- התאים במפת החום (מקטע ⁦1⁩, ⁦9⁩ תקופות) ו-(⁦2⁩ מקטעים, ⁦2⁩ תקופות) חולקים את הזרע ⁦529⁩.

## מבנה המאגר

<div dir="ltr">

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

</div>

שמות קובצי האיורים ב-⁦`output/`⁩ הם בפורטוגזית (⁦`fig1_blast_distribuicao.png`⁩, ...) ונשמרים כפי שהם.
המניפסט רושם את ערכי הגיבוב של האיורים כמידע בלבד, מחוץ ל-⁦`chain_hash`⁩.

## תיעוד

- ⁦[`docs/algorithm.md`](docs/algorithm.md)⁩: מפרט המודל, פסאודו-קוד, פרמטרים, מגבלות.
- ⁦[`docs/findings.md`](docs/findings.md)⁩: טבלאות תוצאות, רגישות, עקומה.
- ⁦[`output/hash-chain.md`](output/hash-chain.md)⁩: המניפסט.
- ⁦[`ROADMAP.md`](ROADMAP.md)⁩: גרסה מתוכננת ⁦v2.0⁩ (טופולוגיה מפורשת של גרף מארחים).

## קרדיט

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/blast-radius-containment)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## ציטוט

> [!NOTE]
> התג משתמש ב-**DOI של המושג** (⁦`10.5281/zenodo.20769939`⁩), שמפנה לגרסה האחרונה שבארכיון. ה-**DOI של הגרסה** שלהלן
> (⁦`10.5281/zenodo.20769940`⁩) הוא גרסה ⁦1.0.0⁩, שנשמרה בארכיון לפני תיקון גודל המקטעים. כדי לצטט את התוצאות המתוקנות,
> ציינו גם את ה-commit. מטא-נתונים קריאים למכונה: ⁦[`CITATION.cff`](CITATION.cff)⁩.

<div dir="ltr">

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

</div>

## רישיון

הקוד (⁦`blast_radius.py`⁩, ⁦`run_all.py`⁩, ⁦`make_provenance.py`⁩, ⁦`tests/`⁩, ⁦`assets/brand/*.py`⁩) כפוף לרישיון
**⁦Apache-2.0⁩** (⁦[`LICENSE`](LICENSE)⁩). התיעוד, האיורים והתוצאות המספריות כפופים לרישיון
**⁦CC BY 4.0⁩** (⁦[`LICENSES/`](LICENSES)⁩). סמל המעבדה אינו נכלל באף אחד משני הרישיונות
(⁦[`NOTICE`](NOTICE)⁩).

## מקורות יסוד

- Rose, S., Borchert, O., Mitchell, S. & Connelly, S. (⁦2020⁩). *Zero Trust Architecture* (NIST SP ⁦800-207⁩). https://doi.org/10.6028/NIST.SP.800-207
- Rais, R., Morillo, C., Gilman, E. & Barth, D. (⁦2024⁩). *Zero Trust Networks* (2nd ed.). O'Reilly.
- Anderson, R. J. (⁦2020⁩). *Security Engineering* (3rd ed.). Wiley.

מקורות אלה מבססים את הרעיון הארכיטקטוני (חסימת תעבורת מזרח-מערב כברירת מחדל, שימוש חוזר בפרטי הזדהות). אף אחד מהם
אינו מספק תימוכין לערך מספרי כלשהו במודל.

## הערת תיקון

**2026-12-22.** גרסה ⁦1.0.0⁩ חישבה את גודל המקטע כ-⁦`1200 // S`⁩, ולכן ⁦32⁩ ו-⁦64⁩ מקטעים השמיטו ⁦16⁩ ו-⁦48⁩ מארחים. עם התיקון, הממוצעים לאחר ⁦9⁩ תקופות עוברים מ-⁦39.0%⁩ ל-⁦40.4%⁩ ומ-⁦15.6%⁩ ל-⁦17.6%⁩. התאים של מקטע ⁦1⁩ ו-⁦16⁩ מקטעים אינם משתנים. הגרסה שבארכיון שומרת על השגיאה. ראו ⁦[`ERRATA.md`](ERRATA.md)⁩.
