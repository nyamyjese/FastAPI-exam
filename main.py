from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import JSONResponse

app = FastAPI()


@app.get("/ping")
def root():
    return "pong"


class WelcomeRequest(BaseModel):
    name: str


@app.get("/welcome")
def welcome(request: WelcomeRequest):
    if not request.name:
        return JSONResponse({"message": "Name is required!"}, status_code=400)
    return f"Welcome to {request.name}!"


class Characteristic(BaseModel):
    max_speed: int
    max_fuel_capacity: int


class Car(BaseModel):
    id: str
    brand: str
    model: str
    characteristics: Characteristic


cars_db: List[Car] = []


@app.post("/cars")
def create_cars(new_cars: List[Car]):
    cars_db.extend(new_cars)
    return JSONResponse({"message": "New cars added"}, status_code=201)


@app.get("/cars")
def get_cars():
    return {"cars": cars_db}


@app.get("/cars/{id}")
def get_car(id: str):
    for car in cars_db:
        if car.id == id:
            return car
    return JSONResponse({"message": "Not found!"}, status_code=404)
