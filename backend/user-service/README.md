# User Service

Runnable Express + TypeScript scaffold for Food Finder's user service.

## Run locally

```bash
npm install
cp .env.example .env
npm run dev
```

The service starts on `http://localhost:3001` by default.

- `GET /health` — process liveness
- `GET /ready` — dependency readiness placeholder
- `GET /version` — current service version
- `POST /user` — create a user
- `GET /user/:id` — get a user
- `PATCH /user/:id` — update one or more user fields
- `DELETE /user/:id` — delete a user

The original versioned `/api/v1/users` route remains available for
compatibility.

## Useful commands

```bash
npm test
npm run typecheck
npm run build
npm start
npm run prisma:generate
npm run prisma:migrate
npm run prisma:studio
```

`npm start` runs the compiled output, so run `npm run build` first.

## Structure

```text
src/
├── config/          environment and application configuration
├── controllers/     HTTP request/response handlers
├── middlewares/     shared Express middleware
├── repositories/    ORM and persistence operations
├── routes/          route declarations
├── services/        business logic and use cases
├── types/           domain models and DTOs
├── utils/           framework-independent helpers
├── app.ts           Express composition
└── index.ts         process startup and graceful shutdown
```

The runtime uses Prisma through the PostgreSQL driver adapter. Set
`DATABASE_URL` for application queries and `DIRECT_URL` for Prisma CLI schema
operations. For an existing database, use `npx prisma db pull` before creating
new migrations.

## Versioning

The canonical service version is stored in [`VERSION.md`](./VERSION.md). The
application reads it at startup and includes it in `/health`, `/ready`, and
`/version`. Update both `VERSION.md` and the version in `package.json` when
publishing a release.
