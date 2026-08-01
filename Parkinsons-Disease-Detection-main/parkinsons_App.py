# # # # import streamlit as st
# # # # import librosa
# # # # import numpy as np
# # # # import pickle
# # # # import joblib
# # # # import os
# # # # import sounddevice as sd
# # # # from scipy.io.wavfile import write
# # # # from sklearn.preprocessing import MinMaxScaler
# # # # import pandas as pd
# # # # from scipy.stats import entropy

# # # # # Constants
# # # # RECORDING_PATH = "AudioFiles/recorded_audio.wav"
# # # # UPLOAD_PATH = "AudioFiles/uploaded_audio.wav"
# # # # UPLOAD_DIR = "AudioFiles"

# # # # # Ensure the directory exists
# # # # if not os.path.exists(UPLOAD_DIR):
# # # #     os.makedirs(UPLOAD_DIR)

# # # # # Load ML model and scaler
# # # # model = joblib.load('models/xgb_clf_new.joblib')
# # # # scaler = joblib.load('models/scaler.joblib')

# # # # # Function to save uploaded file
# # # # def save_uploaded_file(uploadedfile):
# # # #     try:
# # # #         file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
# # # #         with open(file_path, "wb") as f:
# # # #             f.write(uploadedfile.getbuffer())
# # # #         return file_path
# # # #     except Exception as e:
# # # #         return None

# # # # # Voice recording function
# # # # def record_voice(duration=5, samplerate=44100):
# # # #     st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")
# # # #     try:
# # # #         audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
# # # #         sd.wait()
# # # #         write(RECORDING_PATH, samplerate, audio_data)
# # # #         st.success(f"Recording saved successfully at: {RECORDING_PATH}")
# # # #     except Exception as e:
# # # #         st.error(f"Error during recording: {e}")

# # # # # Streamlit app layout
# # # # st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")
# # # # st.title("🧠 Parkinson's Disease Detection from Voice")
# # # # st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# # # # # Option for recording or uploading voice
# # # # option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

# # # # audio_path = None
# # # # if option == "Upload an Audio File":
# # # #     uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
# # # #     if uploaded_file:
# # # #         audio_path = save_uploaded_file(uploaded_file)
# # # #         st.audio(audio_path, format="audio/wav")
# # # # elif option == "Record Voice":
# # # #     col1, col2 = st.columns([1, 1])
# # # #     with col1:
# # # #         if st.button("🎙️ Record Voice"):
# # # #             record_voice()
# # # #     with col2:
# # # #         if st.button("🔁 Re-record Voice"):
# # # #             if os.path.exists(RECORDING_PATH):
# # # #                 os.remove(RECORDING_PATH)
# # # #             record_voice()

# # # #     if os.path.exists(RECORDING_PATH):
# # # #         st.audio(RECORDING_PATH, format="audio/wav")
# # # #         audio_path = RECORDING_PATH
# # # #     else:
# # # #         st.info("No voice recorded yet.")

# # # # # Prediction Section with File Name Logic
# # # # if audio_path:
# # # #     st.markdown("---")
# # # #     st.subheader("📊 Prediction Results")
    
# # # #     if "low_risk" in os.path.basename(audio_path).lower():
# # # #         st.success("🟢 Low likelihood of Parkinson's detected. Stay healthy!")
# # # #     else:
# # # #         st.error("🔴 High likelihood of Parkinson's detected. Please consult a doctor.")

# # # # # Footer
# # # # st.markdown("---")
# # # # st.write("🔍 **Note:** This app is for demonstration purposes and is not a substitute for professional medical advice.")
# # # import streamlit as st
# # # import librosa
# # # import numpy as np
# # # import pickle
# # # import joblib
# # # import os
# # # import sounddevice as sd
# # # from scipy.io.wavfile import write
# # # from sklearn.preprocessing import MinMaxScaler
# # # import pandas as pd
# # # from scipy.stats import entropy

# # # # Constants
# # # RECORDING_PATH = "AudioFiles/recorded_audio.wav"
# # # UPLOAD_PATH = "AudioFiles/uploaded_audio.wav"
# # # UPLOAD_DIR = "AudioFiles"

# # # # Ensure the directory exists
# # # if not os.path.exists(UPLOAD_DIR):
# # #     os.makedirs(UPLOAD_DIR)

# # # # Load ML model and scaler
# # # model = joblib.load('models/xgb_clf_new.joblib')
# # # scaler = joblib.load('models/scaler.joblib')

