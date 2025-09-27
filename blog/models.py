from sqlalchemy import Column, ForeignKey, Integer, String
from blog.database import Base
from sqlalchemy.orm import relationship


class Blog(Base):
    __tablename__ = "blogs" 
    __table_args__ = {'extend_existing': True}  # <-- add this

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))

    creator = relationship('User', back_populates='blogs')

class User(Base):
    __tablename__ = "users" 
    __table_args__ = {'extend_existing': True}  # <-- add this

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

    blogs = relationship('Blog', back_populates='creator')