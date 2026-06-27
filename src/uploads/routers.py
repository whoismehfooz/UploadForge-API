from fastapi import APIRouter , UploadFile, File, BackgroundTasks , status
from src.uploads.controllers import upload_file_controller
from src.uploads.schemas import UploadResponseSchema



upload_router = APIRouter(prefix='/uploads', tags=['uploads'])


@upload_router.post('/',response_model=UploadResponseSchema, status_code=status.HTTP_200_OK)
async def upload_file_endpoint(file:UploadFile = File(...), background_tasks: BackgroundTasks = None):
    return await upload_file_controller(file, background_tasks)