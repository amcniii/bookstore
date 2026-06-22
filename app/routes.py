from fastapi import APIRouter, HTTPException, status

from app.models import Book
from app.database import books
from app.utils import is_valid_book_id

router = APIRouter()


@router.get("/books")
def get_books():
    return books


@router.get("/books/{book_id}")
def get_book(book_id: int):

    if not is_valid_book_id(book_id, books):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return books[book_id]


@router.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book):

    books.append(book)

    return {
        "message": "Book added successfully",
        "book": book
    }


@router.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):

    if not is_valid_book_id(book_id, books):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    books[book_id] = updated_book

    return {
        "message": "Book updated successfully",
        "book": updated_book
    }


@router.delete("/books/{book_id}")
def delete_book(book_id: int):

    if not is_valid_book_id(book_id, books):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    deleted_book = books.pop(book_id)

    return {
        "message": "Book deleted successfully",
        "book": deleted_book
    }