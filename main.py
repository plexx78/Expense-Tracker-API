from datetime import date
from decimal import Decimal
from enum import Enum

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from routes.operations import router as operations_router

app = FastAPI(title="Expense Tracker API")

app.include_router(operations_router)

@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Expanse Tracker API"}
