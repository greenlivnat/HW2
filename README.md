<div dir="rtl">

# מאחורי הקלעים של הבינה המלאכותית
### מהנתון הראשון ועד לתשובה שעל המסך

**מחברות:** ליאת קפהזידר ולבנת בנסון · **קוד קבוצה:** LIATLVNT · **מטלה:** 02

ספר מדע פופולרי בעברית (PDF, ‏44 עמודים) על הדרך שעוברת שאלה שהוקלדה לצ'טבוט, עד שעל המסך מופיעה תשובה. הספר נכתב, נבדק והודר במערכת של סוכני בינה מלאכותית (Claude Code), בהנחיית המחברות ובפיקוחן. כל שלב בתהליך מתועד בריפו הזה.

<p align="center">
  <img src="screenshots/01_cover.png" width="23%" alt="כריכה">
  <img src="screenshots/03_chapter_opener.png" width="23%" alt="פתיחת פרק 1">
  <img src="screenshots/05_temperature_chart.png" width="23%" alt="פרק 4: גרף הטמפרטורה">
  <img src="screenshots/06_experiment_chart.png" width="23%" alt="פרק 5: תוצאות הניסוי">
</p>

> **גרסה v1.0.1 (2026-11-30): ספר מתוקן שנבנה ונבדק בפועל.** הגרסה משלבת את הביקורת העצמאית של ליאת ב-Codex ([PR #1](https://github.com/greenlivnat/HW2/pull/1)), אחרי שכל הצעה בה אומתה מול המקור הראשוני. כל מה שהשתנה מאז v1.0 מפורט ב[סעיף 15](#15-גרסה-v101-מהביקורת-העצמאית-לספר-מתוקן). גרסה v1.0, שהוגשה ב-2026-11-20, נשמרת כפי שהיא ב-[`releases/book_v1.0.pdf`](releases/book_v1.0.pdf).

| | |
|---|---|
| 📕 הספר | [`book.pdf`](book.pdf) (גרסה נוכחית), גרסאות קודמות ב-[`releases/`](releases/) |
| ✅ ביקורת סופית | [`docs/FINAL_SUBMISSION_AUDIT.md`](docs/FINAL_SUBMISSION_AUDIT.md) · [`docs/FINAL_INDEPENDENT_REVIEW.md`](docs/FINAL_INDEPENDENT_REVIEW.md) · [`docs/FINAL_REQUIREMENTS_AUDIT.md`](docs/FINAL_REQUIREMENTS_AUDIT.md) |
| 🤝 עבודה משותפת | [`docs/COLLABORATION.md`](docs/COLLABORATION.md) |
| 🧭 סטטוס | [`docs/STATUS.md`](docs/STATUS.md) |
| 📜 שינויים | [`CHANGELOG.md`](CHANGELOG.md) |
| 🧯 תקלות | [`docs/INCIDENTS.md`](docs/INCIDENTS.md) (IR-01 עד IR-28) |
| 📦 תיעוד חיצוני | [`docs/external/ai_book_documentation/`](docs/external/ai_book_documentation/) (ChatGPT, תהליך וגרסאות קודמות) |

---

## 1. חזון הספר
הספר עוקב אחרי חוט עלילתי אחד: קוראת ששואלת מכונה למה הבצק שלה לא תפח. משם הוא יורד שכבה אחר שכבה: מה זו בינה מלאכותית (פרק 1), איך מכונה לומדת מנתונים (2), מה קורה בתוך רשת נוירונית (3), איך מודל שפה מייצר תשובה טוקן אחר טוקן (4), איך בודקים מודל (5), מה המכונה לא יודעת (6), ומה תפקידו של האדם (7). הנספח, "כך נוצר הספר שאתם קוראים", מספר איך הספר עצמו נבנה.

עקרונות המסמך המחייב (`docs/PRD.md`):
- **כל טענה עם מקור מאומת.** אין מקורות, נתונים או צילומי מסך מומצאים.
- **ניסוי אמיתי.** הגרף בפרק 5 מחושב בניסוי של הספר, ולא מנתונים מדומים.
- **כל המחשה נוצרת מקוד.** ‏Matplotlib ו-TikZ, בלי תמונות חיצוניות.
- **סגנון מדע פופולרי בקול מקורי:** פתיחה בשאלה, סיום בתובנות, וחמש תיבות תוכן קבועות.

## 2. ארכיטקטורת הסוכנים
חמישה סוכנים בארכיטקטורת כוכב. סוכן-העל מתאם, והסוכנים לא מדברים זה עם זה ישירות. כל המידע עובר דרך קבצים, כך שלכל שלב נשאר תיעוד.

```mermaid
flowchart TB
    U([המחברות]) -->|בקשה, אישור| O[Orchestrator<br/>סוכן-העל]
    O -->|משימה בקובץ| R[research-agent<br/>מחקר ואימות מקורות]
    O -->|משימה בקובץ| W[writer-agent<br/>כתיבה ותיקון פרקים]
    O -->|משימה בקובץ| V[reviewer-agent<br/>ביקורת · Detector]
    O -->|דוח ליקויים| F[fixer-agent<br/>תיקון מינימלי]
    R -->|docs/SOURCES.md| W
    W -->|chapters/*.txt| V
    V -->|VERDICT: PASS / REVISE| O
    V -.->|ליקוי שיטתי| O
    O -->|CLS · ממיר · סקריפטים| B[(build.py → book.pdf)]
    B -->|qa-super: 8 Skills| V
```

| סוכן | תפקיד | כותב רק ל- |
|---|---|---|
| **Orchestrator** | מתכנן, מפעיל, בודק שערים (`git status`, ספירות, מזהים), מתעד. אינו כותב תוכן במקום הסוכנים | `docs/STATUS.md`, ‏`agents/runs/*` |
| **research-agent** | מאתר מקורות ומאמת אותם (DOI, רמת גישה, ציטוט ומיקום) | `docs/sources/`, ‏`docs/SOURCES.md` |
| **writer-agent** | כותב ומתקן פרקים על בסיס מקורות מאומתים בלבד | `chapters/*.txt` |
| **reviewer-agent** | ביקורת בלתי תלויה עם ציון ופסק. במצב **Detector** מאתר ליקויים ב-PDF המהודר | `agents/runs/review_*.md` |
| **fixer-agent** | מתקן במינימום שינוי לפי דוח. ליקוי שיטתי מוסלם לסוכן-העל ומתוקן בכלי, לא בטקסט | `chapters/*.txt` |

**כללים:** סוכן אחד בכל רגע; עד 3 סבבי תיקון ליחידה; כל דוח ביקורת מסתיים ב-`VERDICT: PASS` או `VERDICT: REVISE`; כל הפעלה מתועדת ב-`agents/runs/<agent>_<unit>_r<N>.md` (הפרומפט המלא והפלט הגולמי). הפרוטוקול: [`agents/orchestrator_agent.md`](agents/orchestrator_agent.md).

**Skills** (`.claude/skills/`, ‏13): חמישה נהלי סוכנים (`agent-*`) ושמונה בדיקות איכות (`qa-*`). הבדיקות הן קוד דטרמיניסטי (`scripts/qa.py`), שבודק כיווניות, טבלאות, קוד וניסוי, איורים, עימוד, תשתית וגרסת התבנית. `qa-super` מריץ את כולן.

## 3. תהליך הפיתוח
```mermaid
flowchart LR
    M1[M1<br/>הקמה, PRD,<br/>Smoke Test] --> M2[M2<br/>מחקר מקורות] --> M3[M3<br/>7 פרקים + נספח<br/>Writer ⇄ Reviewer] --> M4[M4<br/>ניסוי UCI Digits<br/>ואיורים] --> M5A[M5A<br/>CLS · LuaLaTeX<br/>Detector ⇄ Fixer] --> X{{ביקורת חיצונית<br/>ChatGPT}} --> M5B[M5B + M6<br/>תיקונים · README] --> M7[M7<br/>הגשה]
```

| שלב | מה נעשה | ראיות |
|---|---|---|
| M1 | PRD, ארכיטקטורת סוכנים, ‏Smoke Test (‏80 ← 92) | `agents/runs/smoke_test/` |
| M2 | 73 רשומות מקור, 61 שמישות; כל פרק עם 3 מקורות שמישים לפחות | `docs/SOURCES.md` |
| M3 | Writer ← Reviewer לכל פרק, commit לכל פרק שעבר | `agents/runs/m3_summary.md` |
| M4 | ניסוי מוגדר מראש, ‏3 גרפי Matplotlib ו-7 תרשימי TikZ | `python/`, ‏`latex/figures/` |
| M5A | תבנית `aibook.cls`, ממיר TXT ל-TeX, ‏IEEE, ‏Detector ‏84 ← Fixer ← ‏96 | `agents/runs/review_m5a_r2.md` |
| ביקורת חיצונית | ChatGPT מצא ליקויי עימוד ודיוקים מדעיים שהביקורת הפנימית פספסה | `prompts/12_m5b_m6_external_review.txt` |
| M5B + M6 | תיקונים בכלים, מקורות חדשים, נספח מורחב, Detector, ‏README | `agents/runs/*_m5b_*` |

### גרף השיפור: ציוני הביקורת הפנימית
<img src="assets/charts/figA_2_scores.png" width="70%" alt="ציונים ראשוניים מול סופיים">

> אלה **ציוני ביקורת פנימית של reviewer-agent**, בסבב הראשון ובסבב האחרון של כל יחידה. הם אינם ציון של מרצה או של בודק אנושי. הנתונים: [`python/data/review_scores.csv`](python/data/review_scores.csv).

## 4. תוצאות הניסוי (פרק 5)
מסווג MLP קטן (שכבה נסתרת אחת של 32 נוירונים) על **UCI Optical Recognition of Handwritten Digits**. מקור הנתונים: Alpaydin & Kaynak, 1998, ברישיון CC BY 4.0. העותק הוא `load_digits` של scikit-learn: ‏1,797 תמונות של 8×8 פיקסלים. כל ההגדרות נקבעו **לפני ההרצה** ב-[`python/experiment_config.json`](python/experiment_config.json): ‏seed ‏42, חלוקה של 75% אימון ו-25% בדיקה עם ריבוד, ‏40 תקופות. לניסוי אין קבוצת אימות. קבוצת הבדיקה נמדדת לדיווח בלבד.

| מדד | ערך |
|---|---|
| דוגמאות אימון / בדיקה | 1,347 / 450 |
| דיוק אימון בסוף (תקופה 40) | 0.998 |
| דיוק בדיקה בסוף (תקופה 40) | 0.976 |
| פער הכללה מוערך בסוף | 2.2 נקודות אחוז |
| הפער המרבי | 3.8 נקודות, בתקופה 8 (0.920 מול 0.882) |

<img src="screenshots/06_experiment_chart.png" width="45%" alt="דיוק אימון מול דיוק בדיקה">

שחזור: `python python/generate_chart.py` כותב את `python/data/digits_accuracy.csv`. הבדיקה `python scripts/qa.py code --rerun` מריצה את הניסוי מחדש ומשווה את התוצאה לקובץ השמור.

## 5. מבנה הפרויקט
```
ai_book_starter/
├── book.pdf                 # הספר (נוצר ב-build.py)
├── main.tex                 # מסמך-העל: כריכה, קרדיטים, תוכן, פרקים, ביבליוגרפיה
├── references.bib           # נוצר מ-chapters/*.txt (IEEE)
├── chapters/*.txt           # מקור האמת לתוכן (כותבים ומתקנים כאן)
├── latex/
│   ├── aibook.cls           # התבנית (v1.2.0, עם CHANGELOG פנימי)
│   ├── chapters/*.tex       # נוצרים מה-TXT, לא עורכים ידנית
│   ├── figures/*.tex        # תרשימי TikZ
│   └── layout_tight.tex     # נוצר ב-scripts/layout.py
├── python/                  # הניסוי, הגרפים והנתונים (data/)
├── assets/charts/           # גרפי Matplotlib (PDF + PNG)
├── scripts/                 # build, txt2tex, make_bib, qa, layout, screenshots
├── docs/                    # PRD, OUTLINE, STATUS, SOURCES, INCIDENTS, PROMPT_HISTORY, TODO, PLAN
├── agents/                  # הגדרות הסוכנים, runs/ (כל הרצה), tasks/ (משימות)
├── .claude/agents, skills/  # הגדרות תתי-הסוכנים ו-13 Skills
├── prompts/                 # הפרומפטים של המשתמשות, לפי הסדר
├── releases/                # גרסאות PDF משמעותיות
└── screenshots/             # צילומי מסך מתוך הספר
```

## 6. התקנה והידור
**דרישות:** Python 3.11 ומעלה (נבנה ב-3.13.2), ‏TeX Live או MiKTeX עם LuaLaTeX, ‏biber ו-latexmk (ב-Windows גם Perl, למשל Strawberry Perl), ‏poppler-utils (`pdftotext`, ‏`pdfinfo`, ‏`pdftoppm`, ‏`pdffonts`), והגופן **Assistant** (רישיון OFL, מ-Google Fonts).

**הקמה במחשב חדש:**
1. מתקינים את הגופן Assistant **לכל המשתמשים**, ומריצים `luaotfload-tool --update`.
2. מתקינים את TeX. ב-MiKTeX: מפעילים את MiKTeX Console פעם אחת, מחוץ לכל ארגז חול, ומעדכנים חבילות.
3. `python -m pip install -r requirements.txt`
4. **`python scripts/preflight.py`**: בודק את כל הכלים, מהדר מסמך LuaLaTeX קטן עם Assistant, ובודק ש-Matplotlib מוצא את הגופן. מתחילים לבנות רק כשהפלט הוא `READY`.

```bash
python scripts/preflight.py             # בדיקת סביבה לפני בנייה ראשונה (IR-27)
python scripts/build.py                 # גרפים → bib → TXT→TeX → LuaLaTeX+biber → book.pdf → QA
python scripts/build.py --experiment    # כולל הרצה מחדש של הניסוי
python scripts/qa.py super              # כל בדיקות האיכות → agents/runs/qa/qa_report.md
python scripts/screenshots.py           # צילומי מסך מעודכנים מתוך book.pdf
latexmk main.tex                        # הידור בלבד (LuaLaTeX, לפי .latexmkrc)
```
ב-Windows מריצים `python`, ולא `py`.

```bash
python scripts/contact_sheet.py         # כל עמודי הספר בגיליונות קשר, לבדיקה חזותית (build_logs/contact/)
cd scripts && python -m unittest test_m8_regressions test_codex_regressions   # בדיקות רגרסיה (14)
```

**תקלות נפוצות ופתרונן:**
| תסמין | סיבה | פתרון |
|---|---|---|
| ‏LuaLaTeX נכשל ביצירת `lualatex.fmt`, או מופיע "Windows error 5" / "access denied" | ה-TeX לא מורשה לכתוב לפרופיל המשתמש או ל-registry (למשל בתוך ארגז חול). כך נכשלה הבנייה בביקורת של ליאת (IR-20, ‏IR-27) | מריצים פעם אחת `lualatex --version`, וב-MiKTeX גם `initexmf --dump=lualatex`, כמשתמש רגיל ומחוץ לארגז החול |
| ‏Matplotlib: ‏"findfont: Font family 'Assistant' not found" | הגופן לא מותקן, או שמטמון הגופנים ישן | מתקינים את Assistant, מוחקים את מטמון Matplotlib (`matplotlib.get_cachedir()`) ומריצים שוב |
| ההידור הסתיים בהצלחה אבל ה-PDF ריק | סדר הטעינה של חבילות LaTeX (IR-01) | לא עורכים את סדר ה-`RequirePackage` ב-`latex/aibook.cls` |
| `[FAILED] latex: timed out after 300s` | תקיעה לסירוגין ברמת המערכת (IR-19, ‏IR-28) | מריצים את `build.py` שוב פעם אחת. אם זה חוזר, מריצים `latexmk -g main.tex` ובודקים את `main.log` |
| `git apply` נכשל על טלאי תקין | המרת סופי שורות (`core.autocrlf`, ‏IR-24) | ‏`.gitattributes` כבר מטפל בזה. בעותק ישן מחילים מה-blob: `git show HEAD:<path> \| git apply` |
| ‏`make_bib.py` נעצר: "Hebrew left in references.bib" | הערה בעברית ברשומה של מקור באנגלית | מוסיפים תרגום ל-`HEBREW_NOTES` ב-`scripts/make_bib.py` |

## 7. צילומי מסך
| | | |
|---|---|---|
| <img src="screenshots/02_toc.png" alt="תוכן עניינים"> | <img src="screenshots/04_neuron_math.png" alt="נוסחת הנוירון"> | <img src="screenshots/07_appendix_scores.png" alt="נספח: ציוני הביקורת"> |
| תוכן עניינים, עם מספור זהה ל-PDF | פרק 3: הנוסחה והסימון המתמטי | הנספח: איור נ.2 |

## 8. התפתחות הגרסאות
| תגית | commit | מה | PDF |
|---|---|---|---|
| v0.1 | `32317ba` | הקמה (M1) ומחקר מקורות (M2) | |
| v0.2 | `57f249d` | השלמת הכתיבה (M3): 7 פרקים ונספח | |
| v0.9 | `d5b7b50` | ספר מלא לפני הביקורת החיצונית (46 עמ') | [`releases/book_v0.9.pdf`](releases/book_v0.9.pdf) |
| v0.95 | `498ec46` | אחרי תיקוני הביקורת החיצונית (43 עמ') | [`releases/book_v0.95.pdf`](releases/book_v0.95.pdf) |
| v1.0 | `283bd03` ואחריו commit הסיום | גרסת ההגשה של 2026-11-20. הספר זהה ל-v0.95, ונוספו התיעוד החיצוני ואישור הביקורת החיצונית הסופית | [`releases/book_v1.0.pdf`](releases/book_v1.0.pdf) |
| **v1.0.1** | ענף `livnat/final-academic-remediation` (התגית נוצרת רק אחרי אישור המחברות למיזוג) | **הגרסה המתוקנת:** הביקורת של ליאת אומתה ושולבה, ליקויי העימוד הידועים תוקנו בכלים, ונוספו בדיקות רגרסיה. 44 עמ'. פירוט ב[סעיף 15](#15-גרסה-v101-מהביקורת-העצמאית-לספר-מתוקן) | [`releases/book_v1.0.1.pdf`](releases/book_v1.0.1.pdf) |

**למה v1.0.1 ולא v1.1:** אין בגרסה פרק חדש, ואין שינוי במבנה או בטענות המרכזיות. יש בה תיקוני דיוק בתוך טענות קיימות, תיקוני ייחוס של מקורות, תיקוני עימוד ובדיקות. זו גרסת תיקון.

פירוט: [`CHANGELOG.md`](CHANGELOG.md).

## 9. ניהול משאבים וטוקנים
- **עד סוף M5A:** תועדו 51 הפעלות של תתי-סוכנים, ולשלוש מהן לא נרשם מספר טוקנים. סך הכול **3,511,855 טוקנים**:

  | סוכן | הפעלות | טוקנים |
  |---|---:|---:|
  | writer | 20 | 1,277,930 |
  | reviewer | 19 | 1,408,658 |
  | research | 11 | 722,285 |
  | fixer | 1 | 102,982 |
- **M5B:** research ‏137,008 (החלק שאחרי החידוש), ‏writer ‏137,161, ‏Detector: ראו `agents/runs/reviewer_m5b_r1.md`.
- **אמצעי חיסכון:**
  - סוכן אחד בכל רגע (אחרי HTTP 429, ‏IR-03).
  - קובצי משימה ועובדות במקום הדבקת הקשר ארוך.
  - בדיקות איכות בקוד במקום קריאה של מודל.
  - סבב Detector/Fixer אחד לכל הספר.
  - איחוד משימות של אותו סוכן להרצה אחת.
  - הניסוי רץ פעם אחת, ונבדק לשחזור רק בסוף.
- **נקודות התאוששות:** טבלת חבילות ב-`docs/STATUS.md` §0. אחרי ניתוק בודקים את `git status` וממשיכים מהחבילה הראשונה שלא הושלמה.

## 10. תקלות, פתרונות ולקחים
`docs/INCIDENTS.md` כולל 28 רשומות (IR-20 עד IR-23 מהביקורת של ליאת, ו-IR-24 עד IR-28 מ-M8). כל רשומה מפרידה בין עובדות להשערות, ומסתיימת במניעה שיטתית. מבחר:

| # | תקלה | פתרון שיטתי |
|---|---|---|
| IR-01 | PDF ריק אחרי הידור "מוצלח" | סדר טעינה ב-CLS (tikz ו-tcolorbox לפני polyglossia) |
| IR-03, ‏04, ‏18 | ניתוק API, ‏HTTP 429, פקיעת התחברות | נקודות התאוששות; חידוש אותו סוכן; סוכן אחד בכל רגע |
| IR-05, ‏09 | תיבות ותרשימים זזו מחוץ לעמוד; תיבה שבורה איבדה מסגרת | מסגרת LTR מפורשת ב-CLS; תיבות לא נשברות |
| IR-12 | עובדה שגויה בקובץ העובדות של סוכן-העל | מספרים על הניסוי מחושבים מה-CSV ולא נכתבים ביד |
| IR-14 | עברית הפוכה בגרפים | ‏Matplotlib 3.11 מסדר עברית בעצמו; בדיקה התנהגותית ב-qa-img |
| IR-15 | תיבת תובנות לבדה בעמוד כמעט ריק | `scripts/layout.py` מסדר פרקים צפוף יותר באופן אוטומטי |
| IR-16 | ‏`x_i` ו-`\sum` כטקסט גולמי | סימון `$...$` בממיר; ‏qa-typeset נכשל על TeX גולמי |
| IR-19 | בנייה שנתקעה (לא שוחזרה) | מגבלת זמן לכל שלב ב-build.py |

**לקחים:**
1. **בדיקה אוטומטית היא תנאי הכרחי ולא מספיק.** ‏qa-super עבר נקי, וליקויים חזותיים נמצאו רק בבדיקה בעין, אצל Detector ואצל ChatGPT. כל ליקוי כזה הפך לבדיקה חדשה.
2. **ליקוי שחוזר מתקנים בכלי ולא בטקסט.** תיקון אחד בתבנית או בממיר תיקן את כל הפרקים בבת אחת.
3. **עין מבחוץ.** מודל אחר, שלא השתתף בכתיבה, מצא את מה שהביקורת הפנימית (‏96, ‏PASS) לא מצאה.
4. **התאוששות מתחילה במה שקיים בפועל** (`git status`, קבצים), ולא במה שזוכרים שנעשה.
5. **ציון פנימי הוא כלי בקרה ולא אישור איכות.** ההחלטה על הגשה נשארת אצל המחברות.

### בקרת איכות בגרסה v0.95
- **qa-super:** ‏**92 PASS · 0 WARN · 0 FAIL** (`agents/runs/qa/qa_report.md`). כולל את השחזור של הניסוי, שיצא זהה בית אחר בית.
- **שחזור הספר:** אחרי ניקוי מלא של קובצי הביניים, `build.py` הפיק ספר בן 43 עמודים עם טקסט זהה (השוואת hash של `pdftotext`).
- **Detector:** ‏93, ‏REVISE. שני הליקויים הבינוניים (D-m5b-01, ‏D-m5b-02) תוקנו, ואחריהם האימות האוטומטי עבר.

### ליקויים שהיו ידועים ב-v1.0, ותוקנו ב-v1.0.1
| מזהה | ליקוי ב-v1.0 | התיקון ב-v1.0.1 (בכלים, עם בדיקת רגרסיה) |
|---|---|---|
| D-m5b-03 | נוסחאות ארוכות בתיבת המעבדה בפרק 3 נשברו בין שורות בפסקה מימין לשמאל | ‏`aibook.cls` 1.3.0: נוסחה בתוך שורה לא נשברת. qa-BiDi בודק את זה |
| D-m5b-06 | ‏URL נשבר אחרי "https:" (ב-[60] ובעוד שתי רשומות), ומילים בעברית ברשומות באנגלית | ה-scheme נשאר בקופסה אחת שלא נשברת (`aibook.cls`). ‏`make_bib.py` מתרגם את ההערות ונעצר אם נשארה עברית. ‏qa-typeset ו-qa-BiDi בודקים את שניהם |

## 11. התוצר הסופי מול תיעוד הגרסאות הקודמות
| | מה זה | איפה |
|---|---|---|
| ✅ **התוצר הנוכחי (v1.0.1, ‏44 עמ')** | הספר המתוקן, קוד המקור שלו, הגרפים והתרשימים, וצילומי המסך שבסעיף 7, שהופקו מחדש מהגרסה הזו | [`book.pdf`](book.pdf), ‏[`releases/book_v1.0.1.pdf`](releases/book_v1.0.1.pdf), ‏[`screenshots/`](screenshots/) |
| 🕘 גרסת ההגשה הקודמת (v1.0, ‏43 עמ') | הספר לפני שילוב הביקורת של ליאת. צילומי המסך שלה נשמרו לצורך השוואה | [`releases/book_v1.0.pdf`](releases/book_v1.0.pdf), ‏[`screenshots/v1.0/`](screenshots/v1.0/) |
| 🕘 גרסה קודמת (v0.9, ‏46 עמ') | הספר לפני הביקורת החיצונית | [`releases/book_v0.9.pdf`](releases/book_v0.9.pdf) |
| 🕘 תיעוד תהליך (חיצוני) | חבילת ChatGPT: ביקורת על v0.9, יומן ליווי, צילומי טרמינל מהעבודה, ועמודי טיוטה של v0.9 | [`docs/external/ai_book_documentation/`](docs/external/ai_book_documentation/) |
| 🕘 תיעוד תהליך (פנימי) | כל הרצה של כל סוכן, דוחות ביקורת ו-QA | [`agents/runs/`](agents/runs/), ‏[`docs/PROMPT_HISTORY.md`](docs/PROMPT_HISTORY.md) |

### גרפים ותרשימים של התוצר הסופי
- **גרפי Matplotlib** (נוצרים מקוד, ב-[`python/make_figures.py`](python/make_figures.py)):
  - [פונקציות הפעלה (3.1)](assets/charts/fig3_1_activations.png)
  - [טמפרטורה (4.1)](assets/charts/fig4_1_temperature.png)
  - [ניסוי UCI Digits (5.1)](assets/charts/fig5_1_accuracy.png)
  - [ציוני הביקורת הפנימית (נ.2)](assets/charts/figA_2_scores.png)
- **תרשימי TikZ** (קוד מקור ב-[`latex/figures/`](latex/figures/), מוצגים בספר): עיגולים מקוננים (1.1), מסלול הדוגמאות (2.1), רשת נוירונים (3.2), מודל שפה ב-9 בלוקים (4.2), גבולות הידע (6.1), האדם במעגל (7.1), ארכיטקטורת הסוכנים (נ.1).
- **צילומי מסך נבחרים מהספר:**
  - [כריכה](screenshots/01_cover.png)
  - [תוכן עניינים](screenshots/02_toc.png)
  - [פתיחת פרק](screenshots/03_chapter_opener.png)
  - [נוסחה](screenshots/04_neuron_math.png)
  - [טמפרטורה](screenshots/05_temperature_chart.png)
  - [ניסוי](screenshots/06_experiment_chart.png)
  - [נספח](screenshots/07_appendix_scores.png)

## 12. חבילת התיעוד החיצונית (ChatGPT)
המחברות ליוו את העבודה בשיחה עם ChatGPT, והתיעוד ממנה שולב כמו שהוא, בלי עריכה, בתיקייה [`docs/external/ai_book_documentation/`](docs/external/ai_book_documentation/). **החבילה מתעדת את התהליך ואת הגרסאות הקודמות.** היא אינה בדיקה עצמאית של התוצר הסופי. לפי ההערה שלה עצמה, ה-PDF בן 43 העמודים לא נבדק בה.

| תיקייה | תוכן | גרסה |
|---|---|---|
| [`README.md`](docs/external/ai_book_documentation/README.md) | תיאור החבילה וסייגיה | |
| [`external_review/EXTERNAL_REVIEW.md`](docs/external/ai_book_documentation/external_review/EXTERNAL_REVIEW.md) | **הביקורת החיצונית** שהובילה ל-M5B | v0.9 (46 עמ') |
| [`pdf_draft_pages/`](docs/external/ai_book_documentation/pdf_draft_pages/) | 9 עמודים מ-v0.9 שעליהם נכתבה הביקורת (לפני התיקונים) | v0.9 |
| [`screenshots/`](docs/external/ai_book_documentation/screenshots/) | 16 צילומי טרמינל אמיתיים: הסביבה, ההקמה, ה-Smoke Test, ‏M2, ניתוק ה-API ב-M4 ופקיעת ההתחברות ב-M5B | M1–M5B |
| [`notes/`](docs/external/ai_book_documentation/notes/) | יומן התקדמות, אינדקס פרומפטים, תוכנית M3, וסיכום v0.95 | M1–v0.95 |
| [`visuals/`](docs/external/ai_book_documentation/visuals/) | תרשימי סוכנים, גרפי מחקר וציונים (עם קוד Python), ופלטה מוצעת | M1–v0.95 |

**הבהרות:**
- הגרפים בחבילה מבוססים על דיווחי Claude Code. ‏`overfitting_demo` מבוסס על **נתונים סינתטיים להמחשה**, והוא אינו תוצאת הניסוי של הספר. תוצאות הניסוי נמצאות בסעיף 4.
- הציונים בחבילה הם ציוני ביקורת פנימית של הסוכנים, לא ציוני הגשה.
- לפני השילוב נבדקו כל הקבצים, כולל כל 16 צילומי המסך והמטא-דאטה של התמונות. לא נמצא מידע אישי רגיש: אין תעודות זהות, כתובות מייל, שמות משתמש, מפתחות או סיסמאות. מופיעים רק נתיב הפרויקט וגרסאות הכלים.
- קובץ הדיווח הרשמי למרצה נפרד מהריפו ואינו כלול בו.

## 13. רישיונות וקרדיטים
- **נתונים:** UCI Optical Recognition of Handwritten Digits (Alpaydin & Kaynak, 1998), ‏CC BY 4.0.
- **גופן:** Assistant, ‏SIL Open Font License.
- **מקורות:** רשימה מלאה בסגנון IEEE בסוף הספר, ואינדקס עם רמת הגישה של כל מקור ב-`docs/SOURCES.md`.
- **הפקה:** Claude Code (Anthropic) בהנחיית המחברות.

## 14. ביקורת איכות עצמאית באמצעות Codex ושיתוף פעולה הנדסי

> **הערה (2026-11-30):** את הסעיף הזה כתבה ליאת לפני v1.0.1, והוא נשמר כלשונו. התיקונים שתיאר כ"מוצעים" אומתו מאז ושולבו בספר. ראו סעיף 15.

**הספר המקורי בגרסה v1.0 נשאר ללא שינוי. התיקונים המוצעים נשמרו בנפרד כתיעוד של הביקורת העצמאית, ולא שולבו בקובץ ה־PDF של הספר.**

לאחר שלב הפיתוח המקורי בהובלת לבנת באמצעות Claude Code, ליאת הובילה ביקורת עצמאית באמצעות Codex. סוכנים שהתמחו בתוכן אקדמי, בהפקה ובתשתית הטכנית זיהו ליקויים. סוכן ה־Fixer הכין תיקונים ממוקדים, וסוכן Detector עצמאי בדק את הדיוק ואת גבולות התחולה של הטענות המדעיות, את סימון הטקסט משמאל לימין (LTR) ואת כל 64 מפתחות הציטוטים בפרקים. הביקורת עסקה בסימן השאלה בציטוט של טיורינג, בהסברים על ReLU ועל מנגנון הקשב הסיבתי, במגבלות החלוקה של נתוני הניסוי לפי תמונות, וכן ביחידות המדידה ובתחולת הממצאים של שני מחקרים בפרק 7.

קובץ ה־CSV שהתקבל בהרצה החוזרת של הניסוי היה זהה לקובץ המקורי בכל בייט. במסגרת הביקורת עברו 16 בדיקות של הניסוי, 5 בדיקות רגרסיה ממוקדות ו־17 בדיקות עצמאיות של התרשימים. בבדיקת ה־QA הכוללת עברו 75 בדיקות, ובדיקה אחת נכשלה משום שלא הופק קובץ מן ההידור. סוכן ה־Detector אימת את הערכים באיור 5.1. בנפרד, Matplotlib דיווח על שימוש בגופן חלופי משום שהגופן Assistant לא היה זמין. בספר נשמרו האיורים המקוריים.

ליאת ביצעה את פעולת ה־Git Pull הראשונית, יצרה את ענף העבודה האישי והחזירה לפעולה את כלי Python ו־TeX. אתחול הפורמט של LuaLaTeX עדיין נכשל, ולכן ליאת בחרה לשמור על גרסה v1.0 כפי שפורסמה ולדחות את שילוב התיקונים עד שאפשר יהיה להדר ולבדוק אותם. דוח הביקורת מתעד את כשל האתחול, את ההצעות לשיפור בדיקות ה־QA ואת ההבחנה בין הפיתוח המקורי לעבודת ההמשך של ליאת.

[הספר המקורי](releases/book_v1.0.pdf) | [עמוד 8 בגרסת המקור](screenshots/v1.0/03_chapter_opener.png) | [דוח הביקורת ותוצאות ה־QA](docs/CODEX_REVIEW.md) | [קובץ התיקונים המוצעים והוראות השחזור](docs/review-evidence/README.md) | [מסמך הדרישות (PRD)](docs/PRD.md) | [תיעוד תקלות](docs/INCIDENTS.md) | [‏Skills של Codex](agents/codex/skills/README.md) | [היסטוריית ההנחיות](docs/PROMPT_HISTORY.md) | [תיעוד שיתוף הפעולה](COLLABORATION.md) | [תיאור ה־Pull Request](docs/PULL_REQUEST.md) | [‏Pull Request מס׳ 1](https://github.com/greenlivnat/HW2/pull/1)

## 15. גרסה v1.0.1: מהביקורת העצמאית לספר מתוקן

**בקצרה:** ליאת מצאה ב-Codex שישה ליקויים ב-v1.0, אבל לא הצליחה להדר ספר מתוקן. ב-M8 (‏[`prompts/19_final_academic_remediation.txt`](prompts/19_final_academic_remediation.txt)) הטלאי שלה שולב כלשונו. כל הצעה אומתה מול המקור הראשוני, הטקסט תוקן, ליקויי העימוד הידועים תוקנו בכלים, והספר נבנה ונבדק עמוד אחר עמוד.

```mermaid
flowchart LR
    L[ליאת · Codex<br/>CR-01..CR-06<br/>טלאי מוצע] -->|PR #1, מוזג 9be9026| P[שילוב כלשונו<br/>58fa427]
    P --> R[research-agent<br/>אימות מול מקור ראשוני]
    R -->|2 אושרו · 2 ייחוס תוקן| W[writer-agent<br/>פרקים 3, 5, 7, נספח]
    O[סוכן-העל<br/>CLS · ממיר · bib] --> B[(build.py)]
    W --> B --> Q[qa-super + 14 בדיקות רגרסיה<br/>+ גיליונות קשר]
    Q -->|ליקוי חדש בנספח| F[fixer-agent] --> B
    Q --> V[reviewer-agent<br/>ביקורת עצמאית סופית]
```

### מה תוקן, ואיפה הראיה
| ממצא | ב-v1.0 | ב-v1.0.1 | מקור / ראיה |
|---|---|---|---|
| CR-01 (פרק 7) | "סיכוי נמוך ב-19%", בייחוס לתקציר השפוט | 84.5% בקבוצת הביקורת מול כ-60% וכ-70%, כלומר ירידה מוחלטת של כ-19 **נקודות אחוז**, בייחוס לגרסת נייר העבודה | S-ch07-14; ‏[`research_m8_r1.md`](agents/runs/research_m8_r1.md) |
| CR-02 (פרק 7) | "51% מהמקרים, בתרגילי הניסוי" | בדיקה נפרדת: 57 בעיות, 10 פניות לכל אחת, עם איפוס, ל-GPT Base | S-ch07-10 (אומת מילה במילה) |
| CR-03 (פרק 4) | "כל מיקום רשאי לפנות רק אל מה שלפניו" | קשב סיבתי: הטוקן הנוכחי והטוקנים שלפניו | Vaswani et al., ‏§3.2.3 (אומת) |
| CR-04 (פרק 1) | סימן השאלה של "Can machines think?" זז למקום שגוי | ‏`[LTR:...]` בממיר, ובדיקה ב-qa-BiDi | [לפני](screenshots/v1.0/03_chapter_opener.png) · [אחרי](screenshots/03_chapter_opener.png) |
| CR-05 (פרק 5) | שגיאת הכללה ופער הכללה עורבבו | שגיאת הכללה היא השגיאה הצפויה [S-ch05-14], האומדן שלה הוא שגיאת הבדיקה [S-ch05-13], הפער הוא ההפרש [S-ch05-12], ויש גם מינוח חלופי | S-ch05-14 (חדש) |
| CR-06 (QA) | בדיקת הניסוי השוותה רק שורה אחרונה ומספר שורות | סדר התקופות, השורה הסופית, השורה הטובה ביותר והפערים מושווים ל-JSON | `scripts/qa.py`; בדיקות הרגרסיה של ליאת |
| ReLU (פרק 3) | "...להיתקע בשתיקה באופן בלתי הפיך" | נאמן ל-CS231n: עדכון גדול עלול להשאיר את הנוירון כבוי, והשיפוע דרכו נשאר אפס | S-ch03-01 |
| פרק 7, שורה 30 (MEDIUM) | "יחד הם מראים שעיצוב הכלי... משנים את התוצאה" | רק הניסוי בטורקיה משווה עיצוב מול עיצוב. ההרווארדי משווה מורה AI לשיעור בכיתה. לכן "מרמזים" ולא "מראים" | research_m8_r1, טבלה 2 |
| D-m5b-03 | נוסחה שנשברה בפסקת RTL | ‏CLS 1.3.0 | qa-BiDi |
| D-m5b-06 | ‏URL שבור אחרי "https:", עברית ברשומות באנגלית | ‏CLS 1.3.0, ‏`make_bib.py` | qa-typeset, qa-BiDi |
| חדש | ציטוט לבד בראש עמוד (`[36].`) | ציטוט צמוד למילה שלפניו (`~\cite`), בלי שורות יתומות | qa-typeset |

### דוגמה מלאה: פרומפט ← סוכן ← ממצא ← תיקון ← בדיקה ← commit (CR-04)
1. **פרומפט:** ליאת הורתה ל-Codex לבקר את v1.0 (‏[`prompts/15a_codex_initial_assignment.txt`](prompts/15a_codex_initial_assignment.txt)).
2. **סוכן וממצא:** מבקר העימוד של Codex מצא בעמוד 8 ש"Can machines think?" מודפס עם סימן שאלה במקום שגוי. ממצא CR-04 ב-[`docs/CODEX_REVIEW.md`](docs/CODEX_REVIEW.md), וצילום ב-[`screenshots/v1.0/03_chapter_opener.png`](screenshots/v1.0/03_chapter_opener.png).
3. **תיקון מוצע:** סימון `[LTR:...]` בממיר ובפרק 1, ובדיקת יחידה (`docs/review-evidence/`). הספר לא הודר, כי הסביבה של ליאת לא אפשרה זאת (IR-20).
4. **שילוב:** ב-M8 הטלאי הוחל כלשונו (commit `58fa427`, ‏SHA-256 ‏`4967eece…`).
5. **בדיקה בספר המהודר:** חיתוך של עמוד 8 ב-400 dpi הראה שסימן השאלה בתוך הציטוט. ‏`txt2tex.py` שופר כך שבתוך `[LTR:]` מודפסות מירכאות אנגליות “…” (commit `ed8d59d`).
6. **רגרסיה:** ‏qa-BiDi נכשל על כל ציטוט אנגלי שמסתיים בסימן פיסוק ולא עטוף ב-`[LTR:]` (commit `62ebda1`). הבדיקה אכן **תפסה מופע חדש**: הסעיף החדש בנספח ציטט את אותה שאלה בלי הסימון. ‏fixer-agent תיקן ([`agents/runs/fixer_m8_r1.md`](agents/runs/fixer_m8_r1.md)), ו-qa-super חזר ל-100/0/0.

### בקרת איכות ב-v1.0.1
- **qa-super:** ‏**100 PASS · 0 WARN · 0 FAIL** ב-8 ה-Skills (`agents/runs/qa/qa_report.md`). ב-v1.0 היו 92 בדיקות, כולל השחזור (`--rerun`). ב-M8 נוספו 5 בדיקות רגרסיה (3 ב-qa-BiDi ו-2 ב-qa-typeset) ו-4 בדיקות הידור של סקריפטים חדשים. השחזור אינו חלק מההרצה הרגילה, והוא מתועד בנפרד למטה. כל בדיקת רגרסיה חדשה הורצה גם על `releases/book_v1.0.pdf`, כדי לוודא שהיא נכשלת על הליקוי המקורי (IR-26).
- **בדיקות יחידה:** ‏14/14: ‏5 של ליאת ו-9 של M8.
- **שחזור הניסוי:** ‏`qa.py code --rerun` הריץ את הניסוי מחדש, וה-CSV יצא זהה בית אחר בית (`agents/runs/qa/rerun_m8.txt`).
- **ציטוטים:** ‏66 מפתחות מצוטטים, כולם מוגדרים. ‏24 ה-DOI נבדקו מול Crossref ‏(18) ו-DataCite ‏(6), וכולם נמצאו עם כותרת תואמת (`agents/runs/qa/cite_audit_m8.txt`).
- **הידור:** 44 עמודים, אפס overfull, אין הפניות לא מוגדרות ואין גופנים חסרים. כל העמודים נבדקו בגיליונות קשר (`scripts/contact_sheet.py`), והעמודים ששונו נבדקו ברזולוציה גבוהה.
- **ביקורת עצמאית סופית:** [`docs/FINAL_INDEPENDENT_REVIEW.md`](docs/FINAL_INDEPENDENT_REVIEW.md).

### יישום המשוב ממטלה 01
> מקור ההערות: הפרומפט של M8 (`prompts/19`). מכתב המשוב המקורי אינו בריפוזיטורי, ולכן הנוסח כאן לא אומת מולו.

| הערת המרצה | מה נעשה במטלה 02 | ראיה | מצב |
|---|---|---|---|
| עבודה עם סוכן AI ב-CLI | כל הפיתוח נעשה ב-Claude Code ב-CLI, עם תתי-סוכנים. הביקורת של ליאת נעשתה ב-Codex ב-CLI | `agents/runs/` (80 קובצי הרצה ודוחות), [`docs/CODEX_REVIEW.md`](docs/CODEX_REVIEW.md) | ✅ |
| פרומפטים אמיתיים וממוספרים | ‏`prompts/01` עד `prompts/19`, כלשונם. כל הפעלת סוכן נשמרת עם הפרומפט המלא והפלט הגולמי | [`prompts/`](prompts/), [`docs/PROMPT_HISTORY.md`](docs/PROMPT_HISTORY.md) | ✅ |
| היסטוריית commits משמעותית | commit לכל פרק שעבר ולכל אבן דרך. ב-M8 יש commits נפרדים לפי תחום: מדע, ‏LaTeX, ‏QA, תיעוד ו-PDF | `git log` | ✅ |
| עבודה הדרגתית | ‏M1 עד M8, עם תגיות v0.1, ‏v0.2, ‏v0.9, ‏v0.95, ‏v1.0, ‏v1.0.1 | סעיף 8, ‏[`CHANGELOG.md`](CHANGELOG.md) | ✅ |
| push ו-pull של שתי השותפות | ליאת: commits בשמה, ‏push לענף ו-PR #1. לבנת: יצירת הריפוזיטורי ומיזוג PR #1. ‏**pull של ליאת אחרי מיזוג וביקורת שלה על ה-PR של M8 עדיין לא נעשו** | [`docs/COLLABORATION.md`](docs/COLLABORATION.md) §1, §5 | ⚠️ חלקי: משימות אנושיות H1 עד H3 |
| תרומה אמיתית ונפרדת של שתיהן | שני כלים, שתי סביבות ושני ענפים. כל תרומה מגובה ב-commit או ב-PR | [`docs/COLLABORATION.md`](docs/COLLABORATION.md) | ✅ (הסייג: commits של Claude Code נעשו בזהות `AI Book Project`) |

### מטריצת דרישות (תקציר)
המטריצה המלאה, עם ראיה וחומרה לכל דרישה, נמצאת ב-[`docs/FINAL_REQUIREMENTS_AUDIT.md`](docs/FINAL_REQUIREMENTS_AUDIT.md).

### מגבלות ידועות
- גוף הגרסה השפוטה של Dell'Acqua et al. לא היה נגיש (403). הנתון "כ-19 נקודות אחוז" מיוחס לגרסת נייר העבודה, וכך גם מצוין בספר.
- מסמך ההנחיות המקורי של מטלה 02 ומכתב המשוב של מטלה 01 אינם בריפוזיטורי. הדרישות נבדקו כפי שהן מתועדות בפרויקט, ומה שלא אומת מסומן NOT VERIFIED.
- ‏commits של Claude Code נעשו בזהות המקומית `AI Book Project` (החלטה D3), ולכן Git לא מייחס אותם לחשבון אישי.
- ההידור נתקע לסירוגין (IR-19, ‏IR-28). מגבלת הזמן מכשילה את השלב, ובנייה חוזרת עוברת.

</div>
