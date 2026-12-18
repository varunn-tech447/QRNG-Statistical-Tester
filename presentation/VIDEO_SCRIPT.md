# Video demonstration script — QRNG & Statistical Tester

Target length **3–5 minutes, camera ON** throughout. Screen-share the repo/notebook for the demo parts; keep your face visible in a corner (picture-in-picture) or return to camera between sections. Speak in your own words — this script is a structure, not lines to read verbatim. All numbers below are from the canonical run (`CANONICAL_NUMBERS.md`).

## Before you record

- [ ] Quiet room, plain background, light on your face, camera at eye level.
- [ ] Laptop charged/plugged in; notifications off; only the needed windows open (repo README, notebook or terminal, results table).
- [ ] Run `python src/main.py` once beforehand so `results/` is fresh; keep a terminal ready to run it live (it takes under a minute).
- [ ] Test audio with a 10-second clip. Record at 720p or higher.
- [ ] Have the presentation PDF open as a backup visual (slides 5, 9, 10 are the key ones).

## Script with timings

### 0:00–0:30 — Introduction (camera full-screen)
"Hello, I'm Varun Tej Kallaganti, a final-year B.Tech Computer Science student at ICFAI Tech Hyderabad. For my 1M1B Quantum Computing Virtual Internship, I built Handbook Project 11: a Quantum Random Number Generator and Statistical Tester. The problem is simple: random-looking output isn't necessarily good randomness — so my project generates quantum random bits *and* audits them statistically."

### 0:30–1:15 — Quantum concepts (screen-share: circuit diagram, slide 5 or `results/circuit_diagram.png`)
"Each qubit starts in |0⟩. A Hadamard gate puts it into an equal superposition, (|0⟩ + |1⟩)/√2. By the Born rule, measuring it gives 0 or 1 with probability one-half each — that measurement is my random bit. I use 8 qubits and 8192 shots, so one run gives me 65,536 bits. I compare four streams: a classical PRNG baseline, the ideal simulator, a noisy simulator with asymmetric readout error — where a 1 is misread as 0 ten times more often than the reverse — and the noisy stream after Von Neumann debiasing."

### 1:15–2:30 — Live demo (screen-share: terminal + repo)
Run `python src/main.py` live. While it runs: "The code is split into four files: `quantum_engine.py` builds the circuit and runs the ideal and noisy simulators, `statistical_tests.py` computes entropy, the chi-square test and the runs test, `post_processor.py` does the Von Neumann extraction, and `main.py` runs the whole pipeline and saves the evidence. The run is seeded, so the numbers are exactly reproducible." Then open `results/results_table.md` or the notebook summary table.

### 2:30–3:45 — Results (screen-share: results table + bit-balance chart)
"Three findings. First, the ideal simulator passes both tests — 50.24% zeros, chi-square p of 0.21 — exactly what fair quantum measurement should look like. Second, the noisy stream fails badly: 54.63% zeros with a p-value around 10-to-the-minus-124. That's the readout bias flipping 1s into 0s. Interestingly, its runs test still passes, which taught me that frequency bias and sequential correlation are different failure modes — you need both tests. Third, Von Neumann extraction fixes the bias: 16,221 extracted bits, 49.66% zeros, both tests pass — but it discards about 75% of the bits, so debiasing costs throughput. One honest caveat: my classical PRNG baseline also shows a chi-square 'fail' at p = 0.011 despite a 50.50% split — with 65,000 bits the test is very sensitive, and at the 5% level even a perfect stream fails about 5% of the time by chance. A single fail is a flag, not proof; the noisy stream's p-value is 120 orders of magnitude smaller, and that's the real signal."

### 3:45–4:30 — Limitations and learning (camera, or slide 11)
"Two limitations to be clear about: Aer is a classical simulator, so this demonstrates the quantum workflow, not physical quantum entropy — running on a real IBM QPU is my next step. And statistical tests can't prove true randomness; a pass only means no defect was detected. My main learning: auditing is part of building a random number generator, not an afterthought — entropy alone would have hidden the bias that the chi-square test caught."

### 4:30–4:50 — Close (camera; show repo link on screen)
"The full code, executed notebook, report and presentation are in my public GitHub repository, linked in the submission form. Thank you for watching."

## Recording checklist

- [ ] Total length between 3:00 and 5:00; camera visible throughout (full-screen or picture-in-picture).
- [ ] Audio clear; no long silences; demo actually runs on screen.
- [ ] Upload to YouTube (unlisted is fine only if the link opens without sign-in — **public/unlisted link must be viewable by anyone with the link**) or Google Drive with sharing set to "Anyone with the link".
- [ ] **Test the link in an incognito/private window** — it must play without requesting access.
- [ ] Title the video: "QRNG & Statistical Tester — Varun Tej Kallaganti | 1M1B Quantum Computing Internship".
- [ ] Paste the link into the submission form only after the incognito test passes; keep the local file as backup.

## Likely evaluator questions (be ready)

- Why does H|0⟩ give 50/50 outcomes? → Born rule: probability = squared amplitude = (1/√2)² = ½.
- Why did the PRNG "fail" if it's a good generator? → 65,536-bit sensitivity + 5% false-alarm rate at α = 0.05; practical deviation is only 0.50%.
- Why does asymmetric readout error bias toward zeros? → P(1→0) = 10% ≫ P(0→1) = 1%, so 1s are lost ten times faster.
- What does Von Neumann extraction assume and cost? → independent, stationary bits; discards ~75% of pairs (24.75% retained).
- Is this true quantum randomness? → No — Aer simulates the circuit classically; it validates the workflow and statistics, not physical entropy. QPU run is future scope.
