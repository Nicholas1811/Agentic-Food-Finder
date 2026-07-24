# Version 1.0.0

The user service follows [Semantic Versioning](https://semver.org/):

- **Major** — incompatible API or contract changes.
- **Minor** — backward-compatible functionality.
- **Patch** — backward-compatible fixes.

## Release history

### 1.0.0

- Added the initial runnable Express and TypeScript service scaffold.
- Added versioned API routing under `/api/v1`.
- Added health, readiness, and service-version endpoints.

## Releasing a new version

1. Choose the next semantic version.
2. Update the heading and release history in this file.
3. Update `version` in `package.json` and `package-lock.json`.
4. Run `npm run typecheck` and `npm run build`.
