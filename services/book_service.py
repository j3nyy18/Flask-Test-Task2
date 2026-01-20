from flask import jsonify
from models import db, Book, Author

def create_book(data):
    title = data.get('title')
    price = data.get('price')
    author_id = data.get('author_id')

    if not author_id:
        return jsonify({"error": "author_id is required"}), 400

    author = Author.query.get(author_id)
    if not author:
        return jsonify({"error": "Author not found"}), 404

    if not title or price is None:
        return jsonify({"error": "title and price are required"}), 400

    book = Book(
        title=title,
        price=price,
        author_id=author_id
    )

    db.session.add(book)
    db.session.commit()

    return jsonify({
        "id": book.id,
        "title": book.title,
        "price": book.price,
        "author_id": book.author_id
    }), 201


def update_book_price(book_id, data):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    price = data.get('price')
    if price is None:
        return jsonify({"error": "price is required"}), 400

    book.price = price
    db.session.commit()

    return jsonify({
        "id": book.id,
        "title": book.title,
        "price": book.price
    }), 200