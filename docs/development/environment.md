# Environment Configuration

## Local configuration

- Copy the root `.env.example` to `.env` for local Compose usage.
- Replace placeholder values with private local values before starting
  services. `.env` and other local `.env.*` files are ignored by Git; the
  checked-in `.env.example` is the only allowed environment-file exception.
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