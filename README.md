# Quantum Random Number Generator (QRNG) & Statistical Tester

**Handbook Project 11 (Intermediate) — 1M1B Quantum Computing Virtual Internship (IBM SkillsBuild & AICTE)**

**Author:** Varun Tej Kallaganti — B.Tech Computer Science & Engineering (2027), ICFAI Tech Hyderabad
**Domain:** Quantum Information & Cryptography

## Overview

This project generates random bitstreams with a quantum circuit — a Hadamard gate on every qubit followed by measurement — and then *audits* those bitstreams statistically instead of assuming they are random. Four streams are compared:

1. **Classical PRNG** — seeded Python `random` baseline (deterministic; included for comparison).
2. **Ideal Aer simulator** — 8 qubits × 8192 shots on Qiskit Aer, giving 65,536 bits.
3. **Noisy Aer simulator** — the same circuit with an asymmetric readout-error model (prepared 0 reported as 1 with probability 1%; prepared 1 reported as 0 with probability 10%), modelling a biased measurement device.
4. **Noisy + Von Neumann** — the noisy stream after Von Neumann debiasing extraction.

Every stream is scored with binary Shannon entropy, a Pearson chi-square uniformity test and a Wald–Wolfowitz runs test (α = 0.05). The pipeline also demonstrates rejection sampling for unbiased bounded integers and hexadecimal formatting.

## Results (canonical submission run)

Configuration: 8 qubits × 8192 shots = 65,536 bits per quantum run; Aer `seed_simulator=2026`; PRNG seed 2026. Full evidence in [`results/`](results/) and [`CANONICAL_NUMBERS.md`](CANONICAL_NUMBERS.md).

| Bitstream | Bits | Zeros % | Ones % | Entropy | Chi-square p | Runs p | Audit (α=0.05) |
|---|---:|---:|---:|---:|---:|---:|---|
| Classical PRNG | 65536 | 50.50 | 49.50 | 0.99993 | 0.01111 | 0.5723 | FAIL |
| Ideal Aer simulator | 65536 | 50.24 | 49.76 | 0.99998 | 0.2142 | 0.8374 | PASS |
| Noisy Aer simulator | 65536 | 54.63 | 45.37 | 0.99379 | 1.9e-124 | 0.2404 | FAIL |
| Noisy + Von Neumann | 16221 | 49.66 | 50.34 | 0.99997 | 0.3921 | 0.4357 | PASS |

Von Neumann extraction retained 16,221 of 65,536 noisy bits (24.75%) and restored balance.

![QRNG circuit](results/circuit_diagram.png)

![Bit balance comparison](results/bit_balance.png)

### How to read these results

- The **ideal** stream passes both tests, as expected for fair Hadamard measurement (Born rule: H|0⟩ measures 0 or 1 with probability ½ each).
- The **noisy** stream fails chi-square overwhelmingly (p ≈ 1.9e-124): asymmetric readout error systematically flips 1s to 0s, producing 54.63% zeros. Its runs test still passes (p = 0.240) — frequency bias and sequential correlation are different failure modes, which is why both tests are needed.
- The **classical PRNG** "fails" chi-square at p = 0.011 despite a near-perfect 50.50/49.50 split: with 65,536 bits the test detects even a half-percent deviation, and at α = 0.05 a truly uniform stream fails about 5% of the time by chance. One FAIL is a prompt to investigate, not proof of bias.
- **Von Neumann extraction** (01→0, 10→1, discard 00/11) removes the static bias and the extracted stream passes both tests — at the cost of discarding ~75% of the input.

## Methods

- **Circuit:** `QuantumCircuit(8, 8)`, Hadamard on all qubits, barrier, measure all qubits into classical bits. Shots are collected with `memory=True` so shot order is preserved in the bitstream.
- **Shannon entropy** (bits per symbol, max 1.0) measures symbol balance only.
- **Chi-square uniformity test** compares zero/one counts against the 50/50 expectation.
- **Runs test** (Wald–Wolfowitz, normal approximation with continuity correction) checks sequential independence.
- **Von Neumann extractor** removes static bias under an independent, stationary source model.
- **Rejection sampling** maps bits to a bounded integer (e.g. a die roll 1–6) without modulo bias.

## How to run

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

This regenerates `results/results.json`, `results/results_table.md`, `results/bit_balance.png`, `results/circuit_diagram.png` and the circuit text files. Because the run is seeded, the numbers reproduce exactly.

Run the tests:

```bash
pip install pytest
python -m pytest tests/ -q
```

An executed notebook version is in [`notebook/QRNG_Project_11_Submission.ipynb`](notebook/QRNG_Project_11_Submission.ipynb) (also runs in Google Colab).

## Project structure

```
src/
  quantum_engine.py     Circuit construction; ideal & noisy Aer execution (seeded)
  statistical_tests.py  Shannon entropy, chi-square, runs test, audit verdict
  post_processor.py     Von Neumann extraction; rejection sampling; hex demo
  main.py               End-to-end pipeline; writes all evidence to results/
tests/
  test_qrng.py          5 pytest unit tests
notebook/
  QRNG_Project_11_Submission.ipynb   Executed notebook (outputs embedded)
results/                Canonical run evidence (JSON, table, chart, circuit)
presentation/           12-section presentation (PPTX + PDF) and video script
docs/                   Project report (Markdown + PDF)
CANONICAL_NUMBERS.md    Single source of truth for all quoted numbers
SUBMISSION_CHECKLIST.md Internship submission checklist
```

## Limitations

- Qiskit Aer is a **classical simulator**: this project demonstrates the quantum-circuit workflow and statistical auditing, but the bits are not physical quantum entropy and no QPU result is claimed.
- Statistical tests cannot prove true randomness or cryptographic security; a PASS means no defect was detected by these tests on this sample.
- Von Neumann extraction assumes approximately independent, stationary biased bits and reduces the output rate (~24.75% retained here).
- The runs test uses a normal approximation, appropriate for large samples with both symbols present.

## Future scope

- Run the identical circuit on a real IBM QPU and compare measured device noise against the readout model.
- Add calibration-aware readout mitigation and compare it with Von Neumann extraction.
- Larger samples and a wider randomness test suite (e.g. NIST SP 800-22 style tests).
- Cross-device comparison table (simulator vs multiple QPUs).

## Acknowledgements

Built for the 1M1B Quantum Computing Virtual Internship with IBM SkillsBuild & AICTE, following Handbook Project 11 and the official submission guidelines. Qiskit documentation and tutorials were used for the Aer noise-model APIs.
