from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Datenmodell
class Todo(BaseModel):
    id: int
    title: str
    done: bool = False

# In-Memory-Speicher (nur zum Testen)
todos: List[Todo] = []

@app.get("/")
def root():
    return {"message": "Willkommen bei der ToDo API!"}

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo angelegt", "todo": todo}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for i, t in enumerate(todos):
        if t.id == todo_id:
            todos[i] = updated_todo
            return {"message": "Todo aktualisiert", "todo": updated_todo}
    return {"error": "Todo nicht gefunden"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    global todos
    todos = [t for t in todos if t.id != todo_id]
    return {"message": f"Todo {todo_id} gelöscht"}