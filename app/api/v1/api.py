from fastapi import APIRouter

from app.api.v1.endpoints.categories import router as categories_router
from app.api.v1.endpoints.items import router as items_router
from app.api.v1.endpoints.tags import router as tags_router

router = APIRouter(prefix="/api/v1")
router.include_router(items_router)
router.include_router(categories_router)
router.include_router(tags_router)
