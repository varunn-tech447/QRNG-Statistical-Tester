"""Fill the 12-section QRNG presentation template with canonical-run content."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

SRC = "presentation/template.pptx"
OUT = "presentation/QRNG_Project_Presentation.pptx"

BODIES = {
1: [
 "Intermediate Level — Handbook Project 11",
 "Domain: Quantum Information & Cryptography",
 "Student: Varun Tej Kallaganti, B.Tech CSE (2027), ICFAI Tech Hyderabad",
 "Internship: 1M1B Quantum Computing Virtual Internship (IBM SkillsBuild & AICTE)",
],
2: [
 "Intermediate project selected from the Quantum Computing Internship Handbook.",
 "Project 11: Quantum Random Number Generator (QRNG) & Statistical Tester.",
 "Individual implementation in Python with Qiskit 2.x and Qiskit Aer.",
 "IBM SkillsBuild Guided Learning Experience (GLE) completed — certificate PLAN-3EB60CC970BA (4 Nov 2026).",
],
3: [
 "Classical pseudo-random number generators (PRNGs) are deterministic algorithms: given the seed, every output is fixed.",
 "Cryptography, simulation and sampling need bitstreams that are balanced and sequentially independent — and that claim must be tested, not assumed.",
 "Real quantum devices add a second problem: measurement (readout) imperfections can bias the measured bits.",
 "This project builds a quantum-circuit bit generator, audits its output statistically, and shows how a biased stream can be debiased.",
],
4: [
 "Build an 8-qubit Hadamard-and-measurement circuit and collect repeated shots.",
 "Generate four bitstreams: classical PRNG baseline, ideal Aer simulation, noisy Aer simulation (asymmetric readout error), and the noisy stream after Von Neumann extraction.",
 "Audit every stream with binary Shannon entropy, Pearson chi-square uniformity and the Wald–Wolfowitz runs test.",
 "Compare balance, entropy and p-values; demonstrate rejection sampling for bounded integers and hex formatting.",
],
5: [
 "Qubit and computational basis: |0⟩ and |1⟩.",
 "Superposition: H|0⟩ = (|0⟩ + |1⟩)/√2 — the Hadamard gate creates an equal superposition.",
 "Measurement and the Born rule: outcomes are sampled with probabilities given by the squared amplitudes, so H|0⟩ measures 0 or 1 with probability 1/2 each.",
 "Shots: each shot is one independent preparation-and-measurement cycle; 8192 shots x 8 qubits = 65,536 bits.",
 "Readout error: a prepared state can be reported as the other state; here P(0→1) = 1% and P(1→0) = 10%.",
 "Von Neumann extraction: map bit pairs 01→0 and 10→1, discard 00 and 11, to remove static bias.",
],
6: [
 "Python 3.10+ (developed and tested on Python 3.12).",
 "Qiskit 2.x and Qiskit Aer — circuit construction, transpilation and ideal/noisy simulation.",
 "NumPy and SciPy — statistics (chi-square, normal distribution for the runs test).",
 "Matplotlib — bit-balance chart and circuit diagram.",
 "pytest — unit tests for the extractor, entropy and audit helpers (5 tests, all passing).",
 "Local Aer simulator with seed_simulator=2026 for a reproducible submission run; real IBM QPU execution is future scope, not claimed here.",
],
7: [
 "1. Create 8 qubits and 8 classical bits; apply H to every qubit; measure all qubits.",
 "2. Run 8192 ideal Aer shots with memory=True, preserving shot order; concatenate into a 65,536-bit stream.",
 "3. Generate a seeded classical PRNG baseline of the same length (Python random, seed 2026).",
 "4. Repeat the quantum run with an asymmetric readout-error model (0→1: 1%, 1→0: 10%).",
 "5. Audit each stream: zero/one balance, Shannon entropy, chi-square p-value, runs-test p-value (alpha = 0.05).",
 "6. Apply Von Neumann extraction to the noisy stream and re-audit the extracted bits.",
 "7. Save evidence: results.json, results table, bit-balance chart, circuit diagram and circuit text.",
],
8: [
 "quantum_engine.py — circuit construction and ideal/noisy simulator execution (seeded).",
 "statistical_tests.py — Shannon entropy, Pearson chi-square and Wald–Wolfowitz runs test.",
 "post_processor.py — Von Neumann extraction and rejection sampling (no modulo bias).",
 "main.py — end-to-end pipeline that writes all evidence into results/.",
 "tests/test_qrng.py — 5 pytest unit tests (extractor mapping, entropy bounds, audit, bounded integers).",
 "Full commented source: see the public GitHub repository linked in the submission form.",
],
10: [
 "Ideal Aer stream: 50.24% zeros, entropy 0.99998, chi-square p = 0.214, runs p = 0.837 — PASS, as expected for a fair quantum measurement process.",
 "Noisy stream: 54.63% zeros with chi-square p ≈ 1.9e-124 — the asymmetric readout model (1% vs 10%) systematically flips 1s to 0s, producing a clear zero bias. The runs test still passes (p = 0.240): bias and correlation are different failure modes, and each test catches what the other misses.",
 "Von Neumann extraction: 65,536 noisy bits → 16,221 extracted bits (24.75% retained); the extracted stream passes both tests (49.66% zeros, p = 0.392 / 0.436). Debiasing works, at the cost of output rate.",
 "Classical PRNG baseline: 50.50% zeros but chi-square p = 0.011 — FAIL at alpha = 0.05. With 65,536 bits the test is sensitive enough that a half-percent deviation is statistically significant; and at alpha = 0.05 a truly uniform stream still fails about 5% of the time by chance. A single FAIL is a flag to investigate, not proof of bias — while the noisy stream's p ≈ 1e-124 is unmistakably systematic.",
 "Learning: statistical auditing is part of building a random-number generator, not an afterthought; entropy alone (0.99993 for the PRNG) would have hidden the imbalance the chi-square test caught.",
],
11: [
 "Aer is a classical simulator: its output demonstrates the quantum-circuit workflow but is not physical quantum entropy, and no QPU result is claimed.",
 "Von Neumann extraction assumes approximately independent, stationary biased bits; it discards about 75% of pairs here and does not repair correlated noise.",
 "The runs test uses a normal approximation and needs large samples with both symbols present.",
 "Statistical tests cannot prove true randomness or cryptographic security; a PASS means 'no defect detected by these tests', nothing stronger.",
 "Qiskit APIs evolve between versions; requirements.txt pins the tested range (qiskit >=2.0,<3.0).",
 "Simulator sampling varies between unseeded runs; the submission run is seeded (2026) and its numbers are used consistently across report, notebook and video.",
],
12: [
 "Demonstrated the full workflow: superposition → measurement → statistical audit → debiasing, with reproducible evidence.",
 "Showed quantitatively how asymmetric readout error biases a quantum bitstream (54.63% zeros) and how Von Neumann extraction restores balance (49.66%) at a 24.75% retention cost.",
 "Future scope: run the same circuit on a real IBM QPU and compare device noise with the model; add calibration-aware readout mitigation.",
 "Future scope: larger samples and a wider test suite (e.g. NIST SP 800-22 style tests), plus a cross-device comparison table.",
 "Thank you. Code, notebook and results: public GitHub repository linked in the submission form.",
],
}

CODE_SNIPPET = '''def build_qrng_circuit(num_qubits=8):
    """Prepare |+> on every qubit using H gates, then measure."""
    circuit = QuantumCircuit(num_qubits, num_qubits)
    circuit.h(range(num_qubits))      # equal superposition
    circuit.barrier()
    circuit.measure(range(num_qubits), range(num_qubits))
    return circuit

def von_neumann_extract(bits):
    """01->0, 10->1, discard 00/11: removes static bias."""
    out = []
    for i in range(0, len(bits) - 1, 2):
        pair = bits[i:i+2]
        if pair == "01": out.append("0")
        elif pair == "10": out.append("1")
    return "".join(out)'''

TABLE = [
 ["Bitstream", "Bits", "Zeros %", "Ones %", "Entropy", "Chi-square p", "Runs p", "Audit"],
 ["Classical PRNG", "65536", "50.50", "49.50", "0.99993", "0.01111", "0.5723", "FAIL"],
 ["Ideal Aer simulator", "65536", "50.24", "49.76", "0.99998", "0.2142", "0.8374", "PASS"],
 ["Noisy Aer simulator", "65536", "54.63", "45.37", "0.99379", "1.9e-124", "0.2404", "FAIL"],
 ["Noisy + Von Neumann", "16221", "49.66", "50.34", "0.99997", "0.3921", "0.4357", "PASS"],
]

prs = Presentation(SRC)

def set_body(slide, lines):
    body = [sh for sh in slide.shapes if sh.shape_id == 4][0]
    tf = body.text_frame
    tf.clear()
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = "• " + line
        for r in p.runs:
            r.font.size = Pt(14)
            r.font.color.rgb = RGBColor(0xF2, 0xF2, 0xF2)
    tf.word_wrap = True
    return body

for idx, lines in BODIES.items():
    set_body(prs.slides[idx - 1], lines)

# Slide 8: add code snippet box under the bullets.
s8 = prs.slides[7]
body8 = [sh for sh in s8.shapes if sh.shape_id == 4][0]
body8.height = Inches(2.6)
box = s8.shapes.add_textbox(Inches(1.05), Inches(4.15), Inches(11.4), Inches(2.75))
tf = box.text_frame
tf.word_wrap = True
for i, line in enumerate(CODE_SNIPPET.split("\n")):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.text = line if line else " "
    for r in p.runs:
        r.font.name = "Consolas"
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0xF2, 0xF2, 0xF2)

# Slide 9: results table + images.
s9 = prs.slides[8]
body9 = set_body(s9, [
 "Canonical submission run: 8 qubits x 8192 shots = 65,536 bits per quantum run (Aer seed_simulator=2026; PRNG seed 2026). Von Neumann extraction: 65,536 noisy bits → 16,221 extracted bits (24.75% retained).",
])
body9.height = Inches(0.85)
rows, cols = len(TABLE), len(TABLE[0])
gt = s9.shapes.add_table(rows, cols, Inches(1.05), Inches(2.8), Inches(11.4), Inches(1.9)).table
widths = [2.6, 0.95, 1.05, 1.05, 1.15, 1.6, 1.15, 0.85]
for j, w in enumerate(widths):
    gt.columns[j].width = Inches(w)
for i, row in enumerate(TABLE):
    for j, val in enumerate(row):
        cell = gt.cell(i, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(12)
                r.font.bold = (i == 0)
                if i == 0:
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(0x1F, 0x3B, 0x57)
s9.shapes.add_picture("results/circuit_diagram.png", Inches(1.05), Inches(4.9), height=Inches(1.95))
s9.shapes.add_picture("results/bit_balance.png", Inches(6.85), Inches(4.9), height=Inches(1.95))

prs.save(OUT)
print("saved", OUT)
