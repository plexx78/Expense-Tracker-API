from datetime import date as DateType
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class OperationType(str, Enum):
    income = "income"
    expense = "expense"


class OperationCreate(BaseModel):
    type: OperationType
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str = Field(min_length=1, max_length=50)
    date: DateType
    description: str | None = Field(default=None, max_length=250)


class OperationUpdate(BaseModel):
    type: OperationType | None = None
    amount: Decimal | None = Field(
        default=None, gt=0, max_digits=12, decimal_places=2
    )
    category: str | None = Field(default=None, min_length=1, max_length=50)
    date: DateType | None = None
    description: str | None = Field(default=None, max_length=250)


class Operation(OperationCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
