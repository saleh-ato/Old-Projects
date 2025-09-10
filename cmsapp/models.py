from cmsapp import db,app
#from enum import unique
#from flask_sqlalchemy import SQLAlchemy
#from sqlalchemy.orm import backref
class User(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(80))
    password=db.Column(db.String(20), nullable=False)
    email=db.Column(db.String(200), unique=True , nullable=False)
class Article(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    writer=db.Column(db.String(50), nullable=False)
    title=db.Column(db.String(100), nullable=False)
    text=db.Column(db.Text, nullable=False)

    #category_id = db.Column(db.Integer , db.Foreignkey("category.id") , nullable=False)
    category_id = db.Column(db.Integer , db.ForeignKey("category.id") , nullable=False)

    category= db.relationship("Category", backref=db.backref("articles"))

class Category(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))

with app.app_context():
    db.create_all()