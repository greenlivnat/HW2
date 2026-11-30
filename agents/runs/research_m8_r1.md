# הרצת research-agent: ‏M8 (תיקון אקדמי סופי, v1.0.1), סבב 1

| שדה | ערך |
|---|---|
| סוכן | research-agent (`subagent_type=research-agent`) |
| תאריך | 2026-11-30 |
| יחידה | M8: אימות התיקונים שליאת הציעה בביקורת Codex (CR-01, ‏CR-02, ‏CR-03, ‏CR-05), ‏ReLU ב-CS231n, וביקורת מספרים ומסקנות בפרק 7 |
| קבצים ששונו | `docs/SOURCES.md`, ‏`docs/sources/chapter_03.md`, ‏`chapter_04.md`, ‏`chapter_05.md`, ‏`chapter_07.md` |
| שימוש (לפי הודעת הסיום של ההרצה) | 85 קריאות לכלים, 230,128 טוקנים, 600.6 שניות |
| ריצה במקביל | לא. זה הסוכן היחיד שרץ. בזמן ההרצה ה-Orchestrator עבד על כלי העימוד (`latex/aibook.cls`, ‏`scripts/`), שאינם בתחום הסוכן |

## הפרומפט המלא שנשלח

```
You are invoked by the Orchestrator. Your full task (in Hebrew) is in agents/runs/tasks/research_m8_r1_prompt.txt in the project root C:\biu01\HW2\ai_book_starter. Read it and follow it exactly, including the files it names. Write only the files it allows. Finish with the output it describes.
```
קובץ המשימה: `agents/runs/tasks/research_m8_r1_prompt.txt`.

## הפלט הגולמי

### 1. טבלת אימות

