from decimal import Decimal
from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.category import Category
from app.modules.catalog.models.item import Item
from app.modules.catalog.models.tag import Tag
from app.modules.catalog.repositories.base import BaseRepository


class ItemRepository(BaseRepository[Item]):
    def __init__(self, db: Session) -> None:
        super().__init__(db, Item)

    def list_all(self) -> List[Item]:
        return self.db.query(Item).all()

    def get_by_id(self, item_id: int) -> Optional[Item]:
        return self.db.query(Item).filter(Item.id == item_id).first()

    def create(self, *, name: str, description: Optional[str], price: Decimal, tax: Optional[Decimal], stock: int, category: Category, tags: List[Tag]) -> Item:
        item = Item(
            name=name,
            description=description,
            price=price,
            tax=tax,
            stock=stock,
            category_id=category.id,
        )
        item.tags = tags
        self.add(item)
        self.commit()
        self.refresh(item)
        return item

    def update(self, item: Item, *, name: Optional[str] = None, description: Optional[str] = None, price: Optional[Decimal] = None, tax: Optional[Decimal] = None, stock: Optional[int] = None, category: Optional[Category] = None, tags: Optional[List[Tag]] = None) -> Item:
        if name is not None:
            item.name = name
        if description is not None:
            item.description = description
        if price is not None:
            item.price = price
        if tax is not None:
            item.tax = tax
        if stock is not None:
            item.stock = stock
        if category is not None:
            item.category = category
        if tags is not None:
            item.tags = tags
        self.commit()
        self.refresh(item)
        return item

    def delete(self, item: Item) -> None:
        super().delete(item)
        self.commit()
