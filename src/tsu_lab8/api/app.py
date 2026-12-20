"""REST API для калькулятора."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from tsu_lab8.calculator import calculate


app = FastAPI(
    title="Calculator API",
    description="REST API для выполнения арифметических операций",
    version="1.0.0",
)


class CalculationRequest(BaseModel):
    """Входные данные для вычисления."""

    operation: str
    a: float
    b: float


@app.get("/")
def root():
    """Проверяет доступность API."""
    return {"message": "Calculator API is running"}


@app.post("/calculate")
def calculate_endpoint(request: CalculationRequest):
    """Выполняет арифметическую операцию."""
    try:
        result = calculate(request.operation, request.a, request.b)
    except ZeroDivisionError:
        raise HTTPException(
            status_code=400,
            detail="Division by zero",
        )
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Unknown operation",
        )

    return {"result": result}
