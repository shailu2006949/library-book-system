from fastapi import FastAPI, HTTPException
from schemas import Book

app = FastAPI()

books = []

# Home API
@app.get("/")
def home():
    return {"message": "Library API Running"}

# GET all books
@app.get("/books")
def get_books():
    return books

# POST add book
@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return {"message": "Book added"}

# GET single book
@app.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id >= len(books):
        raise HTTPException(status_code=404, detail="Book not found")
    return books[book_id]

# PUT update book
@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    if book_id >= len(books):
        raise HTTPException(status_code=404, detail="Book not found")
    books[book_id] = book
    return {"message": "Book updated"}

# DELETE book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id >= len(books):
        raise HTTPException(status_code=404, detail="Book not found")
    books.pop(book_id)
    return {"message": "Book deleted"}
@app.get("/search")
def search_book(name: str):
    return [b for b in books if name.lower() in b.title.lower()]
@app.get("/sort")
def sort_books():
    return sorted(books, key=lambda x: x.price)
@app.get("/paginate")
def paginate(skip: int = 0, limit: int = 2):
    return books[skip: skip + limit]