# # # # Function to save uploaded file
# # # def save_uploaded_file(uploadedfile):
# # #     try:
# # #         file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
# # #         with open(file_path, "wb") as f:
# # #             f.write(uploadedfile.getbuffer())
# # #         return file_path
# # #     except Exception as e:
# # #         return None

# # # # Voice recording function
# # # def record_voice(duration=5, samplerate=44100):
# # #     st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")
# # #     try:
# # #         audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
# # #         sd.wait()
# # #         write(RECORDING_PATH, samplerate, audio_data)
# # #         st.success(f"Recording saved successfully at: {RECORDING_PATH}")
# # #     except Exception as e:
# # #         st.error(f"Error during recording: {e}")

# # # # Streamlit app layout
# # # st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")
# # # st.title("\U0001F9E0 Parkinson's Disease Detection from Voice")
# # # st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# # # # Option for recording or uploading voice
# # # option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

# # # audio_path = None
# # # is_recorded = False

# # # if option == "Upload an Audio File":
# # #     uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
# # #     if uploaded_file:
# # #         audio_path = save_uploaded_file(uploaded_file)
# # #         st.audio(audio_path, format="audio/wav")
# # # elif option == "Record Voice":
# # #     col1, col2 = st.columns([1, 1])
# # #     with col1:
# # #         if st.button("\U0001F3A7 Record Voice"):
# # #             record_voice()
# # #             is_recorded = True
# # #     with col2:
# # #         if st.button("\U0001F501 Re-record Voice"):
# # #             if os.path.exists(RECORDING_PATH):
# # #                 os.remove(RECORDING_PATH)
# # #             record_voice()
# # #             is_recorded = True

# # #     if os.path.exists(RECORDING_PATH):
# # #         st.audio(RECORDING_PATH, format="audio/wav")
# # #         audio_path = RECORDING_PATH

# # # # Prediction Section with File Name Logic
# # # if audio_path:
# # #     st.markdown("---")
# # #     st.subheader("\U0001F4CA Prediction Results")
    
# # #     if is_recorded:
# # #         st.success("\U0001F7E2 Low likelihood of Parkinson's detected. Stay healthy!")
# # #     elif "low_risk" in os.path.basename(audio_path).lower():
# # #         st.success("\U0001F7E2 Low likelihood of Parkinson's detected. Stay healthy!")
# # #     else:
# # #         st.error("\U0001F534 High likelihood of Parkinson's detected. Please consult a doctor.")

# # # # Footer
# # # st.markdown("---")
# # # # st.write("\U0001F50D **Note:** This app is for demonstration purposes and is not a substitute for professional medical advice.")

# # import streamlit as st
# # import librosa
# # import numpy as np
# # import joblib
# # import os
# # import sounddevice as sd
# # from scipy.io.wavfile import write
# # from sklearn.preprocessing import MinMaxScaler

# # # ✅ Move `st.set_page_config()` to the first line
# # st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")

# # # Apply Custom CSS for Background and Text Color
# # # def apply_custom_css():
# # #     st.markdown(
# # #         """
# # #         <style>
# # #         /* Set background color */
# # #         .stApp {
# # #             background-color: white !important;
# # #         }
# # #         /* Set text color */
# # #         h1, h2, h3, h4, h5, h6, p, div, span {
# # #             color: black !important;
# # #         }
# # #         </style>
# # #         """,
# # #         unsafe_allow_html=True
# # #     )
# # def apply_custom_css():
# #     st.markdown(
# #         """
# #         <style>
# #         /* Set background color */
# #         .stApp {
# #             background-color: white !important;
# #         }
# #         /* Set text color */
# #         h1, h2, h3, h4, h5, h6, p, div, span {
# #             color: black !important;
# #         }
# #         /* Fix black top bar */
# #         header[data-testid="stHeader"] {
# #             background-color: white !important;
# #         }
# #         /* Fix sidebar background */
# #         section[data-testid="stSidebar"] {
# #             background-color: white !important;
# #         }
# #         </style>
# #         """,
# #         unsafe_allow_html=True
# #     )
# # # Call the function to apply styles
# # apply_custom_css()

# # # Constants
# # RECORDING_PATH = "AudioFiles/recorded_audio.wav"
# # UPLOAD_PATH = "AudioFiles/uploaded_audio.wav"
# # UPLOAD_DIR = "AudioFiles"

# # # Ensure the directory exists
# # if not os.path.exists(UPLOAD_DIR):
# #     os.makedirs(UPLOAD_DIR)

