#!/bin/bash
#
# Run the modular/progressive Streamlit Dashboard
#

set -e

echo "Starting Modular Streamlit Dashboard..."

# Use uv to sync dependencies and run the app
if ! command -v uv >/dev/null 2>&1; then
    echo "Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

uv sync

export API_URL="${API_URL:-http://localhost:8000}"

uv run streamlit run streamlit_app_progressive.py

# Made with Bob
