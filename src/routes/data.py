from fastapi import FastAPI , APIRouter , Depends , UploadFile , File , Status
from fastapi_responses import JSONResponse
import os
from helpers.config import get_settings
from controllers import DataController

data_router = APIRouter(
    prefix="/data",  # Optional: Add a prefix to all routes in this router
    tags=["data"]  # Optional: Add tags for better documentation
)

@data_router.post("/upload/{projectId}") # Define a route for the health check endpoint
async def upload_data(projectId: str , file: UploadFile , settings = Depends(get_settings)):
    is_vaild = DataController().validate_file(file)
    if not is_vaild[0]:
        return JSONResponse(status_code=Status.HTTP_400_BAD_REQUEST , content={"message": is_vaild[1]})

