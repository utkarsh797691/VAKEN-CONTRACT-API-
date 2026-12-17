from pymongo import MongoClient
from .config import MONGODB_URI

client = MongoClient(MONGODB_URI)
db = client["mydb"]  # Get the default database specified in the URI

#Collections
contracts_collection = db["contracts"]
analyses_collection = db["analyses"]

def init_db():
    # Create indexes for the collections if they don't exist
    contracts_collection.create_index("contract_id", unique=True)
    analyses_collection.create_index("analysis_id")