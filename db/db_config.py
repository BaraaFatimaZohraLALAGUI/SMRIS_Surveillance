"""MongoDB connection. The URI can be changed with the MONGO_URI environment variable."""

import os
from pymongo import MongoClient

# Fail after 3 s instead of the default 30 s when MongoDB is not running
client = MongoClient(os.environ.get("MONGO_URI", "mongodb://localhost:27017"), serverSelectionTimeoutMS=3000)

db = client.db_surveillance
