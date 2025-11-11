from typing import Optional
from pymongo  import MongoClient, ASCENDING
from pymongo.database import Database
from pymongo.errors import ConnectionFailure, OperationFailure
from app.core.config import settings

class MongoDB:
    def __init__(self):
        self.client : Optional[MongoClient] = None
        self.db : Optional[Database] = None

    def connect(self) -> None:
        try:
            self.client = MongoClient(settings.mongodb_uri)
            self.db = self.client[settings.mongo_db_name]
            self._initialize_collections()
        except ConnectionFailure as e:
            raise ConnectionFailure(f"Failed to connect to MongoDB: {e}")

    def _initialize_collections(self) -> None:
        try:
            if self.db is None:
                raise ConnectionError("Database not connected")
            books_collection = self.db.books
            books_collection.create_index([("title", ASCENDING)], unique=True)
            books_collection.create_index([("isbn", ASCENDING)], unique=True)
        except OperationFailure as e:
            raise OperationFailure(f"Failed to initialize collections: {e}")

    def disconnect(self):
        if self.client:
            self.client.close()

    def get_collection(self, collection_name: str):
        if self.db is None:
            raise ConnectionError("Database not connected")
        return self.db[collection_name]

mongodb = MongoDB()
    