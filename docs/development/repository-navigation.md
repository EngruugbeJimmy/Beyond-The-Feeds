# Repository Navigation

Start at the root [README](../../README.md) for the project state and local
infrastructure commands.

| Work area | Put it here | Keep in mind |
| --- | --- | --- |
| HTTP API and backend modules | `apps/api/` | The API owns OpenAPI and backend behavior; keep business capabilities inside the modular monolith. |
| Browser application | `apps/web/` | Consume generated API artifacts; do not independently define API payloads. |
| API client and types | `packages/contracts/` | Generated from backend OpenAPI; document reproducible generation. |
| Container image definitions | `infra/docker/` | Keep orchestration in the root Compose file. |
| Local services | `docker-compose.yml` | Local development only; production deployment belongs to a separately reviewed design. |
| Developer commands | `Makefile` | Keep targets discoverable and safe; scripts may hold nontrivial reusable logic. |
| Maintenance utilities | `scripts/` | Give scripts a clear purpose, usage, and failure behavior. |
| Architecture and engineering docs | `docs/` | Update relevant docs when changing a boundary or workflow. |

The API and web paths currently contain guidance only. Add implementation files
when the corresponding milestone defines their behavior, dependencies, and
validation. Do not create a directory for a speculative module; locate a new
capability with its owning application and document cross-module interfaces.