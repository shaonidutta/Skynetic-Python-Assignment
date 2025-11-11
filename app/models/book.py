from typing import Optional

class Book:
    def __init__(self, title: str, author: str, isbn: str, quantity: int, _id: Optional[str] = None):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.quantity = quantity
        self._id = _id

