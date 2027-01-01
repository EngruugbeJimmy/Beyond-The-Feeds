.PHONY: help infra-config infra-up infra-down

help:
	@printf '%s\n' \
	  'infra-config  Validate local Docker Compose configuration' \
	  'infra-up      Start local PostgreSQL and Redis' \
	  'infra-down    Stop local services (keeps database volume)'

infra-config:
	docker compose config --quiet

infra-up:
	docker compose up -d postgres redis

infra-down:
	docker compose down