<!-- # AI-Powered Storage Tier Optimization System

## Overview

An intelligent storage optimization platform that classifies files into Hot, Warm, and Cold storage tiers using Machine Learning and provides archive recommendations to reduce storage costs.

## Features

* Storage Tier Prediction (Hot, Warm, Cold)
* Random Forest Classification
* K-Means Based Label Generation
* Priority Score Ranking
* Archive Recommendations
* Cost Savings Analysis
* Interactive Dashboard
* Cloud Deployment on Render

## Tech Stack

* Python
* Pandas
* Scikit-Learn
* Flask
* Plotly
* Bootstrap
* GitHub
* Render

## Workflow

Dataset Creation
→ K-Means Clustering
→ Storage Tier Labels
→ Random Forest Training
→ Priority Score Calculation
→ Flask Dashboard
→ Cloud Deployment

## Dashboard Features

* KPI Cards
* Storage Distribution Analysis
* Cost Analysis Charts
* Top Archive Candidates
* Smart File Analyzer


## Running with Docker
docker build -t storage-tiering-app .
docker run -p 5000:5000 storage-tiering-app

## Business Impact

The system helps organizations identify underutilized files, optimize storage allocation, and reduce storage costs through intelligent archiving recommendations.

## Deployment

Live Application:
https://ai-storage-optimization-system.onrender.com/

## Author

Isha Patil -->


# AI-Powered Storage Tier Optimization System

## Overview

An intelligent storage optimization platform that classifies files into Hot, Warm, and Cold storage tiers using Machine Learning and provides archive recommendations to reduce storage costs.

## Features

* Storage Tier Prediction (Hot, Warm, Cold)
* Random Forest Classification
* K-Means Based Label Generation
* Priority Score Ranking
* Archive Recommendations
* Cost Savings Analysis
* Interactive Dashboard
* REST API (single and batch prediction, JSON responses)
* Cloud Deployment on Render

## Tech Stack

* Python
* Pandas
* Scikit-Learn
* Flask
* Plotly
* Bootstrap
* GitHub
* Render

## Workflow

Dataset Creation
→ K-Means Clustering
→ Storage Tier Labels
→ Random Forest Training
→ Priority Score Calculation
→ Flask Dashboard
→ Cloud Deployment

## Dashboard Features

* KPI Cards
* Storage Distribution Analysis
* Cost Analysis Charts
* Top Archive Candidates
* Smart File Analyzer

## REST API

Base URL: `https://ai-storage-optimization-system.onrender.com`

| Endpoint | Method | Description |
|---|---|---|
| `/api/health` | GET | Service health check |
| `/api/predict` | POST | Predict storage tier for one file |
| `/api/predict/batch` | POST | Predict storage tier for up to 1000 files |

### POST `/api/predict`

Request:
```json
{"file_size_mb": 4500, "access_frequency": 1, "days_since_last_access": 400}
```

Response (200):
```json
{
  "storage_tier": "Cold",
  "recommendation": "Archive Immediately",
  "estimated_monthly_savings": 360.0
}
```

Example:
```bash
curl -X POST https://ai-storage-optimization-system.onrender.com/api/predict \
  -H "Content-Type: application/json" \
  -d '{"file_size_mb": 4500, "access_frequency": 1, "days_since_last_access": 400}'
```

### POST `/api/predict/batch`

Request:
```json
{"files": [
  {"file_size_mb": 4500, "access_frequency": 1, "days_since_last_access": 400},
  {"file_size_mb": 300, "access_frequency": 120, "days_since_last_access": 5}
]}
```

Each result carries its `index`. An invalid entry returns an `error` for that item only; valid entries are still processed.

### Errors

Invalid input returns `400` with a JSON message, e.g. `{"error": "Missing fields: ['access_frequency']"}`.
Unknown API paths return `404`, wrong HTTP methods return `405`.

## Business Impact

The system helps organizations identify underutilized files, optimize storage allocation, and reduce storage costs through intelligent archiving recommendations.

## Deployment

Live Application:
https://ai-storage-optimization-system.onrender.com/

## Author

Isha Patil
