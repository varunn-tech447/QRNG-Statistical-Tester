# Canonical submission run — QRNG & Statistical Tester

Single source of truth for every number quoted in the presentation, report, README, notebook and video.

- **Run date:** 18 December 2026
- **Configuration:** 8 qubits × 8192 shots = 65,536 bits per quantum run
- **Reproducibility:** Aer `seed_simulator=2026`; classical PRNG `random.Random(2026)`; readout error P(0→1) = 1%, P(1→0) = 10%; significance level α = 0.05
- **Environment:** Python 3.12, Qiskit 2.6.3, Qiskit Aer (local simulator — not a physical QPU)
- **Evidence:** `results/results.json`, `results/results_table.md`, `results/bit_balance.png`, `results/circuit_diagram.png`, `results/ideal_circuit.txt`, `results/noisy_circuit.txt`

## Results

| Bitstream | Bits | Zeros | Ones | Zeros % | Ones % | Entropy | Chi-square p | Runs p | Audit (α=0.05) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Classical PRNG | 65536 | 33093 | 32443 | 50.50 | 49.50 | 0.99993 | 0.01111 | 0.5723 | FAIL |
| Ideal Aer simulator | 65536 | 32927 | 32609 | 50.24 | 49.76 | 0.99998 | 0.2142 | 0.8374 | PASS |
| Noisy Aer simulator | 65536 | 35805 | 29731 | 54.63 | 45.37 | 0.99379 | 1.918e-124 | 0.2404 | FAIL |
| Noisy + Von Neumann | 16221 | 8056 | 8165 | 49.66 | 50.34 | 0.99997 | 0.3921 | 0.4357 | PASS |

Von Neumann extraction: 65,536 noisy bits → 16,221 extracted bits (**24.75% retained**).

Utility demo (from extracted bits, demonstration only — not a production key): die roll = 5; 16-byte demo hex token = `9f873edc48d430024ed14fdfc45acc36` (also in `results/results.json` under `utility_demo`).

## Honest interpretation (use this wording everywhere)

- **Ideal Aer PASS** is the expected behaviour of a fair Hadamard-measurement process: balance within sampling noise, both p-values comfortably above 0.05.
- **Noisy FAIL is systematic, not chance:** a 4.63-percentage-point zero excess with chi-square p ≈ 1.9e-124 cannot arise from a uniform source. It is the designed effect of asymmetric readout error (a prepared 1 is misreported as 0 ten times more often than the reverse). The runs test still passes (p = 0.240) because readout bias changes symbol frequencies without creating sequential correlation — the two tests detect different failure modes.
- **Classical PRNG FAIL needs care:** 50.50% zeros is a tiny practical deviation, but with 65,536 bits the chi-square test is sensitive enough to call it significant (p = 0.011). Separately, at α = 0.05 a genuinely uniform stream fails about 5% of the time by chance (false alarm). Either way, one FAIL verdict is a prompt to investigate, not proof of bias — unlike the noisy stream, whose p-value is 120 orders of magnitude smaller.
- **Sampling variability is real:** earlier exploratory runs at 4096 shots produced slightly different values (one ideal-simulator sample gave chi-square p = 0.0125). No run was cherry-picked: this seeded 8192-shot run is the single submission run, and the notebook reproduces it exactly.
- **A PASS is not proof of randomness or security.** These tests only show that no defect was detected by entropy, chi-square uniformity and runs independence on this sample. Aer output is classical simulation of the quantum workflow, not physical quantum entropy.
