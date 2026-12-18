"""Run the QRNG benchmark pipeline and save evidence under results/."""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from quantum_engine import build_qrng_circuit, run_ideal_qrng, run_noisy_qrng
from statistical_tests import audit_bitstream
from post_processor import von_neumann_extract, bounded_integer_from_bits, demo_hex_token

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)


def save_histogram(streams: dict[str, str], output_path: Path) -> None:
    labels = list(streams)
    zeros = [stream.count("0") / len(stream) * 100 for stream in streams.values()]
    ones = [stream.count("1") / len(stream) * 100 for stream in streams.values()]
    x = list(range(len(labels)))
    width = 0.36
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([i - width / 2 for i in x], zeros, width, label="0")
    ax.bar([i + width / 2 for i in x], ones, width, label="1")
    ax.set_xticks(x, labels, rotation=12)
    ax.set_ylabel("Percentage of bits")
    ax.set_ylim(0, 100)
    ax.set_title("QRNG bit balance comparison")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def main() -> None:
    num_qubits = 8
    shots = 8192
    total_bits = num_qubits * shots

    # Classical baseline (reproducible for benchmarking, not a quantum source).
    rng = random.Random(2026)
    classical_bits = "".join(str(rng.getrandbits(1)) for _ in range(total_bits))

    ideal_bits, circuit_text = run_ideal_qrng(num_qubits=num_qubits, shots=shots)
    noisy_bits, noisy_circuit_text = run_noisy_qrng(
        num_qubits=num_qubits, shots=shots, p_0_to_1=0.01, p_1_to_0=0.10
    )
    extracted_bits = von_neumann_extract(noisy_bits)

    streams = {
        "Classical PRNG": classical_bits,
        "Ideal Aer simulator": ideal_bits,
        "Noisy Aer simulator": noisy_bits,
    }
    audits = {name: audit_bitstream(bits) for name, bits in streams.items()}
    if extracted_bits:
        audits["Noisy + Von Neumann"] = audit_bitstream(extracted_bits)

    payload = {
        "project": "Quantum Random Number Generator (QRNG) & Statistical Tester",
        "level": "Intermediate - Handbook Project 11",
        "backend_note": "Aer simulation is not a physical QPU and does not provide physical quantum entropy.",
        "configuration": {"num_qubits": num_qubits, "shots": shots, "raw_bits_per_quantum_run": total_bits},
        "audits": audits,
        "post_processing": {
            "noisy_input_bits": len(noisy_bits),
            "extracted_bits": len(extracted_bits),
            "retention_percent": 100.0 * len(extracted_bits) / len(noisy_bits) if noisy_bits else 0.0,
        },
    }

    (RESULTS / "results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    (RESULTS / "ideal_circuit.txt").write_text(circuit_text, encoding="utf-8")
    (RESULTS / "noisy_circuit.txt").write_text(noisy_circuit_text, encoding="utf-8")
    save_histogram(streams, RESULTS / "bit_balance.png")

    # Circuit diagram (matplotlib drawer) for the presentation/report evidence.
    circuit = build_qrng_circuit(num_qubits)
    fig = circuit.draw(output="mpl", style="iqp")
    fig.suptitle("QRNG circuit: Hadamard on every qubit, then measurement")
    fig.savefig(RESULTS / "circuit_diagram.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # Human-readable results table (canonical numbers for PPT/report/README).
    lines = [
        "# QRNG results (canonical submission run)",
        "",
        f"Configuration: {num_qubits} qubits x {shots} shots = {total_bits} bits per quantum run; "
        "classical PRNG seeded 2026; Aer seed_simulator=2026.",
        "",
        "| Bitstream | Bits | Zeros % | Ones % | Entropy | Chi-square p | Runs p | Audit (alpha=0.05) |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for name, a in audits.items():
        lines.append(
            f"| {name} | {a['total_bits']} | {a['zero_percent']:.2f} | {a['one_percent']:.2f} | "
            f"{a['shannon_entropy']:.5f} | {a['chi_square_pvalue']:.4g} | {a['runs_test_pvalue']:.4g} | {a['audit']} |"
        )
    pp = payload["post_processing"]
    lines += [
        "",
        f"Von Neumann extraction: {pp['noisy_input_bits']} noisy bits -> {pp['extracted_bits']} extracted bits "
        f"({pp['retention_percent']:.2f}% retained).",
        "",
        "Note on sampling variability: at alpha=0.05 a genuinely uniform stream fails the chi-square "
        "test about 5% of the time by chance, so a single FAIL verdict on an ideal/PRNG stream is a "
        "false alarm, not proof of bias. The noisy stream's failure is systematic (asymmetric readout "
        "error) and is confirmed by the large zero excess and extremely small p-value.",
    ]
    (RESULTS / "results_table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Utility demonstrations use already generated bits, not a secure key service.
    try:
        payload["utility_demo"] = {
            "die_roll_1_to_6": bounded_integer_from_bits(extracted_bits, 1, 6),
            "demo_hex_token_16_bytes": demo_hex_token(extracted_bits, 16),
        }
    except ValueError as exc:
        payload["utility_demo"] = {"note": str(exc)}
    (RESULTS / "results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(json.dumps(payload, indent=2))
    print(f"\nEvidence saved to: {RESULTS}")


if __name__ == "__main__":
    try:
        main()
    except ImportError as exc:
        print("Missing dependency. Install packages with: pip install -r requirements.txt", file=sys.stderr)
        raise
