#!/bin/bash

# Navigate to the project directory (auto-detect current folder)
cd "$(dirname "$0")"

echo "Starting Zone Trading App..."

# Activate virtual environment if exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Install dependencies (only if needed)
pip install flask pandas openpyxl requests >/dev/null 2>&1

# Run the app
python app.py
