# Architecture Overview

## Direction

The system is a modular monolith organized as a monorepo. The API and web
application are separate deployable applications within one repository, while
backend business capabilities remain modules of one backend application.
Modules communicate through explicit internal interfaces; they are not
independent services and should not acquire network boundaries by default.

The initial backend direction is Python 3.12+, FastAPI, Pydantic, SQLAlchemy,
Alembic, and PostgreSQL. The frontend direction is Next.js, TypeScript,
Tailwind CSS, shadcn/ui, and TanStack Query. Docker Compose, Redis, and Celery
are planned infrastructure. This document records direction, not a claim that
these applications or dependencies have already been added.

## Boundaries

- `apps/api/` owns backend application behavior and the authoritative OpenAPI
  description of its HTTP API.
- `apps/web/` owns browser-facing workflows and consumes the API through a
  generated TypeScript client and types.
- `packages/contracts/` is for generated API artifacts and their generation
  instructions, not a second hand-authored definition of backend endpoints or
  payloads.
- `infra/docker/` owns image-specific definitions. The root Compose file
  orchestrates local infrastructure and, in later milestones, application
  containers as appropriate.
- `scripts/` contains focused repository utilities; application behavior does
  not belong there.

Within the API, future capabilities should be grouped by business module. A
module owns its use cases, persistence interactions, and API routes, and should
avoid reaching into another module's private implementation. Shared code is
appropriate only when it represents a stable, genuinely shared concept.

## API contract flow

The backend OpenAPI specification is the single source of truth for HTTP API
shapes. A repeatable generation process will produce TypeScript types and a
client for the frontend. Generated artifacts must not be edited by hand. Any
contract change starts in the API and regenerates frontend artifacts through
the documented toolchain. The generator and checked-in-versus-generated policy
will be selected when API scaffolding is introduced.

## Data and background work

PostgreSQL is the planned system of record. SQLAlchemy and Alembic will be
introduced with the first persistence milestone, not as empty scaffolding.
Redis and Celery are planned for asynchronous work when a real job workflow
exists. Job payloads should identify the owning workspace and be safe to retry
where practical; workers must apply the same authorization and tenant scoping
rules as synchronous request paths.

## Replaceable dependencies

External AI, source-ingestion, and storage providers belong behind narrow
application-owned interfaces. Modules should depend on those interfaces and
provider-neutral domain results, not vendor SDK types throughout the codebase.
Provider adapters own translation, error mapping, and provider-specific
configuration. Avoid a generalized plugin framework until multiple concrete
providers demonstrate a need for one.

See [multi-tenancy](multi-tenancy.md), [provider abstractions](provider-abstractions.md),
and the [accepted ADR](../decisions/0001-modular-monolith.md).