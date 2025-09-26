from fastapi import FastAPI
from .api.v1.submit import router as submit_router
from .core.init_db import init_db

app = FastAPI()

app.include_router(submit_router, prefix="/api/v1")


# Initialize the database on startup
@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/")
async def root():
    return {"message": "YTX Backend is running!"}
