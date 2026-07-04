from typing import Generic, Type, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    def __init__(self, db: Session, model: Type[ModelType]) -> None:
        self.db = db
        self.model = model

    def add(self, instance: ModelType) -> ModelType:
        self.db.add(instance)
        return instance

    def commit(self) -> None:
        self.db.commit()

    def refresh(self, instance: ModelType) -> ModelType:
        self.db.refresh(instance)
        return instance

    def delete(self, instance: ModelType) -> None:
        self.db.delete(instance)
