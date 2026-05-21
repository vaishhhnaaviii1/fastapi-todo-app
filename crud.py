from models import TodoTable, UserTable


# CREATE USER

def create_user(db, user):

    new_user = UserTable(name=user.name)

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user


# GET USERS

def get_users(db):

    return db.query(UserTable).all()


# CREATE TODO

def create_todo(db, todo):

    new_todo = TodoTable(
        task=todo.task,
        user_id=todo.user_id
    )

    db.add(new_todo)

    db.commit()

    db.refresh(new_todo)

    return new_todo


# GET TODOS

def get_todos(db):

    return db.query(TodoTable).all()