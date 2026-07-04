from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.tag import Tag
from app.modules.catalog.repositories.base import BaseRepository


class TagRepository(BaseRepository[Tag]):
    def __init__(self, db: Session) -> None:
        super().__init__(db, Tag)

    def list_all(self) -> List[Tag]:
        return self.db.query(Tag).all()

    def get_by_id(self, tag_id: int) -> Optional[Tag]:
        return self.db.query(Tag).filter(Tag.id == tag_id).first()

    def create(self, name: str) -> Tag:
        tag = Tag(name=name)
        self.add(tag)
        self.commit()
        self.refresh(tag)
        return tag

    def update(self, tag: Tag, *, name: Optional[str] = None) -> Tag:
        if name is not None:
            tag.name = name
        self.commit()
        self.refresh(tag)
        return tag

    def delete(self, tag: Tag) -> None:
        super().delete(tag)
        self.commit()
