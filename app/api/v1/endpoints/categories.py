from typing import List

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.core.security import require_roles
from app.modules.catalog.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate
from app.modules.catalog.services.category_service import CategoryService

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=List[CategoryRead], dependencies=[Depends(require_roles("admin", "support", "customer"))])
def list_categories(db: Session = Depends(get_db)) -> List[CategoryRead]:
    service = CategoryService(db)
    return service.list_categories()


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_roles("admin",))])
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)) -> CategoryRead:
    service = CategoryService(db)
    return service.create_category(name=payload.name, description=payload.description)


@router.get("/{category_id}", response_model=CategoryRead, dependencies=[Depends(require_roles("admin", "support", "customer"))])
def get_category(category_id: int, db: Session = Depends(get_db)) -> CategoryRead:
    service = CategoryService(db)
    category = service.get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.put("/{category_id}", response_model=CategoryRead, dependencies=[Depends(require_roles("admin",))])
def update_category(category_id: int, payload: CategoryUpdate, db: Session = Depends(get_db)) -> CategoryRead:
    service = CategoryService(db)
    category = service.get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return service.update_category(category, name=payload.name, description=payload.description)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_roles("admin",))])
def delete_category(category_id: int, db: Session = Depends(get_db)) -> Response:
    service = CategoryService(db)
    category = service.get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    service.delete_category(category)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
