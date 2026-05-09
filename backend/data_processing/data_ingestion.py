# backend/data_processing/data_ingestion.py
import csv
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import UpdateOne
import asyncio

MONGO_URL = "mongodb://localhost:27017"
DB_NAME = "research_db"
COLLECTION = "experiment_results"

client = AsyncIOMotorClient(MONGO_URL)
collection = client[DB_NAME][COLLECTION]

async def ingest_csv_to_mongo(csv_path: str, experiment_id: int):
    """Read a CSV file and bulk insert rows into MongoDB under the given experiment_id."""
    operations = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Attach experiment_id to each record
            row["experiment_id"] = experiment_id
            operations.append(UpdateOne({"row_id": row["row_id"]}, {"$set": row}, upsert=True))
    if operations:
        await collection.bulk_write(operations)
        print(f"Ingested {len(operations)} rows into {COLLECTION}")
    else:
        print("No rows to ingest")

# Demo usage
if __name__ == "__main__":
    asyncio.run(ingest_csv_to_mongo("/tmp/sample.csv", experiment_id=1))
