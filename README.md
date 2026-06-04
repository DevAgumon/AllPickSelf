# AllPickSelf

AllPickSelf is a personal portfolio continuation of the AllPick team project.

## Overview

- Service: B2C shopping mall inspired by Kakao Shopping
- Frontend: React + Vite
- Backend: Spring Boot
- AI server: FastAPI recommendation server
- Goal: continue the team project as a deployable portfolio project

## Source Projects

- Spring backend: https://github.com/BeanCan0325/AP-Spring
- React frontend: https://github.com/BeanCan0325/AP-React
- FastAPI recommendation server: https://github.com/BeanCan0325/AP-FastAPI

## Monorepo Layout

```text
AllPickSelf/
├── Front/
├── Back/
│   └── AP-Spring/
├── AI/
│   └── AP-FastAPI/
└── docs/
```

## Local Development

Before running each app, copy the example configuration files and fill only your local values.

```powershell
Copy-Item Back/AP-Spring/src/main/resources/application.properties.example Back/AP-Spring/src/main/resources/application.properties
Copy-Item Front/.env.example Front/.env
Copy-Item AI/AP-FastAPI/.env.example AI/AP-FastAPI/.env
```

### Frontend

```powershell
cd Front
npm install
npm run dev
```

### Spring Backend

```powershell
cd Back/AP-Spring
./gradlew.bat bootRun
```

### FastAPI Server

```powershell
cd AI/AP-FastAPI
python -m venv .venv
./.venv/Scripts/Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

## Docker Compose

The monorepo includes a local Docker Compose setup for deployment practice.

```powershell
docker compose up --build
```

Local service URLs:

- Frontend: http://localhost:3000
- Spring backend: http://localhost:8080
- FastAPI server: http://localhost:8000
- Swagger UI: http://localhost:8080/swagger-ui/index.html

The Compose setup starts MySQL and Redis containers for the backend. Real production secrets should be supplied through deployment environment variables, not committed files.

## Notes

- This repository is intended for portfolio development and deployment practice.
- Secrets and local environment files must not be committed.
- Team-project contributions and personal follow-up work should be documented separately.
- Runtime configuration files such as `application.properties` and `.env` are intentionally excluded.
