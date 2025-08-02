from flask import request, jsonify
from app import app, db
from models import User, ForbiddenWord
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS

CORS(app)

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data['username']
    email = data['email']
    password = data['password']

    if User.query.filter_by(username=username).first() or User.query.filter_by(email=email).first():
        return jsonify({'message': 'User already exists'}), 400

    hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
    new_user = User(username=username, email=email, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User registered successfully', 'user_id': new_user.id}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data['username']
    password = data['password']
    user = User.query.filter_by(username=username).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify({'message': 'Invalid credentials'}), 401

    return jsonify({'message': 'Login successful', 'user_id': user.id}), 200

@app.route('/dashboard', methods=['GET'])
def get_dashboard():
    user_id = request.args.get('user_id')
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': 'User not found'}), 404

    forbidden_words = ForbiddenWord.query.filter_by(user_id=user_id).all()
    words_list = [{'id': word.id, 'word': word.word} for word in forbidden_words]

    return jsonify({
        'username': user.username,
        'email': user.email,
        'forbidden_words': words_list
    })

@app.route('/add_word', methods=['POST'])
def add_word():
    data = request.get_json()
    user_id = data['user_id']
    word = data['word']

    if not User.query.get(user_id):
        return jsonify({'message': 'User not found'}), 404

    new_word = ForbiddenWord(word=word, user_id=user_id)
    db.session.add(new_word)
    db.session.commit()
    return jsonify({'id': new_word.id, 'word': new_word.word, 'message': 'Word added successfully'}), 201

@app.route('/delete_word', methods=['DELETE'])
def delete_word():
    data = request.get_json()
    word_id = data['word_id']
    word = ForbiddenWord.query.get(word_id)
    if word:
        db.session.delete(word)
        db.session.commit()
        return jsonify({'message': 'Word deleted successfully'})
    return jsonify({'message': 'Word not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/blocked_words', methods=['GET'])
def get_blocked_words():
    print("Endpoint /blocked_words accessed")
    user_id = request.args.get('user_id')
    forbidden_words = ForbiddenWord.query.filter_by(user_id=user_id).all()
    words_list = [word.word for word in forbidden_words]
    return jsonify({'blocked_words': words_list})

