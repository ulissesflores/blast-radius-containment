<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" alt="הכלת רדיוס הפגיעה: במודל להמחשה עם 1,200 מארחים, חלון ההכלה קובע את רוב התוצאה. ב-16 מקטעים אובדים 70.1% מהמארחים לאחר 9 תקופות ו-3.4% לאחר 3" width="900">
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
> **ממצא.** במודל הזה חלון ההכלה אחראי לרוב ההשפעה. ברשת שטוחה,
> עצירת ההתפשטות לאחר ⁦3⁩ תקופות במקום ⁦9⁩ מפחיתה את רדיוס הפגיעה הממוצע
> מ-⁦100.0%⁩ ל-⁦5.1%⁩. חלוקה ל-⁦16⁩ מקטעים מורידה את הערך לאחר ⁦9⁩ תקופות מ-⁦100.0%⁩ ל-⁦70.1%⁩ ומוסיפה הפחתה של ⁦1.7⁩ נקודות בלבד כאשר
> החלון כבר עומד על ⁦3⁩ תקופות (מ-⁦5.1%⁩ ל-⁦3.4%⁩). החלון הוא ערך קלט שמניחים מראש ולא ערך שנמדד,
> ובמודל אין גלאי. הוא רק עוצר את ההתפשטות לאחר ⁦`D`⁩ תקופות.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img src="assets/brand/cards-he-light.svg" alt="ארבעה תאים: 100.0% מהמארחים נפרצו ברשת שטוחה כשההתפשטות נמשכה 9 תקופות, 70.1% עם 16 מקטעים ו-9 תקופות, 5.1% ברשת שטוחה כשההתפשטות נעצרה לאחר 3 תקופות, 3.4% עם 16 מקטעים ו-3 תקופות" width="900">
</picture>
</p>

**המניע למאגר הזה** הוא הדיווחים הפומביים על מתקפת הכופר בשנת ⁦2024⁩ על Change
Healthcare. הוא אינו מייצג את הרשת ההיא, אינו משתמש בנתונים כלשהם ממנה ואינו אומד את
השפעת האירוע ההוא. זהו מודל סטוכסטי **להמחשה** שכל הפרמטרים שלו
הם בגדר הנחות. המאגר מציע מודל קטן ודטרמיניסטי שאפשר לבחון. כל מספר
ניתן להפקה מחדש מזרע קבוע ומופיע במניפסט שחושב עבורו ערך גיבוב.

## תרומת המאגר

1. **מודל התפשטות שקוף**: תהליך מגע בין חשופים לנגועים ברמת המקטע, עם
   זליגת תעבורת מזרח-מערב תחת חסימה כברירת מחדל (⁦`blast_radius.py`⁩, מפרט ב-⁦[`docs/algorithm.md`](docs/algorithm.md)⁩).
2. **תוצאות המפרידות בין שני אמצעי הבקרה**: ⁦400,000⁩ חזרות לשלושה תרחישים עיקריים,
   טבלת זיהוי לפי מספר המקטעים וחלונות ההכלה והרצת רגישות שבה משנים גורם אחד בכל פעם
   (⁦[`docs/findings.md`](docs/findings.md)⁩). הטבלה היא שמראה כי השפעת החלון דומיננטית.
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
התאים שבממצא עם ⁦400,000⁩ חזרות וזרעים משלה, ולכן הממוצעים תואמים לאלה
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
> אם קובץ מקור כלשהו או תוצאה מספרית כלשהי משתנים, ⁦`chain_hash`⁩ משתנה. אי-התאמה פירושה
> שהתוצאות שפורסמו אינן תואמות עוד לקוד שפורסם.

## שלמות הנתונים

