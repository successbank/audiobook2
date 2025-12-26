# Repository Guidelines

## Project Structure & Module Organization
- `src/` holds the Next.js app. Routes live in `src/pages/` (e.g., `src/pages/index.js`).
- `docker/` contains the Dockerfile used by the compose setup.
- `docker-compose.yml` defines the app, MySQL, and Adminer services.
- `backups/` and `logs/` are host-mounted data folders for the database and runtime logs.

## Build, Test, and Development Commands
Run these from `src/` unless noted:
- `npm install`: install dependencies.
- `npm run dev`: start the Next.js dev server on port 3000.
- `npm run build`: create a production build.
- `npm run start`: run the production server after a build.
From the repo root:
- `docker-compose up --build`: build and start app + database + Adminer with volume mounts.

## Coding Style & Naming Conventions
- JavaScript/React in `src/pages/`; use 2-space indentation (see `src/pages/index.js`).
- Keep file and folder names lowercase and route-driven (e.g., `src/pages/about.js`).
- No formatter or linter is configured; keep JSX minimal and consistent with existing files.

## Testing Guidelines
- No test framework is configured in this repository.
- If adding tests, document the framework and add `npm test` or similar to `package.json`.

## Commit & Pull Request Guidelines
- No Git history is available in this workspace, so there are no established commit conventions.
- Use clear, imperative commit messages (e.g., `Add Docker env documentation`).
- PRs should describe user-facing changes, include setup/usage notes, and attach screenshots for UI changes.

## Configuration & Environment Notes
- `docker-compose.yml` expects environment variables like `PROJECT_NAME`, `WEB_PORT`, `DB_NAME`,
  `DB_USER`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`, `DB_PORT`, and `ADMINER_PORT`.
- Prefer keeping these in a local `.env` file at the repo root when using Docker Compose.
