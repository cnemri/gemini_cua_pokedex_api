#!/bin/bash
set -e

# Configuration
SERVICE_NAME="cua-bbva-scraper"
REGION="us-central1"

echo "🔍 Fetching Service URL for $SERVICE_NAME in $REGION..."
SERVICE_URL=$(gcloud run services describe $SERVICE_NAME --platform managed --region $REGION --format 'value(status.url)')

if [ -z "$SERVICE_URL" ]; then
    echo "❌ Error: Could not find URL for service $SERVICE_NAME"
    exit 1
fi

echo "✅ Found Service URL: $SERVICE_URL"
echo "🚀 Sending scrape request..."

# Make the request
curl -X POST "$SERVICE_URL/api/v1/scrape" \
     -H "Content-Type: application/json" \
     -d '{"ref_catastral": "8228509VK3682N0002WA"}'

echo -e "\n✅ Request complete."