⁦`make_provenance.py`⁩ מחשב ערך **⁦`chain_hash`⁩** יחיד, שהוא ⁦SHA-256⁩ של ייצוג JSON קנוני של
הפרמטרים, ערכי ⁦SHA-256⁩ של ארבעה קובצי מקור (⁦`blast_radius.py`⁩, ⁦`run_all.py`⁩,
⁦`make_provenance.py`⁩, ⁦`tests/test_blast_radius.py`⁩) וערכי ⁦SHA-256⁩ של שני פלטים מספריים
(⁦`results.json`⁩, ⁦`raw_replicas.jsonl`⁩). אפשר לשחזר את התוצאות המספריות מהזרע ברמת הסיבית
בגרסת numpy שנקבעה, ולכן הרצה חוזרת מניבה אותו ערך גיבוב. זהו **מניפסט תוכן** ולא
הוכחה לביצוע ההרצה. הוא אינו מכסה את קובץ README, המסמכים, המחברת, קובץ Dockerfile או
המטא-נתונים. ערכי הגיבוב של האיורים, הפלטפורמה וה-commit נרשמים אך אינם נכללים בחישוב הגיבוב כי
הם משתנים בין מחשבים. לערך הגיבוב שפורסם אין עוגן חיצוני או חותמת זמן.
למי שמעוניין בנקודת ייחוס עצמאית מומלץ לשמור עותק של ערך הגיבוב שפורסם עם הגרסה.

## תוצאות

ארבעה תאים מאותה טבלת זיהוי (⁦40,000⁩ חזרות לכל תא, זרע ⁦513⁩):

| רדיוס פגיעה ממוצע | ⁦9⁩ תקופות | ⁦3⁩ תקופות |
|---|---|---|
| רשת שטוחה | ⁦100.0%⁩ | ⁦5.1%⁩ |
| ⁦16⁩ מקטעים | ⁦70.1%⁩ | ⁦3.4%⁩ |

הרצות של ⁦400,000⁩ חזרות בשלושה מהתאים האלה נותנות ⁦100.0%⁩, ⁦70.2%⁩ ו-⁦3.5%⁩, עם רווחי סמך ברמה של ⁦95%⁩
שחצאי הרוחב שלהם הם ⁦0.001⁩, ⁦0.043⁩ ו-⁦0.004⁩ נקודות. רווחים אלה מתארים את שגיאת Monte Carlo
של הממוצע שהתקבל בסימולציה בהינתן הפרמטרים. אין בהם מידע על אי-הוודאות במודל או
בפרמטרים. הטבלה המלאה (⁦2⁩ עד ⁦12⁩ תקופות) ושאר הטבלאות מופיעות בקובץ
⁦[`docs/findings.md`](docs/findings.md)⁩.

קריאת הטבלה: ברשת שטוחה עצירת ההתפשטות לאחר ⁦2⁩ תקופות נותנת ערך סופי של ⁦1.3%⁩, מתחת ל-⁦3.4%⁩ שמתקבלים עם ⁦16⁩
מקטעים ועצירה לאחר ⁦3⁩. לחלוקה למקטעים יש השפעה גדולה בהרבה כשהחלון ארוך (⁦70.1%⁩ לעומת
⁦100.0%⁩ לאחר ⁦9⁩ תקופות) מאשר כשהוא קצר.

> [!NOTE]
> הגדלת מספר החזרות מצמצמת את הרווח ולא את הממוצע. הממוצע כבר היה מדויק במדגמים
> קטנים. שינוי הממוצעים מחייב מודל אחר או פרמטרים אחרים, כפי שמתוכנן במסמך
> ⁦[`ROADMAP.md`](ROADMAP.md)⁩ (גרף מפורש של מארחים).

## מה נטען ומה לא נטען

**נטען.** בהנחות שנקבעו לפרמטרים, במודל שדה ממוצע זה, הממוצעים הם אלה שבתאים לעיל,
הסדר (רשת שטוחה, ⁦16⁩ מקטעים לאחר ⁦9⁩ תקופות, ⁦16⁩ מקטעים לאחר ⁦3⁩ תקופות) נשמר בכל אחת
מתשע השורות של הרצת הרגישות שבה משנים גורם אחד בכל פעם (שש הפרעות ושלושה עותקים של תרחיש הבסיס), ואפשר להפיק מחדש את המספרים שפורסמו מהזרע.

**לא נטען.**

- דבר על רשת אמיתית או על אירוע אמיתי. אף פרמטר לא כויל לפי נתונים, ובמודל
  אין גלאי, עיכוב בתגובה או כשל בבידוד. "⁦3⁩ תקופות" היא ההנחה שמשהו
  עוצר את ההתפשטות לאחר ⁦3⁩ שלבים. כינויים כמו זיהוי התנהגותי או EDR מתארים את
  המניע ולא רכיב במודל.
