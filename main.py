from fastapi import FastAPI
from enum import StrEnum

app = FastAPI()


class ModelName(StrEnum):
    lenet = "lenet"
    alexnet = "alexnet"
    resnet = "resnet"

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

@app.get("/")
async def root():
    return {"message":"Hello, World!"}

@app.get("/items/{item_id}")
async def get_items(item_id:int, q:str | None = None):
    return {"item": fake_items_db[item_id],"q":q}

@app.get("/models/{model_name}")
async def get_model(model_name:ModelName):
    if model_name.value == "lenet":
        return {"model name": model_name, "message":"LEEEEENET"}
    if model_name is ModelName.alexnet:
        return {"model name": model_name, "message": "Here is ALEEX"}
    if model_name.value == "resnet":
        return {"model name": model_name, "message": "Rssss"}
    return {"model name": model_name, "message": "some random model"}

@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return {"item id: ": item_id}