# Ecommerce AI Service

A secure, modular FastAPI service for catalog management with JWT-based authentication and role-based authorization.

This project is part of a larger **microservices-based** e-commerce platform composed of three independently deployable services: an Auth Service (Laravel), a Products Service and AI Service (Node.js/TypeScript), and a Vue 3 frontend. This repository focuses on the AI-enabled catalog service and works as part of the broader ecosystem.

Main project frontend: https://github.com/WaelAlQawasmi/ecommerce-frontend

## Features
- Modular structure under app/
- CRUD for items, categories, and tags
- Role-based access control for admin/support/customer
- JWT verification with RS256 public keys from an external auth service
- Docker and Docker Compose support
- SQLAlchemy models ready for MySQL

## Architecture and design patterns
The project follows a modular, layered architecture that keeps the codebase easy to extend and test:
- app/api contains the FastAPI routers and dependency injection points for request handling
- app/core holds shared configuration, security utilities, and authentication helpers
- app/modules/catalog groups the catalog domain into models, schemas, repositories, and services
- db contains the SQLAlchemy base configuration and database setup

The main design patterns and conventions used are:
- Separation of concerns: API, service, repository, and persistence responsibilities are kept in distinct layers
- Repository pattern: data access is encapsulated in repository classes for categories, items, and tags
- Service layer pattern: business logic lives in services instead of being embedded directly in endpoint functions
- Dependency injection: FastAPI dependencies provide auth checks, database sessions, and shared services
- Schema-driven validation: Pydantic schemas validate request and response payloads
- Lifespan management: startup and shutdown hooks centralize initialization, table creation, and seeding

## Run locally
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy .env.example to .env and provide your auth public key and database URL.
4. Start the app:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## Application lifecycle
The FastAPI app uses a lifespan handler to:
- create the database tables on startup
- seed reference categories and tags
- keep the initialization logic centralized and testable

## API documentation
- Swagger UI: /docs
- ReDoc: /redoc
- Health check: /health

## Run with Docker
```bash
docker compose up --build
```

## Authentication
The service expects an OAuth2 bearer token in the Authorization header. The token must be a JWT signed with RS256 and include:
- sub
- roles
- iat
- nbf
- exp

Authorization is enforced by role claim. Supported roles:
- admin
- support
- customer
