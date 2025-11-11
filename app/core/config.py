from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    app_name: str = Field(default="Book Inventory API")
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)
    mongodb_uri: str = Field(default="mongodb://localhost:27017")
    mongo_db_name: str = Field(default="book_inventory_db")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

settings = Settings()