# Dockerized Microservices-Based Vehicle Application

## Project Overview

Vehicle World is a Dockerized microservices-based web application developed using Python Flask, HTML and CSS.

The application provides separate vehicle collections for cars and bikes through independent REST APIs, integrated with a frontend application.

The complete application is deployed using Docker Compose.

## Architecture

The application consists of three independent services:

1. **Frontend** – Displays the Vehicle World home page and vehicle collections.
2. **Cars API** – Provides car information through REST API endpoints.
3. **Bikes API** – Provides bike information through REST API endpoints.

### Architecture Flow

```text
                 User Browser
                      |
                      |
                Frontend App
                 Flask :5000
                      |
             Docker Network
                /        \
               /          \
          Cars API       Bikes API
          :5001           :5002
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python Flask | Application and REST APIs |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Linux | Development environment |
| HTML/CSS | Frontend UI |
| Docker Bridge Network | Container communication |

## Project Structure

```text
vehicle-app/
│
├── frontend/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   ├── templates/
│   │   ├── index.html
│   │   └── vehicles.html
│   └── static/
│       └── images/
│
├── cars-api/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── bikes-api/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
└── docker-compose.yml
```

## Application Features

- Vehicle World homepage.
- Separate car and bike collections.
- Independent Cars and Bikes REST APIs.
- Dockerized frontend and backend services.
- Container-to-container communication.
- Vehicle images displayed in frontend.

## Docker Implementation

### Build and Start Containers

```bash
docker compose up -d --build
```

### Check Running Containers

```bash
docker compose ps
```

### Check Docker Images

```bash
docker images
```

### View Application Logs

```bash
docker compose logs -f
```

### Stop Containers

```bash
docker compose down
```

## Application Access

| Service | URL |
|---|---|
| Frontend | http://localhost:8080 |
| Cars API | http://localhost:5001/cars |
| Bikes API | http://localhost:5002/bikes |

## Docker Networking

A custom Docker bridge network is configured using Docker Compose.

The frontend communicates with the backend services through the Docker network.

## Project Outcome

Successfully built and deployed a multi-container microservices application using Docker Compose.

This project provided practical experience in Docker image creation, container lifecycle management, networking and microservices deployment.

## Future Enhancements

- Integrate user registration and login.
- Implement PostgreSQL database.
- Extend into a three-tier architecture.
- Deploy application on Azure Container Apps.
- Implement CI/CD using GitHub Actions.

---
