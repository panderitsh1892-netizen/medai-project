#!/bin/bash

echo "🛑 Stopping MedAI Development Environment..."

echo ""
echo "🔧 Hunting down FastAPI zombies..."
# -9 forces immediate termination. 
# Broadened the search to 'uvicorn' to catch any stray reloader processes.
pkill -9 -f uvicorn

echo "⚙️ Hunting down Celery zombies..."
# Broadened to 'celery' to guarantee all child workers and beat schedulers die instantly.
pkill -9 -f celery

echo "🌐 Stopping React (Vite)..."
pkill -9 -f vite

echo ""
echo "📦 Stopping Docker services..."
# This is perfect. It safely spins down Qdrant, Postgres, and Redis.
docker compose down

echo ""
echo "✅ MedAI Development Environment completely wiped and stopped."