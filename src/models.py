from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Integer, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship 
from typing import List

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(320), nullable=False)
    firstname: Mapped[str] = mapped_column(String(30), nullable=False)
    lastname: Mapped[str] = mapped_column(String(50), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    posts: Mapped[list["Post"]] = relationship('Post', back_populates='author', lazy=True)
    comments: Mapped[list["Comment"]] = relationship('Comment', back_populates='user', lazy=True)
    likes: Mapped[list["Like"]] = relationship('Like', back_populates='user', lazy=True)

    def serialize(self):
         
        return {
            "id": self.id,
            "username": self.username,
            "firstname": self.firstname,
            "lastname": self.lastname,
            "email": self.email
        }


class Post(db.Model):
    __tablename__ = 'post'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    content: Mapped[str] = mapped_column(String(250), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    date: Mapped[int] = mapped_column(DateTime, nullable=False)
    image: Mapped[str] = mapped_column(String(250), nullable=False)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    comments: Mapped[list["Comment"]] = relationship('Comment', back_populates='user', lazy=True)
    likes : Mapped[list["Like"]] = relationship(back_populates='post', lazy=True)

    def serialize(self):
        return {
            "id_post": self.id_post,
            "author_id": self.user_id,
            "date": self.date,
            "image": self.image,
            "title": self.title,
            "content": self.content,

        }


class Like(db.Model):
   __tablename__ = 'like'

   id_like: Mapped[int] = mapped_column(Integer, primary_key=True)
   id_post: Mapped[int] = mapped_column(ForeignKey('post.id'), nullable=False)
   user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)





class Comment(db.Model):
    __tablename__ = 'comment'
    id_comment: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[int] = mapped_column(String(650), nullable=False)
    id_post: Mapped[int] = mapped_column(ForeignKey('post.id'), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)


    def serialize(self):
      return {
        "id_comment": self.id_comment,
        "text": self.text,
        "user_id": self.user_id,
        "post_id": self.post_id,

    }



