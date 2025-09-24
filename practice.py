from fastapi import FastAPI
from pydantic import BaseModel

# Create a FastAPI instance
app = FastAPI()

# In-memory "database" for testing
fake_db = {"1": {"name": "Apple"}, "2": {"name": "Banana"}}

# Pydantic model for data validation
class Item(BaseModel):
    name: str

# GET operation to retrieve an item
@app.get("/items/{item_id}")
def read_item(item_id: str):
    return {"item_id": item_id, "data": fake_db.get(item_id)}

# POST operation to create a new item
@app.post("/items/")
def create_item(item: Item):
    new_id = str(len(fake_db) + 1)
    fake_db[new_id] = item.dict()
    return {"message": "Item created", "item_id": new_id, "item": item}

# DELETE operation to remove an item
@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    if item_id in fake_db:
        del fake_db[item_id]
        return {"message": "Item deleted"}
    return {"message": "Item not found"}