from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.connections import engine
from app.database.base import Base
from app.models.calculation import Calculation
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database.dependencies import get_db

from app.routes.calculator_routes import router

app = FastAPI()
Base.metadata.create_all(bind=engine)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Calculator API Running"}


@app.get("/add")
def add(a: float, b: float, db: Session = Depends(get_db)):

    result = a + b

    calculation = Calculation(
        operation="add",
        num1=a,
        num2=b,
        result=result
    )

    db.add(calculation)

    db.commit()

    return {"result": result}


@app.get("/subtract")
def subtract(a: int, b: int):
    return {"result": a - b}


@app.get("/multiply")
def multiply(a: int, b: int):
    return {"result": a * b}


@app.get("/divide")
def divide(a: int, b: int):

    if b == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": a / b}