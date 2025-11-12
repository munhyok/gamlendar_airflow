import os
from pymongo import MongoClient, AsyncMongoClient
from dotenv import load_dotenv


load_dotenv()

MONGODB_HOST = os.getenv("MONGODB_HOST")
MONGO_INITDB_ROOT_DATABASE = os.getenv("MONGO_INITDB_ROOT_DATABASE")
db_connection = MongoClient(MONGODB_HOST,)

db = db_connection[MONGO_INITDB_ROOT_DATABASE]

game_collection = db["Gamlendar_game"]
