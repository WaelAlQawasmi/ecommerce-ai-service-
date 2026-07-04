from typing import List

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.core.security import require_roles
from app.modules.catalog.schemas.tag import TagCreate, TagRead, TagUpdate
from app.modules.catalog.services.tag_service import TagService

router = APIRouter(prefix="/tags", tags=["tags"])


@router.get("", response_model=List[TagRead], dependencies=[Depends(require_roles("admin", "support", "customer"))])
def list_tags(db: Session = Depends(get_db)) -> List[TagRead]:
    service = TagService(db)
    return service.list_tags()


@router.post("", response_model=TagRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_roles("admin",))])
def create_tag(payload: TagCreate, db: Session = Depends(get_db)) -> TagRead:
    service = TagService(db)
    return service.create_tag(name=payload.name)


@router.get("/{tag_id}", response_model=TagRead, dependencies=[Depends(require_roles("admin", "support", "customer"))])
def get_tag(tag_id: int, db: Session = Depends(get_db)) -> TagRead:
    service = TagService(db)
    tag = service.get_tag(tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.put("/{tag_id}", response_model=TagRead, dependencies=[Depends(require_roles("admin",))])
def update_tag(tag_id: int, payload: TagUpdate, db: Session = Depends(get_db)) -> TagRead:
    service = TagService(db)
    tag = service.get_tag(tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return service.update_tag(tag, name=payload.name)


@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_roles("admin",))])
def delete_tag(tag_id: int, db: Session = Depends(get_db)) -> Response:
    service = TagService(db)
    tag = service.get_tag(tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    service.delete_tag(tag)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
