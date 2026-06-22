# 📚 Bookstore API

A simple REST API built with FastAPI that performs CRUD operations on a bookstore.

## Features

- View all books
- View a single book
- Add books
- Update books
- Delete books
- Request validation using Pydantic
- CORS support
- Swagger UI documentation

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

## API Documentation

Open:

```
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| GET | /books | Get all books |
| GET | /books/{book_id} | Get one book |
| POST | /books | Add a book |
| PUT | /books/{book_id} | Update a book |
| DELETE | /books/{book_id} | Delete a book |

## Tech Stack

- FastAPI
- Pydantic
- Uvicorn