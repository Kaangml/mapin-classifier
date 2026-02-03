#!/bin/bash
set -e
# Simple helper to control docker-compose (supports `docker compose` or legacy `docker-compose`)
# Usage: ./scripts/compose.sh start|stop|status|logs

if [ -f .env ]; then
  set -a; source .env; set +a
fi

DCMD=""
if command -v docker &> /dev/null; then
  if docker compose version &> /dev/null 2>&1; then
    DCMD="docker compose"
  elif command -v docker-compose &> /dev/null; then
    DCMD="docker-compose"
  fi
fi

if [ -z "$DCMD" ]; then
  echo "Error: docker (and docker-compose) not found. Install Docker to use compose helpers."
  exit 1
fi

case "$1" in
  start)
    echo "Starting stack with: $DCMD up -d --build"
    $DCMD up -d --build
    echo "Accessible at: http://localhost:${NGINX_HOST_PORT:-8080}"
    ;;
  stop)
    echo "Stopping stack with: $DCMD down"
    $DCMD down
    ;;
  status)
    $DCMD ps
    ;;
  logs)
    $DCMD logs -f
    ;;
  *)
    echo "Usage: $0 start|stop|status|logs"
    exit 2
    ;;
esac
