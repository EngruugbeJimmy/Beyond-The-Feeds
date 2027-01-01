.PHONY: help infra-config infra-up infra-down infra-status infra-logs

help:
	@printf '%s\n' \
	  'infra-config  Validate local Docker Compose configuration' \
	  'infra-up      Start PostgreSQL and Redis; wait until healthy' \
	  'infra-status  Show infrastructure service status' \
	  'infra-logs    Follow infrastructure service logs' \
	  'infra-down    Stop local services (keeps database volume)'

infra-config:
	@if [ ! -f .env ]; then \
	  printf '%s\n' 'Missing root .env. Create it with: cp .env.example .env' \
	    'Replace the sample PostgreSQL password in .env before continuing.' >&2; \
	  exit 1; \
	fi
	docker compose config --quiet

infra-up:
	docker compose up --detach --wait postgres redis

infra-status:
	docker compose ps

infra-logs:
	docker compose logs --follow postgres redis

infra-down:
	docker compose down