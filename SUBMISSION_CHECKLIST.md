# Submission checklist — 1M1B Quantum Computing Virtual Internship

**Student:** Varun Tej Kallaganti, ICFAI Tech Hyderabad (B.Tech CSE 2027)
**Project:** Handbook Project 11 — Quantum Random Number Generator (QRNG) & Statistical Tester (Intermediate)
**Deadline:** **25 December 2026, 11:59 PM IST** — submit on **23–24 Dec**, keep 25 Dec as buffer only.
**Submission form:** https://forms.gle/FZPKFnCzF7Qg875L7

> ⚠️ **One submission only. It must be complete, and no changes are possible after submitting.** Do not press submit until every box below is ticked and every link has passed the incognito test.

## Certificate requirements

- [x] **IBM SkillsBuild Guided Learning Experience (GLE) — DONE.** Certificate: PLAN-3EB60CC970BA, completed 4 November 2026 (`GLE_CERTIFICATION__Quantam_Computing.pdf`). Keep the PDF filed; re-download from SkillsBuild if the form asks for proof.
- [ ] **Project submission** via the form above, with the three deliverables below.

## Deliverable 1 — Presentation (PDF, 12 mandatory sections in order)

- File: `presentation/QRNG_Project_Presentation.pdf` (source: `QRNG_Project_Presentation.pptx`)
- [ ] PDF opens cleanly; 12 pages; sections in order: 1 Project Title · 2 Project Level · 3 Problem Statement · 4 Project Overview · 5 Quantum Computing Concepts Used · 6 Tools and Technologies · 7 Methodology / Implementation · 8 Code · 9 Results and Outputs · 10 Observations and Learnings · 11 Challenges and Limitations · 12 Conclusion and Future Scope.
- [ ] Slide 1 shows your name and internship; slide 9 shows the canonical results table, circuit diagram and bit-balance chart.
- [ ] Numbers match `CANONICAL_NUMBERS.md` (8 qubits × 8192 shots; Ideal PASS, Noisy FAIL p≈1.9e-124, Von Neumann PASS, 24.75% retained).

## Deliverable 2 — Video demonstration (link)

- Script: `presentation/VIDEO_SCRIPT.md`
- [ ] 3–5 minutes, **camera ON** throughout, demo runs on screen.
- [ ] Uploaded to YouTube or Google Drive; sharing set so **anyone with the link can view**.
- [ ] Link tested in an **incognito/private window** — plays without sign-in or access request.
- [ ] Local backup file saved.

## Deliverable 3 — Public GitHub repository (link)

- Repo contents: this folder (`src/`, `tests/`, `notebook/`, `results/`, `presentation/`, `docs/`, `README.md`, `requirements.txt`, `CANONICAL_NUMBERS.md`).
- [ ] Repository created and set to **Public**; all files pushed.
- [ ] README renders correctly on GitHub (results table, circuit + chart images, run instructions).
- [ ] Notebook opens on GitHub with outputs visible.
- [ ] Repo link tested in an **incognito window** — no sign-in wall.
- [ ] No secrets/keys in the repo (none are used; double-check before pushing).

## Before submitting

- [ ] Open the form signed in with your Google account and note every field (name, enrolment, project title/level, PPT upload, video link, GitHub link) — fill drafts offline first.
- [ ] Re-run `python src/main.py` once and confirm `results/results_table.md` still matches the presentation (seeded run — it must).
- [ ] Run `python -m pytest tests/ -q` — 5 passed.
- [ ] Be ready to explain every part (Born rule, chi-square vs runs test, PRNG false alarm, Von Neumann assumptions, Aer ≠ physical entropy) — see the Q&A at the end of `presentation/VIDEO_SCRIPT.md`.

## Submitting (23–24 Dec)

- [ ] Upload `QRNG_Project_Presentation.pdf`; paste the video link and GitHub repo link; double-check each field.
- [ ] Submit **once**. Screenshot the confirmation page immediately.
- [ ] Save the screenshot + a copy of everything submitted in the internship folder; tell Jesse so the deadline register can be closed.
- [ ] If anything fails (upload error, link rejected): do **not** submit a partial form — fix the link/file first, then submit once, complete.

## Supporting documents in this package (not form uploads, keep filed)

- `docs/PROJECT_REPORT.md` + `docs/Project_Report.pdf` — full written report.
- `CANONICAL_NUMBERS.md` — single source of truth for all quoted numbers.
- `notebook/QRNG_Project_11_Submission.ipynb` — executed notebook reproducing the canonical run.
- GLE certificate PDF (already filed separately).
