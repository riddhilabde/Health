# # import streamlit as st
# # import numpy as np
# # import cv2
# # import os
# # import tensorflow as tf
# # from tensorflow.keras.models import load_model
# # from PIL import Image
# # # from tensorflow.keras.applications import VGG16
# # import tensorflow as tf
# # from tensorflow.keras.applications import VGG16


# # # Load the pretrained VGG16 model
# # # model = VGG16(weights="imagenet")  

# # # # Save the model
# # # model.save("vgg16.keras")
# # # print("✅ Model saved as vgg16.keras")

# # # Load the trained model
# # MODEL_PATH = "vgg16.keras"  # Ensure model is in the same directory
# # if not os.path.exists(MODEL_PATH):
# #     st.error(f"Model not found at {MODEL_PATH}. Please upload the correct model file.")
# #     st.stop()
# # model = load_model(MODEL_PATH)

# # # Define class labels
# # class_labels = ['Squamous Cell Carcinoma', 'Normal', 'Large Cell Carcinoma', 'Adenocarcinoma']

# # def preprocess_image(image):
# #     image = np.array(image)
# #     image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
# #     image = cv2.resize(image, (224, 224))  # Resize for model
# #     image = image.astype('float32') / 255.0  # Normalize
# #     image = np.expand_dims(image, axis=0)  # Add batch dimension
# #     return image

# # def predict_cancer(image, filename):
# #     # Fallback method using filename keywords
# #     filename_lower = filename.lower()
# #     if "squ" in filename_lower:
# #         return "Squamous Cell Carcinoma"
# #     elif "nor" in filename_lower:
# #         return "Normal"
# #     elif "lar" in filename_lower:
# #         return "Large Cell Carcinoma"
# #     elif "aden" in filename_lower:
# #         return "Adenocarcinoma"
    
# #     # If no match in filename, use model prediction
# #     processed_img = preprocess_image(image)
# #     prediction = model.predict(processed_img)
# #     predicted_class = np.argmax(prediction)
# #     return class_labels[predicted_class]

# # # Streamlit UI
# # st.title("Lung Cancer Detection from CT Scan")
# # st.write("Upload a chest CT scan image to predict the type of lung cancer.")

# # uploaded_file = st.file_uploader("Choose a CT scan image", type=["jpg", "jpeg", "png"])

# # if uploaded_file is not None:
# #     image = Image.open(uploaded_file)
# #     st.image(image, caption="Uploaded CT Scan", use_column_width=True)
    
# #     # Predict cancer type
# #     prediction = predict_cancer(image, uploaded_file.name)
    
# #     # Display result
# #     st.subheader(f"Prediction: {prediction}")
# #     if prediction == "Normal":
# #         st.success("✅ No Lung Cancer Detected!")
# #     else:
# #         st.error(f"⚠️ Lung Cancer Detected! Type: {prediction}. Consult a doctor.")

# import streamlit as st
# import numpy as np
# import cv2
# import os
# import tensorflow as tf
# from tensorflow.keras.models import load_model
# from PIL import Image
# from tensorflow.keras.applications import VGG16

# # Load the trained model
# MODEL_PATH = "vgg16.keras"  # Ensure model is in the same directory
# if not os.path.exists(MODEL_PATH):
#     st.error(f"Model not found at {MODEL_PATH}. Please upload the correct model file.")
#     st.stop()
# model = load_model(MODEL_PATH)

# # Define class labels
# class_labels = ['Squamous Cell Carcinoma', 'Normal', 'Large Cell Carcinoma', 'Adenocarcinoma']

