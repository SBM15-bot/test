# import asyncio

# async def task1():
#     print("Task 1 started")
#     await asyncio.sleep(5)
#     print("Task 1 finished")

# async def task2():
#     print("Task 2 started")
#     await asyncio.sleep(1)
#     print("Task 2 finished")

# async def main():
#     await asyncio.gather(task1(), task2())  # Runs both tasks together

# asyncio.run(main())




# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"message": "Hello, World!"}





from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Temporary in-memory database
items = {}

# Pydantic model
class Item(BaseModel):
    name: str
    price: float


# CREATE
@app.post("/items/")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item

    return {
        "item_id": item_id,
        "item": item
    }


# READ
@app.get("/items/")
async def get_items():
    return items


# UPDATE
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    items[item_id] = item

    return {
        "message": "Item updated",
        "item": item
    }


# DELETE
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = items.pop(item_id)

    return {
        "message": "Item deleted",
        "item": deleted_item
    }


