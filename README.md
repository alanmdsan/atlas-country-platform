# Atlas — Country Data Platform

A full-stack application for synchronizing, storing, and exploring country data through a REST API and a responsive web interface.

The platform retrieves country information from an external API, persists it in PostgreSQL, and provides searchable, paginated access through a FastAPI backend and a React frontend.

## Features

- **External API integration:** asynchronously retrieves country data using pagination.
- **Data normalization:** transforms external API responses into a consistent internal data structure.
- **Database persistence:** stores country information in PostgreSQL.
- **Data synchronization:** supports repeatable synchronization with conflict handling.
- **REST API:** provides endpoints for listing and searching countries.
- **Pagination:** supports configurable page sizes and metadata.
- **Search:** filters countries by name.
- **Responsive interface:** displays country information in a responsive card-based layout.
- **Automated tests:** covers API endpoints and service-level behavior.

## Tech Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- HTTPX
- Typer
- Pytest

### Frontend

- React 19
- TypeScript
- Vite
- CSS

### Infrastructure

- Docker
- Docker Compose

## Architecture

The project is organized as a monorepo containing the backend and frontend applications.

```text
atlas-country-platform/
├── app/
│   ├── api/              # API routes and dependencies
│   ├── cli/              # CLI commands
│   ├── core/             # Application configuration
│   ├── database/         # Database connection and base
│   ├── models/           # SQLAlchemy models
│   ├── repositories/     # Database access
│   ├── schemas/          # API schemas
│   └── services/         # Business logic and external API integration
├── alembic/              # Database migrations
├── tests/                # Backend tests
├── frontend/             # React + TypeScript application
├── docker-compose.yml
├── requirements.txt
└── README.md
```

The backend follows a layered architecture:

- **API layer:** handles HTTP requests and responses.
- **Service layer:** contains business logic and data normalization.
- **Repository layer:** manages database operations.
- **External API client:** handles asynchronous communication with the country data provider.

## Prerequisites

Make sure you have the following installed:

- Python 3.12+
- Node.js 22+
- npm
- Docker and Docker Compose
- Git

You will also need valid credentials for the external country data API.

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd atlas-country-platform
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
REST_COUNTRIES_BASE_URL=<YOUR_API_BASE_URL>
REST_COUNTRIES_API_KEY=<YOUR_API_KEY>
DATABASE_URL=postgresql+psycopg://atlas_user:atlas_password@localhost:5433/atlas
```

Replace the API placeholders with the URL and API key provided by your country data API provider.

**Important:** Never commit your `.env` file or expose API credentials.

### 3. Start the database

Start PostgreSQL using Docker Compose:

```bash
docker compose up -d db
```

The database will be available on port `5433` on your local machine.

### 4. Set up the Python environment

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

### 5. Run database migrations

Apply the existing Alembic migrations:

```bash
alembic upgrade head
```

### 6. Synchronize country data

Run the synchronization command:

```bash
python -m app.cli.main sync-countries
```

The command retrieves country data from the external API, normalizes the records, and persists them in PostgreSQL.

### 7. Start the backend

Run the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 8. Start the frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Vite will display the local URL in the terminal, typically:

```text
http://localhost:5173
```

## API Endpoints

| Method | Endpoint                             | Description       |
| ------ | ------------------------------------ | ----------------- |
| GET    | `/api/v1/health`                     | Health check      |
| GET    | `/api/v1/countries/`                 | List countries    |
| GET    | `/api/v1/countries/?search=brazil`   | Search countries  |
| GET    | `/api/v1/countries/?page=2&limit=10` | Paginated results |

### Example response

```json
{
  "data": [
    {
      "code": "BR",
      "external_id": "example-id",
      "name": "Brazil",
      "official_name": "Federative Republic of Brazil",
      "capital": ["Brasília"],
      "region": "Americas",
      "subregion": "South America",
      "population": 203080756,
      "area": 8515767,
      "flag": "🇧🇷"
    }
  ],
  "pagination": {
    "total": 254,
    "page": 1,
    "limit": 10,
    "total_pages": 26
  }
}
```

The values above illustrate the response structure.

## Running Tests

Make sure the Python virtual environment is activated.

Run the backend test suite:

```bash
pytest -v
```

## Frontend Validation

From the `frontend` directory:

Build the production application:

```bash
npm run build
```

Run ESLint:

```bash
npm run lint
```

## Database Management

To stop the PostgreSQL container:

```bash
docker compose down
```

To stop the container and remove the persisted database volume:

```bash
docker compose down -v
```

**Warning:** The second command permanently removes the local PostgreSQL data volume.

---

## Project Goals

Atlas was developed to demonstrate practical full-stack engineering skills, including:

- Designing a layered backend architecture.
- Integrating asynchronous external APIs.
- Implementing database persistence and migrations.
- Building searchable and paginated REST endpoints.
- Developing a typed React application.
- Writing automated backend tests.
- Managing local development infrastructure with Docker.
