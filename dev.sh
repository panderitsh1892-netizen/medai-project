#!/bin/bash

echo "🚀 Starting MedAI Development Environment..."

echo ""
echo "📦 Starting Docker services..."
docker compose up -d

echo ""
echo "🔧 Starting FastAPI backend..."
cd backend || exit

source venv/bin/activate

uvicorn app.main:app --reload &
BACKEND_PID=$!

echo ""
echo "⚙️ Starting Celery worker..."
celery -A app.core.celery_app worker --loglevel=info &
CELERY_PID=$!

cd ..

echo ""
echo "🌐 Starting React frontend..."
cd frontend || exit

npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "=============================================="
echo "✅ MedAI Development Environment Started"
echo ""
echo "Backend : http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo ""
echo "Backend PID : $BACKEND_PID"
echo "Celery PID  : $CELERY_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "Press Ctrl+C to stop everything."
echo "=============================================="

trap 'echo "";
echo "🛑 Shutting down...";
kill $BACKEND_PID $CELERY_PID $FRONTEND_PID 2>/dev/null;
docker compose down;
echo "✅ MedAI stopped.";
exit' INT

wait