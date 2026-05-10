# README.md
# Office Construction Manager Backend

This repository contains the backend API for the Office Construction Manager application. It is built with FastAPI, SQLAlchemy, and asyncpg for PostgreSQL.

## Features
- CRUD operations for construction projects
- Async database access
- JWT authentication (placeholder for future implementation)
- Docker support

## Setup

```bash
# Clone the repo
git clone https://github.com/your-org/office-construction-manager-backend.git
cd office-construction-manager-backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload
```

## API Endpoints

- `GET /api/v1/construction/` - List constructions
- `POST /api/v1/construction/` - Create a new construction
- `GET /api/v1/construction/{id}` - Retrieve a construction
- `PUT /api/v1/construction/{id}` - Update a construction
- `DELETE /api/v1/construction/{id}` - Delete a construction

## Testing

Run tests with:

```bash
pytest
```
