"""Geometry constants for the published plate baseline."""

PLATE_LENGTH_MM = 100.0
PLATE_WIDTH_MM = 100.0
PLATE_THICKNESS_MM = 10.0
LAYER_COUNT = 4
HARMONIC_FORCE_N = 100.0


def plate_volume_mm3() -> float:
    """Return gross plate volume in mm^3."""
    return PLATE_LENGTH_MM * PLATE_WIDTH_MM * PLATE_THICKNESS_MM
