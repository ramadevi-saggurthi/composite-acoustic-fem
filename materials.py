"""Material data loading and validation helpers."""

from pathlib import Path
import pandas as pd


def load_material_table(path: str | Path = "data/material_properties_template.csv") -> pd.DataFrame:
    """Load the project material-property table."""
    return pd.read_csv(path)


def check_missing_elastic_properties(materials: pd.DataFrame) -> pd.DataFrame:
    """Return rows missing key isotropic elastic properties.

    Orthotropic composite models require a richer property schema; this check
    is only a first-pass completeness check, not a material-model validator.
    """
    required = ["density_kg_per_mm3", "youngs_modulus_mpa", "poissons_ratio"]
    return materials.loc[materials[required].isna().any(axis=1), ["material", *required]]
