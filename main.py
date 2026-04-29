from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
import cv2
import face_recognition
import os
import numpy as np
import pickle
from datetime import datetime

app = FastAPI()

def load_encoded_data():
    with open('encoded_images.pickle', 'rb') as file:
        names, encodeList = pickle.load(file)
    return names, encodeList

# Load encoded images and names during application startup using FastAPI's dependency injection
names, encodeList = load_encoded_data()

# Function to record attendance
def record_attendance(employee_id: int, name: str):
    try:
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d %H:%M:%S")
        with open('attendance.csv', 'a') as file:
            file.write(f'{employee_id},{name},{dt}\n')
        print(f"Attendance recorded for Employee ID: {employee_id}, Name: {name}")
    except Exception as e:
        print("Error during attendance recording")
        raise e

# Function to recognize faces from the uploaded image
def recognize_faces(upload_image, names, encodeList):
    try:
        img_np = np.fromstring(upload_image, np.uint8)
        img = cv2.imdecode(img_np, cv2.IMREAD_COLOR)
        img_resize = cv2.resize(img, (0, 0), None, 0.25, 0.25)
        img_resize = cv2.cvtColor(img_resize, cv2.COLOR_BGR2RGB)

        # Finding face in the current frame
        face = face_recognition.face_locations(img_resize)
        # Encode detected face
        encodeImg = face_recognition.face_encodings(img_resize, face)

        recognized_faces = []

        # Finding matches with existing images
        for encodecurr, loc in zip(encodeImg, face):
            match = face_recognition.compare_faces(encodeList, encodecurr)
            faceDist = face_recognition.face_distance(encodeList, encodecurr)
            index_BestMatch = np.argmin(faceDist)

            if match[index_BestMatch]:
                name = names[index_BestMatch]
                y1, x2, y2, x1 = loc
                # Retaining the original image size for rectangle location
                y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
                recognized_faces.append({"name": name, "location": [x1, y1, x2, y2]})
                # Sample Employee ID (Change this with your own ID retrieval mechanism)
                employee_id = 12345
                record_attendance(employee_id, name)

        return recognized_faces
    except Exception as e:
        print("Error during facial recognition")
        raise e

# API endpoint to capture a live image from the camera and perform facial recognition
@app.get("/capture-and-recognize/")
async def capture_and_recognize_endpoint():
    try:
        recognized_faces = recognize_faces()
        return recognized_faces
    except Exception as e:
        print("Error during facial recognition")
        return {"error": "An error occurred during facial recognition"}

# API endpoint to add new employee details
@app.post("/add-employee/")
async def add_employee(employee_id: int, name: str, file: UploadFile = File(...), names=Depends(load_encoded_data)):
    try:
        # Check if the name already exists
        if name in names:
            raise HTTPException(status_code=400, detail="Employee name already exists")

        # Save the uploaded image
        contents = await file.read()
        img_np = np.fromstring(contents, np.uint8)
        img = cv2.imdecode(img_np, cv2.IMREAD_COLOR)

        # Encode the new employee image
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encodeImg = face_recognition.face_encodings(img)[0]

        # Add new employee details to the lists
        names.append(name)
        encodeList.append(encodeImg)

        # Save the updated encoded data to the serialized file
        with open('encoded_images.pickle', 'wb') as file:
            pickle.dump((names, encodeList), file)

        return {"message": "Employee details added successfully"}
    except Exception as e:
        return {"error": "An error occurred while adding employee details"}

# API endpoint to delete an existing employee details
@app.delete("/delete-employee/{name}")
async def delete_employee(name: str, names=Depends(load_encoded_data)):
    try:
        # Check if the name exists in the employee list
        if name not in names:
            raise HTTPException(status_code=404, detail="Employee not found")

        # Find the index of the employee to be deleted
        index = names.index(name)

        # Remove the employee details from the lists
        del names[index]
        del encodeList[index]

        # Save the updated encoded data to the serialized file
        with open('encoded_images.pickle', 'wb') as file:
            pickle.dump((names, encodeList), file)

        return {"message": "Employee details deleted successfully"}
    except Exception as e:
        return {"error": "An error occurred while deleting employee details"}

# ... (other existing API endpoints)
