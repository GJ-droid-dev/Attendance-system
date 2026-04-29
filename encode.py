import cv2
import face_recognition
import os
import numpy as np
import pickle
from concurrent.futures import ThreadPoolExecutor

def encode_image(image_path):
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    encode_img = face_recognition.face_encodings(img)[0]
    return encode_img

def encode_images(images_path, output_file):
    images = []
    names = []

    List = os.listdir(images_path)
    image_paths = [os.path.join(images_path, name) for name in List]

    with ThreadPoolExecutor() as executor:
        encoded_images = list(executor.map(encode_image, image_paths))

    names = [os.path.splitext(os.path.basename(path))[0] for path in image_paths]

    with open(output_file, 'wb') as file:
        pickle.dump((names, encoded_images), file)

    print("Encoding completed and saved to", output_file)

# Usage example:
if __name__ == "__main__":
    images_path = 'C:\\Users\\jangr\\Documents\\Attendance System\\Images'
    output_file = 'encoded_images.pickle'
    encode_images(images_path, output_file)
