from fastapi import APIRouter
from fastapi import status
from .schema import YouTubeSubmit
import uuid

router = APIRouter()


@router.post("/submit", status_code=status.HTTP_202_ACCEPTED)
async def submit_video(payload: YouTubeSubmit):
    job_id = str(uuid.uuid4())
    return {"job_id": job_id, "url": str(payload.url), "status": "queued"}
