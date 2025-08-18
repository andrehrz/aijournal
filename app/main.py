from fastapi import FastAPI
from app.routers import auth


app = FastAPI(title="AI Journaling App")

@app.get("/")
def read_root():
    return {"message": "Hello, journaling world!"}

@app.get("/entries/{entry_id}")
def read_entry(entry_id: int):
    return {"message": f"Reading entry {entry_id}"}

app.include_router(auth.router)

