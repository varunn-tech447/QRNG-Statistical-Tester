# Project Report

## Title
Quantum Random Number Generator (QRNG) & Statistical Tester

**Student:** Varun Tej Kallaganti — B.Tech Computer Science & Engineering (2027), ICFAI Tech Hyderabad
**Internship:** 1M1B Quantum Computing Virtual Internship (IBM SkillsBuild & AICTE)
**Date:** 18 December 2026

## Project level
Intermediate — Handbook Project 11

## Abstract
This project studies quantum-circuit-based random bit generation using Hadamard gates and measurement. It compares a classical pseudo-random baseline with ideal and noisy Qiskit Aer simulation outputs (8 qubits × 8192 shots = 65,536 bits per quantum run). Three statistical measures — binary Shannon entropy, Pearson chi-square uniformity and the Wald–Wolfowitz runs test — are used to audit the generated sequences. An asymmetric readout-error model demonstrates measurement bias, while a Von Neumann extractor is applied to reduce static bias. The implementation also demonstrates rejection sampling for bounded integers and hexadecimal formatting. All numbers below come from one seeded submission run (Aer `seed_simulator=2026`), reproduced exactly by the included code and notebook.

## 1. Problem statement
Classical PRNGs are deterministic algorithms: given the seed, every output is fixed. Applications in cryptography, simulation and sampling need bitstreams that are balanced and sequentially independent, and that claim must be evaluated rather than assumed. Quantum measurement offers a physical source of randomness, but real devices introduce measurement imperfections that can bias the output. This project explores how quantum measurement probabilities can be used to generate bit samples, how measurement imperfections affect sample quality, and how statistical auditing plus debiasing can detect and correct the damage.

## 2. Objectives
1. Construct an 8-qubit Hadamard-and-measurement circuit.
2. Generate an ideal simulator bitstream (65,536 bits) and a classical PRNG baseline of the same length.
3. Simulate asymmetric readout errors (P(0→1) = 1%, P(1→0) = 10%) and observe the resulting bias.
4. Evaluate every bitstream using entropy, chi-square and runs tests at α = 0.05.
5. Apply Von Neumann extraction to the noisy stream and compare pre-/post-extraction metrics.
6. Demonstrate bounded integer generation using rejection sampling.

## 3. Concepts used
- **Qubit and computational basis:** two-level quantum system with basis states |0⟩ and |1⟩.
- **Superposition:** the Hadamard gate maps H|0⟩ = (|0⟩ + |1⟩)/√2, an equal superposition.
- **Born rule and measurement:** measuring H|0⟩ in the Z basis yields 0 or 1 with probability ½ each; each shot is one independent preparation-and-measurement cycle.
- **Readout error:** a prepared state can be reported as the other state; an asymmetric error matrix biases the measured distribution.
- **Shannon entropy:** H(X) = −Σ p(x) log₂ p(x); maximum 1.0 bit per symbol for a balanced binary source. It measures balance only.
- **Chi-square uniformity test:** compares observed zero/one counts with the 50/50 expectation.
- **Wald–Wolfowitz runs test:** checks whether the number of runs (maximal blocks of equal bits) matches sequential independence.
- **Von Neumann extraction:** map non-overlapping pairs 01→0 and 10→1, discard 00 and 11; removes static bias for independent, stationary sources.
- **Rejection sampling:** draw fixed-width candidates and reject out-of-range values, avoiding modulo bias.

## 4. Tools and technologies
Python 3.10+ (tested on 3.12), Qiskit 2.x (2.6.3), Qiskit Aer, NumPy, SciPy and Matplotlib; pytest for unit tests. The local Aer simulator is used with `seed_simulator=2026` so the submission run is exactly reproducible. Real QPU execution is future scope and is not claimed in this report.

## 5. Methodology
1. Prepare 8 qubits in |0⟩.
2. Apply H to each qubit to create equal superposition.
3. Measure every qubit in the Z/computational basis.
4. Run 8192 shots on ideal Aer with `memory=True`; concatenate per-shot outcomes in chronological order into a 65,536-bit stream.
5. Generate a seeded Python PRNG comparison stream (`random.Random(2026)`) of the same length.
6. Run a second 8192-shot simulation with asymmetric readout error (0→1: 1%, 1→0: 10%).
7. Calculate entropy, chi-square p-value and runs-test p-value for each sequence; verdict PASS only if both p-values exceed α = 0.05.
8. Apply Von Neumann extraction to non-overlapping pairs of the noisy stream.
9. Re-audit the extracted sequence and save all evidence (JSON, table, chart, circuit diagram) under `results/`.

## 6. Implementation
The implementation is divided into `quantum_engine.py` (circuit construction and seeded ideal/noisy execution), `statistical_tests.py` (entropy, chi-square, runs test and audit verdict), `post_processor.py` (Von Neumann extraction, rejection sampling, hex formatting) and `main.py` (end-to-end pipeline writing evidence to `results/`). Five pytest unit tests cover the extractor mapping, entropy bounds, audit behaviour and bounded-integer generation; all pass. An executed notebook (`notebook/QRNG_Project_11_Submission.ipynb`) mirrors the pipeline and reproduces the same numbers.

## 7. Results and outputs

Canonical submission run (8 qubits × 8192 shots; Aer seed 2026; PRNG seed 2026):