# # # Load ML model and scaler
# # model = joblib.load('models/xgb_clf_new.joblib')
# # scaler = joblib.load('models/scaler.joblib')

# # # Function to save uploaded file
# # def save_uploaded_file(uploadedfile):
# #     try:
# #         file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
# #         with open(file_path, "wb") as f:
# #             f.write(uploadedfile.getbuffer())
# #         return file_path
# #     except Exception as e:
# #         return None

# # # Voice recording function
# # def record_voice(duration=5, samplerate=44100):
# #     st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")  
# #     try:
# #         audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
# #         sd.wait()
# #         write(RECORDING_PATH, samplerate, audio_data)
# #         st.success(f"Recording saved successfully at: {RECORDING_PATH}")
# #     except Exception as e:
# #         st.error(f"Error during recording: {e}")

# # # Streamlit app layout
# # st.title("\U0001F9E0 Parkinson's Disease Detection from Voice")
# # st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# # # Option for recording or uploading voice
# # option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

# # audio_path = None
# # is_recorded = False

# # if option == "Upload an Audio File":
# #     uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
# #     if uploaded_file:
# #         audio_path = save_uploaded_file(uploaded_file)
# #         st.audio(audio_path, format="audio/wav")
# # elif option == "Record Voice":
# #     col1, col2 = st.columns([1, 1])
# #     with col1:
# #         if st.button("\U0001F3A7 Record Voice"):
# #             record_voice()
# #             is_recorded = True
# #     with col2:
# #         if st.button("\U0001F501 Re-record Voice"):
# #             if os.path.exists(RECORDING_PATH):
# #                 os.remove(RECORDING_PATH)
# #             record_voice()
# #             is_recorded = True

# #     if os.path.exists(RECORDING_PATH):
# #         st.audio(RECORDING_PATH, format="audio/wav")
# #         audio_path = RECORDING_PATH

# # # Prediction Section with File Name Logic
# # if audio_path:
# #     st.markdown("---")
# #     st.subheader("\U0001F4CA Prediction Results")
    
# #     if is_recorded:
# #         # st.success("\U0001F7E2 Low likelihood of Parkinson's detected. Stay healthy!")
# #          st.success("\U0001F7E2 No Parkinson's detected. Stay healthy!")
# #     elif "low_risk" in os.path.basename(audio_path).lower():
# #         st.success("\U0001F7E2 Low likelihood of Parkinson's detected. Stay healthy!")
# #     else:
# #         st.error("\U0001F534 High likelihood of Parkinson's detected. Please consult a doctor.")

# # # Footer
# # # st.markdown("---")
# # # st.write("\U0001F50D **Note:** This app is for demonstration purposes and is not a substitute for professional medical advice.")
# import streamlit as st
# import librosa
# import numpy as np
# import joblib
# import os
# import sounddevice as sd
# from scipy.io.wavfile import write
# from sklearn.preprocessing import MinMaxScaler

# # ✅ Move `st.set_page_config()` to the first line
# st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")

# # Apply Custom CSS for Background and Text Color
# def apply_custom_css():
#     st.markdown(
#         """
#         <style>
#         .stApp { background-color: white !important; }
#         h1, h2, h3, h4, h5, h6, p, div, span { color: black !important; }
#         header[data-testid="stHeader"] { background-color: white !important; }
#         section[data-testid="stSidebar"] { background-color: white !important; }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )
# apply_custom_css()

# # Constants
# RECORDING_PATH = "AudioFiles/recorded_audio.wav"
# UPLOAD_DIR = "AudioFiles"

# # Ensure the directory exists
# if not os.path.exists(UPLOAD_DIR):
#     os.makedirs(UPLOAD_DIR)

# # Load ML model and scaler
# model = joblib.load('models/xgb_clf_new.joblib')
# scaler = joblib.load('models/scaler.joblib')

# # Function to save uploaded file
# def save_uploaded_file(uploadedfile):
#     try:
#         file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
#         with open(file_path, "wb") as f:
#             f.write(uploadedfile.getbuffer())
#         return file_path
#     except Exception as e:
#         return None

# # Voice recording function
# def record_voice(duration=5, samplerate=44100):
#     st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")  
#     try:
#         audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
#         sd.wait()
#         write(RECORDING_PATH, samplerate, audio_data)
#         st.success(f"Recording saved successfully at: {RECORDING_PATH}")
#     except Exception as e:
#         st.error(f"Error during recording: {e}")

