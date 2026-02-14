from fastapi import FastAPI, HTTPException, Depends
from app.schemas import PostCreate
from . import db_model
from sqlalchemy.orm import Session

from .db import engine, session

app = FastAPI()

db_model.Base.metadata.create_all(bind=engine)

text_posts = [
    {
        "id": 1,
        "title": "New Beginnings",
        "content": "Starting something new always feels exciting.",
    },
    {
        "id": 2,
        "title": "Morning Thoughts",
        "content": "A fresh cup of coffee can change your whole mood.",
    },
    {
        "id": 3,
        "title": "Tech Update",
        "content": "AI is transforming the way we build software.",
    },
    {
        "id": 4,
        "title": "Daily Motivation",
        "content": "Consistency beats talent when talent is inconsistent.",
    },
    {
        "id": 5,
        "title": "Learning Python",
        "content": "Practice small programs every day to improve fast.",
    },
    {
        "id": 6,
        "title": "Weekend Plans",
        "content": "Time to relax, read books, and recharge energy.",
    },
    {
        "id": 7,
        "title": "Fitness Journey",
        "content": "Small progress each day leads to big results.",
    },
    {
        "id": 8,
        "title": "Coding Tip",
        "content": "Write clean and readable code for future you.",
    },
    {
        "id": 9,
        "title": "Travel Dreams",
        "content": "Exploring new places opens your mind to possibilities.",
    },
    {
        "id": 10,
        "title": "Gratitude Note",
        "content": "Being thankful makes life more meaningful.",
    },
]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()
    count = db.query(db_model.Post).count()

    if count == 0:
        for post in text_posts:
            db.add(db_model.Post(**post))

    db.commit()


init_db()


@app.get("/posts")
def get_all_posts(db: Session = Depends(get_db)):
    db_post = db.query(db_model.Post).all()

    return db_post


@app.get("/posts/{id}")
def get_post(id: int, db: Session = Depends(get_db)):
    db_post = db.query(db_model.Post).filter(db_model.Post.id == id).first()
    if db_post:
        return db_post


@app.post("/posts")
def create_post(post: PostCreate, db: Session = Depends(get_db)):

    new_post = {
        "id": 11,
        "title": post.title,
        "content": post.content,
    }

    db.add(db_model.Post(**new_post))
    db.commit()

    return new_post


@app.put("/posts/{id}")
def update_post(id: int, update_post: PostCreate, db: Session = Depends(get_db)):
    db_post = db.query(db_model.Post).filter(db_model.Post.id == id).first()
    if db_post:
        db_post.content = update_post.content
        db_post.title = update_post.title
    db.commit()


@app.delete("/posts/{id}")
def delete_post(id: int, db: Session = Depends(get_db)):
    db_post = db.query(db_model.Post).filter(db_model.Post.id == id).first()
    if db_post:
        db.delete(db_post)
    db.commit()
