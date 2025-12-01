from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship 
from typing import List

db = SQLAlchemy()


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    firstname: Mapped[str] = mapped_column(String(30), nullable=False)
    lastname: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[str] = mapped_column(String(320), nullable=False)
    likes : Mapped[List["Likes"]] = relationship(back_populates='user')

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "firstname": self.firstname,
            "lastname": self.lastname,
            "email": self.email
        }


class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[int] = mapped_column(DateTime, nullable=False)
    image: Mapped[str] = mapped_column(String(250), nullable=False)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    content: Mapped[str] = mapped_column(String(250), nullable=False)
    likes : Mapped[List["Likes"]] = relationship(back_populates='post')

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "date": self.date,
            "image": self.image,
            "title": self.title,
            "content": self.content,

        }


class Comment(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[int] = mapped_column(String(650), nullable=False)
    likes: Mapped[List["Likes"]] = relationship(back_populates='comment')


    def serialize(self):
      return {
        "id": self.id,
        "user_id": self.user_id,
        "post_id": self.post_id,
        "text": self.text,

    }


class Likes(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'), primary_key=True)
    comment_id: Mapped[int] = mapped_column(ForeignKey('comment.id'), primary_key=True)
