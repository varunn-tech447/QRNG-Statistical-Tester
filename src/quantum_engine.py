"""Quantum bitstream generation with Qiskit Aer (ideal and noisy simulators)."""
from __future__ import annotations

from math import ceil
from typing import List, Tuple

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError


def build_qrng_circuit(num_qubits: int = 8) -> QuantumCircuit:
    """Prepare |+> on every qubit using H gates, then measure in the Z basis."""
    if num_qubits < 1:
        raise ValueError("num_qubits must be at least 1")
    circuit = QuantumCircuit(num_qubits, num_qubits)
    circuit.h(range(num_qubits))
    circuit.barrier()
    circuit.measure(range(num_qubits), range(num_qubits))
    return circuit


def _memory_to_bitstream(memory: List[str]) -> str:
    # get_memory preserves shot order. Spaces separate classical registers, if any.
    return "".join(item.replace(" ", "") for item in memory)


def run_ideal_qrng(num_qubits: int = 8, shots: int = 8192, seed: int = 2026) -> Tuple[str, str]:
    """Return (chronological bitstream, text circuit diagram) from ideal Aer."""
    circuit = build_qrng_circuit(num_qubits)
    backend = AerSimulator(seed_simulator=seed)
    compiled = transpile(circuit, backend)
    result = backend.run(compiled, shots=shots, memory=True).result()
    return _memory_to_bitstream(result.get_memory(compiled)), str(circuit.draw(output="text"))


def run_noisy_qrng(
    num_qubits: int = 8,
    shots: int = 8192,
    p_0_to_1: float = 0.01,
    p_1_to_0: float = 0.10,
) -> Tuple[str, str]:
    """Run with asymmetric measurement readout errors to model a biased device."""
    for value in (p_0_to_1, p_1_to_0):
        if not 0.0 <= value < 1.0:
            raise ValueError("Readout error probabilities must be in [0, 1).")
    circuit = build_qrng_circuit(num_qubits)
    noise_model = NoiseModel()
    # Rows correspond to prepared 0/1; columns correspond to measured 0/1.
    readout_error = ReadoutError([
        [1.0 - p_0_to_1, p_0_to_1],
        [p_1_to_0, 1.0 - p_1_to_0],
    ])
    noise_model.add_all_qubit_readout_error(readout_error)
    backend = AerSimulator(noise_model=noise_model, seed_simulator=2026)
    compiled = transpile(circuit, backend)
    result = backend.run(compiled, shots=shots, memory=True).result()
    return _memory_to_bitstream(result.get_memory(compiled)), str(circuit.draw(output="text"))
