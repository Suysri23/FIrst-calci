from app.models.calculation import Calculation

def perform_addition(a,b,db):
    result = a+b
    calculation = Calculation(
        operation="add",
        num1=a,
        num2=b,
        result=result
    )

    db.add(calculation)
    db.commit()
    return result

def get_history(db):
    calculations = db.query(Calculation).all()
    return calculations