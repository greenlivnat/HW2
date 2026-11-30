# FINAL REQUIREMENTS AUDIT: מטלה 02 (LIATLVNT), גרסה v1.0.1

> **עודכן:** 2026-11-30, ענף `livnat/final-academic-remediation`. כל שורה נבדקה מול הקובץ או ה-commit שמצוין בה. מצב "לאחר תיקון" נמדד על הבנייה האחרונה: 45 עמודים, ‏qa-super ‏102 PASS, ‏1 WARN, ‏0 FAIL, ‏unittest 19/19.

## מקורות הדרישות, ומה אפשר לאמת
| קוד | מקור | זמינות |
|---|---|---|
| **A** | הנחיות מטלה 02 כפי שהועברו לפרויקט: ‏`docs/PRD.md` (גרסה 1.7; בסעיף 1.5 "לפי דרישות המרצה שהעבירה המשתמשת"), ‏`prompts/10_m4_m5a.txt` | **מסמך ההנחיות המקורי אינו בריפוזיטורי.** הדרישות נבדקות כפי שהן מתועדות בפרויקט |
| **B** | "Lecturer's assignment requirements" בפרומפט של ליאת, `prompts/15a_codex_initial_assignment.txt` §5 | ניסוח מחדש של הדרישות, לא המסמך המקורי |
| **C** | משוב מטלה 01 (ציון 96.5, ‏100 עם בונוס), כפי שמובא ב-`prompts/19_final_academic_remediation.txt` §10 | **מכתב המשוב המקורי אינו בריפוזיטורי.** NOT VERIFIED מול המקור |
| **D** | הפרומפט של M8, ‏`prompts/19_final_academic_remediation.txt` §2 (רשימת דרישות החובה) | זמין |

חומרה: BLOCKER / HIGH / MEDIUM / LOW. המצב לפני M8 הוא המצב ב-v1.0, ‏`0d5a0ad`. המצב אחרי הוא המצב בענף הנוכחי.

