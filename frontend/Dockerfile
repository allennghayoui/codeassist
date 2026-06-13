FROM node:22-alpine

# pnpm via corepack - version pin matches package.json "packageManager" field.
RUN corepack enable && corepack prepare pnpm@9.15.4 --activate

WORKDIR /app

# Install deps in a separate layer so source changes don't invalidate them.
# Lockfile is committed (frontend/pnpm-lock.yaml) so --frozen-lockfile works.
COPY package.json pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile

# Source is mounted from the host at runtime (see docker-compose.dev.yml).
# A named volume protects /app/node_modules from being shadowed by the host mount.

EXPOSE 3000

CMD ["pnpm", "dev"]