from fastapi import FastAPI
from .api.v1.hello import router as hello_router
from .api.v1.submit import router as submit_router

app = FastAPI()

app.include_router(hello_router, prefix="/api/v1")
app.include_router(submit_router, prefix="/api/v1")
