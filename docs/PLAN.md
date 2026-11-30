# PLAN: תוכנית העבודה

> **עודכן:** 2026-11-18 (PRD 1.5). המצב השוטף ונקודת ההתאוששות נמצאים ב-`docs/STATUS.md`. המשימות הפתוחות ב-`docs/TODO.md`.

## אבני דרך
| אבן דרך | תוכן | מצב |
|---|---|---|
| M1 | PRD, מבנה, ארכיטקטורת סוכנים, Smoke Test | ✅ |
| M2 | מחקר מקורות (research-agent) | ✅ |
| M3 | 7 פרקים ונספח (writer ← reviewer, עד 3 סבבים) | ✅ |
| **M4** | ניסוי UCI Digits, ‏11 המחשות (VISUALS.md) ועוד איור הנספח, טבלאות | ✅ (ממתין לאישור) |
| **M5A** | ‏CLS, ממיר TXT←TeX, ‏LuaLaTeX ו-biber, ‏IEEE, ‏Detector ← Fixer, ‏PDF ראשוני מלא, סקריפט בנייה | ✅ (ממתין לאישור) |
| M5B | ליטוש לפי משוב המשתמשת על ה-PDF הראשוני | ⏳ |
| M6 | ביקורת סופית (Detector), ‏README עם צילומי מסך, עדכון אחרון לנספח | ⏳ |
| M7 | ‏push ל-`https://github.com/greenlivnat/HW2` והגשה | ⏳ רק אחרי אישור |

## צינור ההפקה (בר-שחזור)
```
chapters/*.txt ──scripts/txt2tex.py──► latex/chapters/*.tex ─┐
chapters/*.txt ──scripts/make_bib.py─► references.bib ───────┤
python/experiment_config.json ─► python/generate_chart.py ─► python/data/*.csv ─► python/make_figures.py ─► assets/charts/*.pdf ─┤
latex/figures/*.tex (TikZ) ──────────────────────────────────┤
latex/aibook.cls + main.tex ──latexmk (LuaLaTeX + biber)─────┴► main.pdf ─► book.pdf ─► scripts/qa.py super
```
פקודה אחת: `python scripts/build.py` (ועם `--experiment` גם הניסוי).

## חלוקת אחריות בין הסוכנים (M4/M5A)
| עבודה | מבצע |
|---|---|
| ניסוי, איורים, CLS, ממיר, בנייה ו-QA (כלים דטרמיניסטיים) | Orchestrator |
| השלמת 4 המקומות בפרק 5, תקציר ומילות מפתח, עדכון הנספח | writer-agent |
| בדיקת הספר המהודר (qa-super ובדיקה ידנית) | reviewer-agent במצב Detector |
| 19 הליקויים הקלים מ-M3, וממצאי Detector בשכבת ה-TXT | fixer-agent |
| ליקויים שיטתיים (CLS, ממיר, Skills) | Orchestrator, עם רשומה ב-`docs/INCIDENTS.md` |

## כללי עבודה
סוכן אחד בכל רגע; מודל חסכוני (sonnet) לכתיבה, איתור ותיקון; נקודת התאוששות ב-STATUS אחרי כל חבילה; commit מקומי בלבד.

## M8: תיקון אקדמי סופי ו-v1.0.1 (2026-11-30)
| שלב | מבצע | תוצר |
|---|---|---|
| שילוב הטלאי של ליאת כלשונו (PR #1 כבר מוזג) | Orchestrator | commit `58fa427` |
| אימות ההצעות מול מקורות ראשוניים, וביקורת פרק 7 | research-agent | `agents/runs/research_m8_r1.md` |
| תיקון פרקים 3, 5 ו-7 | writer-agent r1 | `agents/runs/writer_m8_r1.md` |
| עדכון הנספח (D13) | writer-agent r2 | `agents/runs/writer_m8_r2.md` |
| ליקויים שיטתיים: CLS 1.3.0, ממיר, bib, preflight, בדיקות רגרסיה | Orchestrator | commits `ed8d59d`, ‏`62ebda1` |
| ליקוי ש-QA תפס בטקסט החדש | fixer-agent r1 | `agents/runs/fixer_m8_r1.md` |
| ביקורת עצמאית סופית | reviewer-agent | `docs/FINAL_INDEPENDENT_REVIEW.md` |
| החלטת GO/NO-GO, ואחריה PR, מיזוג, תגית ו-Release (רק באישור) | Orchestrator והמחברות | `docs/FINAL_SUBMISSION_AUDIT.md` |

כללים: סוכן אחד בכל רגע; commit לכל תחום; נקודת התאוששות ב-`docs/STATUS.md` §000.
