#!/bin/bash

# Setup script for automatic weekly execution on Linux/Mac
# Usage: bash setup_cron.sh

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_BIN="${PROJECT_DIR}/venv/bin/python"
LOG_FILE="${PROJECT_DIR}/logs/payment_tracker.log"

echo "🚀 Setting up weekly automatic execution..."
echo ""

# Check if virtual environment exists
if [ ! -f "$PYTHON_BIN" ]; then
    echo "❌ Virtual environment not found at $PYTHON_BIN"
    echo "   Create it with: python3 -m venv venv"
    exit 1
fi

# Create cron job command (daily at 9:00 AM)
CRON_COMMAND="0 9 * * * cd $PROJECT_DIR && $PYTHON_BIN src/main.py >> $LOG_FILE 2>&1"

echo "📝 This will run every day at 9:00 AM:"
echo "   $CRON_COMMAND"
echo ""

# Check if cron job already exists
if crontab -l 2>/dev/null | grep -q "payment_tracker"; then
    echo "⚠️  Cron job already exists. Skipping..."
else
    # Add cron job
    (crontab -l 2>/dev/null; echo "$CRON_COMMAND") | crontab -
    echo "✅ Cron job installed successfully!"
fi

echo ""
echo "📋 To verify or edit the cron job:"
echo "   crontab -e"
echo ""
echo "📊 Logs will be written to:"
echo "   $LOG_FILE"
echo ""
echo "⏰ Cron format: 0 9 * * * = Every day at 09:00 AM"
echo ""
echo "✨ Setup complete!"
