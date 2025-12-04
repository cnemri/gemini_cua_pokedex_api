#!/bin/bash
set -e

# Configuration
SERVICE_NAME="cua-bbva-scraper"
REGION="us-central1"
VERTEXAI_LOCATION="global"
PROJECT_ID=$(gcloud config get-value project)
IMAGE_URI="gcr.io/$PROJECT_ID/$SERVICE_NAME"
SERVICE_ACCOUNT_NAME="cua-scraper-sa"
SERVICE_ACCOUNT_EMAIL="$SERVICE_ACCOUNT_NAME@$PROJECT_ID.iam.gserviceaccount.com"

echo "🚀 Deploying $SERVICE_NAME to Project: $PROJECT_ID in Region: $REGION"

# 1. Create Service Account (if not exists)
echo "👤 Checking Service Account..."
if ! gcloud iam service-accounts describe $SERVICE_ACCOUNT_EMAIL --project $PROJECT_ID > /dev/null 2>&1;
then
    echo "   Creating Service Account: $SERVICE_ACCOUNT_NAME..."
    gcloud iam service-accounts create $SERVICE_ACCOUNT_NAME \
        --display-name="Service Account for CUA Scraper" \
        --project $PROJECT_ID
    echo "   Waiting 10 seconds for IAM propagation..."
    sleep 10
else
    echo "   Service Account $SERVICE_ACCOUNT_NAME already exists."
fi

# 2. Grant IAM Permissions (Idempotent)
echo "🔑 Configuring IAM permissions..."
# Grant Vertex AI User role so it can call Gemini
gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:$SERVICE_ACCOUNT_EMAIL" \
    --role="roles/aiplatform.user" \
    --condition=None > /dev/null

# 3. Build and Push Docker Image
echo "📦 Building Docker image..."
gcloud builds submit --tag $IMAGE_URI .

# 4. Deploy to Cloud Run
echo "☁️  Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
    --image $IMAGE_URI \
    --platform managed \
    --region $REGION \
    --allow-unauthenticated \
    --service-account $SERVICE_ACCOUNT_EMAIL \
    --memory 2Gi \
    --cpu 2 \
    --timeout 300 \
    --set-env-vars PLAYWRIGHT_HEADLESS=true \
    --set-env-vars USE_VERTEXAI=true \
    --set-env-vars VERTEXAI_PROJECT=$PROJECT_ID \
    --set-env-vars VERTEXAI_LOCATION=$VERTEXAI_LOCATION \
    --set-env-vars PLAYWRIGHT_SCREEN_WIDTH=1440 \
    --set-env-vars PLAYWRIGHT_SCREEN_HEIGHT=900

echo "✅ Deployment Complete!"
echo "   Service URL: $(gcloud run services describe $SERVICE_NAME --platform managed --region $REGION --format 'value(status.url)')"
