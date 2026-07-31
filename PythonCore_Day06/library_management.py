from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

app = FastAPI()

book = {
    "title": "Dế Mèn Phiêu Lưu Ký",
    "author": "Tô Hoài",
    "price": 45000,
    "pages": 200
}

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int
    title: str
    author: str
    price: float
    pages: int

books_db = []

book_id_counter = 1

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    global book_id_counter

    new_book = {
        "id": book_id_counter,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "pages": book.pages
    }

    books_db.append(new_book)

    book_id_counter += 1

    return new_book

@app.get("/books/{book_id}", response_model=BookResponse)
def get_book_by_id(book_id: int):
    for book in books_db:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=404, detail="Không tìm thấy id sách")