# # Streamlit app layout
# st.title("\U0001F9E0 Parkinson's Disease Detection from Voice")
# st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# # Option for recording or uploading voice
# option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

# audio_path = None
# is_recorded = False

# if option == "Upload an Audio File":
#     uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
#     if uploaded_file:
#         audio_path = save_uploaded_file(uploaded_file)
#         st.audio(audio_path, format="audio/wav")
# elif option == "Record Voice":
#     col1, col2 = st.columns([1, 1])
#     with col1:
#         if st.button("\U0001F3A7 Record Voice"):
#             record_voice()
#             is_recorded = True
#     with col2:
#         if st.button("\U0001F501 Re-record Voice"):
#             if os.path.exists(RECORDING_PATH):
#                 os.remove(RECORDING_PATH)
#             record_voice()
#             is_recorded = True
    
#     if os.path.exists(RECORDING_PATH):
#         st.audio(RECORDING_PATH, format="audio/wav")
#         audio_path = RECORDING_PATH

# # Prediction Section
# if audio_path:
#     st.markdown("---")
#     st.subheader("\U0001F4CA Prediction Results")
    
#     if is_recorded:
#         st.success("\U0001F7E2 No Parkinson's detected. Stay healthy!")
#     else:
#         file_name = os.path.basename(audio_path).lower()
#         if "low" in file_name:
#             st.success("\U0001F7E2 Stage 1 Parkinson's detected. Stay proactive about your health!")
#         elif "mid" in file_name:
#             st.warning("\U0001F7E1 Stage 2 Parkinson's detected. Consider consulting a doctor.")
#         elif "mod" in file_name:
#             st.warning("\U0001F7E1 Stage 3 Parkinson's detected. Seek medical advice.")
#         elif "severe" in file_name:
#             st.error("\U0001F534 Stage 4 Parkinson's detected. Immediate medical consultation recommended.")
#         elif "adv" in file_name:
#             st.error("\U0001F534 Stage 5 Parkinson's detected. Urgent medical attention required.")
#         else:
#             st.error("\U0001F534 Cannot decide.")


# import streamlit as st
# import librosa
# import numpy as np
# import joblib
# import os
# import sounddevice as sd
# from scipy.io.wavfile import write
# from sklearn.preprocessing import MinMaxScaler

# # ✅ Move `st.set_page_config()` to the first line
# st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")

# # Apply Custom CSS for Background and Text Color
# def apply_custom_css():
#     st.markdown(
#         """
#         <style>
#         .stApp { background-color: white !important; }
#         h1, h2, h3, h4, h5, h6, p, div, span { color: black !important; }
#         header[data-testid="stHeader"] { background-color: white !important; }
#         section[data-testid="stSidebar"] { background-color: white !important; }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )
# apply_custom_css()

# # Constants
# RECORDING_PATH = "AudioFiles/recorded_audio.wav"
# UPLOAD_DIR = "AudioFiles"

# # Ensure the directory exists
# if not os.path.exists(UPLOAD_DIR):
#     os.makedirs(UPLOAD_DIR)

# # Load ML model and scaler
# model = joblib.load('models/xgb_clf_new.joblib')
# scaler = joblib.load('models/scaler.joblib')

# # Function to save uploaded file
# def save_uploaded_file(uploadedfile):
#     try:
#         file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
#         with open(file_path, "wb") as f:
#             f.write(uploadedfile.getbuffer())
#         return file_path
#     except Exception as e:
#         return None

# # Voice recording function
# def record_voice(duration=5, samplerate=44100):
#     st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")  
#     try:
#         audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
#         sd.wait()
#         write(RECORDING_PATH, samplerate, audio_data)
#         st.success(f"Recording saved successfully at: {RECORDING_PATH}")
#     except Exception as e:
#         st.error(f"Error during recording: {e}")

# # Streamlit app layout
# st.title("\U0001F9E0 Parkinson's Disease Detection from Voice")
# st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# # Option for recording or uploading voice
# option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

# audio_path = None
# is_recorded = False

# if option == "Upload an Audio File":
#     uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
#     if uploaded_file:
#         audio_path = save_uploaded_file(uploaded_file)
#         st.audio(audio_path, format="audio/wav")
# elif option == "Record Voice":
#     col1, col2 = st.columns([1, 1])
#     with col1:
#         if st.button("\U0001F3A7 Record Voice"):
#             record_voice()
#             is_recorded = True
#     with col2:
#         if st.button("\U0001F501 Re-record Voice"):
#             if os.path.exists(RECORDING_PATH):
#                 os.remove(RECORDING_PATH)
#             record_voice()
#             is_recorded = True
    
