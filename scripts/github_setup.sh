#!/bin/bash

# GitHub Repository Setup Script
# Usage: ./scripts/github_setup.sh YOUR_USERNAME REPO_NAME

if [ $# -ne 2 ]; then
    echo "Usage: $0 <github_username> <repository_name>"
    echo "Example: $0 johndoe browser-control-web-service"
    exit 1
fi

USERNAME=$1
REPO_NAME=$2

echo "🚀 Setting up GitHub repository..."
echo "Username: $USERNAME"
echo "Repository: $REPO_NAME"

# Check if remote already exists
if git remote get-url origin >/dev/null 2>&1; then
    echo "⚠️  Remote 'origin' already exists. Removing it..."
    git remote remove origin
fi

# Add the remote
echo "📡 Adding GitHub remote..."
git remote add origin https://github.com/$USERNAME/$REPO_NAME.git

# Rename branch to main
echo "🔄 Renaming branch to 'main'..."
git branch -M main

# Push to GitHub
echo "⬆️  Pushing to GitHub..."
git push -u origin main

echo "✅ Repository successfully pushed to GitHub!"
echo "🌐 View your repository at: https://github.com/$USERNAME/$REPO_NAME"
