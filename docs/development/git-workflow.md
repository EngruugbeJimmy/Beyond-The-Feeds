# Git and Pull Request Workflow

## Branching

- Keep `main` releasable. Do not commit implementation work directly to it.
- Create a short-lived branch from an up-to-date `main` for each focused change.
- Use `feat/<issue-or-milestone>-<short-name>` for features,
  `fix/<issue-or-milestone>-<short-name>` for fixes, and `docs/<short-name>` or
  `chore/<short-name>` for documentation and maintenance.
- Keep a pull request focused. Split unrelated work so each change can be
  reviewed and reverted independently.

## Commit messages

Use the Conventional Commits shape:

```text
<type>(optional-scope): imperative summary
```

Common types: `feat`, `fix`, `docs`, `refactor`, `test`, `build`, and `chore`.
Keep the subject concise and describe the outcome. Use a body for motivation,
important trade-offs, or migration notes. Reference issue or milestone IDs when
available. Do not include secrets or generated noise in commits.

Examples:

```text
docs(architecture): record modular monolith boundaries
feat(api): add workspace-scoped source endpoint
```

## Pull requests

- Explain the problem, the chosen approach, and any relevant trade-offs.
- State the affected areas and link the issue or milestone when available.
- List the checks actually run and clearly identify checks not run.
- Include screenshots for user-visible changes and migration/configuration
  notes when applicable.
- Update architecture or developer documentation when the change alters a
  boundary, workflow, or operational requirement.
- Keep generated artifacts in sync with their source and document the
  generation command.
- Request review from an owner of the affected area. Resolve review threads and
  obtain at least one approval from another contributor before merging; use
  additional reviewers for cross-cutting, security-sensitive, or data-risk
  changes.
- Do not merge while required checks fail or a material review concern remains
  unresolved. Prefer the repository's configured merge strategy once one is
  established.

## Review expectations

Review for correctness, tenant isolation, security and privacy, failure
behavior, maintainability, tests, and consistency with documented boundaries.
Separate blocking defects from suggestions, explain the impact of requested
changes, and acknowledge assumptions that need a product or architecture
decision. Authors remain responsible for validating their changes and responding
to all review comments.