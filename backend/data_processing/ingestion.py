"""Data ingestion utilities.

Supports CSV, JSON, and generic file streams.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable, List, Dict

import pandas as pd

# CSV ingestion

def ingest_csv(file_path: str | Path, delimiter: str = ",") -> pd.DataFrame:
    return pd.read_csv(file_path, delimiter=delimiter)

# JSON ingestion

def ingest_json(file_path: str | Path) -> pd.DataFrame:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return pd.json_normalize(data)

# Generic stream ingestion (e.g., from S3)

def ingest_stream(stream, format: str = "csv") -> pd.DataFrame:
    if format == "csv":
        return pd.read_csv(stream)
    elif format == "json":
        return pd.read_json(stream)
    else:
        raise ValueError(f"Unsupported format: {format}")

# Example: convert DataFrame to list of dicts

def df_to_dicts(df: pd.DataFrame) -> List[Dict]:
    return df.to_dict(orient="records")

__all__ = [
    "ingest_csv",
    "ingest_json",
    "ingest_stream",
    "df_to_dicts",
]