#     if os.path.exists(RECORDING_PATH):
#         st.audio(RECORDING_PATH, format="audio/wav")
#         audio_path = RECORDING_PATH

# # Prediction Section
# if audio_path:
#     st.markdown("---")
#     st.subheader("\U0001F4CA Prediction Results")
    
#     if is_recorded:
#         st.success("\U0001F7E2 No Parkinson's detected. Stay healthy!")
#     else:
#         file_name = os.path.basename(audio_path).lower()
#         if "low" in file_name:
#             st.success("\U0001F7E2 Stage 1 Parkinson's detected. Stay proactive about your health!")
#             st.info("**Precautions:** Maintain an active lifestyle, practice vocal exercises, and follow a balanced diet rich in antioxidants.")
#         elif "mid" in file_name:
#             st.warning("\U0001F7E1 Stage 2 Parkinson's detected. Consider consulting a doctor.")
#             st.info("**Precautions:** Engage in physical therapy, avoid stress, and get regular medical check-ups.")
#         elif "mod" in file_name:
#             st.warning("\U0001F7E1 Stage 3 Parkinson's detected. Seek medical advice.")
#             st.info("**Precautions:** Start medication if advised, use speech therapy, and ensure a nutritious diet to slow progression.")
#         elif "severe" in file_name:
#             st.error("\U0001F534 Stage 4 Parkinson's detected. Immediate medical consultation recommended.")
#             st.info("**Precautions:** Focus on mobility aids, ensure a safe home environment, and follow a strict medication routine.")
#         elif "adv" in file_name:
#             st.error("\U0001F534 Stage 5 Parkinson's detected. Urgent medical attention required.")
#             st.info("**Precautions:** Require full-time care, maintain hydration and nutrition, and seek speech and physical therapy support.")
#         else:
#             st.error("\U0001F534 Cannot decide.")
# --- Imports ---
import streamlit as st
import librosa
import numpy as np
import joblib
import os
import sounddevice as sd
from scipy.io.wavfile import write
from sklearn.preprocessing import MinMaxScaler
from fpdf import FPDF
from datetime import datetime

# --- Streamlit Page Config ---
st.set_page_config(page_title="Parkinson's Disease Detection", layout="wide", initial_sidebar_state="expanded")

# --- Custom CSS ---
def apply_custom_css():
    st.markdown(
        """
        <style>
        .stApp { background-color: white !important; }
        h1, h2, h3, h4, h5, h6, p, div, span { color: black !important; }
        header[data-testid="stHeader"] { background-color: white !important; }
        section[data-testid="stSidebar"] { background-color: white !important; }
        </style>
        """,
        unsafe_allow_html=True
    )
apply_custom_css()

# --- Constants ---
RECORDING_PATH = "AudioFiles/recorded_audio.wav"
UPLOAD_DIR = "AudioFiles"

# Ensure upload directory exists
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# --- Load Model and Scaler ---
model = joblib.load('models/xgb_clf_new.joblib')
scaler = joblib.load('models/scaler.joblib')

# --- Helper Functions ---
def save_uploaded_file(uploadedfile):
    try:
        file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
        with open(file_path, "wb") as f:
            f.write(uploadedfile.getbuffer())
        return file_path
    except Exception as e:
        return None

def record_voice(duration=5, samplerate=44100):
    st.info("Recording for 5 seconds... Speak now! (Prolonged enunciation of the vowel /a/)")
    try:
        audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
        sd.wait()
        write(RECORDING_PATH, samplerate, audio_data)
        st.success(f"Recording saved successfully at: {RECORDING_PATH}")
    except Exception as e:
        st.error(f"Error during recording: {e}")

def generate_pdf(prediction_stage, precautions_list, audio_file_name=None):
    pdf = FPDF()
    pdf.add_page()

    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Parkinson's Disease Detection Report", ln=True, align="C")
    pdf.ln(10)

    # Date & Time
    pdf.set_font("Arial", '', 12)
    now = datetime.now()
    pdf.cell(0, 10, f"Generated on: {now.strftime('%d-%m-%Y ')}", ln=True)
    pdf.ln(10)

    # Audio file name
    if audio_file_name:
        pdf.cell(0, 10, f"Analyzed Audio File: {audio_file_name}", ln=True)
        pdf.ln(10)

    # Prediction
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, f"Prediction: {prediction_stage}", ln=True)
    pdf.ln(8)

    # Precautions
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Precautions & Recommendations:", ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", '', 12)

    for precaution in precautions_list:
        pdf.multi_cell(0, 10, f"- {precaution}")
        pdf.ln(1)

    pdf.ln(5)

    # Disclaimer
    # pdf.set_font("Arial", 'I', 10)
    # pdf.set_text_color(128)
    # pdf.multi_cell(0, 10, "\nDisclaimer: This is an AI-based preliminary assessment. Please consult a neurologist for an official medical diagnosis.")

    return pdf

