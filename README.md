# SmartTaskManager

A containerized Task Management application built using Flask, PostgreSQL, Redis, Docker and Docker Compose.

## Project Overview

SmartTaskManager allows users to add and delete tasks. Tasks are stored permanently in PostgreSQL, while Redis is used for caching to improve performance.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript, Nginx
- **Backend:** Python, Flask, REST API
- **Database:** PostgreSQL
- **Caching:** Redis
- **Containerization:** Docker
- **Orchestration:** Docker Compose
- **Version Control:** Git and GitHub
- **CI/CD:** Jenkins (upcoming setup)

## Project Architecture

The application consists of four containers:

1. Frontend – serves the web interface.
2. Backend – handles API requests.
3. PostgreSQL – stores task data.
4. Redis – caches task data.

## Project Setup

### 1. Clone the repository

```powershell
git clone https://github.com/ShifaSaeed/SmartTaskManager.git
cd SmartTaskManager
```

### 2. Create environment file

```powershell
Copy-Item .env.example .env
```

Update the password inside `.env` if needed.

### 3. Build and start containers

```powershell
docker compose up --build -d
```

### 4. Open the application

- Frontend: http://localhost:8080
- Backend API: http://localhost:5000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## Useful Docker Commands

Check running containers:

```powershell
docker compose ps
```

View logs:

```powershell
docker compose logs
```

Stop application containers:

```powershell
docker compose down
```

Note: Do not use `docker compose down -v` if you want to preserve database volumes and stored tasks.

## Future Improvements

- Jenkins CI/CD pipeline
- Automated testing
- Automated Docker image builds
- GitHub-triggered deployments