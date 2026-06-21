from fastapi import FastAPI, HTTPException
from mockdata import data
from typing import Optional
from pydantic import BaseModel

class CreateInfo(BaseModel):
    id : int
    name: str
    course: str

app = FastAPI()

@app.get("/")
def home():
    return "this is home"

@app.get("/data/{index}")
def get_data(index: int):
    if index < 0 or index >= len(data):
        return {"error": "Index out of range"}
    return data[index]

@app.get("/data")
def get_full_data(
    index : Optional[int] = None
):
    if index is None:   #this is good as it will handle the 0 case as 0 is treated as False
        return data
    elif index < 1 or index > len(data):
        raise HTTPException(
            status_code=404,
            detail="Index out of range"
        )
    return data[index-1]


@app.post("/create")
def create_data(
    entry: CreateInfo,
):
    data.append(entry.model_dump())         #converting python object to dict. this comes in pydantic v2
    return data


@app.put("/update/{index}")
def update_data(
    info: CreateInfo,
    index: int
):
    if index < 1 or index > len(data):
        raise HTTPException(
        status_code=404,
        detail="Invalid index"
    )
    data[index-1] = info.model_dump()
    
    return {
        "detail": "Data updated successfully",
        "updated_data": data[index-1]
    }


@app.delete("/delete/{index}")
def delete_data(
    index: int
):
    if index <1 or index > len(data):
        raise HTTPException(
            status_code=404,
            detail="Invalid index"
        )
    
    removed = data.pop(index-1)
    return {
        "status": 200,
        "detail": "Data deleted successfully",
        "removed data": removed
    }