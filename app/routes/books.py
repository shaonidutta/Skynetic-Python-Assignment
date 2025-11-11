from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from pymongo.collection import Collection
from pydantic import ValidationError

from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.services.book_service import BookService
from app.db.mongodb import mongodb


router = APIRouter(prefix="/api/v1/books", tags=["books"])


def get_book_service() -> BookService:
    collection = mongodb.get_collection("books")
    return BookService(collection)


@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(
    book_data: BookCreate,
    book_service: BookService = Depends(get_book_service)
):
    try:
        return book_service.create_book(book_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
async def get_all_books(
    book_service: BookService = Depends(get_book_service)
):
    return book_service.get_all_books()


@router.get("/{isbn}", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def get_book_by_isbn(
    isbn: str,
    book_service: BookService = Depends(get_book_service)
):
    book = book_service.get_book_by_isbn(isbn)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Book with ISBN {isbn} not found")
    return book


@router.put("/{isbn}", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def update_book(
    isbn: str,
    book_data: BookUpdate,
    book_service: BookService = Depends(get_book_service)
):
    try:
        book = book_service.update_book(isbn, book_data)
        if not book:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Book with ISBN {isbn} not found")
        return book
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{isbn}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    isbn: str,
    book_service: BookService = Depends(get_book_service)
):
    deleted = book_service.delete_book(isbn)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Book with ISBN {isbn} not found")
    return None

