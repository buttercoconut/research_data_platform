# backend/data_processing/data_analysis.py
import statistics
from typing import List, Dict

# Simple statistical analysis on a list of numeric values

def compute_statistics(values: List[float]) -> Dict[str, float]:
    """Return mean, median, std deviation, min, max for a list of numbers."""
    if not values:
        return {"mean": 0, "median": 0, "std": 0, "min": 0, "max": 0}
    return {
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "std": statistics.stdev(values) if len(values) > 1 else 0,
        "min": min(values),
        "max": max(values),
    }

# Example: analyze a column from a dataset
async def analyze_column(csv_path: str, column_name: str) -> Dict[str, float]:
    import csv
    values = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                val = float(row[column_name])
                values.append(val)
            except (ValueError, KeyError):
                continue
    return compute_statistics(values)

# Demo usage
if __name__ == "__main__":
    import asyncio
    stats = asyncio.run(analyze_column("/tmp/sample.csv", "measurement"))
    print(stats)
