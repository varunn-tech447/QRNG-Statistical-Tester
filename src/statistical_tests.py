"""Statistical audit helpers for binary sequences."""
from __future__ import annotations

import math
from collections import Counter
from typing import Dict

from scipy.stats import chisquare, norm


def shannon_entropy(bits: str) -> float:
    """Binary Shannon entropy in bits per symbol; maximum is 1.0."""
    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("bits must be a non-empty string containing only 0 and 1")
    counts = Counter(bits)
    total = len(bits)
    return -sum((count / total) * math.log2(count / total) for count in counts.values())


def runs_test_pvalue(bits: str) -> float:
    """Two-sided Wald-Wolfowitz runs-test p-value using a normal approximation."""
    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("bits must be a non-empty string containing only 0 and 1")
    n0, n1 = bits.count("0"), bits.count("1")
    if n0 == 0 or n1 == 0 or len(bits) < 2:
        return 0.0
    runs = 1 + sum(bits[i] != bits[i - 1] for i in range(1, len(bits)))
    n = n0 + n1
    mean = 1 + (2 * n0 * n1) / n
    variance = (2 * n0 * n1 * (2 * n0 * n1 - n)) / (n * n * (n - 1))
    if variance <= 0:
        return 0.0
    # Continuity correction for the discrete runs statistic.
    z = (abs(runs - mean) - 0.5) / math.sqrt(variance)
    return float(min(1.0, max(0.0, 2.0 * norm.sf(max(0.0, z)))))


def audit_bitstream(bits: str, alpha: float = 0.05) -> Dict[str, float | int | str | bool]:
    """Measure balance, entropy and sequential independence; report a simple verdict."""
    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("bits must be a non-empty string containing only 0 and 1")
    n0, n1 = bits.count("0"), bits.count("1")
    n = len(bits)
    chi_p = float(chisquare([n0, n1], f_exp=[n / 2, n / 2]).pvalue)
    runs_p = runs_test_pvalue(bits)
    entropy = shannon_entropy(bits)
    passed = chi_p > alpha and runs_p > alpha
    return {
        "total_bits": n,
        "zeros": n0,
        "ones": n1,
        "zero_percent": 100.0 * n0 / n,
        "one_percent": 100.0 * n1 / n,
        "shannon_entropy": entropy,
        "chi_square_pvalue": chi_p,
        "runs_test_pvalue": runs_p,
        "alpha": alpha,
        "audit": "PASS" if passed else "FAIL",
        "passed": passed,
    }
