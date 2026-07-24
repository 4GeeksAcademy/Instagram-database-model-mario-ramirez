from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

db = SQLAlchemy()

class Follow(db.Model):
    __tablename__ = 'follow'

    id: Mapped[int] = mapped_column(primary_key=True)

    following_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    follower_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "following_id": self.following_id,
            "follower_id": self.follower_id,
        }


class User(db.Model):

    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    user_name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    full_name: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)


    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "user_name": self.user_name,
            "full_name": self.full_name,
            "is_active": self.is_active,
            # do not serialize the password, its a security breach
        }

class Post(db.Model):

    __tablename__ = 'post'

    id:Mapped[int] = mapped_column(primary_key=True)
    header: Mapped[str] = mapped_column(String(200), nullable=False)
    location: Mapped[str] = mapped_column(String(100), nullable=True)
    image: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str] = mapped_column(String(1000), nullable=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "header": self.header,
            "image": self.image,
            "description": self.description,

            "user_id": self.user_id,
        }


class Comment(db.Model):

    __tablename__ = 'comments'

    id: Mapped[int] = mapped_column(primary_key=True)
    comment: Mapped[str] = mapped_column(String(500), nullable=False)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            'comment': self.comment,
            'user_id': self.user_id,
            'post_id': self.post_id,
        }

class Like(db.Model):
    __tablename__ = 'likes'

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "post_id": self.post_id,
        }






try:
    from eralchemy2 import render_er
    render_er(db.metadata, 'diagram.png')
    print("¡Diagrama generado exitosamente!")
except Exception as e:
    print("Error al generar el diagrama:", e)