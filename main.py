from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library API")

# --- Модель книги ---
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# --- Временная база данных (список) ---
books = [
    Book(id=1, title="1984", author="George Orwell", year=1949),
    Book(id=2, title="Brave New World", author="Aldous Huxley", year=1932),
]

# --- Получить все книги ---
@app.get("/books")
def get_books():
    return books

# --- Получить книгу по ID ---
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")

# --- Добавить новую книгу ---
@app.post("/books")
def add_book(book: Book):
    for b in books:
        if b.id == book.id:
            raise HTTPException(status_code=400, detail="ID уже существует")
    books.append(book)
    return book

# --- Обновить книгу ---
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for i, book in enumerate(books):
        if book.id == book_id:
            books[i] = updated_book
            return updated_book
    raise HTTPException(status_code=404, detail="Книга не найдена")

# --- Удалить книгу ---
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book.id == book_id:
            del books[i]
            return {"message": "Книга удалена"}
    raise HTTPException(status_code=404, detail="Книга не найдена")
