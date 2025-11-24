#!/bin/bash

# Prompt for customer name
read -p "Enter customer name: " customer_name

# Validate customer name is not empty
if [ -z "$customer_name" ]; then
    echo "Error: Customer name cannot be empty"
    exit 1
fi

# Delete folders (silently skip if they don't exist)
rm -rf .cursor
rm -rf .tessl
rm -rf .claude

# Delete files (silently skip if they don't exist)
rm -f .mcp.json
rm -f AGENTS.md
rm -f CLAUDE.md
rm -f tessl.json

echo "Cleanup complete!"

# Create and checkout new branch
branch_name="demo-${customer_name}"
git checkout -b "$branch_name"

echo "Created and checked out branch: $branch_name"
