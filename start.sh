#!/bin/bash
cd "$(dirname "$0")"

echo ""
echo "======================================"
echo "  Trading Zone Tracker — Setup Check"
echo "======================================"

# Check Python
if ! command -v python3 &>/dev/null; then
  echo "❌ Python3 not found. Install from https://python.org"
  exit 1
fi

# Install dependencies quietly
echo "📦 Checking dependencies..."
pip3 install -r requirements.txt -q

echo ""
echo "======================================"
echo "  Starting Trading Zone Tracker..."
echo "======================================"
echo ""

gunicorn app:app