## 1. הספר והפקתו
| # | דרישה | מקור | מה יושם | ראיה | לפני M8 | חומרה | תיקון שנדרש | אחרי M8 |
|---|---|---|---|---|---|---|---|---|
| 1 | ספר בהיקף הנדרש (לפחות 20 עמ', ויעד פנימי של 25) | A ‏(PRD §1, §3.1), ‏D | ‏7 פרקים ונספח. ‏11,934 מילים בפרקים (ספירה ב-Python) | `pdfinfo book.pdf`: ‏45 עמ' | PASS (43) | — | — | **PASS** (45) |
| 2 | ‏LuaLaTeX | A ‏(PRD 1.5), ‏B §5.3, ‏D | ‏`.latexmkrc`, ‏`build.py` ← `latexmk -g`. ‏`main.log`: ‏LuaHBTeX 1.24.0 | `build_logs/build_run3.txt` | PASS | — | — | **PASS** |
| 3 | ‏CLS מותאם, עם גרסה | A, ‏B, ‏D | ‏`latex/aibook.cls` 1.3.0 עם CHANGELOG | qa-cls-version (3 PASS) | PASS (1.2.0) | — | — | **PASS** |
| 4 | ‏`main.tex` וקובצי פרקים נפרדים | A, ‏B, ‏D | ‏`main.tex` + `latex/chapters/*.tex`, שנוצרים מ-`chapters/*.txt` (מקור האמת) | `main.tex:48–58` | PASS | — | — | **PASS** |
| 5 | תוכן עניינים, רשימת איורים ורשימת טבלאות | D | ‏TOC, ‏LOF (11), ‏LOT (2) | qa-typeset, ‏`main.lof`/`.lot` | PASS | — | — | **PASS** |
| 6 | תקציר ומילות מפתח | D | ‏`\chapter*{תקציר}` ו-`keywordsbox` | `main.tex:33–40` | PASS | — | — | **PASS** |
| 7 | ביבליוגרפיה IEEE | A, ‏D | ‏biblatex `style=ieee`, ‏biber. ‏66 מפתחות מצוטטים, כולם מוגדרים | `agents/runs/qa/cite_audit_m8.txt` | PARTIAL: ‏URL שבור, עברית ברשומות באנגלית (D-m5b-06) | LOW | תיקון בכלים | **PASS** (qa-typeset, ‏qa-BiDi) |
| 8 | גרפים מקוריים מקוד | A, ‏B §5.3, ‏D | ‏4 גרפי Matplotlib ו-7 תרשימי TikZ, בלי תמונות מהרשת | `python/make_figures.py`, ‏`latex/figures/` | PASS | — | — | **PASS** |
| 9 | נוסחאות וטבלאות | D | נוסחאות (3.1), ‏(3.2), ‏(5.1) ומתמטיקה בתוך השורה. טבלאות 5.1 ו-5.2 (5.2 נבדקת מול ה-CSV) | qa-table (4 PASS) | PARTIAL: נוסחה נשברת בפסקת RTL (D-m5b-03) | LOW | ‏CLS 1.3.0 | **PASS** |
| 10 | עברית ואנגלית מקצועיות (BiDi) | A, ‏B §5.5, ‏D | ‏polyglossia, ‏`\textenglish`, סימון `[LTR:]` | qa-BiDi (9 PASS) | PARTIAL: ‏CR-04, סימן שאלה במקום שגוי | LOW | ‏`[LTR:]` + בדיקה | **PASS** (לפני ואחרי: `screenshots/v1.0/03…` מול `screenshots/03…`) |
| 11 | עימוד: אין עמודים כמעט ריקים, טבלאות שלמות, תיבות לא נחתכות | D §5 | ‏`layout.py`, תיבות שלא נשברות, אין widow/club | גיליונות קשר (45 עמ'), אפס overfull | PASS, עם שורה יתומה "[36]." בעמ' 24 | LOW | ‏`~\cite`, ‏`\widowpenalty` | **PASS** |
| 12 | תוצר שאפשר לפתוח ולהוריד | D | ‏`book.pdf`, ‏`releases/book_v1.0.1.pdf` (אחרי השערים), ‏GitHub Release (אחרי אישור) | — | PASS (v1.0) | — | פרסום רק באישור | **PARTIAL** עד מיזוג ו-Release (ראו FINAL_SUBMISSION_AUDIT §ט) |

## 2. דיוק מדעי ומקורות
| # | דרישה | מקור | מה יושם | ראיה | לפני | חומרה | אחרי |
|---|---|---|---|---|---|---|---|
| 13 | דיוק מדעי ומתמטי | B §5.5, ‏D §4 | ‏CR-01, 02, 03, 05, ‏ReLU, ‏ch7:30 אומתו מול מקורות ראשוניים ותוקנו | `agents/runs/research_m8_r1.md`, ‏`writer_m8_r1.md` | PARTIAL (MEDIUM ×4) | MEDIUM | **PASS** |
| 14 | כל טענה מעוגנת במקור מאומת; אין מקורות מומצאים | A, ‏D §4E | ‏3 מקורות חדשים (S-ch05-14, ‏S-ch07-14, ‏S-ch07-15), כולם עם ציטוט מילולי | `docs/sources/chapter_05.md`, ‏`chapter_07.md` | PARTIAL (ייחוס שגוי ב-CR-01) | MEDIUM | **PASS** |
| 15 | ‏DOI, מחברים, שנים וכותרות | D §4E | בדיקה אוטומטית של 24 DOI: ‏Crossref (17 OK, ‏1 CHECK: מחבר מוסדי של NIST) ו-DataCite (6 OK) | `scripts/audit/cite_audit.py`, ‏`agents/runs/qa/cite_audit_m8.txt` | לא נבדק אוטומטית | LOW | **PASS** (הערות LOW: ‏NIST כמחבר תאגידי; שנת ICLR מול שנת arXiv) |
| 16 | ניסוי UCI Digits: מקור, חלוקה, seed, בלי דליפה, בלי ולידציה, התאמה בין CSV, גרף, טבלה וטקסט | B, ‏D §4F | ‏seed 42, ‏scaler רק על האימון, הבדיקה לדיווח בלבד. מגבלת הכותבים נוספה (Liat) | qa-code (18 PASS), ‏`rerun_m8.txt` | PARTIAL (בדיקת QA חלקית, CR-06) | LOW | **PASS** |

## 3. הנדסה, סוכנים ותיעוד
| # | דרישה | מקור | מה יושם | ראיה | לפני | אחרי |
|---|---|---|---|---|---|---|
| 17 | מערכת סוכנים בפועל: Orchestrator, ‏Research, ‏Writer, ‏Reviewer/Detector, ‏Fixer | A, ‏B §5.1 | ‏5 סוכנים ב-`.claude/agents/`. ב-M8 רצו research, ‏writer ×2, ‏fixer ו-reviewer, אחד בכל רגע | `agents/runs/*_m8_*` | PASS | **PASS** |
| 18 | שמונה QA Skills שפועלים בפועל | A, ‏D §8 | ‏qa-super, ‏BiDi, ‏table, ‏code, ‏img, ‏typeset, ‏infra, ‏cls-version, כולן בקוד (`scripts/qa.py`) | `agents/runs/qa/qa_report.md` (102 PASS) | PASS (92) | **PASS** |
| 19 | בדיקות רגרסיה לממצאים שתוקנו | D §8 | ‏7 בדיקות ב-qa ו-19 בדיקות יחידה. כל בדיקה חדשה נכשלת על v1.0 (בדיקת מוטציה) | `scripts/test_*.py`, ‏IR-26 | PARTIAL (5 של ליאת, לא משולבות) | **PASS** |
| 20 | ‏PRD, ‏PLAN, ‏TODO, ‏README | A, ‏D | עודכנו ל-M8 | `docs/` | PASS | **PASS** |
| 21 | ועדת מומחים, ‏Red Team, ‏Detector עצמאי | B §5.1–5.2 | ‏PRD §16 (ועדה). ‏Red Team: ‏ChatGPT (M5B), ‏Codex (ליאת), ‏reviewer-agent סופי | `docs/FINAL_INDEPENDENT_REVIEW.md` | PASS | **PASS** |
| 22 | פרומפטים אמיתיים וממוספרים | B §5.4, ‏C, ‏D | ‏`prompts/01`–`19`, כלשונם. כל הרצת סוכן עם פרומפט מלא ופלט גולמי | `docs/PROMPT_HISTORY.md` | PASS | **PASS** |
| 23 | חקר אירועים | A, ‏B §5.1 | ‏IR-01 עד IR-28: עובדות, השערות ומניעה | `docs/INCIDENTS.md` | PASS (IR-01–23) | **PASS** |
| 24 | תיקון בעיות שיטתיות בכלי הייצור | D §5 | ‏D-m5b-03, ‏D-m5b-06, ‏widow ו-CR-04 תוקנו ב-CLS, בממיר וב-bib, לא ביד | commit `ed8d59d` | PARTIAL | **PASS** |
| 25 | שחזור הניסוי והספר | B §5.3, ‏D | ‏CSV זהה בית אחר בית. בניית הבסיס זהה ל-v1.0 (md5 של הטקסט). ‏`preflight.py` | `rerun_m8.txt`, ‏IR-27 | PARTIAL (ליאת לא הצליחה לבנות) | **PASS** בסביבה המקורית. סביבה חדשה: לפי `preflight.py` |
| 26 | עבודת CLI אמיתית | C, ‏D | ‏Claude Code CLI (כל הפיתוח), ‏Codex CLI (ליאת) | צילומי טרמינל ב-`docs/external/…/screenshots/` | PASS | **PASS** |

## 4. שיתוף פעולה והגשה
| # | דרישה | מקור | מה יושם | ראיה | לפני | חומרה | אחרי |
|---|---|---|---|---|---|---|---|
| 27 | תרומה אמיתית ונפרדת של שתי המחברות | B §5.6, ‏C | ליאת: ‏commits `f2aa6d0` ו-`1cb4a5d`, ‏PR #1. לבנת: הריפוזיטורי, מיזוג `9be9026`, הובלת הפיתוח (לפי README) | `docs/COLLABORATION.md` | PARTIAL | MEDIUM | **PARTIAL**: ‏Git לא מייחס ללבנת את commits הפיתוח (זהות `AI Book Project`, ‏D3) |
| 28 | ‏push ו-pull של שתי השותפות | C | ליאת: ‏push לענף שלה, ו-pull לפני העבודה (לפי הדיווח שלה). לבנת: מיזוג PR. ‏pull של ליאת אחרי המיזוג לא תועד | `docs/COLLABORATION.md` §5 | PARTIAL | MEDIUM | **PARTIAL**: משימות אנושיות H1–H3. לא ידומו |
| 29 | קוד קבוצה LIATLVNT, ושתי המחברות בספר | B §5.6 | כריכה, עמוד קרדיטים, ‏PDF metadata | `pdfinfo` Author | PASS | — | **PASS** |
| 30 | גישה של המרצה לריפוזיטורי | B §5.6 | הריפוזיטורי ציבורי. ליאת אימתה קריאה בלי הזדהות | `docs/CODEX_REVIEW.md` | NOT VERIFIED | — | **NOT VERIFIED** (הרשאה ספציפית למרצה לא נבדקה) |
| 31 | דוח הגשה `LIATLVNT-ex02.pdf` בתבנית הרשמית | B §5.6, ‏D §16 | **התבנית הרשמית אינה בריפוזיטורי.** הפרטים הוכנו ב-FINAL_SUBMISSION_AUDIT, ולא נוצר מסמך חלופי | — | NOT VERIFIED | — | **NOT VERIFIED**: משימה אנושית H4 |
| 32 | פרטיות: אין מידע אישי רגיש | D §12 | נסרקו קבצים, צילומים (16) ותבניות סוד. מיילים מופיעים רק במטא-דאטה של commits, שכבר ציבורית | הסריקה מתועדת ב-STATUS | PASS | — | **PASS** |

## סיכום
- **BLOCKER:** ‏0. ‏**HIGH:** ‏0.
- **MEDIUM פתוחים: 2 (שורות 27 ו-28), ושניהם תלויים בפעולות אנושיות של המחברות, לא בקוד או בספר.** הנימוק לכך שאינם חוסמים: הם לא פוגעים בנכונות הספר או בשחזור שלו. הפתרון שלהם הוא בדיוק הצעדים שנדרשים לפרסום (PR, ביקורת של ליאת, pull). אסור לדמות אותם מחשבון אחר.
- **NOT VERIFIED:** מקור ההנחיות ומכתב המשוב המקוריים, הרשאת המרצה, ותבנית הדוח הרשמית.
