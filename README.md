# Incident Management API

A simple, containerized REST API for tracking incidents, built with FastAPI, SQLAlchemy, and PostgreSQL.

## How to Run

This project is fully containerized with Docker.

### Prerequisites
- Docker
- Docker Compose

### 1. Configure Environment
Copy and rename .env.example to .env.

```bash
cp .env.example .env
```

Open .env and set your custom values

### 2. Build and Run
From the project root, run:
```bash
docker-compose up --build
```
The API will be available at `http://localhost:8000`.

## API Endpoints

The interactive Swagger UI documentation is available at `http://localhost:8000/docs`.

### Create an Incident
- **Endpoint:** `POST /incidents/`
- **Description:** Creates a new incident.
- **Example Request Body:**
  ```json
  {
    "description": "Report from Monitoring System XYZ failed to upload.",
    "source": "monitoring"
  }
  ```

### Get Incidents
- **Endpoint:** `GET /incidents/`
- **Description:** Retrieves a list of all incidents.
- **Example with Filter:** `GET /incidents/?status=open`

### Update Incident Status
- **Endpoint:** `PATCH /incidents/{incident_id}`
- **Description:** Updates the status of an existing incident.
- **Example Request Body:**
  ```json
  {
    "status": "investigating"
  }
  ```