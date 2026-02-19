# MoodleMind AI Mentor

An AI-powered academic mentor system that transforms Moodle from a passive file repository into a proactive learning assistant using Google Cloud's Vertex AI platform.

## Features

- **Gap Radar**: Identifies student knowledge gaps by analyzing performance data
- **Smart Study Planner**: Generates personalized study schedules based on gaps and available time
- **Practice Generator**: Creates targeted practice questions for weak areas
- **Course Assistant**: Provides course-specific Q&A using RAG architecture

## Setup

### Prerequisites

- Python 3.9 or higher
- Google Cloud Platform account with Vertex AI enabled
- Google Cloud credentials JSON file

### Installation

1. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure Google Cloud credentials:
   - Copy `config.example.json` to `config.json`
   - Update with your GCP project details
   - Set `GOOGLE_APPLICATION_CREDENTIALS` environment variable to point to your credentials JSON file

### Configuration

Create a `.env` file with:
```
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/credentials.json
GCP_PROJECT_ID=your-project-id
GCP_REGION=us-central1
```

## Project Structure

```
moodlemind-ai-mentor/
├── src/                    # Source code
│   ├── data_ingestion/    # Document parsing and ingestion
│   ├── rag/               # RAG processing layer
│   └── agents/            # AI agent features
├── tests/                 # Test files
├── data/                  # Data directory
│   └── demo/             # Demo environment data
├── config.json           # Vertex AI configuration
└── requirements.txt      # Python dependencies
```

## Usage

Coming soon...

## Development

Run tests:
```bash
pytest tests/
```

Run property-based tests:
```bash
pytest tests/ -m property
```