| משימה | מקור | ציטוט מילולי ומיקום | רמת גישה | פסק | ניסוח מומלץ לפרק (בעברית) |
|---|---|---|---|---|---|
| 1 (CR-01) | S-ch07-04 (Organization Science 2026, ‏DOI 10.1287/orsc.2025.21838) | התקציר ב-Crossref וב-OpenAlex, שנשלף שוב: "subjects using AI were 19% less likely to produce correct solutions compared with those without AI". גוף המאמר ו"סעיף 5.2" לא נגישים: ‏pubsonline החזיר 403 בשלוש כתובות, ולפי OpenAlex הגרסה השפוטה אינה בגישה פתוחה. | תקציר בלבד | **תיקון נדרש**: הייחוס בפרק שגוי, התוכן נכון. "סעיף 5.2" לא אומת. | אפשרות א: "...נמוך בכ-19 נקודות אחוז (לפי גרסת נייר העבודה: כ-84.5% בקבוצת הביקורת לעומת 60% ו-70% בשתי קבוצות ה-AI) [S-ch07-14]". אפשרות ב, ניסוח בטוח: "...הגיעו לפתרון נכון בתדירות נמוכה בבירור מקבוצת הביקורת (לפי התקציר השפוט, '19% less likely') [S-ch07-04]". |
| 1 (CR-01) | **S-ch07-14 (חדש)**: נייר העבודה HBS WP 24-013 / SSRN 4573321, עותק ב-mitsloan.mit.edu. ‏MIT Sloan הוא המוסד של המחברת השותפה Kellogg, ובתחתית העמודים יש חותמת SSRN. | תקציר (עמ' 2): "For a task selected to be outside the frontier, however, consultants using AI were 19 percentage points less likely to produce correct solutions compared to those without AI." סעיף 3.2 (עמ' 14): "Subjects in the control group were correct about this exercise about 84.5% of the time, while the AI conditions scored at 60% and 70% (for an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them to the control condition)." ברגרסיה: "24 percentage points versus 13 percentage points" (GPT+Overview מול GPT Only). | טקסט מלא (עמודי PDF‏ 1–6 ו-16–20) | **מאושר** כבסיס ל"נקודות אחוז" ול"משימה אחת", בתנאי שהייחוס הוא לנייר העבודה. | כמו אפשרות א. |
| 1 (CR-01) | **S-ch07-15 (חדש)**: דף של HBS AI Institute מ-9 באפריל 2026, מקור משני | "But for the task outside the frontier (the brand strategy case), the results flipped sharply." ‏"The control group (no AI) answered correctly 84.5% of the time." ‏"...70.6% for those with GPT access" / "60% for those with access and the prompt-engineering overview". בדף אין "19%" ואין "percentage points". | טקסט מלא (הדף) | **מאושר כחיזוק משני בלבד** | — |
| 2 (CR-02) | S-ch07-10 (PNAS, ‏PMC12232635) | בתת-הסעיף "GPT Errors vs. Student Performance", שנמצא בתוך "Potential Mechanism: Asking for Solutions": "For each of the 57 total practice problems, we ask GPT Base for the answer ten times (resetting the system between queries)"; ‏"We find that GPT Base gives a correct answer only 51% of the time on average"; ‏"repeatedly querying GPT Base using the most common message used by students" (הציטוטים חלקיים, כי הכלי קיצר אותם). | טקסט מלא | **מאושר**: ‏57, עשר פניות, איפוס, ו-51% מתייחס ל-GPT Base בבדיקה הזו. | הנוסח הנוכחי תקין. תוספת אופציונלית: "...בניסוח ההודעה הנפוצה ביותר של התלמידים". |
| 3 (CR-03) | S-ch04-01 (arXiv 1706.03762v7, ‏HTML) | סעיף 3.2.3: "allow each position in the decoder to attend to all positions in the decoder up to and including that position." וגם: "We need to prevent leftward information flow in the decoder to preserve the auto-regressive property." סעיף 3.1: "This masking, combined with fact that the output embeddings are offset by one position," ... "ensures that the predictions for position i can depend only on the known outputs at positions less than i." | טקסט מלא | **מאושר** לנוסח הנוכחי של פרק 4 שורה 44. הפרפרזה הישנה בטענה 6 של הרשומה ("רק למיקומים שלפניו") סומנה כלא מדויקת. **S-ch04-04 אינו מתאר את המסכה**: בסעיף 2.3 (עמ' 4) כתוב רק "largely follows the details of the OpenAI GPT model". | הנוסח הנוכחי תקין. הערה: "קשב סיבתי" הוא מונח מקובל, אבל הוא אינו מופיע במאמר. |
| 4 (CR-05) | **S-ch05-14 (חדש)**: Shalev-Shwartz & Ben-David, *Understanding Machine Learning*, Cambridge UP 2014, ‏DOI 10.1017/CBO9781107298019, ‏ISBN 978-1-107-05713-5. העותק הרשמי מאתר המחבר, לשימוש אישי. | סעיף 2.1 (עמ' 35 בעותק המקוון): "L_(D,f)(h) has several synonymous names such as the generalization error, the risk, or the true error of h". סעיף 2.2: "the training error – the error the classifier incurs over the training sample". סעיף 2.2.1: "...This phenomenon is called overfitting." | טקסט מלא (סעיפים 2.1–2.3.1) | **תיקון נדרש בייחוס**: ההגדרה בשורה 46 נכונה, אבל המקור שלה צריך להיות S-ch05-14 ולא S-ch05-13. הערת המינוח חסרה. | "שגיאת הכללה (generalization error) היא השגיאה הצפויה של המודל על נתונים חדשים מאותו מקור [S-ch05-14]. אי אפשר לחשב אותה ישירות, ולכן אומדים אותה באמצעות השגיאה על הדוגמאות שהוחזקו בצד [S-ch05-13]. ההפרש בינה לבין שגיאת האימון נקרא פער הכללה (generalization gap) [S-ch05-12]. יש מחברים שקוראים לפער עצמו 'שגיאת הכללה' [S-ch05-10] [S-ch05-12]." |
| 4 (עקביות) | S-ch05-08, ‏S-ch05-02 (הרשומות הקיימות מספיקות, לא נשלפו מחדש) | ציטוטי M5B: "matches (memorizes) the training set so closely..."; ‏"An underfit model doesn't even make good predictions on the training data"; וסעיף 3.5.1 מנוסח מול validation. | טקסט מלא | **מאושר**: שורות 48, 50 ו-90 תואמות. | — |
| 5 | S-ch03-01 (CS231n) | (א) "the ReLU units can irreversibly die during training since they can get knocked off the data manifold"; ‏"...the neuron will never activate on any datapoint again"; ‏"the gradient flowing through the unit will forever be zero from that point on"; ‏"With a proper setting of the learning rate this is less frequently an issue." (ב) "neurons between two adjacent layers are fully pairwise connected, but neurons within a single layer share no connections". (ג) "the output layer neurons most commonly do not have an activation function" / "(or you can think of them as having a linear identity activation function)". (ד) "connected in an acyclic graph" ו-"Cycles are not allowed since that would imply an infinite loop in the forward pass". כל אלה בתת-הסעיף Layer-wise organization, שבו המילה feed-forward אינה מופיעה. היא מופיעה רק בכותרת "Example feed-forward computation". | טקסט מלא | שורה 55: **תיקון קל**. הסייג "כל עוד..." אינו במקור, והמקור חזק יותר ("irreversibly", "forever"). שורה 70: **מאושר** לגבי אציקליות (ההגבלה ל"הזנה קדימה" מדויקת יותר מהמקור ולא סותרת אותו) ולגבי חיבור מלא. שכבת הפלט: **מאושר עם הערה**. המקור אומר "most commonly", לא רק "בדוגמה הזאת". | שורה 55: "נוירון כזה עלול 'למות' במהלך האימון: עדכון גדול מדי של המשקולות יכול להביא אותו למצב שבו הוא לא מופעל על אף דוגמה, והשיפוע דרכו נשאר אפס מאז והלאה. בקצב למידה מתאים זה קורה לעתים רחוקות יותר [S-ch03-01]." שורה 70 (אופציונלי): "ברוב הרשתות שכבת הפלט מחזירה ציונים ללא פונקציית הפעלה, אך הבחירה תלויה במשימה [S-ch03-01]." |

### 2. ביקורת פרק 7 (משימה 6)

| שורה | טענה בפרק | מה המקור אומר | בעיה (אם יש) | חומרה | תיקון מוצע |
|---|---|---|---|---|---|
| 13 | "נמוך בממוצע בכ-19 נקודות אחוז לעומת קבוצת הביקורת [S-ch07-04]" | בתקציר השפוט כתוב "19% less likely". בנייר העבודה (S-ch07-14) כתוב "19 percentage points", ממוצע של 60% ו-70% מול 84.5%. | הייחוס שגוי: S-ch07-04 לא אומר "נקודות אחוז". הנתון עצמו נכון לפי נייר העבודה. | MEDIUM | לייחס ל-S-ch07-14 ולציין שזו גרסת נייר העבודה, או להשתמש בניסוח הבטוח (טבלה 1). |
| 13 | "במשימה שהייתה מחוץ לגבול" (ביחיד) | S-ch07-14: "For a task selected to be outside the frontier". ‏S-ch07-15: "the task outside the frontier (the brand strategy case)". | אין בעיה. הניסוח של התקציר השפוט סביב המילה task לא נשלף מילולית. | LOW | להוסיף [S-ch07-14]. |
| 13 | 758 עובדי ידע, רישום מראש, BCG, 2026; ‏12.2% יותר משימות, ‏25.1% מהר יותר, איכות גבוהה יותר | בתקציר השפוט, כלשונו. | אין בעיה. היחידות הן אחוזים יחסיים, ו-RCT מצדיק ניסוח סיבתי. | — | — |
| 13 | "אותה מערכת מצטיינת במשימה אחת ומכשילה באחרת" | "helps with some tasks and hurts others". | "מכשילה" חזק במקצת מ-"less likely to be correct". | LOW | "...ופוגעת בביצועים באחרת". |
| 19 | 453 אנשי מקצוע; ‏40% פחות זמן; איכות +18%; פערים הצטמצמו | בתקציר Noy & Zhang, כלשונו. ניסוי אקראי מקוון. | אין בעיה. המגבלה (משימות כתיבה קצרות) מופיעה בשורה 21. | — | — |
| 20 | 5,172 נציגים; ‏+15% פניות לשעה; "העלה" | בתקציר QJE. לפי הרשומה, הטמעה מדורגת ולא ניסוי אקראי. | הניסוח הסיבתי "העלה" מקובל, כי המחברים מציגים אפקט סיבתי. אבל תכנון הזיהוי לא נקרא, ושורה 18 קוראת לשני המחקרים "מחקרים" בלי להבחין ביניהם. | LOW | אופציונלי: "...שהוטמע בהדרגה בקרב 5,172 נציגים...". |
| 26 | כמעט 1,000 תלמידים, ט'–י"א, ‏4×90 דקות, תיכון אחד בטורקיה; ‏+48% ו-+127% בתרגול; ‏−17% במבחן; Tutor לא נבדל מהביקורת | ברשומה, כלשונו (Main Results). האחוזים יחסיים לקבוצת הביקורת. | אין בעיה. | — | — |
| 26 | "תלמידים ש... נשענו עליה כמו על 'קב': ביקשו פתרונות והעתיקו אותם" | "often use GPT Base as a 'crutch'..." | הושמט ה-"often", ולכן הטענה מוכללת לכל התלמידים. | LOW | "...רבים מהתלמידים שהשתמשו בגרסה הפתוחה...". |
| 26 | 57 בעיות × 10 פניות, איפוס, ‏51% (GPT Base) | אומת מילולית (טבלה 1). | אין בעיה. | — | — |
| 28 | Harvard, ‏PS2, סתיו 2023, ‏194 סטודנטים, crossover; "למדו יותר ובפחות זמן, מובהק" | בגרסה השפוטה: "learn significantly more in less time". ‏"Of the 233 enrolled students, 194 were eligible". | ‏194 הם הזכאים. גודל המדגם שנותח בפועל לא אומת. | LOW | "...עם 194 סטודנטים שעמדו בתנאי ההשתתפות...". |
| 30 | "יחד הם מראים שעיצוב הכלי ואופן השימוש בו משנים את התוצאה" | ברשומה זה מסומן כ"פרשנות, לא עובדה". רק ב-Bastani יש השוואה אקראית בין שני עיצובים. Kestin משווה מורה AI לכיתה, ולא עיצוב מול עיצוב. | מסקנה סיבתית רחבה יותר מהממצאים, בלי ציטוט. | MEDIUM | "בניסוי בטורקיה, הבדל בעיצוב (רמזים במקום תשובות) שינה את התוצאה [S-ch07-10]. יחד עם המחקר מהרווארד, הממצאים מרמזים שעיצוב הכלי ואופן השימוש בו משפיעים על התוצאה." |
| 34 | אומצה 13.6.2024; הוראות כלליות מ-2.2.2025; חלה מ-2.8.2026 | ‏S-ch07-09 (מטא-דאטה) תומך בכל שלושת התאריכים. | חלק מההוראות חלות בתאריכים אחרים, ותיקונים מאוחרים לתקנה לא אומתו (פער 4). | LOW | "...והתקנה חלה ככלל מ-2 באוגוסט 2026". |
| 34 | ס' 14: פיקוח, הבנה, פרשנות, עקיפה, "כפתור עצירה"; רק סיכון גבוה | ‏S-ch07-08, כלשונו. | אין בעיה. | — | — |
| 37 | הגדרת automation bias; ‏S-ch02-14 מונה אותה | ‏S-ch07-08 ס' 14(4)(b); ‏chapter_02.md שורה 238. | אין בעיה. הפרק עצמו מסייג ("לא כממצא"). | — | — |
| 42 | ‏150+ המלצות → 18 הנחיות; 49 מעצבים; 20 מוצרים; FP/FN; ‏G1, ‏G2, ‏G11, ‏G9 | S-ch07-05 ו-S-ch07-06, כלשונם. | אין בעיה. | — | — |
| 44 | אונסק"ו: "אינם ערוכים במידה רבה לאמת"; "האדם יישאר הגורם הפועל" | "largely unprepared to validate the tools"; ‏"a human-agent and age-appropriate approach..." | ‏"age-appropriate" הושמט. "הגורם הפועל" הוא פרשנות סבירה של human-agent. | LOW | אופציונלי: "...גישה שבה האדם הוא הגורם הפועל, ומותאמת לגיל...". |
| 49 | לא הרגישו שביצעו או למדו פחות | "did not perceive that they performed worse or learned less". | אין בעיה. | — | — |
| 56 | "התוצאה תלויה במשימה, באדם ובאופן שבו עוצבה" | סינתזה של המחברת. היא נתמכת חלקית: משימה (S-ch07-04), אדם (S-ch07-03 ו-S-ch07-01), עיצוב (S-ch07-10). | ניסוח כללי בלי ציטוט. מקובל כסיכום, ומסויג ב"משהו צנוע יותר". | LOW | אופציונלי: להוסיף "במחקרים שהוצגו כאן". |
| 62 | "...ולכן בודקים כל תשובה מחדש [S-ch07-04]" | ההמלצה היא של הספר, לא של המקור. | נורמה מיוחסת למקור. | LOW | "...אינה ערובה להצלחה בבאה [S-ch07-04]; לכן כדאי לבדוק כל תשובה מחדש." |
| 63–65 | תובנות | תואמות לרשומות. | אין בעיה. | — | — |

### 3. כתובות URL שאוחזרו (OK / FAILED + סיבה)
1. https://api.openalex.org/works/doi:10.1287/orsc.2025.21838: ‏OK. הגרסה השפוטה אינה פתוחה. ‏SSRN רשום כ-submittedVersion פתוח, ואין pdf_url.
2. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12232635/fullTextXML: ‏OK
3. https://arxiv.org/html/1706.03762: ‏OK (v7)
4. https://cs231n.github.io/neural-networks-1/: ‏OK (נשלף פעמיים)
5. https://api.crossref.org/works/10.1287/orsc.2025.21838: ‏OK
6. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4573321: ‏FAILED (HTTP 403)
7. https://pubsonline.informs.org/doi/10.1287/orsc.2025.21838: ‏FAILED (HTTP 403)
8. https://www.hbs.edu/ris/Publication%20Files/24-013_d9b45b68-9e74-42d6-a1c6-c72fb70c7282.pdf: ‏FAILED (HTTP 403)
9. https://api.openalex.org/works/doi:10.2139/ssrn.4573321: ‏OK
10. https://api.semanticscholar.org/graph/v1/paper/DOI:10.2139/ssrn.4573321?fields=title,year,openAccessPdf,abstract,externalIds: ‏OK (אין תקציר. ה-openAccessPdf מפנה רק ל-DOI של SSRN)
11. WebSearch "jagged technological frontier" "19 percentage points"...: ‏OK. שימש רק לאיתור העותק ב-MIT Sloan, והסיכום של מנוע החיפוש לא שימש כמקור.
12. https://pubsonline.informs.org/doi/full/10.1287/orsc.2025.21838?af=R: ‏FAILED (HTTP 403)
13. https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf: ‏OK. הממיר לא חילץ טקסט. הקובץ נשמר, ועמודי PDF‏ 1–6 ו-16–20 נקראו ישירות.
14. WebSearch "...accepted manuscript wrap.warwick OR dash.harvard": ‏OK. לא נמצא עותק של הגרסה השפוטה.
15. https://d3.harvard.edu/?p=29980: ‏FAILED (הפניית 301 אל aiinstitute.hbs.edu)
16. https://aiinstitute.hbs.edu/?p=29980: ‏OK (נשלף פעמיים)
17. https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/: ‏FAILED (הוחזר דף ריק)
18. https://cs.nyu.edu/~mohri/mlbook/: ‏OK (נשלף פעמיים. לא נפתחה רשומה)
19. https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf: ‏OK. הממיר לא חילץ טקסט. הקובץ נשמר, ועמודי PDF‏ 1–5 ו-34–37 נקראו ישירות.
20. https://api.crossref.org/works?query.bibliographic=Understanding+Machine+Learning+From+Theory+to+Algorithms+Shalev-Shwartz&rows=3: ‏OK
21. https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf: ‏OK. הממיר לא חילץ טקסט. הקובץ נשמר, ועמוד 4 נקרא ישירות.

### 4. פערים ופריטים לא מאומתים
- **גוף הגרסה השפוטה של Dell'Acqua et al. ו"סעיף 5.2" לא אומתו** (403, ואין עותק פתוח). ייתכן שמספרים השתנו בין נייר העבודה לגרסה השפוטה: S-ch07-15 מדווח 31% ו-11% לחצאי המיומנות, ונייר העבודה 43% ו-17%. המסקנה שה-"19%" בתקציר השפוט הוא בפועל 19 נקודות אחוז היא **הסקה חשבונית**: ירידה יחסית של 19% מ-84.5% הייתה נותנת כ-68.4%, ואילו הממוצע בפועל הוא כ-65%. זה לא נוסח שאומת בגרסה השפוטה.
- **העותק של נייר העבודה** נמצא באתר MIT Sloan, המוסד של מחברת שותפה. זה אינו אתר HBS ואינו SSRN, ושניהם החזירו 403. ההסתייגות מתועדת ברשומה.
- **הניסוח המילולי של התקציר השפוט סביב המילה "task"** (יחיד או רבים) לא נשלף.
- **Mohri et al.**: קובץ ה-PDF (קישור Dropbox) לא נפתח, ולא נפתחה רשומה.
- **S-ch05-14**: ההגדרה בסעיף 2.1 היא לשגיאת סיווג 0-1. ההכללה לפונקציות הפסד אחרות לא נקראה. מספרי העמודים הם של העותק המקוון, שאינם זהים לספר המודפס, ולכן מצטטים לפי סעיף.
- **Kestin**: לא אומת גודל המדגם שנותח בפועל מתוך 194 הזכאים. **Brynjolfsson**: תכנון הזיהוי הסיבתי לא נקרא.
- תאריכי התחולה האחרים של ה-AI Act ותיקונים מאוחרים לתקנה לא אומתו. זה פער ישן שעדיין פתוח.
- רוב הציטוטים מ-Europe PMC, ‏arXiv HTML ו-CS231n קוצרו על ידי כלי האחזור, ולכן מסומנים "חלקי" ברשומות. אין להשלים אותם מהזיכרון.

### 5. קבצים ששונו
- C:\biu01\HW2\ai_book_starter\docs\sources\chapter_03.md: נוספה טענה 10א ל-S-ch03-01, עם הערת עדכון בראש הקובץ ושורה ביומן.
- C:\biu01\HW2\ai_book_starter\docs\sources\chapter_04.md: טענה 6 של S-ch04-01 תוקנה. הנוסח הישן נשמר ומסומן כלא מדויק. נבדק ש-S-ch04-04 אינו מתאר את המסכה. נוספו הערת עדכון ושתי שורות ביומן.
- C:\biu01\HW2\ai_book_starter\docs\sources\chapter_05.md: נוספה רשומה S-ch05-14, ונוסף תת-סעיף "עדכון M8" בסעיף "מה מותר ומה אסור" (ארבעת המרכיבים, בדיקת שורה 46 ועקביות overfitting/underfitting). פער 8 סומן כנסגר, ונוספו פערים 11–12 וארבע שורות ביומן.
- C:\biu01\HW2\ai_book_starter\docs\sources\chapter_07.md: נוספו רשומות S-ch07-14 ו-S-ch07-15 ועדכוני M8 ל-S-ch07-04 ול-S-ch07-10. ההערה הישנה ב-S-ch07-04 נשמרה עם הסבר על העדכון. נוספו סעיף "מה מותר ומה אסור (M8)", שורות 15–16 בטבלת הנתונים, עדכון לפער 3, פערים 3א–3ג ושורות 33–46 ביומן.
- C:\biu01\HW2\ai_book_starter\docs\SOURCES.md: נוספו הערת M8, שורות בטבלה ל-S-ch05-14, ‏S-ch07-14 ו-S-ch07-15, והכרעה על ה-19. עודכנו פערים, פריט 14 בטבלת האסורים, ונוסף פריט 18. בביבליוגרפיה נוספו רשומות 20ב ו-49א ותת-פריט ברשומה 9. טבלת הסיכום עודכנה: 79 מזהים ו-61 רשומות.
- לא נגעתי בפרקים, ב-LaTeX או בקבצים אחרים. את git status לא יכולתי להריץ, כי אין לי כלי Bash בהרצה הזו. מומלץ שה-Orchestrator יבדוק אותו.

Sources:
- [MIT Sloan copy of SSRN 4573321 (HBS WP 24-013)](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf)
- [HBS AI Institute: Back to the Beginnings of AI at Work](https://aiinstitute.hbs.edu/?p=29980)
- [Crossref: 10.1287/orsc.2025.21838](https://api.crossref.org/works/10.1287/orsc.2025.21838)
- [Europe PMC PMC12232635](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12232635/fullTextXML)
- [arXiv 1706.03762 HTML](https://arxiv.org/html/1706.03762)
- [CS231n Neural Networks Part 1](https://cs231n.github.io/neural-networks-1/)
- [Understanding Machine Learning (PDF, author site)](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf)

## שער האיכות של ה-Orchestrator
- **תחום כתיבה:** לפי `git status`, השתנו רק `docs/SOURCES.md` ו-`docs/sources/chapter_0{3,4,5,7}.md` (186 שורות נוספו, 7 נמחקו). הקבצים האחרים ששונו באותו זמן (`latex/`, ‏`scripts/`, ‏`references.bib`) שונו על ידי ה-Orchestrator עצמו בעבודת העימוד. **עבר.**
- **פורמט:** חמשת חלקי הפלט קיימים. לכל פסק יש ציטוט ומיקום. פריטים שלא אומתו מסומנים "לא אומת". **עבר.**
- **הכרעה על הסתירות בטלאי של ליאת:**
  - CR-01: הנתון "19 נקודות אחוז" נכון, אבל רק לפי נייר העבודה (S-ch07-14). לכן מתקנים את הייחוס, ולא את הנתון. זה גם מתקן את הרשומה הישנה שלנו, שאסרה את הניסוח.
  - CR-05: ההגדרה של ליאת נכונה, אבל הייחוס שגוי. מעבירים אותה ל-S-ch05-14 ומחזירים את הערת המינוח.
  - CR-02 ו-CR-03 אושרו כלשונם.
  - ReLU: הסייג של ליאת לא מופיע במקור, ולכן מנסחים מחדש לפי CS231n.
- **הצעד הבא:** writer-agent, ‏`writer_m8_r1`, על פרקים 3, 5, 7. פרק 4 לא דורש שינוי.
