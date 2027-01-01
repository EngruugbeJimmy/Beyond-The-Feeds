# Docker Images

This directory is reserved for Dockerfiles and image-specific configuration
when the API or web application is scaffolded. There are no application images
yet. The root `docker-compose.yml` is the single local orchestration entry
point; keep service definitions and named volumes there unless a later
operational need justifies a separate Compose file.

The local infrastructure currently uses PostgreSQL 17 Alpine and Redis 7
Alpine. Keep these major versions unless a deliberate, reviewed update is
approved and verified. Do not make incidental image-version changes.

The PostgreSQL initialization user is for local database initialization and
administration only. Before connecting an API to this database, introduce a
separate least-privilege application role. Do not use the initialization user
as the API runtime account. PostgreSQL role initialization is outside the
current milestone.

Redis is disposable local infrastructure today. Do not add a persistence volume
or treat Redis as durable job or application storage until durability and
recovery requirements are explicitly established.