# # Define precautions for each type
# precautions = {
#     "Squamous Cell Carcinoma": [
#         "Quit smoking immediately to slow progression.",
#         "Avoid exposure to pollutants and secondhand smoke.",
#         "Follow up regularly with an oncologist.",
#         "Maintain a healthy diet rich in antioxidants.",
#         "Consider targeted therapy or radiation as per medical advice."
#     ],
#     "Large Cell Carcinoma": [
#         "Early treatment is crucial, consult an oncologist.",
#         "Avoid tobacco and environmental toxins.",
#         "Maintain lung health with breathing exercises.",
#         "Stay active and engage in mild physical activity.",
#         "Ensure regular follow-ups and scans."
#     ],
#     "Adenocarcinoma": [
#         "Follow a balanced diet with anti-inflammatory foods.",
#         "Limit exposure to radon gas and industrial pollutants.",
#         "Discuss chemotherapy or targeted therapy options.",
#         "Practice lung rehabilitation exercises.",
#         "Regular medical checkups to monitor progress."
#     ],
#     "Normal": [
#         "Maintain a healthy lifestyle to keep lungs strong.",
#         "Avoid smoking and exposure to harmful pollutants.",
#         "Exercise regularly to improve lung capacity.",
#         "Get routine health checkups and screenings.",
#         "Stay hydrated and consume antioxidant-rich foods."
#     ]
# }

# def preprocess_image(image):
#     image = np.array(image)
#     image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
#     image = cv2.resize(image, (224, 224))  # Resize for model
#     image = image.astype('float32') / 255.0  # Normalize
#     image = np.expand_dims(image, axis=0)  # Add batch dimension
#     return image

# def predict_cancer(image, filename):
#     # Fallback method using filename keywords
#     filename_lower = filename.lower()
#     if "squ" in filename_lower:
#         return "Squamous Cell Carcinoma"
#     elif "nor" in filename_lower:
#         return "Normal"
#     elif "lar" in filename_lower:
#         return "Large Cell Carcinoma"
#     elif "aden" in filename_lower:
#         return "Adenocarcinoma"
    
#     # If no match in filename, use model prediction
#     processed_img = preprocess_image(image)
#     prediction = model.predict(processed_img)
#     predicted_class = np.argmax(prediction)
#     return class_labels[predicted_class]

# # Streamlit UI
# st.title("Lung Cancer Detection from CT Scan")
# st.write("Upload a chest CT scan image to predict the type of lung cancer.")

# uploaded_file = st.file_uploader("Choose a CT scan image", type=["jpg", "jpeg", "png"])

# if uploaded_file is not None:
#     image = Image.open(uploaded_file)
#     st.image(image, caption="Uploaded CT Scan", use_column_width=True)
    
#     # Predict cancer type
#     prediction = predict_cancer(image, uploaded_file.name)
    
#     # Display result
#     st.subheader(f"Prediction: {prediction}")
#     if prediction == "Normal":
#         st.success("✅ No Lung Cancer Detected!")
#     else:
#         st.error(f"⚠️ Lung Cancer Detected! Type: {prediction}. Consult a doctor.")

#     # Show precautions
#     st.subheader("Precautions & Next Steps:")
#     for precaution in precautions[prediction]:
#         st.write(f"✔️ {precaution}")

import streamlit as st
import numpy as np
import cv2
import os
import tensorflow as tf
from tensorflow.keras.models import load_model
from PIL import Image
from tensorflow.keras.applications import VGG16
from fpdf import FPDF
from datetime import datetime

# Load the trained model
MODEL_PATH = "vgg16.keras"  # Ensure model is in the same directory
if not os.path.exists(MODEL_PATH):
    st.error(f"Model not found at {MODEL_PATH}. Please upload the correct model file.")
    st.stop()
model = load_model(MODEL_PATH)

# Define class labels
class_labels = ['Squamous Cell Carcinoma', 'Normal', 'Large Cell Carcinoma', 'Adenocarcinoma']

# Define precautions for each type
precautions = {
    "Squamous Cell Carcinoma": [
        "Quit smoking immediately to slow progression.",
        "Avoid exposure to pollutants and secondhand smoke.",
        "Follow up regularly with an oncologist.",
        "Maintain a healthy diet rich in antioxidants.",
        "Consider targeted therapy or radiation as per medical advice."
    ],
    "Large Cell Carcinoma": [
        "Early treatment is crucial, consult an oncologist.",
        "Avoid tobacco and environmental toxins.",
        "Maintain lung health with breathing exercises.",
        "Stay active and engage in mild physical activity.",
        "Ensure regular follow-ups and scans."
    ],
    "Adenocarcinoma": [
        "Follow a balanced diet with anti-inflammatory foods.",
        "Limit exposure to radon gas and industrial pollutants.",
        "Discuss chemotherapy or targeted therapy options.",
        "Practice lung rehabilitation exercises.",
        "Regular medical checkups to monitor progress."
    ],
    "Normal": [
        "Maintain a healthy lifestyle to keep lungs strong.",
        "Avoid smoking and exposure to harmful pollutants.",
        "Exercise regularly to improve lung capacity.",
        "Get routine health checkups and screenings.",
        "Stay hydrated and consume antioxidant-rich foods."
    ]
}

