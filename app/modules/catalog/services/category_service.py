from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.category import Category
from app.modules.catalog.repositories.category_repository import CategoryRepository


class CategoryService:
    def __init__(self, db: Session) -> None:
        self.repository = CategoryRepository(db)

    def list_categories(self) -> List[Category]:
        return self.repository.list_all()

    def get_category(self, category_id: int) -> Optional[Category]:
        return self.repository.get_by_id(category_id)

    def create_category(self, *, name: str, description: Optional[str] = None) -> Category:
        return self.repository.create(name=name, description=description)

    def update_category(self, category: Category, *, name: Optional[str] = None, description: Optional[str] = None) -> Category:
        return self.repository.update(category, name=name, description=description)

    def delete_category(self, category: Category) -> None:
        self.repository.delete(category)
