from fastapi import FastAPI
from database import engine, SessionLocal
import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Inventory API running"}

@app.post("/add-item")
def add_item(item: schemas.ItemCreate):
    db = SessionLocal()
    new_item = models.Item(name=item.name, quantity=item.quantity)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@app.get("/items")
def get_items():
    db = SessionLocal()
    return db.query(models.Item).all()