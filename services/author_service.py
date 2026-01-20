from flask import jsonify
from models import db, Author

def create_author(data):
    name = data.get('name')
    bio = data.get('bio')

    if not name:
        return jsonify({"error": "name is required"}), 400

    existing = Author.query.filter_by(name=name).first()
    if existing:
        return jsonify({"error": "Author already exists"}), 400

    author = Author(name=name, bio=bio)
    db.session.add(author)
    db.session.commit()

    return jsonify({
        "id": author.id,
        "name": author.name,
        "bio": author.bio
    }), 201


def get_author_with_books(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"error": "Author not found"}), 404

    return jsonify({
        "id": author.id,
        "name": author.name,
        "bio": author.bio,
        "books": [
            {
                "id": book.id,
                "title": book.title,
                "price": book.price
            }
            for book in author.books
        ]
    }), 200


def delete_author(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"error": "Author not found"}), 404

    db.session.delete(author)
    db.session.commit()

    return jsonify({"message": "Author and books deleted"}), 200