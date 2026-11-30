# STATUS: מצב הפרויקט והמשך עבודה

> **מטרת הקובץ:** לאפשר המשך עבודה בסשן חדש של Claude Code בלי לאבד מידע.
> **עודכן:** 2026-11-30: ‏M8 (v1.0.1) בתהליך, ראו §000. קודם לכן: ✅ **v1.0.** הספר (43 עמודים, זהה ל-v0.95) אושר להגשה אחרי ביקורת חיצונית סופית. M7: ההיסטוריה והתגיות הועלו ל-https://github.com/greenlivnat/HW2 (ראו רשומה 012).
> **בתחילת סשן חדש קוראים לפי הסדר:**
> 1. `CLAUDE.md`
> 2. הקובץ הזה
> 3. `agents/orchestrator_agent.md`
> 4. `docs/PRD.md` (גרסה 1.2) ו-`docs/OUTLINE.md`

## 000. נקודת התאוששות: M8, תיקון אקדמי סופי לקראת v1.0.1 (בתהליך, מ-2026-11-30)
> הבקשה: רשומה 013 ב-`docs/PROMPT_HISTORY.md` ("FINAL MASTER PROMPT", ‏`prompts/19_final_academic_remediation.txt`). ענף: `livnat/final-academic-remediation`, מבוסס על `9be9026` (main אחרי מיזוג PR #1 של ליאת). **סוכן אחד בכל רגע, בלי push ל-main, בלי תגית ובלי merge ללא אישור אנושי.** אחרי ניתוק: בודקים `git status` ו-`git log`, וממשיכים מהחבילה הראשונה שלא סומנה ✅.

| חבילה | מצב | תוצרים |
|---|---|---|
| W0 סביבה ו-Git: PR #1 כבר מוזג (`9be9026`); main קודם ב-fast-forward; ענף עבודה; בנייה בסיסית זהה ל-v1.0 (md5 של הטקסט זהה, 43 עמ', QA 91/0/0 בלי `--rerun`) | ✅ | |
| W1 שילוב הטלאי של ליאת (SHA-256 `4967eece…`, הוחל מה-blob ב-Git בגלל `core.autocrlf`), כולל בדיקות הרגרסיה שלה (5/5) | ✅ | `chapters/`, `scripts/{txt2tex,qa}.py`, `scripts/test_codex_regressions.py` |
| W2 research-agent: אימות CR-01, CR-02, CR-03, CR-05 (סתירות בין הטלאי לרשומות המקורות), ביקורת מספרים בפרק 7 | ✅ שתי הצעות אושרו, בשתיים תוקן הייחוס; S-ch05-14, ‏S-ch07-14, ‏S-ch07-15 | `agents/runs/research_m8_r1.md` |
| W3 writer-agent: תיקון הטקסט לפי W2; r2: הנספח (D13); fixer r1: ‏`[LTR:]` בנספח, שנתפס ב-QA | ✅ | `agents/runs/{writer_m8_r1,writer_m8_r2,fixer_m8_r1}.md` |
| W4 עימוד וכלים: נוסחאות ארוכות (D-m5b-03), ‏URL ב-[60] (D-m5b-06), ביקורת חזותית מלאה | ✅ ‏CLS 1.3.0, ‏make_bib, ממיר; גיליונות קשר | commit `ed8d59d` |
| W5 בנייה, QA, רגרסיה, שחזור | ✅ 45 עמ', ‏qa-super 102/0/0, ‏unittest 19/19, ‏CSV זהה בית אחר בית, ‏preflight; פרטיות: אין סודות ואין מיילים בקבצים, ו-16 צילומים נבדקו | `agents/runs/qa/` |
| W6 ביקורת עצמאית (reviewer-agent אחד) וסבב תיקון אחד לכל היותר | ✅ ‏r1 ‏82 REVISE ← תיקונים (IR-29 ועוד) ← r2 ‏88 REVISE ← ‏F-16 תוקן (fixer r2), ‏F-15 מנומק | `docs/FINAL_INDEPENDENT_REVIEW.md` |
| W7 תיעוד: README, ‏COLLABORATION, ‏FINAL_REQUIREMENTS_AUDIT, ‏CHANGELOG, ‏PRD 1.7, ‏PLAN, ‏TODO, ‏PROMPT_HISTORY 019, ‏IR-24 עד IR-28 | ✅ (FINAL_SUBMISSION_AUDIT אחרי W6) | |
| W8 החלטת GO/NO-GO; ‏`releases/book_v1.0.1.pdf` רק אחרי כל השערים; merge, תגית ו-Release רק באישור | ✅ **GO** (`docs/FINAL_SUBMISSION_AUDIT.md`), ‏PDF ‏`767753b8…`, 45 עמ'. **פורסם:** ‏PR #2 מוזג (`a438e5d`), תגית v1.0.1, ‏Release (Latest). ההורדה אומתה: SHA-256 זהה, 45 עמ'. **נותר לאדם:** ‏H2 (ביקורת ליאת על PR #2 ו-`git pull`), ‏H4 (דוח מודל) | |

## 00. נקודת התאוששות: M5B + M6 (הושלם, 2026-11-20)
> הבקשה: רשומה 011 ב-`docs/PROMPT_HISTORY.md` (תיקוני ביקורת חיצונית של ChatGPT, נספח, README, תגיות, CHANGELOG). **סוכן אחד בכל רגע, סבב Detector/Fixer אחד, בלי push.** אחרי ניתוק: מתחילים מהחבילה הראשונה שלא סומנה ✅.

| חבילה | מצב | תוצרים |
|---|---|---|
| Q1 תשתית: CLS 1.2.0 (מספור רציף, מחברות, קרדיטים, מטא-דאטה, ביבליוגרפיה, תיבת תובנות), מתמטיקה בממיר, עברית בגרפים (IR-14), תרשים 2.1, גרף ציונים | ✅ (בנייה עברה; 86 PASS, ‏2 FAIL צפויים: TeX גולמי בפרק 3, ובדיקת הכיווניות שתוקנה) | `latex/aibook.cls`, `scripts/txt2tex.py`, `python/make_figures.py`, `latex/figures/fig2_1.tex` |
| Q2 research-agent: מקור ל-tanh ולהגדרת שגיאת הכללה | ✅ S-ch03-05, ‏S-ch05-12, ‏S-ch05-13 (`agents/runs/research_m5b_r1.md`) |
| Q3+Q4 writer-agent (הרצה אחת): תיקונים מדעיים בפרקים 3, 4, 5 ועדכון הנספח | ✅ `agents/runs/writer_m5b_r1.md`; qa-super 90/0/0 | `chapters/chapter_0{3,4,5}.txt` |
| Q5א עימוד שיטתי (עמודים כמעט ריקים, איור 5.1 וטבלה 5.2) | ✅ scripts/layout.py + \chapterlayout; ‏44 עמ'; 91/0/0; צילומי מסך ב-screenshots/ | `latex/aibook.cls`, `scripts/build.py` |
| Q5 בנייה, ‏Detector r1 ← Fixer r1 ← אימות | ✅ Detector 93 REVISE (2 בינוניים) ← Fixer + תיקוני כלים ← אימות אוטומטי 92/0/0 | `agents/runs/*_m5b_*` |
| Q6 שחזור ניסוי וספר | ✅ ניסוי: CSV זהה בית אחר בית; ספר: הידור נקי, טקסט זהה (md5 fe54c0ad…), 43 עמ' | `agents/runs/qa/` |
| Q7 README, ‏CHANGELOG, תגיות, גרסאות PDF, מסמכים, commit מקומי | ✅ צילומי מסך, README, CHANGELOG, releases/book_v0.95.pdf, מסמכים, commit ותגית v0.95 | |

**ליקויים ידועים (קלים, לא חוסמים):** D-m5b-03 (נוסחאות ארוכות נשברות בפסקת RTL, פרק 3); D-m5b-06 (URL ברשומה [60] נשבר אחרי "https:", ומילים עבריות ברשומות באנגלית).
**חבילת התיעוד החיצונית שולבה** (`docs/external/ai_book_documentation/`, ‏README §11–12, 2026-11-20). **ממתין למשתמשות:** אישור v1.0 ו-M7 (‏push).

## 0. נקודת התאוששות: M4 + M5A (הושלם, 2026-11-18)
> חבילות שהושלמו מסומנות ✅. בהמשך אחרי ניתוק מתחילים מהחבילה הראשונה שלא סומנה, ולא מריצים שוב חבילה שסומנה.

| חבילה | מצב | תוצרים |
|---|---|---|
| P1 ניסוי UCI Digits | ✅ | `python/experiment_config.json` (נקבע לפני ההרצה), `python/generate_chart.py`, `python/data/digits_accuracy.csv`, `python/data/digits_summary.json` |
| P2 איורי Matplotlib 3.1, 4.1, 5.1 | ✅ (כולל תיקון המקרא ב-4.1 והתווית ב-5.1 אחרי הניתוק) | `python/make_figures.py`, `assets/charts/*.pdf` |
| P3 תשתית: CLS, ממיר, bib, TikZ, בנייה ו-QA | ✅ `python scripts/build.py` עובר (46 עמ'). QA: ‏72 PASS, ‏6 FAIL צפויים (תוכן פרק 5, נספח, PLAN/TODO) | `latex/aibook.cls` v1.0.0, `scripts/{txt2tex,make_bib,qa,build}.py`, `latex/figures/*.tex`, `main.tex`, `.latexmkrc` |
| P4 מסמכים: PRD 1.5, ‏PLAN, ‏TODO, Skills, Fixer, חקר אירועים | ✅ | `docs/PRD.md` §16, `docs/PLAN.md`, `docs/TODO.md`, `.claude/skills/` (13), `agents/fixer_agent.md`, `.claude/agents/fixer-agent.md`, `docs/INCIDENTS.md` (IR-01 עד IR-08) |
| P5 writer ← Detector ← Fixer ← Detector | ✅ ‏84 (REVISE) ← 96 (PASS) | `agents/runs/{writer_m4_r1,reviewer_m5a_r1,fixer_m5a_r1,reviewer_m5a_r2}.md` |
| P6 הידור סופי, נספח, STATUS, ‏PROMPT_HISTORY 010, commit מקומי | ✅ (בלי push) | `git log` |

**תקלה IR-04 (ניתוק API):** ראו `docs/INCIDENTS.md`.

**פתוח, ממתין להחלטת המשתמשת:**
1. R-ch03-11 (קל, מקורות): עוגן ברשומה S-ch03-01 לטענות על tanh. אפשר להפעיל research-agent או להשאיר כגזירה מתמטית.
2. D-m5a-08 (קל): רווח לבן בעמוד 29, סביב איור 5.1 וטבלה 5.2.
3. ‏qa-code `--rerun` (שחזור בית אחר בית) ייבדק בביקורת הסופית.
4. M6: ‏README עם צילומי מסך. M7: ‏push רק באישור.

## 1. איפה אנחנו
| אבן דרך | מצב | ראיות |
|---|---|---|
| M1: הקמה, PRD וארכיטקטורת סוכנים | ✅ | `docs/PROMPT_HISTORY.md` רשומות 001–003 |
| Smoke Test של שלושת הסוכנים | ✅ PASS (80 ← 92) | `agents/runs/smoke_test/README.md`, רשומה 004 |
| M2: מחקר מקורות | ✅ | `docs/SOURCES.md`, ‏`docs/sources/`, ‏`agents/runs/research_*`, רשומה 005 |
| עדכון PRD ו-OUTLINE לגרסה 1.2, ו-commit של M2 | ✅ | רשומה 006, `git log` |
| **M3: כתיבת 7 פרקים ונספח** (Writer ו-Reviewer) | ✅ כל היחידות עברו (PASS). ציונים סופיים: 98, 98, 97, 97, 95, 97, 99, ובנספח 99 | רשומות 007–009, `agents/runs/m3_summary.md` |
| **M4: ניסוי, גרפים, טבלאות ותרשימים** | ✅ | רשומה 010, `python/`, `latex/figures/` |
| **M5A: CLS, ‏LuaLaTeX, ‏IEEE, ‏Detector ← Fixer, ‏PDF מלא** | ✅ ‏Detector: ‏84 ← 96 (PASS) | רשומה 010, `agents/runs/review_m5a_r2.md` |
| M5B: ליטוש לפי משוב (ביקורת חיצונית ChatGPT) | ✅ | רשומה 011, `agents/runs/*_m5b_*` |
| M6: ביקורת סופית, README ותיעוד | ✅ v0.95 | `README.md`, `CHANGELOG.md`, `releases/` |
| M7: push ל-GitHub ‏(`greenlivnat/HW2`) והגשה | ✅ v1.0, באישור המשתמשות | רשומה 012, D8 |

## 2. החלטות של המשתמשת (מחייבות)
| # | החלטה | מקור |
|---|---|---|
| D1 | שורש הפרויקט: `ai_book_starter/`. גופן: Assistant. עברית: `fontspec` עם `polyglossia` | רשומה 001 |
| D2 | ארכיטקטורת כוכב: Orchestrator ועוד 3 תתי-סוכנים, עד 3 סבבי תיקון לכל יחידה | רשומה 002 |
| D3 | זהות Git מקומית: `AI Book Project <book@localhost>`, ענף master | רשומה 005 |
| D4 | תרשים פרק 4: **"קבלת הטקסט"** במקום "ניקוי קלט", עם חץ לולאה | רשומה 006, PRD 1.2 |
| D5 | גרף פרק 5: **ניסוי עצמאי אמיתי על UCI Digits**, ולא נתונים מדומים | רשומה 006, PRD 1.2 |
| D6 | נספח **"כך נוצר הספר שאתם קוראים"** (`chapters/appendix.txt`) | רשומה 006, PRD 1.2 |
| D7 | Commit רק לפי בקשה מפורשת | `CLAUDE.md` |
| D8 | **GitHub רק ב-M7:** ‏push ל-`https://github.com/greenlivnat/HW2` רק אחרי השלמת כל התוצרים והתיעוד. עד אז commits מקומיים בלבד, **ללא push** | רשומה 007, PRD 1.3 |
| D9 | **סגנון כתיבה:** מדע פופולרי ברוח ספרי קרל סייגן בקול מקורי; פתיחה בשאלה; סיום בתובנות; חוט עלילתי (מהשאלה שהוקלדה ועד התשובה); בלי ניסוחים גנריים | רשומה 007, PRD 1.3 סעיף 6 |
| D10 | **פלטה:** Midnight Blue `#101B35`, ‏Turquoise `#00C9C8`, ‏Violet `#7956D8`, ‏Gold `#E4B65C`, ‏Paper White `#F5F7FA` (מחליפה את הפלטה של PRD 1.2) | רשומה 007, PRD 1.3 סעיף 6 |
| D11 | **פרק 1 קודם:** לא כותבים את פרקים 2–7 לפני שהמשתמשת מאשרת את פרק 1 ואת הסגנון. commit מקומי אחרי אישור התוצר | רשומה 007 |
| D12 | **פרק 1 והסגנון אושרו.** חמש תיבות תוכן, המחשה בקוד לכל פרק (בפרק 1: עיגולים מקוננים), המשכיות עלילת הבצק, מקום לתוצאות M4 בפרק 5, commit לכל פרק שאושר. כל אלה מוגדרים ב-`docs/STYLE_GUIDE.md` | רשומה 008, PRD 1.4 |
| D13 | **הנספח** נכתב אחרי 7 הפרקים, על בסיס תיעוד אמיתי בלבד, ו**מתעדכן בהמשך** (M4–M7) לפי ההתקדמות | רשומה 008 |

## 3. החלטות של ה-Orchestrator שהמשתמשת לא ביקשה במפורש
- **I8 (בסיס המקורות):** רשומות ברמת "מטא-דאטה בלבד" לא משמשות לטענות תוכן.
  - S-ch07-09 משמשת רק לתאריכי ה-AI Act.
  - מ-S-ch01-04 לא משתמשים במשפט מעמוד הספר. הגדרת הלמידה מגיעה מ-S-ch01-03.
  - פירוט: `agents/runs/research_all_r1.md`.
- **ניתוב ליקויים לפי מהות:** אם תיקון דורש טענה בלי מקור, הליקוי עובר קודם ל-Research, גם כשהוא מסווג כ"סגנון".

## 4. בסיס המקורות (סיכום)
- `docs/SOURCES.md`: אינדקס מאוחד, כללי שימוש ל-Writer, הצלבות, ביבליוגרפיה ורשימת "אסור להשתמש" (סעיף 3.8).
- `docs/sources/chapter_XX.md`: רשומות מפורטות, כולל הטענות שכל מקור תומך בהן ומיקומן, נתונים, רעיונות להמחשה, פערים ויומן אחזורים.
- **בסך הכול 73 רשומות, ו-61 מהן שמישות** (46 בטקסט מלא, 15 בתקציר בלבד, 12 במטא-דאטה בלבד). לכל פרק יש לפחות 3 רשומות שמישות.
- **הסתייגויות שה-Writer חייב לכבד:**
  - **פרק 1:** את ההיררכיה AI ⊃ ML ⊃ DL מציגים כסיכום של הספר. לא משתמשים בציטוט המפורסם שמיוחס ל-Samuel.
  - **פרק 3:** הנוסחה בצורה המפוצלת, z ואחריה f(z), היא סימון דידקטי. את Rosenblatt ו-McCulloch & Pitts מזכירים רק כציון היסטורי. דוגמה מספרית תסומן כ"להמחשה".
  - **פרק 4:** לא מתארים שכבות של צ'טבוטים מסחריים (RLHF, הנחיות מערכת). המילה "temperature" בפרק 4 (דגימה) שונה מ-"temperature" בפרק 6 (כיול).
  - **פרק 5:** את שיעור השגיאה מציגים כ-"1 פחות דיוק". את Sokolova & Lapalme מזכירים לכל היותר כקריאה נוספת.
  - **פרק 6:** לא מציינים אחוזי הזיה. ב-Mata v. Avianca כותבים "בין היתר שש החלטות". לדוגמת ההטיה מפנים ל-Gender Shades (S-ch02-01), עם שתי הסתייגויות. שורה חריגה ב-PDF של Carlini פסולה לשימוש.
  - **פרק 7:** לגדלי אפקט תמיד מצרפים אוכלוסייה ומשימה. המחקרים של Bastani ו-Kestin מצומצמים, ואסור להכליל מהם. מעדיפים את הנוסח של הגרסה שעברה שיפוט. אין תחזיות מספריות על שוק העבודה.

## 5. תוכנית ל-M3 (כתיבה וביקורת)
**יחידות:** ch01 עד ch07 ונספח (`appendix`). יחידות בלתי תלויות אפשר להריץ במקביל.

**לכל יחידה:**
1. **writer-agent:** כותב את `chapters/chapter_XX.txt` (או `chapters/appendix.txt`).
   - הקלט: PRD ו-OUTLINE, ‏`docs/SOURCES.md`, ‏`docs/sources/chapter_XX.md`, ו-`agents/writer_agent.md`.
   - צריך לכלול בפרומפט: אורך יעד לפי PRD סעיף 4, ההסתייגויות מסעיף 4 כאן, והחלטה I8.
2. **שער:** `git status` (רק הקובץ שהוקצה), ספירת מילים ב-Python, ובדיקה שכל מזהה מקור קיים ב-`SOURCES.md`.
3. **reviewer-agent:** כותב את `agents/runs/review_chXX_r1.md`, עם `SCORE: x/100` ושורה אחרונה `VERDICT: ...`.
4. **REVISE:** מנתבים את הליקויים (סעיף 3 כאן), כותבים `chapter_XX` מתוקן, ומריצים בדיקה חוזרת. עד 3 סבבים.
5. **תיעוד:** `agents/runs/writer_chXX_rN.md` ו-`reviewer_chXX_rN.md`, עם הפרומפט המלא והפלט הגולמי, ורשומה ב-`PROMPT_HISTORY`.

**נספח:** כותבים אותו **אחרון**, אחרי שסבבי M3 של הפרקים הסתיימו, כדי שיוכל לכלול את הציונים שלהם. המקורות שלו הם תיעוד הפרויקט בלבד.

**הערה ל-LaTeX:** ‏`latex/chapters/*.tex` נכתבים בשלב M5, אלא אם יוחלט אחרת.

## 6. עובדות טכניות (נבדקו)
- **Python:** משתמשים ב-`python` (3.13.2), לא ב-`py`.
- **ספריות Python:** matplotlib 3.11.2, ‏scikit-learn 1.9.1 ו-numpy 2.2.4 מותקנות. `load_digits()` עובד ומחזיר (1797, 64).
- **LaTeX:** MiKTeX עם XeTeX ו-latexmk. **את `graphicx`, `tikz` ו-`tcolorbox` טוענים לפני `polyglossia`,** אחרת ה-PDF יוצא ריק. ב-Matplotlib מגדירים `pdf.fonttype=42`.
- **ספירת מילים בעברית:** עם Python (`len(text.split())`), לא עם `wc -w`.
- **הגדרות הסוכנים** (`.claude/agents/`) נטענות רק בתחילת סשן. בסשן חדש העדכונים מ-M2 ייטענו (Research: נתיבי `docs/sources/` ורמת גישה. Writer: קבצי הפרקים).
- **אתרים חסומים לאחזור:** nature.com, ‏science.org, ‏ACM DL, ‏PubMed, ‏deeplearningbook.org, ‏EUR-Lex. עובדים: Crossref, ‏OpenAlex, ‏Europe PMC, ‏DataCite, ‏arXiv ו-ACL Anthology.

## 5א. סיכום M3 (הושלם 2026-11-18)
| יחידה | ציונים לפי סבב | מילים | ליקויים קלים פתוחים |
|---|---|---|---|
| ch01 | 84 ← 92 ← 98 | 1,225 | R-ch01-15, 16 |
| ch02 | 92 ← 94 ← 98 | 1,579 | R-ch02-12, 13, 14 |
| ch03 | 88 ← 97 | 1,494 | R-ch03-09, 10, 11 |
| ch04 | 88 ← 97 | 1,533 | R-ch04-09, 10 |
| ch05 | 81 ← 95 | 1,577 | R-ch05-09 עד 12 |
| ch06 | 89 ← 97 | 1,482 | R-ch06-14, 15, 16 |
| ch07 | 90 ← 99 | 1,122 | R-ch07-11 |
| נספח | 90 ← 99 | 1,150 | R-app-07 |

**סה"כ בפרקים:** 10,012 מילים. בגוף הפרקים מצוטטים 61 מזהי מקורות שונים. **כל 19 הליקויים הפתוחים קלים.** פירוט: `agents/runs/m3_summary.md`.

**משימות פתוחות ל-M4/M5:**
1. **הגהת ליקויים קלים:** writer-agent מטפל ב-19 הליקויים הקלים בסבב הגהה אחד, ואחריו בדיקת reviewer.
   - **שים לב לתקרה:** ch01 ו-ch02 כבר מיצו 3 סבבים, ולכן כל סבב נוסף שלהם מחייב אישור של המשתמשת.
   - **R-ch02-12 ו-R-ch06-14 קשורים:** השם Gender Shades חסר בגוף פרק 2.
2. **M4:** ניסוי UCI Digits דרך `python/generate_chart.py`. אחרי ההרצה ממלאים בפרק 5 את 4 סימוני `[ממתין ל-M4]` (writer, ואחריו reviewer). בפרק 5 טבלה 5.2 מופיעה לפני 5.1, וצריך לסדר את המספור. R-ch04-10: עמודת "כל השאר" באיור 4.1.
3. **הנספח מתעדכן** אחרי M4–M7, בסימון `[ממתין לעדכון]` (D13).
4. **M5:** הביבליוגרפיה הסופית כוללת רק מזהים שמצוטטים בפועל. S-ch01-04 כבר לא מצוטט.

**שיטת העבודה ב-M3:**
- קובצי משימה ב-`agents/runs/tasks/`.
- עותק של כל סבב ב-`agents/runs/versions/`.
- סקריפט שער אחיד: ספירת מילים, מזהים, איזון תיבות, איורים ו"ממתין ל-M4".
- commit לכל פרק שעבר.
- **מדריך הסגנון המחייב:** `docs/STYLE_GUIDE.md`.

**ל-M4:** רשימת ההמחשות המתוכננות תרוכז ב-`docs/VISUALS.md`.

## 7. איך לחזור ל-M3 בסשן חדש
1. קוראים את `CLAUDE.md` ואת הקובץ הזה.
2. מריצים `git status` ו-`git log --oneline` ומוודאים שהעץ נקי.
3. מוודאים שהסוכנים `research-agent`, ‏`writer-agent` ו-`reviewer-agent` זמינים.
4. מתחילים ב-M3 לפי סעיף 5, ומעדכנים את הקובץ הזה בסוף כל שלב.


## Independent Codex continuation ? 2026-11-27

**NO-GO for a new PDF candidate.** Source fixes and focused regressions completed. The Windows helper can execute commands in unelevated sandbox mode. MiKTeX format setup and Git index creation still hit permission errors. The v1.0 PDF and historical release artifacts are preserved. See [results and readiness criteria](CODEX_REVIEW.md).


### Final build follow-up

Experiment reproduction is now verified byte-for-byte. Focused regression 5/5. Aggregate QA 75 PASS, 0 structured WARN, 1 FAIL. MiKTeX format initialization still blocks the new PDF. Git staging remains blocked. See [the current evidence and updated assessment](CODEX_REVIEW.md).


## Current scope and status

GO for the local documentation-only contribution. The original v1.0 publication and executable QA match the baseline. The proposed edits are recoverable from [the review evidence](review-evidence/README.md). Commit, push and PR remain pending because the session cannot write Git metadata or reach GitHub through the shell. The remote repository is publicly readable.


## Published documentation and Hebrew README follow-up

The documentation-only contribution was committed as `f2aa6d04bf1295390226b38f7810cb46e236b8f4`, pushed to `liat/assignment02-critical-review` and included in [Pull Request #1](https://github.com/greenlivnat/HW2/pull/1). GitHub confirmed the review request to greenlivnat. The README's independent review section is now section 14 in Hebrew. The original book and publication sources remain at the baseline. The earlier pending status is historical.
