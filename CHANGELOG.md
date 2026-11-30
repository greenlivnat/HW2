# CHANGELOG

כל השינויים המהותיים בפרויקט "מאחורי הקלעים של הבינה המלאכותית". הרשומות מבוססות על היסטוריית ה-Git האמיתית (`git log`) ועל התגיות. לכל גרסה מצוינים ה-commit והתאריך. פירוט ההחלטות וההרצות: `docs/PROMPT_HISTORY.md` ו-`agents/runs/`.

הפורמט מבוסס על [Keep a Changelog](https://keepachangelog.com/). הגרסאות הן אבני דרך של הספר, ולא של ספרייה.

## [v1.0.1] (2026-11-30): הביקורת העצמאית של ליאת, מאומתת ומשולבת (M8)
**הגרסה הנוכחית.** ענף `livnat/final-academic-remediation`, על בסיס `9be9026` (main אחרי מיזוג PR #1). אושרה לפרסום ב-2026-11-30, אחרי ביקורת חיצונית נוספת ב-ChatGPT, לפי המשתמשות (`prompts/20_final_publish.txt`). התגית ו-GitHub Release נוצרים על commit המיזוג ל-main. הספר: ‏`releases/book_v1.0.1.pdf`, ‏45 עמודים, ‏SHA-256 ‏`767753b89f6572aed2668b1e6b7c7f9bfd99d5080adf67d4a00e2fc561b714b2`. ממצא אסתטי שנותר: עמ' 19 (F-15). פירוט: README §15, ‏`docs/FINAL_SUBMISSION_AUDIT.md`.

### תוקן (מדע, בפרקים)
- **CR-01, פרק 7:** "19%" ← כ-19 **נקודות אחוז** (84.5% מול כ-60% וכ-70%), בייחוס לגרסת נייר העבודה (S-ch07-14, חדש). הייחוס לתקציר השפוט תוקן.
- **CR-02, פרק 7:** הנתון 51% מתייחס לבדיקה נפרדת של GPT Base (57 בעיות × 10 פניות, עם איפוס).
- **CR-03, פרק 4:** קשב סיבתי: הטוקן הנוכחי והטוקנים שלפניו.
- **CR-05, פרק 5:** שגיאת הכללה = השגיאה הצפויה (S-ch05-14, חדש), שגיאת בדיקה = אומדן שלה, פער הכללה = ההפרש. נוספה הערה על המינוח החלופי.
- **פרק 3:** ‏ReLU "מת", בנוסח נאמן ל-CS231n. שכבת הפלט "בדרך כלל" בלי פונקציית הפעלה. רשת "בהזנה קדימה".
- **פרק 5:** מגבלה: החלוקה היא לפי תמונות, ולכן אין ראיה להכללה לכותבים חדשים (מהטלאי של ליאת).
- **פרק 7:** מסקנה רחבה מדי ("מראים" ← "מרמזים", עם הבחנה בין שני המחקרים), ועוד 5 דיוקים קלים.

### תוקן (עימוד, בכלים)
- `latex/aibook.cls` **1.3.0:** נוסחה בתוך שורה לא נשברת בפסקת RTL (D-m5b-03). המרווחים במתמטיקה כמעט לא נמתחים. אין שורות יתומות. ה-scheme של URL לא נשבר (D-m5b-06; ב-v1.0 היו שלושה URL שבורים).
- `scripts/make_bib.py`: הערות בעברית ברשומות באנגלית מתורגמות, והבנייה נעצרת אם נשארה עברית.
- `scripts/txt2tex.py`: ‏`[LTR:...]` (CR-04, מהטלאי של ליאת) עם מירכאות אנגליות. ציטוט צמוד למילה שלפניו. נתיבי `scripts/` ו-`.claude/` מומרים.

### נוסף
- שילוב הטלאי של ליאת כלשונו (`58fa427`), ובדיקות הרגרסיה שלה.
- בדיקות QA: ‏3 ב-qa-BiDi ו-4 ב-qa-typeset, וכולן נבדקו מול v1.0 (IR-26). ‏`scripts/test_m8_regressions.py` (14 בדיקות).
- `scripts/preflight.py` (בדיקת סביבה עם הידור אמיתי), `scripts/contact_sheet.py`, ‏`scripts/audit/cite_audit.py`.
- נספח: סעיף נ.8, "מבקרת שנייה, מחשב אחר".
- `docs/COLLABORATION.md`, ‏`docs/FINAL_REQUIREMENTS_AUDIT.md`, ‏`docs/FINAL_INDEPENDENT_REVIEW.md`, ‏`docs/FINAL_SUBMISSION_AUDIT.md`, ‏IR-24 עד IR-28, ‏`prompts/19_final_academic_remediation.txt`, ‏`.gitattributes`.
- `screenshots/v1.0/`: צילומי v1.0 נשמרו להשוואה.

### תוצאות
- 45 עמודים (43 ב-v1.0). הסיבות: שתי רשומות חדשות בביבליוגרפיה, סעיף בנספח, ופסקאות שנפרדו מחדש (IR-29). ‏qa-super ‏102 PASS, ‏1 WARN (עמ' 19), ‏0 FAIL, ‏unittest 19/19, ‏CSV הניסוי זהה בית אחר בית, ‏66 מפתחות ציטוט מוגדרים.

## [v1.0] (2026-11-20): גרסת ההגשה הקודמת (M7), והוחלפה ב-v1.0.1
- **אישור:** הספר אושר להגשה אחרי ביקורת חיצונית סופית של v0.95 ב-ChatGPT, ובאישור המחברות (`prompts/14_m7_final_submission.txt`).
- **הספר:** זהה ל-v0.95 (‏43 עמודים; ‏`releases/book_v1.0.pdf` זהה בית אחר בית ל-`book_v0.95.pdf`). בגרסה הזו לא היה הידור מחדש ולא הורצו בדיקות מחדש. התוצאות האחרונות: qa-super ‏92/0/0.
- **נוסף:** חבילת התיעוד החיצונית `docs/external/ai_book_documentation/` (commit ‏`283bd03`), ו-README שמפריד בין התוצר הסופי לגרסאות הקודמות.
- **GitHub:** ההיסטוריה המלאה והתגיות v0.1 עד v1.0 הועלו ל-`greenlivnat/HW2`. הענף `main` מוזג (מיזוג רגיל, בלי force) עם ה-commit הראשוני שנוצר ב-GitHub.
- **ליקויים ידועים, קלים ולא חוסמים:** D-m5b-03, ‏D-m5b-06.

## [v0.95] (2026-11-20): תיקוני הביקורת החיצונית (M5B + M6, commit `498ec46`)
הספר v0.9 עבר ביקורת חיצונית ב-ChatGPT (`prompts/12_m5b_m6_external_review.txt`). כל ליקוי שיטתי תוקן בכלי (תבנית, ממיר, סקריפט), וקיבל בדיקה אוטומטית ורשומת חקר אירוע (IR-14 עד IR-19).

### נוסף
- שמות המחברות (ליאת קפהזידר ולבנת בנסון) על הכריכה, בעמוד קרדיטים חדש, ובשדה המחבר של ה-PDF.
- איור נ.2: ציוני הביקורת הפנימית של הסוכנים, סבב ראשון מול אחרון (`python/data/review_scores.csv`).
- מקורות: S-ch03-05 (LeCun et al., Efficient BackProp, 1998), ‏S-ch05-12 ו-S-ch05-13 (Hardt & Recht, *Patterns, Predictions, and Actions*, 2022).
- `scripts/layout.py`: מאתר עמודים כמעט ריקים בסוף פרקים, ומסדר את הפרקים האלה צפוף יותר (`\chapterlayout`).
- `scripts/screenshots.py`: צילומי מסך ל-README מתוך ה-PDF.
- בדיקות QA חדשות: כיוון העברית בגרפים, סימוני TeX גולמיים ב-PDF, התאמת מספרי העמודים ל-PDF, שדה מחבר, ואיסור על תיבות שנשברות.
- מגבלת זמן לכל שלב ב-`scripts/build.py` (IR-19).
- `README.md` מלא, `CHANGELOG.md`, ועותקי PDF ב-`releases/`.

### שונה
- תבנית `aibook.cls` 1.2.0:
  - מספור עמודים ערבי רציף, זהה למספור ב-PDF.
  - ביבליוגרפיה מיושרת לימין, עם URL שנשבר בלי מתיחה, ורשומה שאינה נחצית בין עמודים.
  - עמודי איורים נדחסים לראש העמוד.
  - תיבת תובנות קומפקטית.
- פרק 3:
  - הנוסחאות מוצגות כמתמטיקה (סימון `$...$` חדש בממיר).
  - הקטע על tanh מנוסח בלי קביעות גורפות, ועם מקור מדויק.
- פרק 4: הוסבר שבגרף הטמפרטורה "כל השאר" הם 15 טוקנים, ונבדק בקוד שכל התפלגות מסתכמת ל-1.
- פרק 5:
  - הוכנסה ההבחנה בין פער הכללה (generalization gap) לשגיאה על נתונים חדשים.
  - הגדרות התאמת יתר ותת-התאמה דויקו.
  - ההסבר על קבוצת הבדיקה תואם עכשיו לקוד הניסוי: אין קבוצת אימות, והבדיקה משמשת לדיווח בלבד.
- הנספח הורחב: חמשת הסוכנים, Detector ו-Fixer, ‏Skills, חקר אירועים, ‏LuaLaTeX, הביקורת החיצונית וניהול הטוקנים.
- מספר העמודים ירד מ-46 ל-43.

### תוקן
- עברית הפוכה בגרפים 4.1 ו-5.1 (IR-14): ‏Matplotlib 3.11 מסדר עברית בעצמו, ולכן ההיפוך הידני הפך אותה פעם שנייה.
- עמודים כמעט ריקים שהכילו רק תיבת תובנות (IR-15).
- סימוני LaTeX גולמיים בעמוד 17 (IR-16).
- כתובות URL "מרווחות" בביבליוגרפיה, ותווית "נספח" בפתיחת רשימת המקורות (IR-17).
- חפיפות בתרשים 2.1.

### בקרת איכות
- qa-super: ‏92 PASS · 0 WARN · 0 FAIL, כולל שחזור של הניסוי שיצא זהה בית אחר בית.
- הספר נבנה מחדש אחרי ניקוי מלא, והטקסט יצא זהה. ‏43 עמודים, שמור ב-`releases/book_v0.95.pdf`.
- Detector ‏93 (REVISE), ואחריו Fixer ותיקונים בכלים.

### ליקויים ידועים (קלים, אינם חוסמים)
- D-m5b-03: נוסחאות ארוכות בפרק 3 נשברות בין שורות בפסקה מימין לשמאל.
- D-m5b-06: כתובת URL ברשומה [60] נשברת אחרי "https:", ויש מילים בעברית ברשומות באנגליות.

## [v0.9] (2026-11-18): ספר מלא לפני הביקורת החיצונית (commit `d5b7b50`)
M4 + M5A:
- ניסוי עצמאי על UCI Digits.
- איורי Matplotlib ו-TikZ.
- תבנית `aibook.cls` ומעבר ל-LuaLaTeX עם biber וציטוטי IEEE.
- ממיר TXT ל-TeX, ‏13 Skills ו-`scripts/qa.py`.
- Detector ו-Fixer: ‏84 ← 96, ‏PASS.
- ‏`book.pdf` בן 46 עמודים, שמור ב-`releases/book_v0.9.pdf`.

## [v0.2] (2026-11-18): השלמת הכתיבה (commit `57f249d`)
M3:
- שבעה פרקים ונספח, כל אחד עבר ביקורת: `9c92142` (פרק 1, ‏84 ← 92 ← 98), ‏`eb2a1b5` (פרק 7), ‏`4392ffe` (פרק 4), ‏`2e8f83a` (פרקים 3 ו-5), ‏`8f293e8` (פרק 6), ‏`633775e` (פרק 2).
- מדריך סגנון ו-PRD 1.4.

## [v0.1] (2026-11-17): הקמה ומחקר (commit `32317ba`)
- `9092765`: שלד הפרויקט (M1), ארכיטקטורת הסוכנים ו-Smoke Test (‏80 ← 92).
- `32317ba`: מחקר מקורות מאומת לכל הפרקים (M2), ו-PRD ו-OUTLINE בגרסה 1.2.


## היסטוריה: הערות הביקורת של ליאת (2026-11-27, נשמרו כלשונן)
> המצב שמתואר כאן קדם ל-v1.0.1. הוא עודכן בסעיף [v1.0.1] בראש הקובץ: ה-PDF נבנה, וה-commits נוצרו.

### Unreleased — v1.0.1 source candidate

- Corrected study units and scope, causal masking, feed-forward and ReLU descriptions, and the distinction between generalization error and gap.
- Added explicit LTR spans to the chapter converter and corrected the Turing example.
- Strengthened experiment consistency checks, added focused regressions and recorded the independent review.
- PDF compilation and local commits remain blocked by the Windows execution profile. The tracked PDF still matches v1.0.


Final verification now includes a byte-identical isolated experiment rerun and independent review of regenerated chart values. PDF and commit blockers are still open.


### Unreleased independent review documentation

Preserved the original v1.0 publication. Archived the source-verified proposals and regression tests separately, completed the independent review and collaboration evidence, and prepared the documentation-only PR. The previous source-candidate notes above are historical.
