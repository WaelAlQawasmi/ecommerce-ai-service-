from typing import List

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.core.security import require_roles
from app.modules.catalog.models.category import Category
from app.modules.catalog.models.tag import Tag
from app.modules.catalog.schemas.item import ItemCreate, ItemRead, ItemUpdate
from app.modules.catalog.services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=List[ItemRead], dependencies=[Depends(require_roles("admin", "support", "customer"))])
def list_items(db: Session = Depends(get_db)) -> List[ItemRead]:
    service = ItemService(db)
    return service.list_items()


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_roles("admin", "support"))])
def create_item(payload: ItemCreate, db: Session = Depends(get_db)) -> ItemRead:
    service = ItemService(db)
    category = db.query(Category).filter(Category.id == payload.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    tags = db.query(Tag).filter(Tag.id.in_(payload.tag_ids)).all() if payload.tag_ids else []
    if len(tags) != len(set(payload.tag_ids)):
        raise HTTPException(status_code=404, detail="One or more tags not found")

    return service.create_item(
        name=payload.name,
        description=payload.description,
        price=payload.price,
        tax=payload.tax,
        stock=payload.stock,
        category=category,
        tags=tags,
    )


@router.get("/{item_id}", response_model=ItemRead, dependencies=[Depends(require_roles("admin", "support", "customer"))])
def get_item(item_id: int, db: Session = Depends(get_db)) -> ItemRead:
    service = ItemService(db)
    item = service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=ItemRead, dependencies=[Depends(require_roles("admin", "support"))])
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)) -> ItemRead:
    service = ItemService(db)
    item = service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    category = None
    if payload.category_id is not None:
        category = db.query(Category).filter(Category.id == payload.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")

    tags = None
    if payload.tag_ids is not None:
        tags = db.query(Tag).filter(Tag.id.in_(payload.tag_ids)).all() if payload.tag_ids else []
        if len(tags) != len(set(payload.tag_ids)):
            raise HTTPException(status_code=404, detail="One or more tags not found")

    return service.update_item(
        item,
        name=payload.name,
        description=payload.description,
        price=payload.price,
        tax=payload.tax,
        stock=payload.stock,
        category=category,
        tags=tags,
    )


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_roles("admin",))])
def delete_item(item_id: int, db: Session = Depends(get_db)) -> Response:
    service = ItemService(db)
    item = service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    service.delete_item(item)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
