from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "todos"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column("title", db.String(255), nullable=False)
    def to_dict(self):
        return {"title": self.title, "id": self.id}
