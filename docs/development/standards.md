# Coding Standards

These standards establish expectations without pinning formatter or linter
dependencies before application scaffolding.

## General

- Prefer clear, explicit code and small modules with one reason to change.
- Keep business rules in the owning backend module, not in routes, scripts, or
  provider adapters.
- Use types at application boundaries and validate untrusted input there.
- Make error handling, retries, and side effects explicit. Do not silently
  discard failures.
- Keep configuration outside source code. Never commit secrets, credentials,
  private datasets, or production exports.
- Add or update tests with behavior changes. Tests should exercise observable
  behavior and important isolation or failure cases.
- Document non-obvious operational steps and decisions close to the relevant
  code or in `docs/`.

## Python (API)

- Use `snake_case` for modules, functions, and variables; `PascalCase` for
  classes; and `UPPER_SNAKE_CASE` for constants.
- Add type annotations to public interfaces and keep request/response
  validation explicit with Pydantic.
- Keep HTTP concerns in the API boundary and business operations in the owning
  module. Avoid coupling domain behavior to a particular provider SDK.
- Follow the formatter, linter, and test runner selected when the API is
  scaffolded; keep their configuration in `apps/api/` unless it demonstrably
  needs to be shared.

## TypeScript (web)

- Use `camelCase` for variables and functions, `PascalCase` for React
  components and types, and descriptive file names consistent with the
  surrounding Next.js conventions.
- Keep API types and client calls generated from backend OpenAPI. Do not
  duplicate endpoint payload definitions in frontend feature code.
- Keep server/client boundaries and asynchronous loading, error, and empty
  states explicit.
- Follow the formatter, linter, and test runner selected when the web app is
  scaffolded; avoid adding root-wide tooling before there is a concrete shared
  requirement.

## Documentation and dependencies

- Use Markdown headings in a logical hierarchy and relative links for
  repository documentation.
- Add dependencies only for an identified need; explain material architectural
  or operational effects in an ADR where appropriate.
- Keep generated files reproducible and identify their source and command.