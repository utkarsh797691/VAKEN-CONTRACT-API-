from pymongo import MongoClient
from .config import MONGODB_URI

client = MongoClient(MONGODB_URI)

db = client["vaken_contract"]

# Collections
contracts_collection = db["contracts"]
analyses_collection = db["analyses"]


def init_db():
    client.admin.command("ping")

    contracts_collection.create_index(
        "contract_id", unique=True
    )

    analyses_collection.create_index("analysis_id")

    print("MongoDB connected successfully")