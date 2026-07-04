from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.api import router as api_router
from app.core.config import Settings, get_settings
from app.db.base import Base, SessionLocal, engine
from app.modules.catalog.models.category import Category
from app.modules.catalog.models.tag import Tag


def should_seed_initial_data(settings: Settings) -> bool:
    return settings.app_env.lower() not in {"prod", "production"}


def create_app() -> FastAPI:
    settings = get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        Base.metadata.create_all(bind=engine)

        if should_seed_initial_data(settings):
            db = SessionLocal()
            try:
                if not db.query(Category).filter(Category.name == "Electronics").first():
                    db.add(Category(name="Electronics", description="Electronic devices and accessories"))
                if not db.query(Tag).filter(Tag.name == "featured").first():
                    db.add(Tag(name="featured"))
                if not db.query(Tag).filter(Tag.name == "sale").first():
                    db.add(Tag(name="sale"))
                db.commit()
            finally:
                db.close()

        yield

    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        description="Secure, modular e-commerce catalog service with JWT auth and role-based authorization",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_hosts,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "service": settings.app_name}

    app.include_router(api_router)
    return app
