#!/bin/bash

echo "🔄 Rebuilding Docker image..."
# Force rebuild to pick up code changes
docker compose build --no-cache

echo "🚀 Restarting Systemd Service..."
sudo systemctl restart open-webui-higashi

echo "✅ Done! Check status with: sudo systemctl status open-webui-higashi"
