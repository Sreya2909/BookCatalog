from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory book store (list of dicts)
books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "price": 10.99},
    {"id": 2, "title": "1984", "author": "George Orwell", "price": 8.99},
    {"id": 3, "title": "Clean Code", "author": "Robert C. Martin", "price": 29.99},
]

# GET /books/ -> list
@app.route('/books/', methods=['GET'])
def get_books():
    return jsonify(books), 200

# GET /books/<id>/ -> details
@app.route('/books/<int:book_id>/', methods=['GET'])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book), 200

# POST /books/ -> add new
@app.route('/books/', methods=['POST'])
def add_book():
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    data = request.get_json()
    title = data.get("title")
    author = data.get("author")
    price = data.get("price")
    if not title or not author or price is None:
        return jsonify({"error": "Missing fields: title, author, price required"}), 400
    try:
        price = float(price)
    except (ValueError, TypeError):
        return jsonify({"error": "Price must be a number"}), 400

    new_id = max((b["id"] for b in books), default=0) + 1
    new_book = {"id": new_id, "title": title, "author": author, "price": price}
    books.append(new_book)
    return jsonify(new_book), 201

if __name__ == "__main__":
    # Keeps it bound to localhost:5000 (same host as Django will call)
    app.run(host="127.0.0.1", port=5000, debug=True)
