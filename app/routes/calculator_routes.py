from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.services.calculator_service import perform_addition

from app.services.calculator_service import(
    perform_addition,
    get_history
)

router = APIRouter()

@router.get("/add")
def add(a: float, b: float, db: Session = Depends(get_db)):
    result = perform_addition(a, b, db)
    return {"result": result}

@router.get("/history")
def history(db: Session = Depends(get_db)):
    calculations = get_history(db)
    return calculations