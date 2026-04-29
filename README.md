# CV Attendance System

A computer vision-based employee attendance system that uses facial recognition to automatically record attendance. Built with FastAPI and the `face_recognition` library.

## Features

- **Face Encoding** — Pre-process and encode employee face images for fast recognition
- **Live Recognition** — Recognize faces from uploaded images and log attendance automatically
- **REST API** — Manage employees and trigger recognition via HTTP endpoints
- **Attendance Logging** — Records employee ID, name, and timestamp to a CSV file

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — Web framework for the REST API
- [face_recognition](https://github.com/ageitgey/face_recognition) — Face detection and recognition
- [OpenCV](https://opencv.org/) — Image processing
- [NumPy](https://numpy.org/) — Numerical operations

## Project Structure

```
├── main.py              # FastAPI application and API endpoints
├── encode.py            # Script to encode employee face images
├── Images/              # Directory for employee face images (one image per employee)
├── attendance.csv       # Attendance log (auto-generated)
└── encoded_images.pickle  # Serialized face encodings (auto-generated)
```

## Prerequisites

- Python 3.8+
- [CMake](https://cmake.org/) (required by `dlib` which `face_recognition` depends on)
- A C++ compiler (e.g. Visual Studio Build Tools on Windows)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/jangr/cv-attendance-system.git
   cd cv-attendance-system
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn opencv-python face_recognition numpy
   ```

## Usage

### Step 1 — Add employee images

Place one clear face photo per employee in the `Images/` folder. Name each file after the employee (e.g. `John_Doe.jpg`).

### Step 2 — Encode faces

Run the encoding script to generate `encoded_images.pickle`:

```bash
python encode.py
```

### Step 3 — Start the API server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive docs: `http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/capture-and-recognize/` | Recognize faces and record attendance |
| `POST` | `/add-employee/` | Add a new employee with their face image |
| `DELETE` | `/delete-employee/{name}` | Remove an employee by name |

### POST `/add-employee/`

| Parameter | Type | Description |
|-----------|------|-------------|
| `employee_id` | `int` | Unique employee identifier |
| `name` | `str` | Employee name |
| `file` | `UploadFile` | Face image file |

## Attendance Log

Attendance is recorded in `attendance.csv` with the following format:

```
employee_id,name,timestamp
12345,John_Doe,2024-01-15 09:32:10
```

## License

This project is licensed under the MIT License.
