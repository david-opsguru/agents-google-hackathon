# MoodleMind Setup Instructions

## Step 1: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 3: Configure Google Cloud Credentials

### Option A: Using Service Account Key (Recommended for Development)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Navigate to "IAM & Admin" > "Service Accounts"
3. Create a new service account or select an existing one
4. Click "Keys" > "Add Key" > "Create new key" > "JSON"
5. Download the JSON key file
6. Save it securely (e.g., `~/.gcp/moodlemind-credentials.json`)

### Option B: Using Application Default Credentials

```bash
gcloud auth application-default login
```

## Step 4: Set Up Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and update with your values:
```
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/credentials.json
GCP_PROJECT_ID=your-project-id
GCP_REGION=us-central1
VERTEX_AI_LOCATION=us-central1
```

## Step 5: Configure Vertex AI Settings

1. Copy the example config file:
```bash
cp config.example.json config.json
```

2. Edit `config.json` and update with your GCP project details:
```json
{
  "gcp_project_id": "your-actual-project-id",
  "gcp_region": "us-central1",
  ...
}
```

## Step 6: Enable Required Google Cloud APIs

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable compute.googleapis.com
```

## Step 7: Verify Installation

Run the configuration test:
```bash
pytest tests/test_config.py -v
```

## Step 8: Set Up Vertex AI Vector Search (Optional for MVP)

For production use, you'll need to create a Vector Search index:

```bash
# This will be automated in future versions
# For now, the system can work in demo mode without Vector Search
```

## Troubleshooting

### Issue: "Could not find credentials"
- Ensure `GOOGLE_APPLICATION_CREDENTIALS` points to a valid JSON key file
- Verify the service account has necessary permissions (Vertex AI User, Storage Object Viewer)

### Issue: "Project not found"
- Verify `GCP_PROJECT_ID` in `.env` matches your actual GCP project ID
- Ensure you have access to the project

### Issue: "API not enabled"
- Run: `gcloud services enable aiplatform.googleapis.com`

## Next Steps

Once setup is complete, you can:
1. Run the test suite: `pytest tests/`
2. Ingest demo data: `python -m src.main ingest` (coming soon)
3. Start using MoodleMind features

## Demo Mode

The system is configured to run in demo mode by default, which:
- Uses local files instead of Moodle API
- Works without Vector Search setup
- Allows immediate testing and development

To disable demo mode, edit `config.json`:
```json
{
  "demo_mode": {
    "enabled": false
  }
}
```
