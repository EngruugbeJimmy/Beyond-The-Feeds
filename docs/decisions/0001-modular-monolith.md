# ADR-0001: Modular Monolith and Monorepo Boundaries

- Status: Accepted
- Date: 2027-01-01

## Context

Beyond the Feeds needs a backend, a web frontend, provider integrations, and
shared API artifacts. The initial product is operated by one workspace owner,
but its data boundaries must support future workspaces. Independent services
would add operational and coordination costs before independent deployment or
scaling needs have been demonstrated.

## Decision

- Use a monorepo with distinct `apps/api/`, `apps/web/`, and
  `packages/contracts/` ownership boundaries.
- Build the backend as a modular monolith: business capabilities are explicit
  modules in one backend application, not separately deployed services by
  default.
- Treat backend OpenAPI as the single source of truth for the HTTP contract;
  generate frontend TypeScript types and client artifacts from it.
- Keep AI, ingestion, and storage providers behind narrow application-owned
  interfaces and replaceable adapters.
- Design tenant-owned data and operations with explicit workspace scope even
  before multi-user authentication is introduced.
- Keep local infrastructure orchestration in the root `docker-compose.yml`.

## Consequences

The repository can evolve the API and web client together while retaining clear
ownership. Module boundaries and contract generation need discipline because
they are not enforced by separate deployments. Provider interfaces should be
introduced alongside real use cases rather than as speculative frameworks.
Authentication, authorization, tenant context propagation, deployment topology,
and database-level isolation require later decisions before implementation.

## Alternatives considered

- **Microservices from the outset:** rejected because independent deployment
  needs and operational benefits are not established.
- **A single undifferentiated application directory:** rejected because it
  obscures API, web, and generated-contract ownership.
- **Hand-maintained API types in both backend and frontend:** rejected because
  definitions can drift; generated frontend artifacts will follow backend
  OpenAPI instead.