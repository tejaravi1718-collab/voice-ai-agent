import os
import psycopg
from pymongo import MongoClient

URL = os.getenv("DATABASE_URL", "postgresql://agent:agent@localhost:5433/repairs")
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")

def connect():
    return psycopg.connect(URL, autocommit=True)

def mongo():
    return MongoClient(MONGO_URL).repairs