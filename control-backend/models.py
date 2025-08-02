from app import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    forbidden_words = db.relationship('ForbiddenWord', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'
        
class ForbiddenWord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    word = db.Column(db.String(64), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'<ForbiddenWord {self.word}>'
