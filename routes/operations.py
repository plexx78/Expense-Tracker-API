from fastapi import APIRouter, HTTPException, Response, status

from database.repositories import operation_repository
from models.operation import Operation, OperationCreate, OperationUpdate

router = APIRouter(prefix="/operations", tags=["operations"])

@router.post("", response_model=Operation, status_code=status.HTTP_201_CREATED)
def create_operation(data: OperationCreate) -> Operation:
    return operation_repository.create(data)

@router.get("", response_model=list[Operation])
def get_operations() -> list[Operation]:
    return operation_repository.get_all()

@router.get("/{operation_id}", response_model = Operation)
def get_operation_by_id(operation_id: int) -> Operation:
    operation = operation_repository.get_by_id(operation_id)

    if operation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Операция не найдена.",
            )
    return operation

@router.patch("/{operation_id}", response_model= Operation)
def update_operation(operation_id: int, data: OperationUpdate) -> Operation:
    operation = operation_repository.update(operation_id, data)

    if operation is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Операция не найдена.",
            )
    return operation

@router.delete("/{operation_id}", status_code=status.HTTP_204_NO_CONTENT, )
def delete_operation(operation_id: int) -> Response:
    was_deleted = operation_repository.delete(operation_id)

    if not was_deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail ="Операция не найдена",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)