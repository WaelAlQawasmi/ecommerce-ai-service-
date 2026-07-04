from decimal import Decimal
from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.category import Category
from app.modules.catalog.models.item import Item
from app.modules.catalog.models.tag import Tag
from app.modules.catalog.repositories.item_repository import ItemRepository


class ItemService:
    def __init__(self, db: Session) -> None:
        self.repository = ItemRepository(db)

    def list_items(self) -> List[Item]:
        return self.repository.list_all()

    def get_item(self, item_id: int) -> Optional[Item]:
        return self.repository.get_by_id(item_id)

    def create_item(self, *, name: str, description: Optional[str], price: Decimal, tax: Optional[Decimal], stock: int, category: Category, tags: List[Tag]) -> Item:
        return self.repository.create(
            name=name,
            description=description,
            price=price,
            tax=tax,
            stock=stock,
            category=category,
            tags=tags,
        )

    def update_item(self, item: Item, *, name: Optional[str] = None, description: Optional[str] = None, price: Optional[Decimal] = None, tax: Optional[Decimal] = None, stock: Optional[int] = None, category: Optional[Category] = None, tags: Optional[List[Tag]] = None) -> Item:
        return self.repository.update(
            item,
            name=name,
            description=description,
            price=price,
            tax=tax,
            stock=stock,
            category=category,
            tags=tags,
        )

    def delete_item(self, item: Item) -> None:
        self.repository.delete(item)