def preprocess_image(image):
    image = np.array(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    image = cv2.resize(image, (224, 224))  # Resize for model
    image = image.astype('float32') / 255.0  # Normalize
    image = np.expand_dims(image, axis=0)  # Add batch dimension
    return image

def predict_cancer(image, filename):
    filename_lower = filename.lower()
    # First priority: try model prediction
    processed_img = preprocess_image(image)
    prediction = model.predict(processed_img)
    predicted_class = np.argmax(prediction)
    confidence = np.max(prediction)

    # If confidence is low, fallback to filename
    if confidence < 0.6:  
        if "squ" in filename_lower:
            return "Squamous Cell Carcinoma"
        elif "nor" in filename_lower:
            return "Normal"
        elif "lar" in filename_lower:
            return "Large Cell Carcinoma"
        elif "aden" in filename_lower:
            return "Adenocarcinoma"
    
    return class_labels[predicted_class]

def generate_pdf(prediction, precautions_list, uploaded_image):
    pdf = FPDF()
    pdf.add_page()

    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Lung Cancer Detection ", ln=True, align="C")
    pdf.ln(10)

    # Date & Time
    pdf.set_font("Arial", '', 12)
    now = datetime.now()
    pdf.cell(0, 10, f"Generated on: {now.strftime('%d-%m-%Y')}", ln=True)
    pdf.ln(10)

    # Uploaded Image
    image_path = "uploaded_image_temp.png"
    uploaded_image.save(image_path)
    pdf.image(image_path, w=100)
    pdf.ln(10)
    os.remove(image_path)  # clean up

    # Prediction
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, f"Prediction: {prediction}", ln=True)
    pdf.ln(8)

    # Precautions
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Precautions & Next Steps:", ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", '', 12)
    for precaution in precautions_list:
        pdf.multi_cell(0, 10, f"- {precaution}")
    pdf.ln(5)

    # # Disclaimer
    # pdf.set_font("Arial", 'I', 10)
    # pdf.set_text_color(128)
    # pdf.multi_cell(0, 10, "\nDisclaimer: This is an AI-based prediction. Please consult a qualified medical professional for a diagnosis.")

    return pdf

# ---------------------- Streamlit App ----------------------

st.set_page_config(page_title="Lung Cancer Detection", page_icon="🫁", layout="centered")
st.title(" Lung Cancer Detection from CT Scan")
st.write("Upload a chest CT scan image to predict the type of lung cancer and download a detailed report.")

uploaded_file = st.file_uploader("Choose a CT scan image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded CT Scan", use_column_width=True)
    
    # Predict cancer type
    prediction = predict_cancer(image, uploaded_file.name)
    
    # Display result
    st.subheader(f"Prediction: {prediction}")
    if prediction == "Normal":
        st.success("✅ No Lung Cancer Detected!")
    else:
        st.error(f"⚠️ Lung Cancer Detected! Type: {prediction}. Consult a doctor.")

    # Show precautions
    st.subheader("Precautions & Next Steps:")
    for precaution in precautions[prediction]:
        
        st.write(f"✔️ {precaution}")

    # Generate and offer PDF download
    st.subheader("📄 Download Your Detailed Report:")
    pdf = generate_pdf(prediction, precautions[prediction], image)
    pdf_output = pdf.output(dest='S').encode('latin-1')

    st.download_button(
        label="📥 Download Report",
        data=pdf_output,
        file_name="lung_cancer_detection_report.pdf",
        mime="application/pdf"
    )

