# Quantum Random Number Generator (QRNG) & Statistical Tester

Handbook Project 11 — 1M1B Quantum Computing Virtual Internship (IBM SkillsBuild & AICTE)

**Varun Tej Kallaganti** · B.Tech CSE (2027), ICFAI Tech Hyderabad

## What this project does

I built a small quantum random number generator using Qiskit. The circuit applies a Hadamard gate to 8 qubits and measures them, so every shot gives 8 random bits. I run 8192 shots, which gives 65,536 bits in total.

Instead of just trusting that the bits are random, I test them. I compared four bitstreams:

1. **Classical PRNG** — Python's `random` module with a fixed seed, as a baseline.
2. **Ideal simulator** — the circuit on Qiskit Aer with no noise.
3. **Noisy simulator** — the same circuit with a readout error model (0 read as 1 with 1% chance, 1 read as 0 with 10% chance), so the measurement device is biased.
4. **Noisy + Von Neumann** — the noisy bits after Von Neumann debiasing.

Each stream is checked with Shannon entropy, a chi-square test and a runs test (alpha = 0.05).

## Results

| Bitstream | Bits | Zeros % | Entropy | Chi-square p | Runs p | Result |
|---|---:|---:|---:|---:|---:|---|
| Classical PRNG | 65536 | 50.50 | 0.99993 | 0.01111 | 0.5723 | FAIL |
| Ideal Aer | 65536 | 50.24 | 0.99998 | 0.2142 | 0.8374 | PASS |
| Noisy Aer | 65536 | 54.63 | 0.99379 | 1.9e-124 | 0.2404 | FAIL |
| Noisy + Von Neumann | 16221 | 49.66 | 0.99997 | 0.3921 | 0.4357 | PASS |

![QRNG circuit](results/circuit_diagram.png)

![Bit balance](results/bit_balance.png)

### What I learnt from the results

- The ideal stream passes both tests. With a Hadamard gate, each qubit measures 0 or 1 with equal probability, so this is expected.
- The noisy stream fails badly (54.63% zeros). Because 1s flip to 0s more often than the other way, zeros pile up. The runs test still passes, which showed me that bias in frequency and correlation in sequence are two different problems.
- The classical PRNG "fails" the chi-square test at p = 0.011 even though the split looks fine (50.50/49.50). With 65,536 bits the test is very sensitive, and at alpha = 0.05 even a good stream fails about 5% of the time by chance. So one FAIL means "investigate", not "definitely biased".
- Von Neumann extraction fixed the noisy stream (49.66% zeros, PASS), but it kept only 16,221 of 65,536 bits. Debiasing works, but it costs most of the output.

## How it works

- **Circuit** (`src/circuit.py`): 8 qubits, Hadamard on each, measure all. I used `memory=True` so the order of shots is preserved, which the runs test needs.
- **Tests** (`src/stats_tests.py`): Shannon entropy checks balance, chi-square checks the 0/1 counts against 50/50, and the runs test checks whether the sequence looks independent.
- **Extractor** (`src/extractor.py`): Von Neumann extraction (01 -> 0, 10 -> 1, discard 00 and 11). It also has rejection sampling to make an unbiased number in a range, like a dice roll from 1 to 6.
- **Pipeline** (`src/main.py`): runs everything and saves the outputs to `results/`.

## How to run

You need Python 3.10 or above.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

This regenerates everything in `results/`. The run uses seed 2026, so you will get the same numbers as above.

To run the tests:

```bash
pip install pytest
python -m pytest tests/ -q
```

There is also a notebook version in `notebook/qrng_project.ipynb` with the outputs saved.

## Project structure

```
src/
  circuit.py      Circuit and simulator runs (ideal and noisy)
  stats_tests.py  Entropy, chi-square, runs test
  extractor.py    Von Neumann extraction, rejection sampling
  main.py         Runs the full pipeline and saves results
tests/
  test_qrng.py    Unit tests
notebook/         Notebook version with outputs
results/          Output files from the run (JSON, charts, circuit)
presentation/     Project presentation
docs/             Project report
```

## Limitations

- Qiskit Aer is a simulator running on a classical computer. The bits are not physical quantum randomness, and I am not claiming any real quantum hardware result.
- Passing these tests does not prove the bits are truly random or secure for cryptography. It only means these tests found no problem in this sample.
- Von Neumann extraction assumes the biased bits are independent. It also throws away about 75% of the bits.

## Future work

- Run the same circuit on a real IBM quantum computer and compare the noise.
- Try readout error mitigation instead of Von Neumann extraction and compare.
- Use more randomness tests, like the NIST SP 800-22 suite.

## Acknowledgements

Built for the 1M1B Quantum Computing Virtual Internship with IBM SkillsBuild and AICTE, following Handbook Project 11. I used the Qiskit documentation for the Aer noise model.
