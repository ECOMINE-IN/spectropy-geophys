"""Magnetic / gravity processing using harmonica."""

from __future__ import annotations

from pathlib import Path


def reduce_to_pole(
    in_tif: str | Path,
    out_tif: str | Path,
    field_inclination_deg: float,
    field_declination_deg: float,
) -> Path:
    """Reduce a magnetic anomaly grid to the pole (single-step Fourier RTP)."""
    raise NotImplementedError("Implement in Week 5 using harmonica")


def vertical_derivative(in_tif: str | Path, out_tif: str | Path, order: int = 1) -> Path:
    """Compute the n-th vertical derivative of a potential-field grid."""
    raise NotImplementedError("Implement in Week 5")


def upward_continuation(in_tif: str | Path, out_tif: str | Path, height_m: float) -> Path:
    """Upward-continue a grid by `height_m`."""
    raise NotImplementedError("Implement in Week 5")
