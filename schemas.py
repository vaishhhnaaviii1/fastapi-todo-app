from pydantic import BaseModel


# TODO SCHEMAS

class TodoBase(BaseModel):

    id: int
    task: str

    class Config:

        from_attributes = True


# USER CREATE

class UserCreate(BaseModel):

    name: str


# USER RESPONSE

class UserResponse(BaseModel):

    id: int
    name: str
    todos: list[TodoBase] = []

    class Config:

        from_attributes = True


# TODO CREATE

class TodoCreate(BaseModel):

    task: str
    user_id: int


# TODO RESPONSE

class TodoResponse(BaseModel):

    id: int
    task: str
    user_id: int

    class Config:

        from_attributes = True