#!/bin/bash

# Hugging Face Deployment Script for RedRob AI Recruiter
# Usage: ./deploy.sh YOUR_USERNAME SPACE_NAME

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}╔════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║   RedRob AI Recruiter - HuggingFace Deployment   ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════╝${NC}"
echo ""

# Check arguments
if [ $# -lt 2 ]; then
    echo -e "${RED}Error: Missing arguments${NC}"
    echo "Usage: ./deploy.sh YOUR_USERNAME SPACE_NAME"
    echo "Example: ./deploy.sh johndoe redrob-ai-recruiter"
    exit 1
fi

HF_USERNAME=$1
SPACE_NAME=$2
SPACE_URL="https://huggingface.co/spaces/${HF_USERNAME}/${SPACE_NAME}"

echo -e "${YELLOW}Configuration:${NC}"
echo "  Username: ${HF_USERNAME}"
echo "  Space Name: ${SPACE_NAME}"
echo "  Space URL: ${SPACE_URL}"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo -e "${RED}Error: git is not installed${NC}"
    exit 1
fi

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo -e "${YELLOW}Initializing git repository...${NC}"
    git init
fi

# Backup original README
if [ -f "README.md" ] && [ ! -f "README_ORIGINAL.md" ]; then
    echo -e "${YELLOW}Backing up original README...${NC}"
    cp README.md README_ORIGINAL.md
fi

# Use HuggingFace README
if [ -f "README_HUGGINGFACE.md" ]; then
    echo -e "${YELLOW}Switching to HuggingFace README...${NC}"
    cp README_HUGGINGFACE.md README.md
fi

# Add all files
echo -e "${YELLOW}Staging files...${NC}"
git add .

# Commit
echo -e "${YELLOW}Creating commit...${NC}"
if git diff --staged --quiet; then
    echo -e "${YELLOW}No changes to commit${NC}"
else
    git commit -m "Deploy to HuggingFace Spaces: $(date '+%Y-%m-%d %H:%M:%S')"
fi

# Check if remote exists
if git remote | grep -q "^space$"; then
    echo -e "${YELLOW}Remote 'space' already exists, updating...${NC}"
    git remote set-url space ${SPACE_URL}
else
    echo -e "${YELLOW}Adding HuggingFace remote...${NC}"
    git remote add space ${SPACE_URL}
fi

# Get current branch
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)

# Push to HuggingFace
echo -e "${YELLOW}Pushing to HuggingFace Spaces...${NC}"
git push space ${CURRENT_BRANCH}:main -f

echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║            Deployment Successful! 🎉               ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${GREEN}Your Space is now building at:${NC}"
echo -e "${GREEN}${SPACE_URL}${NC}"
echo ""
echo -e "${YELLOW}Next Steps:${NC}"
echo "1. Visit the Space URL above"
echo "2. Monitor the build logs in the 'Logs' tab"
echo "3. Wait 5-10 minutes for Docker build to complete"
echo "4. Your app will be live at the same URL"
echo ""
echo -e "${YELLOW}Tip:${NC} First load may be slow while models download (~80MB)"
echo ""
