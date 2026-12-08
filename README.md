# Healthcare No-Show Risk API

Portfolio project by **Maneesh Polavarapu** showing a small FastAPI service that scores appointment no-show risk from scheduling features.

## What it shows
- FastAPI REST endpoint with typed request/response models
- Transparent rule-based risk scoring that can be replaced by a trained ML model
- Unit tests for scoring behaviour
- Docker packaging

## Tech stack
Python, FastAPI, Pydantic, Docker, REST APIs

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`.

## Example request
```json
{
  "age": 42,
  "days_until_appointment": 21,
  "previous_no_shows": 2,
  "reminder_sent": false,
  "distance_miles": 18.5
}
```

This is a portfolio demonstration using synthetic logic, not a clinical decision tool.
