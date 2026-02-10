from fastapi import FastAPI , APIRouter , Depends
import os

from helpers.config import get_settings
base_router = APIRouter(
    # prefix="/api/v1",  # Optional: Add a prefix to all routes in this router
    # tags=["base"]  # Optional: Add tags for better documentation

)

@base_router.get("/") # Define a route for the root endpoint  (default is GET)
async def welcome():
    return {"message": "Welcome to the mini-rag application!"}

@base_router.get("/info") # Define a route for the health check endpoint
async def info(settings = Depends(get_settings)):
    settings = get_settings()
    return {"app": settings.APP_NAME, "version": settings.APP_VERSION}