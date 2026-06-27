from fastapi import FastAPI 
from src.uploads.routers import upload_router




app = FastAPI(title='UploadForge API', description='An API for uploading files', version='1.0.0')


app.include_router(upload_router)