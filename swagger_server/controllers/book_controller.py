import connexion
from swagger_server.models.create_book_request import CreateBookRequest
from swagger_server.models.create_book_response import CreateBookResponse
from swagger_server.models.delete_book_response import DeleteBookResponse

# -----------------------------
# In-memory database
# -----------------------------
books_db = [
    {
        "bookID": "1",
        "bookTitle": "Clean Code",
        "bookAuthor": "Robert C. Martin",
        "bookDescription": "Classic book on software design"
    },
    {
        "bookID": "2",
        "bookTitle": "The Pragmatic Programmer",
        "bookAuthor": "Andrew Hunt",
        "bookDescription": "Software engineering tips"
    }
]

# -----------------------------
# CREATE BOOK
# -----------------------------
def create_book(book):
    if connexion.request.is_json:
        book = CreateBookRequest.from_dict(connexion.request.get_json())

    # Vérifier si le bookID existe déjà
    for b in books_db:
        if b["bookID"] == book.bookID:
            return CreateBookResponse(status="error", message="Book already exists"), 403

    new_book = {
        "bookID": book.bookID,
        "bookTitle": book.bookTitle,
        "bookAuthor": book.bookAuthor,
        "bookDescription": book.bookDescription
    }
    books_db.append(new_book)

    return CreateBookResponse(status="success", message="Book created successfully"), 200


# -----------------------------
# LIST ALL BOOKS
# -----------------------------
def list_books():
    return [
        {
            "book_id": b["bookID"],
            "book_title": b["bookTitle"],
            "book_author": b["bookAuthor"],
            "book_description": b["bookDescription"]
        } for b in books_db
    ], 200


# -----------------------------
# GET BOOK BY ID
# -----------------------------
def get_book_by_id(bookID):
    for b in books_db:
        if b["bookID"] == bookID:
            return {
                "book_id": b["bookID"],
                "book_title": b["bookTitle"],
                "book_author": b["bookAuthor"],
                "book_description": b["bookDescription"]
            }, 200
    return {"message": "Book not found"}, 404


# -----------------------------
# UPDATE BOOK
# -----------------------------
def update_book(bookID, book):
    if connexion.request.is_json:
        book = CreateBookRequest.from_dict(connexion.request.get_json())

    for i, b in enumerate(books_db):
        if b["bookID"] == bookID:
            updated_book = {
                "bookID": bookID,
                "bookTitle": book.bookTitle,
                "bookAuthor": book.bookAuthor,
                "bookDescription": book.bookDescription
            }
            books_db[i] = updated_book
            return {
                "book_id": updated_book["bookID"],
                "book_title": updated_book["bookTitle"],
                "book_author": updated_book["bookAuthor"],
                "book_description": updated_book["bookDescription"]
            }, 200

    return {"message": "Book not found"}, 404


# -----------------------------
# DELETE BOOK
# -----------------------------
def delete_book(bookID):
    for i, b in enumerate(books_db):
        if b["bookID"] == bookID:
            del books_db[i]
            return DeleteBookResponse(status="success", message="Book deleted successfully"), 200
    return DeleteBookResponse(status="error", message="Book not found"), 404