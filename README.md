# Dockerized Flask API – Phase 1

## Description
This project demonstrates basic Docker containerization by running a simple Flask API inside a Docker container.

## Tech Stack
- Python
- Flask
- Docker

## Setup Instructions

### Build Docker Image
```bash
docker build -t flask-api .
docker run -d -p 5001:5000 flask-web-app
http://localhost:5001