- ששני אמצעי הבקרה מחזקים זה את זה. הטבלה מראה שהשפעת החלון דומיננטית ושהחלוקה למקטעים
  מוסיפה מעט כשהחלון כבר קצר.
- שיש אי-תלות בפרמטרים. רק הסדר נשמר בהרצת הרגישות. לאחר ⁦9⁩ תקופות
  הממוצע עבור ⁦16⁩ מקטעים נע בין ⁦24.4%⁩ ל-⁦95.4%⁩, ולאחר ⁦3⁩ תקופות בין ⁦1.6%⁩ ל-⁦5.3%⁩. לא נבדקו
  הפרעות משותפות או שינויים ביחס בין החלונות.
- ש-⁦`cross`⁩ ו-⁦`f`⁩ ניתנים לזיהוי בנפרד. רק המכפלה שלהם נכנסת לדינמיקה.

**מגבלות ידועות המחייבות גרסה חדשה** (קוד המקור והתוצאות חתומים בחותם המניפסט, ראו
[⁦ADR 4⁩](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- תוקן בגרסה זו: גדלי המקטעים מאוזנים כעת (נבדלים לכל היותר במארח אחד ומסתכמים ב-1,200). גרסה 1.0.0 השתמשה ב-`1200 // S`, שדימתה 1,184 ו-1,152 מארחים עבור 32 ו-64 מקטעים והגבילה את שני ממוצעי הסריקה ל-98.67% ול-96%; הערכים שפורסמו היו 39.0% ו-15.6%, והמתוקנים הם 40.4% ו-17.6%. התאים הראשיים (1 ו-16 מקטעים) זהים ביט-לביט בשתי הגרסאות. הגרסה שפורסמה 1.0.0 כוללת שגיאה זו; ראו [ERRATA.md](ERRATA.md).
- גדלי מקטעים לא שווים (כשמספר המקטעים אינו מחלק את 1,200): הלחץ בין מקטעים מחלק במשלים של מקטע היעד, בעוד שבחירה אחידה בין מארחים מחוץ למקטע המקור הייתה משתמשת בגודל מקטע המקור; ההבדל הוא לכל היותר מארח אחד למקטע. ההתפרצות מתחילה במקטע 0, הגדול במארח אחד כשיש שארית.
- ⁦`raw_replicas.jsonl`⁩ מכיל שלוש רשומות מסוכמות (סיכום והיסטוגרמה עם ⁦50⁩ מחלקות), ולא את
  נתוני החזרות הגולמיים.
- שבע הבדיקות שב-⁦`tests/`⁩ בודקות דטרמיניזם, גבולות ומונוטוניות, ולא את הממוצעים שפורסמו.
  ⁦`assets/brand/`⁩ מוסיף בדיקות המחייבות התאמה בין המספרים בקובץ README זה לאלה שב-⁦`output/results.json`⁩.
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

שמות קובצי האיורים ב-⁦`output/`⁩ הם בפורטוגזית (⁦`fig1_blast_distribuicao.png`⁩, ...). הם
חלק מהפלטים החתומים ונשמרים כפי שהם.

## תיעוד

- ⁦[`docs/algorithm.md`](docs/algorithm.md)⁩: מפרט המודל, פסאודו-קוד, פרמטרים, מגבלות.
- ⁦[`docs/findings.md`](docs/findings.md)⁩: תוצאות מלאות, רגישות, עקומה.
- ⁦[`output/hash-chain.md`](output/hash-chain.md)⁩: המניפסט.
- ⁦[`ROADMAP.md`](ROADMAP.md)⁩: גרסה מתוכננת ⁦v2.0⁩ (טופולוגיה מפורשת של גרף מארחים).

## קרדיט

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## ציטוט

> [!NOTE]
> התג משתמש ב-**DOI של המושג** (⁦`10.5281/zenodo.20769939`⁩), שמפנה תמיד
> לגרסה האחרונה. כדי לצטט בדיוק את הגרסה הזאת, השתמשו ב-**DOI של הגרסה** שלהלן
> (⁦`10.5281/zenodo.20769940`⁩, ⁦v1.0.0⁩). מטא-נתונים קריאים למכונה: ⁦[`CITATION.cff`](CITATION.cff)⁩.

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
