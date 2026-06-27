# 🚀 UploadForge API

> **An asynchronous file upload service built with FastAPI, featuring background processing, file validation, unique file storage, and automatic upload logging.**

![Python](https://img.shields.io/badge/Python-3.13+-blue?style=for-the-badge\&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.138-green?style=for-the-badge\&logo=fastapi)
![Async](https://img.shields.io/badge/Async-Enabled-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-orange?style=for-the-badge)

---

# ✨ Overview

UploadForge API is a lightweight backend service that demonstrates how modern applications handle file uploads professionally.

Instead of simply receiving a file, the API validates it, stores it using a unique filename, performs background processing, and maintains upload logs without blocking the client response.

This project focuses on understanding the complete lifecycle of a file upload in FastAPI.

---

# 🔥 Features

* 📤 Asynchronous file uploads
* 📁 Automatic upload directory creation
* 📝 Upload logging using Background Tasks
* 🛡 File extension validation
* 📏 Maximum file size validation (5 MB)
* 🆔 UUID-based unique filenames
* 📂 Binary file handling
* ⚡ FastAPI async endpoints
* 📚 Automatic Swagger documentation

---

# 🛠 Tech Stack

* Python
* FastAPI
* Pydantic
* Pathlib
* UUID
* BackgroundTasks
* Uvicorn

---

# 📂 Project Structure

```text
UploadForge-API/
│
├── uploaded_files/
│
├── src/
│   ├── uploads/
│   │   ├── controllers.py
│   │   ├── routers.py
│   │   ├── schemas.py
│   │   └── __init__.py
│   │
│   └── utils/
│       ├── settings.py
│       └── __init__.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/whoismehfooz/UploadForge-API.git
```

Move into the project

```bash
cd UploadForge-API
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows

```powershell
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the server

```bash
fastapi dev main.py
```

---

# 📤 Upload Endpoint

## Upload File

**POST**

```
/uploads/
```

### Request

Use **multipart/form-data**

| Field | Type |
| ----- | ---- |
| file  | File |

---

# ✅ Successful Response

```json
{
    "message": "File uploaded successfully.",
    "filename": "6c65747f-2b0d-4f4f-90f7-5b55d5f979da.png",
    "content_type": "image/png",
    "size": 20060
}
```

---

# 🛡 Validation

The API validates:

* Allowed file extensions
* Maximum upload size (5 MB)

Supported file types

* .txt
* .pdf
* .doc
* .jpg
* .jpeg
* .png
* .gif

---

# ⚡ Background Processing

After a successful upload:

* The client immediately receives a response.
* Upload logging runs in the background.
* The uploaded file information is appended to `upload.log`.

This keeps the API responsive while performing additional work asynchronously.

---

# 📝 Upload Log Example

```text
==================================================
Filename     : 6c65747f-2b0d-4f4f-90f7-5b55d5f979da.png
Content Type : image/png
Size         : 20060 Bytes
Status       : Uploaded Successfully
==================================================
```

---

# 🧠 Concepts Practiced

* Async API Development
* UploadFile
* File Handling
* Binary File Writing
* Pathlib
* UUID
* Background Tasks
* Response Models
* File Validation
* HTTP Exceptions

---

# 📌 Future Improvements

* Drag & Drop Uploads
* Multiple File Upload Support
* Cloud Storage (AWS S3)
* Image Compression
* Thumbnail Generation
* Virus Scanning
* File Metadata Extraction
* Download Endpoint
* File Delete Endpoint
* User Authentication

---

# 👨‍💻 Author

**Mehfooz**

Backend Developer Journey 🚀

---

## ⭐ If you found this project helpful, consider giving it a star!
