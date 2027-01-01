# API Application

This package currently provides centralized typed configuration only. It does
not include FastAPI startup, routes, database engines, Redis clients, or
business modules.

The package requires Python 3.12 or newer. Runtime dependencies are constrained
to Pydantic 2.x (`>=2.10,<3`) and Pydantic Settings 2.x (`>=2.7,<3`), with
python-dotenv 1.x (`>=1,<2`) for local `.env` parsing. Tests use pytest 8.x
(`>=8.3,<9`). These major-version bounds keep the API on the supported Pydantic
v2 settings model while allowing compatible patch/minor updates; dependency
locking can be introduced with the API's broader toolchain.

## Configuration

Configuration is defined by `beyond_the_feeds.config.Settings` and loaded once
per process by the cached `get_settings()` factory. All API variables use the
`BTF_` prefix. Local defaults support offline construction and tests; staging
and production require `BTF_DATABASE_PASSWORD` from the process environment.

When running from a repository checkout, local mode loads the root `.env` using
its path relative to the installed source file, not the current working
directory. Set `BTF_ENVIRONMENT` in the process environment to select `test`,
`staging`, or `production`; those modes do not load dotenv files. Process
environment values take precedence over `.env` values. Explicit values passed
to `Settings` are useful for isolated tests.

Install and run the configuration tests from this directory:

```sh
python -m pip install -e '.[test]'
python -m pytest
```

The selected settings object contains a secret field; do not log or print the
object. PostgreSQL runtime credentials are distinct from Compose's
`POSTGRES_*` initialization variables. `BTF_DATABASE_USER=btf_app` is the
intended future API runtime account name, but this account has not yet been
provisioned in the local PostgreSQL container. The PostgreSQL initialization
account remains separate and must not be used by the API. No database or Redis
connection is opened by configuration validation.

When application scaffolding begins, keep HTTP routes, persistence, business
modules, and provider adapters inside this application boundary. The backend
owns the authoritative OpenAPI specification. See the [architecture overview](../../docs/architecture/overview.md)
and [coding standards](../../docs/development/standards.md).