from fastapi import APIRouter, Depends
from fastapi import status
from sqlalchemy.orm import Session
from .schema import YouTubeSubmit
from ...core.database import get_db
from ...models.job import DownloadJob
import uuid

router = APIRouter()


# Test endpoint to verify database connection
@router.get("/test-db")
async def test_database(db: Session = Depends(get_db)):
    """Test database connection"""
    try:
        # Try to query the database (will be empty but should work)
        jobs_count = db.query(DownloadJob).count()
        return {
            "status": "success",
            "message": "Database connection successful",
            "jobs_count": jobs_count,
        }
    except Exception as e:
        return {"status": "error", "message": f"Database connection failed: {str(e)}"}


@router.post("/submit", status_code=status.HTTP_202_ACCEPTED)
async def submit_video(payload: YouTubeSubmit):
    job_id = str(uuid.uuid4())
    return {"job_id": job_id, "url": str(payload.url), "status": "queued"}
