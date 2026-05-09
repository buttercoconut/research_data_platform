# data_ingestion.py
import json
from pymongo import MongoClient
from .config import settings

client = MongoClient(settings.MONGODB_URL)
mongo_db = client["research_data"]

# Example ingestion function

def ingest_experiment_results(experiment_id: int, results: dict):
    collection = mongo_db["experiment_results"]
    document = {
        "experiment_id": experiment_id,
        "results": results,
    }
    collection.insert_one(document)

# Example usage
if __name__ == "__main__":
    sample_results = {"geneA": 12.5, "geneB": 7.8}
    ingest_experiment_results(1, sample_results)
