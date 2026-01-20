from flask import Flask, request
from flask_migrate import Migrate

from models import db
from services.author_service import (
    create_author,
    get_author_with_books,
    delete_author
)
from services.book_service import (
    create_book,
    update_book_price
)

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)

# -------- ROUTES (VERY THIN) --------

@app.route('/authors', methods=['POST'])
def add_author():
    data = request.get_json()
    return create_author(data)

@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    return create_book(data)

@app.route('/authors/<int:id>', methods=['GET'])
def get_author(id):
    return get_author_with_books(id)

@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    data = request.get_json()
    return update_book_price(id, data)

@app.route('/authors/<int:id>', methods=['DELETE'])
def remove_author(id):
    return delete_author(id)

# ----------------------------------

if __name__ == '__main__':
    app.run(debug=True)