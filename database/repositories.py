from models.operation import Operation, OperationCreate, OperationUpdate

class OperationRepository:
    def __init__(self) -> None:
        self._operations: dict[int, Operation] = {}
        self._next_id = 1

    def get_all(self) -> list[Operation]:
        return list(self._operations.values())

    def get_by_id(self, operation_id: int) -> Operation | None:
        return self._operations.get(operation_id)

    def create(self, data: OperationCreate) -> Operation:
        operation = Operation(
            id = self._next_id,
            **data.model_dump(),
            )
        
        self._operations[self._next_id] = operation
        self._next_id += 1

        return operation

    def update(self, operation_id: int, data: OperationUpdate) -> Operation | None:
        current_operation = self.get_by_id(operation_id)

        if current_operation is None:
            return None

        updated_data = current_operation.model_dump()
        changes = data.model_dump(exclude_unset=True, exclude_none=True)
        updated_data.update(changes)

        updated_operation = Operation(**updated_data)
        self._operations[operation_id] = updated_operation

        return updated_operation

    def delete(self, operation_id: int) -> bool:
        if operation_id not in self._operations:
            return False
        del self._operations[operation_id]
        return True

operation_repository = OperationRepository()