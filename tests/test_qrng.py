"""Unit tests for the QRNG post-processing and statistical helpers."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest

from post_processor import von_neumann_extract, bounded_integer_from_bits
from statistical_tests import shannon_entropy, audit_bitstream


def test_von_neumann_mapping():
    assert von_neumann_extract("0110") == "01"
    assert von_neumann_extract("0011") == ""
    assert von_neumann_extract("01011010") == "0011"


def test_von_neumann_rejects_bad_bits():
    with pytest.raises(ValueError):
        von_neumann_extract("012")


def test_entropy_bounds():
    assert shannon_entropy("01" * 500) == pytest.approx(1.0)
    assert shannon_entropy("0" * 100) == pytest.approx(0.0)
    with pytest.raises(ValueError):
        shannon_entropy("")


def test_audit_balanced_stream():
    bits = "01" * 5000
    result = audit_bitstream(bits)
    assert result["total_bits"] == 10000
    assert result["zero_percent"] == pytest.approx(50.0)


def test_bounded_integer_range():
    bits = "0110110010101111000011110101" * 4
    for _ in range(5):
        value = bounded_integer_from_bits(bits, 1, 6)
        assert 1 <= value <= 6
