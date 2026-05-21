from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class UserTable(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    todos = relationship("TodoTable", back_populates="owner")


class TodoTable(Base):

    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)

    task = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("UserTable", back_populates="todos")