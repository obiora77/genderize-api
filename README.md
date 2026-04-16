# HNG Backend Stage 0 Task Genderize Classification API

A FastAPI service that integrates with the [Genderize API](https://genderize.io) to classify names.

## Features
- GET /api/classify?name={name}
- Extracts gender, probability, and count (renamed to sample_size)
- Computes is_confident when probability >= 0.7 AND sample_size >= 100
- Adds processed_at timestamp (UTC, ISO 8601)
- Handles edge cases: missing name, invalid type, no prediction
- CORS enabled (Access-Control-Allow-Origin: *)

## Requirements
- Python 3.11 or newer
- `fastapi==0.110.0`
- `uvicorn==0.29.0`
- `httpx==0.27.0`

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Success Response
```json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-01T12:00:00Z"
  }
}
```