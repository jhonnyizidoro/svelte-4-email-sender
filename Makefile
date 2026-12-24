.PHONY: dev down api worker frontend

dev:
	docker compose --env-file backend/.env up -d --wait
	make -j3 api worker frontend

down:
	docker compose --env-file backend/.env down

api:
	cd backend && uv run --env-file .env uvicorn main:app --reload

worker:
	cd backend && uv run watchfiles --filter python 'celery -A tasks worker --loglevel=info'

frontend:
	pnpm --dir frontend dev --clearScreen false
