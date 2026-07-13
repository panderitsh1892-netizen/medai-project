#!/bin/bash

echo "🛑 Stopping MedAI Development Environment..."

echo ""
echo "🔧 Stopping FastAPI..."
pkill -f "uvicorn app.main:app"

echo "⚙️ Stopping Celery..."
pkill -f "celery -A app.core.celery_app worker"

echo "🌐 Stopping React (Vite)..."
pkill -f "vite"

echo ""
echo "📦 Stopping Docker services..."
docker compose down

echo ""
echo "✅ MedAI Development Environment Stopped."