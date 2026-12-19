"""Von Neumann debiasing and unbiased formatting helpers."""
from __future__ import annotations


def von_neumann_extract(bits: str) -> str:
    """Map 01->0, 10->1, discard 00 and 11 from non-overlapping pairs.

    This removes static bias only under an approximately independent, stationary
    source model. It does not repair arbitrary correlations or guarantee that a
    finite output sample passes every statistical test.
    """
    if any(bit not in "01" for bit in bits):
        raise ValueError("bits must contain only 0 and 1")
    output = []
    for i in range(0, len(bits) - 1, 2):
        pair = bits[i:i + 2]
        if pair == "01":
            output.append("0")
        elif pair == "10":
            output.append("1")
    return "".join(output)


def bounded_integer_from_bits(bits: str, lower: int, upper: int) -> int:
    """Use rejection sampling on an available bitstream; never use modulo bias."""
    if lower > upper:
        raise ValueError("lower must be <= upper")
    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("a non-empty binary string is required")
    span = upper - lower + 1
    width = max(1, (span - 1).bit_length())
    for start in range(0, len(bits) - width + 1, width):
        candidate = int(bits[start:start + width], 2)
        if candidate < span:
            return lower + candidate
    raise ValueError("Not enough usable bits; generate a longer bitstream and retry.")


def demo_hex_token(bits: str, length_bytes: int = 16) -> str:
    """Format bits as hex for demonstration only; not a production crypto key."""
    needed = length_bytes * 8
    if length_bytes < 1 or len(bits) < needed:
        raise ValueError(f"Need at least {needed} bits to make this demo token")
    return f"{int(bits[:needed], 2):0{length_bytes * 2}x}"
