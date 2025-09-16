from typing import List

from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import JSONResponse
from starlette.requests import Request


app = FastAPI()

app.get("/ping")
def root ():
    return f"pong"


class WelcomeRequest(BaseModel) :
    name:str

app.get("/welcome")
def welcome (request: WelcomeRequest):
    return f"Welcome to{request.name} !"
    if WelcomeRequest is None:
        return JSONResponse(dict(message="Not found!"), status_code=400)


class Characteristic:
    max_speed : int
    max_fuel_capacity : int


class Car(BaseModel):
    id: str
    brand: str
    model: str
    characteristics : Characteristic

cars_db: List[Car] = []

@app.post("/cars")
def create_cars(new_cars: List[Car]):
    cars_db.extend(new_cars)
    return JSONResponse({"message": "New cars add"}, status_code=201)

@app.get("/cars")
def get_cars():
    return {"cars": cars_db}

@app.get("/cars/{id}")
def get_car(id: str):
    if id is None:
        return JSONResponse({"message": "Not found!"}, status_code=404)
