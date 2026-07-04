from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.category import Category
from app.modules.catalog.repositories.base import BaseRepository


class CategoryRepository(BaseRepository[Category]):
    def __init__(self, db: Session) -> None:
        super().__init__(db, Category)

    def list_all(self) -> List[Category]:
        return self.db.query(Category).all()

    def get_by_id(self, category_id: int) -> Optional[Category]:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def create(self, name: str, description: Optional[str] = None) -> Category:
        category = Category(name=name, description=description)
        self.add(category)
        self.commit()
        self.refresh(category)
        return category

    def update(self, category: Category, *, name: Optional[str] = None, description: Optional[str] = None) -> Category:
        if name is not None:
            category.name = name
        if description is not None:
            category.description = description
        self.commit()
        self.refresh(category)
        return category

    def delete(self, category: Category) -> None:
        super().delete(category)
        self.commit()
