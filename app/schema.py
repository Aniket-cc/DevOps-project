import strawberry
from strawberry.types import Info
from typing import List, Optional
from datetime import datetime

from .database import SessionLocal
from .models import Todo as TodoModel


@strawberry.type
class Todo:
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime


@strawberry.input
class CreateTodoInput:
    title: str
    description: Optional[str] = None


@strawberry.input
class UpdateTodoInput:
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        pass


@strawberry.type
class Query:
    @strawberry.field
    def todos(self) -> List[Todo]:
        """Get all todos."""
        db = SessionLocal()
        try:
            todos = db.query(TodoModel).all()
            return [
                Todo(
                    id=todo.id,
                    title=todo.title,
                    description=todo.description,
                    completed=todo.completed,
                    created_at=todo.created_at,
                    updated_at=todo.updated_at,
                )
                for todo in todos
            ]
        finally:
            db.close()

    @strawberry.field
    def todo(self, id: int) -> Optional[Todo]:
        """Get a single todo by ID."""
        db = SessionLocal()
        try:
            todo = db.query(TodoModel).filter(TodoModel.id == id).first()
            if todo is None:
                return None
            return Todo(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                created_at=todo.created_at,
                updated_at=todo.updated_at,
            )
        finally:
            db.close()


@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_todo(self, input: CreateTodoInput) -> Todo:
        """Create a new todo."""
        db = SessionLocal()
        try:
            todo = TodoModel(
                title=input.title,
                description=input.description,
            )
            db.add(todo)
            db.commit()
            db.refresh(todo)
            return Todo(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                created_at=todo.created_at,
                updated_at=todo.updated_at,
            )
        finally:
            db.close()

    @strawberry.mutation
    def update_todo(self, id: int, input: UpdateTodoInput) -> Optional[Todo]:
        """Update an existing todo."""
        db = SessionLocal()
        try:
            todo = db.query(TodoModel).filter(TodoModel.id == id).first()
            if todo is None:
                return None

            if input.title is not None:
                todo.title = input.title
            if input.description is not None:
                todo.description = input.description
            if input.completed is not None:
                todo.completed = input.completed

            db.commit()
            db.refresh(todo)
            return Todo(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                created_at=todo.created_at,
                updated_at=todo.updated_at,
            )
        finally:
            db.close()

    @strawberry.mutation
    def delete_todo(self, id: int) -> bool:
        """Delete a todo. Returns True if successful."""
        db = SessionLocal()
        try:
            todo = db.query(TodoModel).filter(TodoModel.id == id).first()
            if todo is None:
                return False
            db.delete(todo)
            db.commit()
            return True
        finally:
            db.close()


schema = strawberry.Schema(query=Query, mutation=Mutation)
