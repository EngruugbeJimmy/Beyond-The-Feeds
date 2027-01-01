# Docker Images

This directory is reserved for Dockerfiles and image-specific configuration
when the API or web application is scaffolded. There are no application images
yet. The root `docker-compose.yml` is the single local orchestration entry
point; keep service definitions and named volumes there unless a later
operational need justifies a separate Compose file.