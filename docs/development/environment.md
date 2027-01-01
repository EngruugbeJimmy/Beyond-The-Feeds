# Environment Configuration

## Local configuration

- Copy the root `.env.example` to `.env` for local Compose usage.
- Replace `POSTGRES_PASSWORD=replace-with-a-local-only-password` with a private
  local value before starting services. This sample is a placeholder, not a
  secure credential. `.env` and other local `.env.*` files are ignored by Git;
  the checked-in `.env.example` is the only allowed environment-file exception.
- Add a variable to `.env.example` only when it is required to understand or
  run the documented local setup. Use obvious placeholders, never working
  credentials.
- Read configuration from the process environment in application code. Keep
  defaults limited to non-sensitive local behavior and validate required
  settings when an application starts.
- Use separate configuration and secret-management mechanisms for test,
  staging, and production environments. Do not put production settings or
  credentials in this repository.

## Secrets and safety

Never commit API keys, passwords, tokens, private source material, database
exports, or production environment files. Do not print secret values in logs,
tests, screenshots, or error messages. If a secret is accidentally committed,
revoke or rotate it immediately; deleting it in a later commit does not undo
exposure.

The current Compose file publishes PostgreSQL and Redis only on loopback for
local development. It is not a production deployment template. The sample
PostgreSQL password in `.env.example` is a placeholder and must be replaced
before use.

## Local connections

From the host, connect to PostgreSQL at `localhost:5432` by default, using the
database `beyond_the_feeds`, user `btf_local`, and the password in `.env`.
`POSTGRES_PORT` changes the host-side port. Connect to Redis at `localhost:6379`
by default; `REDIS_PORT` changes its host-side port.

Future containers attached to this Compose project should use the service DNS
names `postgres:5432` and `redis:6379`. The service name, rather than
`localhost`, routes container-to-container traffic over Compose's project
network.

## PostgreSQL persistence and recovery

PostgreSQL data lives in the named volume `postgres_data`. Ordinary
`docker compose down` and `make infra-down` stop and remove the containers but
preserve that volume. Starting the services again reuses the existing database
data.

The official PostgreSQL image applies `POSTGRES_DB`, `POSTGRES_USER`, and
`POSTGRES_PASSWORD` only when initializing an empty data directory. Changing
those values in `.env` does not alter a database already stored in the volume.
If configuration or credentials appear mismatched:

1. Run `make infra-config` to check Compose interpolation and configuration.
2. Check `make infra-status` and inspect startup output with `make infra-logs`.
3. Compare the intended values in `.env` with the database and user that were
  used when the volume was first initialized.
4. Restore the original local settings or use a deliberate, backed-up database
  credential recovery procedure. Do not remove the volume to troubleshoot a
  credential mismatch.

Deleting the `postgres_data` volume permanently deletes the database data it
contains. Volume deletion is not a routine troubleshooting step. No Make target
deletes it.

## Redis data policy

Redis is currently disposable local infrastructure and has no persistent
volume. Data may be lost when its container is replaced or restarted. Do not use
it as durable storage for important application data or background jobs until
persistence, recovery, and delivery guarantees have been deliberately designed.

## Image updates

The Compose file keeps the PostgreSQL 17 Alpine and Redis 7 Alpine major
versions. Image updates must be deliberate, reviewed, and validated against
this local setup; do not change versions as incidental maintenance.

## Database roles

The configured PostgreSQL initialization user is for local database setup and
administration. It is not intended as the future API runtime user. A separate
least-privilege PostgreSQL application role must be introduced before API
database integration. This milestone does not add role initialization scripts.

## API application settings

The API uses one Pydantic Settings model with a `BTF_` prefix and a cached
`get_settings()` factory. Configuration is validated when the settings object
is first created; no database or Redis connection is made during validation.
See [apps/api/README.md](../../apps/api/README.md) for the package test command.

`BTF_ENVIRONMENT` selects `local`, `test`, `staging`, or `production`. The
default is `local`. In local mode, the API reads the repository-root `.env` at
an absolute path derived from its source location, regardless of the process
working directory. Process environment values take precedence over dotenv
values. In `test`, `staging`, and `production`, dotenv loading is disabled;
tests should inject settings or environment variables directly. Do not add
environment-specific dotenv files.

| Setting group | Variables | Initial behavior |
| --- | --- | --- |
| Application | `BTF_ENVIRONMENT`, `BTF_APP_NAME`, `BTF_APP_VERSION`, `BTF_LOG_LEVEL` | Environment and metadata have safe local defaults; log level is validated. |
| API | `BTF_API_HOST`, `BTF_API_PORT` | Defaults to `127.0.0.1:8000`; no server is started by this package yet. |
| PostgreSQL runtime | `BTF_DATABASE_HOST`, `BTF_DATABASE_PORT`, `BTF_DATABASE_NAME`, `BTF_DATABASE_USER`, `BTF_DATABASE_PASSWORD` | Host-side defaults are `localhost:5432`; runtime variables are separate from Docker image `POSTGRES_*` initialization settings. Password has no default and is required in staging/production. |
| Redis runtime | `BTF_REDIS_HOST`, `BTF_REDIS_PORT` | Host-side defaults are `localhost:6379`; validation does not create a client or connect. |

`BTF_DATABASE_USER=btf_app` is the intended future API runtime account name;
this account has not yet been provisioned in the local PostgreSQL container.
The PostgreSQL initialization account remains separate and is not the API
runtime account. The optional local `BTF_DATABASE_PASSWORD` allows settings to
be constructed without an initialized application database. Supply the actual
least-privilege runtime account credentials when database integration is
implemented. Staging and production must receive `BTF_DATABASE_PASSWORD`
through the process environment or an approved secret manager; no production
secret belongs in `.env.example` or source control. Secret fields use Pydantic
`SecretStr` and must not be printed or logged. Validation errors are configured
to hide input values.

Configuration tests are isolated from the developer's `.env` and need no live
services. From `apps/api/`, run `python -m pytest`. Tests should use explicit
settings/environment overrides and never production credentials.