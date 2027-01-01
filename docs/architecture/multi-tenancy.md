# Future Multi-Tenancy

The first release may serve one workspace owner, but data and application
boundaries must not assume a single global workspace. This is a future design
constraint, not an instruction to add authentication or tenant infrastructure
in this milestone.

## Design expectations

- Treat a workspace as the tenant boundary for workspace-owned content and
  production data. Define ownership explicitly as each domain area is added.
- Carry trusted workspace context through API use cases, persistence queries,
  background jobs, audit events, and storage paths. Do not rely on a client
  supplied workspace identifier as proof of access.
- Scope reads and writes by workspace at the owning repository or query
  boundary. Avoid unscoped access paths for tenant-owned records.
- Model global reference data separately from workspace-owned data and document
  the distinction.
- Include workspace identity in relevant uniqueness constraints and indexes
  when the domain permits it; validate isolation with cross-workspace tests.
- Keep provider credentials and integration configuration associated with the
  correct workspace once those features exist.
- Make tenant context explicit in queued work so a worker cannot silently run
  without it.

Authentication, membership, authorization policy, database row-level security,
and the exact tenant context mechanism remain undecided. Evaluate them together
before introducing user access. Do not treat a database `workspace_id` column
alone as an authorization system.