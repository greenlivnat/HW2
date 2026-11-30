# עבודה משותפת: ליאת קפהזידר ולבנת בנסון (LIATLVNT, מטלה 02)

> **עיקרון:** כל שורה כאן נשענת על ראיה שאפשר לבדוק, כמו commit, ‏PR, קובץ או פרומפט. מה שאין לו ראיה מסומן "לא מאומת" או "משימה אנושית שנותרה". הקובץ הזה מאחד את התיעוד. הרשומה של ליאת עצמה, [`COLLABORATION.md`](../COLLABORATION.md) בשורש, נשמרת כפי שכתבה אותה.

## 1. ציר זמן לפי Git (מאומת ב-`git log`)

| תאריך | commit | מחבר ב-Git | מה קרה |
|---|---|---|---|
| 2026-11-17 | `85021c6` | ‏`greenlivnat` (החשבון של לבנת) | Initial commit: יצירת הריפוזיטורי `greenlivnat/HW2` ב-GitHub |
| 2026-11-17 עד 2026-11-20 | ‏`9092765` … `0d5a0ad` (15 commits) | ‏`AI Book Project` (זהות Git מקומית, החלטה D3) | פיתוח הספר ב-Claude Code, ‏M1 עד M7. לפי ה-README (הסעיף שליאת כתבה) "שלב הפיתוח המקורי בהובלת לבנת באמצעות Claude Code" |
| 2026-11-20 | ‏`f741a0e`, ‏`0d5a0ad` | ‏`AI Book Project` | v1.0: מיזוג עם ה-initial commit, ‏push ותגיות v0.1 עד v1.0 (רשומה 012 ב-`docs/PROMPT_HISTORY.md`) |
| 2026-11-27 | [`f2aa6d0`](https://github.com/greenlivnat/HW2/commit/f2aa6d0), ‏[`1cb4a5d`](https://github.com/greenlivnat/HW2/commit/1cb4a5d) | ‏**Liat Kafezider** | הביקורת העצמאית ב-Codex: תיעוד, טלאי מוצע, בדיקות רגרסיה, ‏Skills של Codex ופרומפטים 15–18. ה-push היה לענף `liat/assignment02-critical-review` |
| 2026-11-27 | [PR #1](https://github.com/greenlivnat/HW2/pull/1) | נפתח מהענף של ליאת (לפי `COLLABORATION.md`, ‏Codex פתח אותו בהנחייתה) | בקשת ביקורת ל-`greenlivnat` |
| 2026-11-29 | [`9be9026`](https://github.com/greenlivnat/HW2/commit/9be9026) | ‏**greenlivnat** (committer: ‏GitHub) | מיזוג PR #1 ל-main בממשק GitHub |
| 2026-11-30 | ‏`58fa427` … `0e54601` (ענף `livnat/final-academic-remediation`) | ‏`AI Book Project` | ‏M8: שילוב הטלאי של ליאת, אימות, תיקונים, QA ו-v1.0.1 (ראו §4) |
| 2026-11-30 | [PR #2](https://github.com/greenlivnat/HW2/pull/2), מיזוג `a438e5d`, תגית v1.0.1, [Release](https://github.com/greenlivnat/HW2/releases/tag/v1.0.1) | ‏greenlivnat (דרך ה-API, מסשן Claude Code, באישור המחברות, `prompts/20`) | פרסום v1.0.1. בקשת ביקורת נשלחה ל-liatkaf |

## 2. התרומה של ליאת (לפי ראיות)
- **ביקורת עצמאית בכלי אחר ובסביבה אחרת:** ‏Codex בממשק שורת פקודה. היו בה מבקר אקדמי, מבקר עימוד, מבקר טכני, ‏Fixer ו-Detector עצמאי. ראיות: [`docs/CODEX_REVIEW.md`](CODEX_REVIEW.md), [`agents/codex/skills/`](../agents/codex/skills/README.md).
- **ממצאים CR-01 עד CR-06** (פרקים 1, 4, 5, 7 ובדיקת הניסוי ב-QA), ‏**טלאי מוצע** ו-**5 בדיקות רגרסיה**. ראיות: [`docs/review-evidence/`](review-evidence/README.md).
- **פרומפטים אמיתיים:** [`prompts/15_codex_recovery.txt`](../prompts/15_codex_recovery.txt) עד [`prompts/18_codex_hebrew_readme.txt`](../prompts/18_codex_hebrew_readme.txt).
- **פעולות סביבה ו-Git (לפי הדיווח שלה ב-`COLLABORATION.md`):**
  - יצרה את ענף העבודה;
  - הריצה `git pull --ff-only origin main` ("Already up to date", לפני ואחרי ב-`0d5a0ad`);
  - שחזרה את סביבת Python ואת כלי TeX ו-Perl.
  - צילומי המסך של הפעולות האלה נמצאים אצלה ולא בריפוזיטורי. לכן הם **לא מאומתים כאן**, אבל ה-commits שלה מאומתים.
- **החלטה ניהולית:** לא לשנות את v1.0 כל עוד ה-PDF המתוקן לא נבנה ולא נבדק, ולשמור את ההצעות כטלאי ([`docs/INCIDENTS.md`](INCIDENTS.md), ‏IR-20 "Final management decision").
- **ההשפעה על v1.0.1:** כל ששת הממצאים שלה טופלו. שניים אושרו כלשונם. בשניים התוכן נכון והייחוס תוקן ([`agents/runs/research_m8_r1.md`](../agents/runs/research_m8_r1.md), ‏IR-25). ההצעות לממיר ול-QA שולבו (commit `58fa427`).

## 3. התרומה של לבנת (לפי ראיות)
- **יצירת הריפוזיטורי:** ‏`85021c6`, מהחשבון `greenlivnat`.
- **הובלת הפיתוח המקורי ב-Claude Code (M1 עד M7):** כך כתוב ב-README בסעיף שליאת כתבה. ה-commits של השלב הזה נעשו בזהות המקומית `AI Book Project`, ולכן **Git עצמו לא מייחס אותם לחשבון אישי**. ההחלטות שלה בשלב הזה מתועדות בפרומפטים 01–14 וב-`docs/PROMPT_HISTORY.md`, רשומות 001–012.
- **ביקורת ומיזוג של PR #1:** ‏`9be9026`, מהחשבון `greenlivnat`, ב-2026-11-29.
- **M8:** הסשן הנוכחי רץ בסביבת Claude Code המקורית, שבה נבנה v1.0, על ענף בשם `livnat/...`. הפרומפט: [`prompts/19_final_academic_remediation.txt`](../prompts/19_final_academic_remediation.txt).

## 4. M8: איך שתי העבודות התחברו
- ההצעות של ליאת לא מוזגו לספר בעיוורון. כל טענה נבדקה מול המקור הראשוני (research-agent), ורק אחר כך נכנסה לטקסט (writer-agent).
- ה-commit הראשון של M8 (`58fa427`) מחיל את הטלאי שלה **כלשונו**. ה-SHA-256 זהה לזה שהיא תיעדה (`4967eece…`). לכן כל ההבדל בין ההצעה שלה לבין מה שנכנס בסוף גלוי ב-`git diff 58fa427 HEAD`.
- בדיקת הרגרסיה שלה, `scripts/test_codex_regressions.py`, רצה בכל בנייה. שונתה בה שורה אחת, כי סוג המירכאות השתנה, והמקור נשמר ב-`docs/review-evidence/`.

## 5. משימות אנושיות שנותרו (לא ידומו מחשבון אחר)
| # | משימה | מי | למה |
|---|---|---|---|
| H1 ✅ | ‏PR #2 נפתח מהחשבון greenlivnat ונשלחה בקשת ביקורת ל-liatkaf (2026-11-30) | לבנת | המשוב ממטלה 01 דורש push ו-pull של שתי השותפות ותרומה נפרדת |
| H2 | לבקר את ה-PR, להשאיר הערה או אישור מהחשבון שלה, ואחרי המיזוג להריץ `git pull` ולתעד את הפלט | ליאת | אין עדיין ראיה ב-Git ל-pull של ליאת אחרי מיזוג |
| H3 ✅ | אישור מפורש (`prompts/20_final_publish.txt`): מוזג `a438e5d`, תגית ו-Release נוצרו | שתיהן | כלל הפרויקט: אין מיזוג או פרסום בלי אישור אנושי |
| H4 | הגשת `LIATLVNT-ex02.pdf` במודל (כל סטודנטית בנפרד), בתבנית הרשמית של המרצה | כל אחת | התבנית אינה בריפוזיטורי (ראו `docs/FINAL_SUBMISSION_AUDIT.md`) |

> **הערה על זהות ה-commits:** ה-commits של Claude Code נעשו בזהות `AI Book Project <book@localhost>`, לפי החלטה D3. הזהות הזו לא שונתה בדיעבד, ולא תשונה. היסטוריה לא נכתבת מחדש.
