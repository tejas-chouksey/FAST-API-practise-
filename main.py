from fastapi import FastAPI
from pydantic import BaseModel , Field

app = FastAPI()
class Item(BaseModel):

    name: str = Field(..., description="The name of the item")
    price: float = Field(..., description="The price of the item")

class Store:
    data = {} # attribute
    next_id = 1

@app.post("/create")
def create_item(item: Item): # pydantic object
    Store.data[Store.next_id] = item
    Store.next_id += 1
    return {'id': Store.next_id - 1, **item.model_dump()}