| Bitstream | Bits | Zeros | Ones | Zeros % | Entropy | Chi-square p | Runs p | Audit |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Classical PRNG | 65536 | 33093 | 32443 | 50.50 | 0.99993 | 0.01111 | 0.5723 | FAIL |
| Ideal Aer simulator | 65536 | 32927 | 32609 | 50.24 | 0.99998 | 0.2142 | 0.8374 | PASS |
| Noisy Aer simulator | 65536 | 35805 | 29731 | 54.63 | 0.99379 | 1.9e-124 | 0.2404 | FAIL |
| Noisy + Von Neumann | 16221 | 8056 | 8165 | 49.66 | 0.99997 | 0.3921 | 0.4357 | PASS |

The ideal simulator stream is balanced within sampling noise (50.24% zeros) and passes both tests comfortably, as expected for a fair Hadamard-measurement process.

The noisy stream shows a clear zero bias (54.63% zeros, entropy down to 0.99379) with a chi-square p-value of about 1.9e-124 — far too extreme to be chance. This is the designed effect of asymmetric readout error: prepared 1s are misreported as 0s ten times more often than the reverse. Its runs test still passes (p = 0.240), showing that frequency bias and sequential correlation are distinct failure modes and both tests are needed.

Von Neumann extraction reduced the 65,536 noisy bits to 16,221 extracted bits (24.75% retained). The extracted stream is balanced (49.66% zeros, entropy 0.99997) and passes both tests, demonstrating effective static debiasing at the cost of output rate.

The classical PRNG baseline is near-perfectly balanced in practical terms (50.50% zeros, entropy 0.99993) yet its chi-square p-value is 0.011, below the 0.05 threshold. With 65,536 bits the test is sensitive enough to flag a half-percent deviation, and at α = 0.05 a genuinely uniform stream fails about 5% of the time by chance. A single FAIL is therefore a prompt to investigate, not proof of bias — in sharp contrast to the noisy stream, whose p-value is some 120 orders of magnitude smaller. Earlier exploratory runs at 4096 shots gave slightly different values (one ideal sample returned p = 0.0125); this sampling variability is expected, no run was cherry-picked, and the seeded run above is the single submission run used consistently across the report, presentation, notebook and video.

Utility demonstration from the extracted bits (illustrative only, not a production key): rejection sampling produced a die roll of 5 (range 1–6), and the first 128 extracted bits format as the hex token `9f873edc48d430024ed14fdfc45acc36`.

## 8. Observations and learnings
- The ideal simulator sample is approximately balanced and passes both statistical checks, confirming the circuit behaves as the Born rule predicts.
- The asymmetric readout model introduces a strong, systematic zero bias that entropy alone understates (0.99379 still looks "high") but the chi-square test exposes decisively.
- The runs test passing on the biased stream taught a key lesson: balance tests and independence tests catch different defects; a credible audit needs both.
- Von Neumann extraction restores balance but discards about 75% of pairs — debiasing trades throughput for quality, and it only works under independence and stationarity assumptions.
- Statistical test success does not establish true randomness or cryptographic security; it only shows no defect was detected by these tests on this sample.
- Seeding the simulator (`seed_simulator=2026`) made the whole experiment exactly reproducible, which is what allows the report, notebook and presentation to quote one consistent set of numbers.

## 9. Challenges and limitations
- Qiskit API versions and backend interfaces change between releases; the included `requirements.txt` pins the tested range (qiskit >=2.0,<3.0).
- Aer simulator output is classical simulation of the quantum workflow, not physical quantum entropy; no QPU result is claimed.
- The runs test uses a normal approximation with continuity correction and is most meaningful for large samples with both symbols present.
- Von Neumann extraction assumes independent, stationary biased bits, reduces output rate, and cannot repair correlated noise.
- Statistical tests cannot prove unpredictability or security; PASS means only that these tests detected no defect.
- Unseeded simulator sampling varies between runs; the submission run is seeded and documented so results can be verified.

## 10. Conclusion and future scope
The project demonstrates the complete quantum-circuit workflow from superposition to measurement, together with a practical pipeline for auditing and post-processing bitstreams. It shows quantitatively how asymmetric readout error biases a quantum bitstream (54.63% zeros, p ≈ 1.9e-124) and how Von Neumann extraction restores balance (49.66% zeros) at a 24.75% retention cost. Future work: run the identical circuit on a real IBM QPU and compare device noise with the model; add calibration-aware readout mitigation; use larger samples and a wider test suite (e.g. NIST SP 800-22 style tests); and produce a cross-device comparison across simulators and QPUs.

## 11. References and acknowledgement
- 1M1B Quantum Computing Virtual Internship — Project Handbook, Project 11 (QRNG & Statistical Tester), and the official submission guidelines (Dec 2026).
- IBM SkillsBuild Guided Learning Experience PLAN-3EB60CC970BA (completed 4 Nov 2026).
- Qiskit and Qiskit Aer documentation and tutorials (circuit construction, Aer noise models, readout error).
- J. von Neumann, "Various techniques used in connection with random digits" (1951) — debiasing extractor.
- Wald & Wolfowitz runs test; Pearson chi-square test — standard statistical references as implemented in SciPy.

Acknowledgement: thanks to Team 1M1B and IBM SkillsBuild for the internship programme and project handbook. AI assistance was used for learning, debugging and document preparation; all code was executed, tested and verified by the author, and every result quoted here is reproducible from the submitted repository.
