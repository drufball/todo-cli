#!/bin/bash

# Get customer name from positional argument
customer_name="$1"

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

# Create and checkout new branch only if customer name was provided
if [ -n "$customer_name" ]; then
    branch_name="demo-${customer_name}"
    git checkout -b "$branch_name"
    echo "Created and checked out branch: $branch_name"
fi
