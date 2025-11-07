# Flask Advertisement API

## Description
REST API for managing advertisements built with Flask.

## Features
- Create new advertisements (POST /ads)
- Get all advertisements (GET /ads) 
- Get specific advertisement (GET /ads/<id>)
- Update advertisements (PUT /ads/<id>)
- Delete advertisements (DELETE /ads/<id>)

## Required Fields
- title (string)
- description (string)
- owner (string)
- created_date (auto-generated)
- id (auto-generated)

## Running the Application
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install Flask

# Run the application
python app.py