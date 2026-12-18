# QRNG results (canonical submission run)

Configuration: 8 qubits x 8192 shots = 65536 bits per quantum run; classical PRNG seeded 2026; Aer seed_simulator=2026.

| Bitstream | Bits | Zeros % | Ones % | Entropy | Chi-square p | Runs p | Audit (alpha=0.05) |
|---|---:|---:|---:|---:|---:|---:|---|
| Classical PRNG | 65536 | 50.50 | 49.50 | 0.99993 | 0.01111 | 0.5723 | FAIL |
| Ideal Aer simulator | 65536 | 50.24 | 49.76 | 0.99998 | 0.2142 | 0.8374 | PASS |
| Noisy Aer simulator | 65536 | 54.63 | 45.37 | 0.99379 | 1.918e-124 | 0.2404 | FAIL |
| Noisy + Von Neumann | 16221 | 49.66 | 50.34 | 0.99997 | 0.3921 | 0.4357 | PASS |

Von Neumann extraction: 65536 noisy bits -> 16221 extracted bits (24.75% retained).

Note on sampling variability: at alpha=0.05 a genuinely uniform stream fails the chi-square test about 5% of the time by chance, so a single FAIL verdict on an ideal/PRNG stream is a false alarm, not proof of bias. The noisy stream's failure is systematic (asymmetric readout error) and is confirmed by the large zero excess and extremely small p-value.
