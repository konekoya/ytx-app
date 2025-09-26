# YTX Backend

FastAPI-based backend for processing YouTube videos. This service handles URL submissions, manages download jobs in an SQLite database, and processes videos using yt-dlp.

## Architecture

- **Framework**: FastAPI with async support
- **Database**: SQLite with SQLAlchemy ORM
- **Background Tasks**: FastAPI BackgroundTasks
- **Video Processing**: yt-dlp for YouTube video downloads

## Project Structure

```
ytx-backend/
├── src/
│   └── app/
│       ├── api/
│       │   └── v1/
│       │       ├── submit.py          # API endpoints
│       │       ├── schema.py          # Input schemas
│       │       └── schemas/
│       │           └── job.py         # Response schemas
│       ├── core/
│       │   ├── database.py            # Database configuration
│       │   └── init_db.py             # Database initialization
│       ├── models/
│       │   └── job.py                 # SQLAlchemy models
│       └── main.py                    # FastAPI application
├── ytx_app.db                         # SQLite database file
├── downloads/                         # Downloaded video files
├── requirements.txt
├── pyproject.toml
├── Dockerfile
└── README.md
```

## Database Schema

### DownloadJob Table

```sql
CREATE TABLE download_jobs (
    id VARCHAR PRIMARY KEY,           -- UUID job identifier
    url VARCHAR NOT NULL,             -- YouTube video URL
    title VARCHAR,                    -- Video title (extracted after processing)
    status VARCHAR DEFAULT 'queued', -- Job status: queued, downloading, completed, failed
    progress INTEGER DEFAULT 0,      -- Download progress (0-100)
    file_path VARCHAR,               -- Path to downloaded file
    error_message TEXT,              -- Error details if failed
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME             -- Last updated timestamp
);
```

## API Endpoints

### POST /api/v1/submit
Submit a YouTube URL for processing.

**Request Body:**
```json
{
    "url": "https://www.youtube.com/watch?v=example"
}
```

**Response:**
```json
{
    "job_id": "uuid-string",
    "url": "https://www.youtube.com/watch?v=example",
    "status": "queued"
}
```

### GET /api/v1/status/{job_id}
Get the status of a download job.

**Response:**
```json
{
    "id": "uuid-string",
    "url": "https://www.youtube.com/watch?v=example",
    "title": "Video Title",
    "status": "completed",
    "progress": 100,
    "file_path": "downloads/uuid_Video_Title.mp4",
    "error_message": null,
    "created_at": "2025-09-27T12:00:00Z",
    "updated_at": "2025-09-27T12:05:00Z"
}
```

### GET /api/v1/test-db
Test database connection and get job count.

**Response:**
```json
{
    "status": "success",
    "message": "Database connection successful",
    "jobs_count": 0
}
```

## Setup & Installation

### Prerequisites
- Python 3.11+
- pip for dependency management

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ytx-backend
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   uvicorn src.app.main:app --reload
   ```

4. **Access the API**:
   - API Base URL: `http://localhost:8000`
   - Interactive Docs: `http://localhost:8000/docs`
   - Test Database: `http://localhost:8000/api/v1/test-db`

## Database Management

The SQLite database is automatically created when you first start the application. You can inspect it using:

- **TablePlus**: Open the `ytx_app.db` file directly
- **SQLite CLI**: `sqlite3 ytx_app.db`
- **VS Code Extension**: Install "SQLite Viewer" extension

### Common SQL Queries

```sql
-- View all jobs
SELECT * FROM download_jobs ORDER BY created_at DESC;

-- Count jobs by status
SELECT status, COUNT(*) FROM download_jobs GROUP BY status;

-- Clear completed jobs
DELETE FROM download_jobs WHERE status = 'completed';
```

## Configuration

### Database Location
The SQLite database file (`ytx_app.db`) is created in the project root directory. You can modify the location in `src/app/core/database.py`.

### Download Settings
Video downloads are configured with these default settings:
- **Output Directory**: `downloads/`
- **Quality**: Best quality up to 720p
- **Filename Pattern**: `{job_id}_{title}.{ext}`

## Dependencies

- **fastapi**: Web framework
- **uvicorn**: ASGI server  
- **sqlalchemy**: ORM and database toolkit
- **yt-dlp**: YouTube video downloader
- **pydantic**: Data validation and serialization

## Future Enhancements

- **Queue System**: Replace FastAPI BackgroundTasks with Redis + Celery/RQ
- **Database**: Migrate from SQLite to PostgreSQL for production
- **File Storage**: Add cloud storage integration for downloaded files
- **Authentication**: Implement API key or JWT-based auth

## Docker

To build and run the application using Docker, use the provided `Dockerfile`. Ensure Docker is installed and running, then execute:
```
docker build -t ytx-backend .
docker run -p 8000:8000 ytx-backend
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.