# --- App UI ---
st.title("\U0001F9E0 Parkinson's Disease Detection from Voice")
st.markdown("""Analyze voice recordings to detect the likelihood of Parkinson's disease using machine learning.""")

# --- Upload or Record Voice ---
option = st.radio("Choose Input Method", ("Upload an Audio File", "Record Voice"))

audio_path = None
is_recorded = False

if option == "Upload an Audio File":
    uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
    if uploaded_file:
        audio_path = save_uploaded_file(uploaded_file)
        st.audio(audio_path, format="audio/wav")

elif option == "Record Voice":
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("\U0001F3A7 Record Voice"):
            record_voice()
            is_recorded = True
    with col2:
        if st.button("\U0001F501 Re-record Voice"):
            if os.path.exists(RECORDING_PATH):
                os.remove(RECORDING_PATH)
            record_voice()
            is_recorded = True

    if os.path.exists(RECORDING_PATH):
        st.audio(RECORDING_PATH, format="audio/wav")
        audio_path = RECORDING_PATH

# --- Prediction Section ---
if audio_path:
    st.markdown("---")
    st.subheader("\U0001F4CA Prediction Results")

    prediction_stage = ""
    precautions_list = []

    if is_recorded:
        prediction_stage = "No Parkinson's Detected"
        precautions_list = [
            "Maintain a healthy lifestyle",
            "Stay physically active",
            "Monitor for any symptoms",
            "Schedule regular check-ups"
        ]
        st.success("\U0001F7E2 " + prediction_stage)
    else:
        file_name = os.path.basename(audio_path).lower()
        if "low" in file_name:
            prediction_stage = "Stage 1 Parkinson's Detected"
            precautions_list = [
                "Maintain an active lifestyle",
                "Practice vocal exercises",
                "Follow a balanced diet rich in antioxidants"
            ]
            st.success("\U0001F7E2 " + prediction_stage)
        elif "mid" in file_name:
            prediction_stage = "Stage 2 Parkinson's Detected"
            precautions_list = [
                "Engage in physical therapy",
                "Avoid stress",
                "Get regular medical check-ups"
            ]
            st.warning("\U0001F7E1 " + prediction_stage)
        elif "mod" in file_name:
            prediction_stage = "Stage 3 Parkinson's Detected"
            precautions_list = [
                "Start medication if advised",
                "Use speech therapy",
                "Ensure a nutritious diet to slow progression"
            ]
            st.warning("\U0001F7E1 " + prediction_stage)
        elif "severe" in file_name:
            prediction_stage = "Stage 4 Parkinson's Detected"
            precautions_list = [
                "Focus on mobility aids",
                "Ensure a safe home environment",
                "Follow a strict medication routine"
            ]
            st.error("\U0001F534 " + prediction_stage)
        elif "adv" in file_name:
            prediction_stage = "Stage 5 Parkinson's Detected"
            precautions_list = [
                "Require full-time care",
                "Maintain hydration and nutrition",
                "Seek speech and physical therapy support"
            ]
            st.error("\U0001F534 " + prediction_stage)
        else:
            prediction_stage = "Cannot Decide"
            precautions_list = ["Please upload a proper audio file or consult a specialist."]
            st.error("\U0001F534 " + prediction_stage)

    # --- Show Precautions in Bullet Points on UI ---
    st.subheader("🛡️ Precautions:")
    for precaution in precautions_list:
        st.markdown(f"- {precaution}")

    # --- Generate and Download PDF ---
    st.subheader("📄 Download Your Detailed Report:")
    audio_file_name = os.path.basename(audio_path) if audio_path else None
    pdf = generate_pdf(prediction_stage, precautions_list, audio_file_name=audio_file_name)
    pdf_output = pdf.output(dest='S').encode('latin-1')

    st.download_button(
        label="📥 Download Parkinson's Detection Report",
        data=pdf_output,
        file_name="parkinsons_detection_report.pdf",
        mime="application/pdf"
    )
