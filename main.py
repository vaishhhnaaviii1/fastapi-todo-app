from fastapi import FastAPI

from database import engine, SessionLocal
from models import Base

from schemas import (
    UserCreate,
    UserResponse,
    TodoCreate,
    TodoResponse
)

import crud


Base.metadata.create_all(bind=engine)

app = FastAPI()


# CREATE USER

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):

    db = SessionLocal()

    return crud.create_user(db, user)


# GET USERS

@app.get("/users", response_model=list[UserResponse])
def get_users():

    db = SessionLocal()

    return crud.get_users(db)


# CREATE TODO

@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoCreate):

    db = SessionLocal()

    return crud.create_todo(db, todo)


# GET TODOS

@app.get("/todos", response_model=list[TodoResponse])
def get_todos():

    db = SessionLocal()

    return crud.get_todos(db)