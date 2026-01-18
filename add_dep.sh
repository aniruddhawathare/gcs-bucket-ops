#!/usr/bin/env bash

set -e  # exit on error

DEP="$1"
REQ_IN="requirements.in"
REQ_TXT="requirements.txt"

echo "Adding $DEP to $REQ_IN"

if [ -z "$DEP" ]; then
  echo "❌ Usage: sh add_dep.sh <dependency-name>"
  exit 1
fi

# Ensure requirements.in exists
touch "$REQ_IN"

# Add dependency if not already present
if grep -Fxq "$DEP" "$REQ_IN"; then
  echo "ℹ️  '$DEP' already exists in $REQ_IN"
else
  echo "$DEP" >> "$REQ_IN"
  echo "✅ Added '$DEP' to $REQ_IN"
fi

# Compile if pip-tools is available
if command -v pip-compile >/dev/null 2>&1; then
  echo "🔒 Compiling dependencies with hashes..."
  pip-compile --generate-hashes "$REQ_IN"
else
  echo "⚠️  pip-compile not found. Skipping lock file generation."
fi

# Install dependencies
if [ -f "$REQ_TXT" ]; then
  echo "📦 Installing from $REQ_TXT"
  pip install -r "$REQ_TXT"
else
  echo "📦 Installing '$DEP' directly"
  pip install "$DEP"
fi
