from flask import Flask, request, jsonify
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import os

app = Flask(__name__)

# Load the trained VGG16 model
MODEL_PATH = "vgg16_lung_cancer.h5"
model = load_model(MODEL_PATH)

# Define image size for preprocessing
IMG_SIZE = (224, 224)

def preprocess_image(img_path):
    """Load and preprocess the image for VGG16 model."""
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    img_array /= 255.0  # Normalize to [0,1]
    return img_array

@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint to predict lung cancer from a CT scan image."""
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    
    # Save the uploaded file
    file_path = "temp_scan.jpg"
    file.save(file_path)
    
    # Preprocess and predict
    img_array = preprocess_image(file_path)
    prediction = model.predict(img_array)
    
    # Assuming binary classification: [Cancerous, Non-Cancerous]
    result = "Cancer Detected" if prediction[0][0] > 0.5 else "No Cancer Detected"
    
    return jsonify({"prediction": result, "confidence": float(prediction[0][0])})

if __name__ == '__main__':
    app.run(debug=True)
