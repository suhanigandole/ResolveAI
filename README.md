# ResolveAI

**Intelligent IT Service Desk and Incident Management Platform**

ResolveAI is a Python-based IT service desk application designed to manage IT support tickets and incident records. It currently provides a REST API built with FastAPI and PostgreSQL database integration.

## Current Features

- Create IT support tickets.
- Retrieve all tickets.
- Retrieve individual tickets by ID.
- Update ticket information and status.
- Delete tickets.
- Store ticket records persistently in PostgreSQL.
- Interactive API documentation using Swagger UI.
- Database health-check endpoint.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Psycopg 3
- Pydantic
- Uvicorn
- python-dotenv

## Project Structure

```text
ResolveAI/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── tickets.py
│   │   ├── core/
│   │   ├── db/
│   │   │   └── database.py
│   │   ├── ml/
│   │   ├── models/
│   │   │   └── ticket.py
│   │   ├── rag/
│   │   ├── schemas/
│   │   │   └── ticket.py
│   │   └── main.py
│   └── __init__.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── .env  (local only; not committed)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/suhanigandole/ResolveAI.git
cd ResolveAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```text
resolveai_db
```

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/resolveai_db
```

Replace `YOUR_PASSWORD` with your own PostgreSQL password.

### 5. Run the application

```bash
python -m uvicorn backend.app.main:app --reload
```

## API Documentation

After starting the backend, open:

- Swagger UI: http://127.0.0.1:8000/docs
- Home: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Database health: http://127.0.0.1:8000/database-health

## Ticket Management Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tickets/` | Retrieve all tickets |
| POST | `/api/tickets/` | Create a ticket |
| GET | `/api/tickets/{ticket_id}` | Retrieve a ticket |
| PATCH | `/api/tickets/{ticket_id}` | Update a ticket |
| DELETE | `/api/tickets/{ticket_id}` | Delete a ticket |

## Future Development

Planned enhancements include:

- User authentication and role-based access.
- Machine learning-based ticket classification.
- SLA breach risk prediction.
- Similar incident retrieval.
- GenAI-powered IT support assistant.
- Retrieval-Augmented Generation (RAG).
- Analytics dashboard and frontend.

## Project Status

**Current stage:** FastAPI backend and PostgreSQL ticket management.

This project is under active development.

## Author

Developed as a practical Python backend and AI engineering portfolio project.

## Phase 4: Authentication and RBAC

- User registration and login
- Secure password hashing using Argon2id
- JWT-based authentication
- Current user profile endpoint
- Role-based access control
- Employee, Support and Admin roles
- Protected ticket management APIs
- PostgreSQL user management