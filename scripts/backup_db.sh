#!/usr/bin/env bash
set -euo pipefail

# Run from the project root.
cd "$(dirname "$0")/.."

if [ ! -f ".env.docker" ]; then
    echo "ERROR: .env.docker not found."
    exit 1
fi

mkdir -p backups

TIMESTAMP=$(date -u +%Y%m%d_%H%M%S)
BACKUP_FILE="backups/aladdins_${TIMESTAMP}.backup"
TEMP_FILE="${BACKUP_FILE}.partial"

trap 'rm -f "$TEMP_FILE"' EXIT

echo "Creating PostgreSQL backup..."

docker compose --env-file .env.docker exec -T db \
    sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' \
    > "$TEMP_FILE"

if [ ! -s "$TEMP_FILE" ]; then
    echo "ERROR: Backup is empty."
    exit 1
fi

mv "$TEMP_FILE" "$BACKUP_FILE"
trap - EXIT

echo "Backup completed: $BACKUP_FILE"