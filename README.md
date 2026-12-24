# Email sender

Svelte 4 frontend, FastAPI + Celery backend, with RabbitMQ and Mailpit in Docker.

## Setup

You need Docker, [uv](https://docs.astral.sh/uv/), [pnpm](https://pnpm.io/) and Node 22.13 or newer.

Run once, from the project root:

```sh
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
pnpm --dir frontend install
git config core.hooksPath .githooks
```

The last command turns on the pre-commit hook, which runs the linters and type checks. Python packages install by themselves on the first run.

## Run

```sh
make dev
```

This starts everything. Press Ctrl+C to stop the apps, then `make down` to stop the containers.

Default addresses (change the ports in `backend/.env` and `frontend/.env`):

- App: http://localhost:5173
- API docs: http://localhost:8000/docs
- Emails (Mailpit): http://localhost:8025
- RabbitMQ: http://localhost:15672 (log in with `RABBITMQ_USER` and `RABBITMQ_PASS` from `backend/.env`)
