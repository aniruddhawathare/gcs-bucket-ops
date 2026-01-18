#!/usr/bin/env bash

set -e

COMMAND=$1

if [ "$COMMAND" = "dev" ]; then
    echo "🚀 Starting development server..."
    # Ensure local environment variables are loaded if needed, run.py does this too
    APP_ENV=dev python run.py
elif [ "$COMMAND" = "prod" ]; then
    echo "🚀 Deploying to Google App Engine..."
    gcloud app deploy app.yaml
else
    echo "Usage: ./manage.sh [dev|prod]"
    exit 1
fi
