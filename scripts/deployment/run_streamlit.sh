#!/bin/bash
#
# Run Streamlit Dashboard
# This script starts the Streamlit frontend that connects to the FastAPI backend
#

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Starting Streamlit Dashboard...${NC}"

# Use uv to sync dependencies and run the app
if ! command -v uv >/dev/null 2>&1; then
    echo -e "${BLUE}Installing uv...${NC}"
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

# Sync workspace dependencies
echo -e "${BLUE}Syncing dependencies with uv...${NC}"
uv sync

# Set API URL (default to localhost, can be overridden)
export API_URL="${API_URL:-http://localhost:8000}"

echo -e "${GREEN}Dependencies synced${NC}"
echo -e "${BLUE}API URL: ${API_URL}${NC}"
echo -e "${BLUE}Starting Streamlit on http://localhost:8501${NC}"
echo ""

# Run streamlit via uv
uv run streamlit run streamlit_app_progressive.py

# Made with Bob
