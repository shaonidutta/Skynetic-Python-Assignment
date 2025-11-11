from typing import List, Optional, Dict, Any
from pymongo.collection import Collection
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from app.schemas.book import BookCreate, BookUpdate, BookResponse


class BookService:

    def __init__(self, collection: Collection):
        self.collection = collection

    def create_book(self, book_data: BookCreate) -> BookResponse:
        book_dict = book_data.model_dump()
        try:
            result = self.collection.insert_one(book_dict)

            book_dict["_id"] = str(result.inserted_id)

            return BookResponse(**book_dict)
        
        except DuplicateKeyError as e:
            raise ValueError(str(e))

    def get_all_books(self) -> List[BookResponse]:
        books = []
        for book in self.collection.find():
            book["_id"] = str(book["_id"])

            books.append(BookResponse(**book))
        return books

    def get_book_by_isbn(self, isbn: str) -> Optional[BookResponse]:
        book = self.collection.find_one({"isbn": isbn})
        if book:
            book["_id"] = str(book["_id"])

            return BookResponse(**book)
        return None

    def update_book(self, isbn: str, book_data: BookUpdate) -> Optional[BookResponse]:
        update_dict = book_data.model_dump(exclude_unset=True, exclude_none=True)
        if not update_dict:
            return self.get_book_by_isbn(isbn)
        try:
            result = self.collection.find_one_and_update(
                {"isbn": isbn},

                {"$set": update_dict},

                return_document=True
            )
            if result:
                result["_id"] = str(result["_id"])
                
                return BookResponse(**result)
            return None
        except DuplicateKeyError as e:
            raise ValueError(str(e))

    def delete_book(self, isbn: str) -> bool:
        result = self.collection.delete_one({"isbn": isbn})
        return result.deleted_count > 0

