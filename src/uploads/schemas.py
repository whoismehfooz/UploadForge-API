from pydantic import BaseModel
from typing import List



class UploadResponseSchema(BaseModel):
    message: str 
    filename:str
    content_type:str
    size:int

    