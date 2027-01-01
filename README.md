# Beyond the Feeds

Beyond the Feeds is an AI-powered editorial intelligence and documentary
production platform. The repository is being established as a modular monorepo;
application implementations have not started yet.

## Current state

This milestone establishes repository organization, engineering conventions,
architecture decisions, and local PostgreSQL/Redis infrastructure. It does not
include the API or web application, database models or migrations,
authentication, AI integrations, or business functionality.

## Repository map

| Path | Purpose |
| --- | --- |
| `apps/api/` | Future FastAPI modular-monolith backend. |
| `apps/web/` | Future Next.js and TypeScript frontend. |
| `packages/contracts/` | Generated frontend API types/client derived from backend OpenAPI; no duplicate manually maintained API schemas. |
| `infra/docker/` | Dockerfiles and image-specific configuration when applications are introduced. |
| `scripts/` | Small, documented development and maintenance utilities. |
| `docs/architecture/` | System boundaries, tenancy, integrations, and data-flow guidance. |
| `docs/development/` | Setup, repository navigation, coding, contribution, and review standards. |
| `docs/decisions/` | Accepted Architecture Decision Records (ADRs). |
| `docker-compose.yml` | Root entry point for local infrastructure services. |
| `Makefile` | Unified developer command entry point. |

Directories for future applications are intentionally documentation-only until
their implementation milestones begin. New modules should have an owner,
defined responsibility, and tests rather than being created as empty scaffolding.

## Local infrastructure

Requirements: Docker with the Compose plugin and GNU Make. No Python or
JavaScript dependencies are needed for this milestone.

1. Copy `.env.example` to `.env` in the repository root.
2. Replace the sample PostgreSQL password with a private, local-only value.
	Never commit `.env` or put production credentials in this repository.
3. Check and start the local services:

	```sh
	make infra-config
	make infra-up
	```

The Compose stack currently contains PostgreSQL and Redis only. Published ports
bind to `127.0.0.1`; this is a local development setup, not a production
deployment. `make infra-down` stops the services and preserves the PostgreSQL
volume. See [environment conventions](docs/development/environment.md) for
configuration rules.

## Architecture and engineering

- [Architecture overview](docs/architecture/overview.md)
- [Multi-tenancy considerations](docs/architecture/multi-tenancy.md)
- [Provider abstractions](docs/architecture/provider-abstractions.md)
- [Repository navigation](docs/development/repository-navigation.md)
- [Coding standards](docs/development/standards.md)
- [Git and pull request workflow](docs/development/git-workflow.md)
- [Architecture decisions](docs/decisions/)

The backend OpenAPI document will be the API contract source of truth. The
frontend will consume generated TypeScript types and a client from that
document. See [ADR-0001](docs/decisions/0001-modular-monolith.md) for the
initial structural decision.