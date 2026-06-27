import uuid
from fastapi import UploadFile, BackgroundTasks , HTTPException, status
from pathlib import Path

UPLOAD_DIR = Path('uploaded_files')

ALLOWED_FILE_EXTENSIONS = {
    '.txt',
    '.pdf',
    '.doc',
    '.jpg',
    '.jpeg',
    '.png',
    '.gif',

}

ALLOWED_EXTENSIONS = ', '.join(sorted(ALLOWED_FILE_EXTENSIONS))

MAX_FILE_SIZE = 5*1024*1024


def log_upload(
    filename: str,
    content_type: str,
    size: int
):
    with open("upload.log", "a") as log_file:
        log_file.write("=" * 50 + "\n")
        log_file.write(f"Filename     : {filename}\n")
        log_file.write(f"Content Type : {content_type}\n")
        log_file.write(f"Size         : {size} Bytes\n")
        log_file.write("Status       : Uploaded Successfully\n")
        log_file.write("=" * 50 + "\n\n")


async def upload_file_controller(file: UploadFile,background_tasks: BackgroundTasks):

    file_bytes = await file.read()

    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in ALLOWED_FILE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'File type {file_extension} is not allowed. Allowed types are: {ALLOWED_EXTENSIONS}'
        )
    
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'The maximum allowed file size is 5MB.'
        )
    
    UPLOAD_DIR.mkdir(exist_ok=True)

    unique_filename = f"{uuid.uuid4()}{Path(file_extension).suffix}"
    
    upload_path = UPLOAD_DIR / unique_filename

    with open(upload_path, "wb") as f:
        f.write(file_bytes)

    background_tasks.add_task(
        log_upload,
        unique_filename,
        file.content_type,
        len(file_bytes)
    )

    return {
        "message": "File uploaded successfully",
        "filename": unique_filename,
        "content_type": file.content_type,
        "size": len(file_bytes)
    }