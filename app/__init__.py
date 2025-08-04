from fastapi import FastAPI
from .database import engine
from .models.book import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the Book API"}
