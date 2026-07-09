#!/bin/bash

docker compose down

pkill -f uvicorn
pkill -f vite

echo "Everything stopped."