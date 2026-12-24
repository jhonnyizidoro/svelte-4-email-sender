# Email sender

Simple app to learn Svelte 4.

## Build order

1. Login, session, routing
2. Email form and list, saving to SQLite (no queue yet)
3. Filters and HTML editor
4. RabbitMQ, Celery, Mailpit
5. Status updates in the list

## Frontend

SPA with Svelte 4 + Vite, 2 pages.

### Login (/login)

- Login form (email, password)
- Error message for wrong credentials

### Home (/)

- Redirects to /login if there is no session
- Email form: to, subject, body
- HTML editor for the body (start with a textarea, then Quill or Tiptap)
- Preview in a sandboxed iframe
- List of previous emails with status badge
- Filters: search and status
- Loading, error and empty states
- Logout button

### Components

- App (routing and session check)
- Card (reusable wrapper)
- EmailForm
- HtmlEditor
- EmailList
- EmailItem
- StatusBadge

### Stores

- session: logged-in user or null
- route: current path

### Svelte 4 concepts to cover

- Routing: route store + <svelte:component this={Screen} />
- Session: writable store, read with $session
- Child components and props (export let): EmailList > EmailItem > StatusBadge
- Slots: Card with a default slot and a named "header" slot
- Computed values ($:): filtered list, canSend
- DOM events: on:click, on:submit|preventDefault
- Component events (createEventDispatcher): EmailForm dispatches "sent"
- bind: form inputs, filters, HtmlEditor
- use: action: connect the editor library to a div
- {#await}: session check (/me) when the app opens
- {#each emails as email (email.id)}: email list
- onMount: load emails, refresh every few seconds while any is queued
- onDestroy: stop refreshing

Remember: emails.push(x) doesn't update the screen,
use emails = [x, ...emails]

## Backend

Python FastAPI + SQLite. User credentials hardcoded in dev.
Session in an HttpOnly cookie. All endpoints except /login need a session.
Vite proxies /api to FastAPI in dev, removing the /api prefix.

- POST /login { email: str, password: str }
- POST /logout
- GET /me
- POST /send-email { to: str, subject: str, body: str }
  - saves the email as queued, then calls send_email.delay(email_id)
- GET /emails?status=&search=

### emails table

id, to, subject, body, status (queued | sent | failed), created_at

## Queue and worker

- RabbitMQ as the Celery broker
- Celery task send_email(email_id)
  - loads the email from the database
  - sends it to Mailpit over SMTP
  - retries up to 3 times
  - updates the status to sent or failed

## Dev setup

Docker Compose with RabbitMQ and Mailpit.

## Out of scope

Sign-up, attachments, drafts, pagination, WebSockets
