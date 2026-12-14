from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI

from database.session import engine
from models.orm_operation import Base, OperationModel
from routes.operations import router as operations_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Importing OperationModel registers its table in Base.metadata.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Expense Tracker API", lifespan=lifespan)
app.include_router(operations_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Expense Tracker API"}
