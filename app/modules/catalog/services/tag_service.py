from typing import List, Optional

from sqlalchemy.orm import Session

from app.modules.catalog.models.tag import Tag
from app.modules.catalog.repositories.tag_repository import TagRepository


class TagService:
    def __init__(self, db: Session) -> None:
        self.repository = TagRepository(db)

    def list_tags(self) -> List[Tag]:
        return self.repository.list_all()

    def get_tag(self, tag_id: int) -> Optional[Tag]:
        return self.repository.get_by_id(tag_id)

    def create_tag(self, *, name: str) -> Tag:
        return self.repository.create(name=name)

    def update_tag(self, tag: Tag, *, name: Optional[str] = None) -> Tag:
        return self.repository.update(tag, name=name)

    def delete_tag(self, tag: Tag) -> None:
        self.repository.delete(tag)
