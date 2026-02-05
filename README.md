## Phase 2 – Multi-Service Orchestration

This phase extends the application using Docker Compose by adding a PostgreSQL database service.

### Architecture
- Flask Web Application
- PostgreSQL Database

### Features
- Multi-container orchestration using Docker Compose
- Environment variables for database configuration
- Persistent database storage using Docker volumes
- Inter-service communication between Flask and PostgreSQL
- Service scaling using Docker Compose

### Run Instructions
```bash
```
docker compose up --build
Access:

Home: http://localhost:5000

About: http://localhost:5000/about

Scaling Services
docker compose up --scale web=2
Runs multiple Flask containers behind Docker networking.

 Cleanup
docker compose down
docker system prune -a
