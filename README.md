# Dees (Python rewrite)
Backend for a messaging platform built for an educational institution — Python rewrite of an earlier .NET/ASP.NET version, built from scratch.

## Status
🚧 Early stage. Currently implemented: ~15 endpoints for managing system entities with role-based access control and JWT authentication. Client and remaining business logic not yet implemented.

## Getting started
1. Install [Docker](https://www.docker.com/) and Docker Compose
2. Run:
```

docker compose up --build

```
3. API available at `http://localhost:8000`, with hot-reload enabled for development
4. PostgreSQL is provisioned automatically via the `db` service

## Architecture
* **API**: FastAPI, served via `uvicorn` with `--reload` for local development
* **Database**: PostgreSQL 16, accessed via `asyncpg`
* **Auth**: JWT-based (HS256), with role-based endpoint access control
* **Environment**: fully containerized via `docker-compose.yaml` — API + DB, no manual setup required

## Stack
`FastAPI`, `SQLAlchemy` (async), `PostgreSQL`, `asyncpg`, `JWT`, `Docker`

## Notes
* This is a from-scratch rewrite of a prior .NET-based version of the same messenger — this version focuses on entity/access management as the current milestone.
