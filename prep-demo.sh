#!/bin/bash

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
