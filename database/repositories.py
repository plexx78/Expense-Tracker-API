from sqlalchemy.orm import Session

from models.operation import OperationCreate, OperationUpdate
from models.orm_operation import OperationModel


class OperationRepository:
    def get_all(self, db: Session) -> list[OperationModel]:
        return db.query(OperationModel).order_by(OperationModel.id).all()

    def get_by_id(self, db: Session, operation_id: int) -> OperationModel | None:
        return db.get(OperationModel, operation_id)

    def create(self, db: Session, data: OperationCreate) -> OperationModel:
        values = data.model_dump()
        values["type"] = data.type.value
        operation = OperationModel(**values)

        db.add(operation)
        db.commit()
        db.refresh(operation)
        return operation

    def update(
        self,
        db: Session,
        operation_id: int,
        data: OperationUpdate,
    ) -> OperationModel | None:
        operation = self.get_by_id(db, operation_id)
        if operation is None:
            return None

        changes = data.model_dump(exclude_unset=True, exclude_none=True)
        if "type" in changes:
            changes["type"] = data.type.value

        for field, value in changes.items():
            setattr(operation, field, value)

        db.commit()
        db.refresh(operation)
        return operation

    def delete(self, db: Session, operation_id: int) -> bool:
        operation = self.get_by_id(db, operation_id)
        if operation is None:
            return False

        db.delete(operation)
        db.commit()
        return True


operation_repository = OperationRepository()
