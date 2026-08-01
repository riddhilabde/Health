

# import streamlit as st
# import numpy as np
# import librosa
import streamlit as st
import numpy as np
import librosa
import os
import google.generativeai as genai
import soundfile as sf
import resampy

from dotenv import load_dotenv
import os

load_dotenv()

# Configure Gemini API (replace with your actual API key)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))  # Replace with your actual API key!

# Constants
UPLOAD_DIR = "AudioFiles"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Precomputed mean and std values from a dataset (replace with actual values)
PRECOMPUTED_MEAN = {
    'MDVP:Fo(Hz)': 150.0, 
    'MDVP:Fhi(Hz)': 200.0, 
    'MDVP:Flo(Hz)': 100.0, 
    'MDVP:Jitter(%)': 0.5, 
    'MFCC_mean': -3.0, 
    'MFCC_std': 2.5
}

PRECOMPUTED_STD = {
    'MDVP:Fo(Hz)': 30.0, 
    'MDVP:Fhi(Hz)': 40.0, 
    'MDVP:Flo(Hz)': 20.0, 
    'MDVP:Jitter(%)': 0.1, 
    'MFCC_mean': 1.0, 
    'MFCC_std': 0.5
}

def extract_features(file_path):
    """Extracts audio features from the uploaded .wav or .mp3 file."""
    try:
        data, samplerate = sf.read(file_path)
        if file_path.lower().endswith(".mp3"):
            y = resampy.resample(data, samplerate, 22050)
            sr = 22050
        else:
            y, sr = librosa.load(file_path, sr=None)

        features = {}

        # Extract pitch-based features
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        pitches = pitches[pitches > 0]
        features['MDVP:Fo(Hz)'] = float(np.mean(pitches)) if len(pitches) > 0 else 0.0
        features['MDVP:Fhi(Hz)'] = float(np.max(pitches)) if len(pitches) > 0 else 0.0
        features['MDVP:Flo(Hz)'] = float(np.min(pitches)) if len(pitches) > 0 else 0.0

        # Extract jitter
        jitter = librosa.feature.rms(y=y)[0]
        features['MDVP:Jitter(%)'] = float(np.mean(jitter)) * 100

        # Extract MFCCs
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        features['MFCC_mean'] = np.mean(mfccs)
        features['MFCC_std'] = np.std(mfccs)

        return features
    except Exception as e:
        st.error(f"Error during feature extraction: {e}")
        return None

def normalize_features(features):
    """Normalizes features using precomputed mean and standard deviation."""
    try:
        normalized_features = {
            key: (features[key] - PRECOMPUTED_MEAN[key]) / PRECOMPUTED_STD[key]
            for key in features.keys()
        }
        return normalized_features
    except Exception as e:
        st.error(f"Error in feature normalization: {e}")
        return None

def predict_with_gemini(features):
    """Sends extracted features to Gemini for prediction with improved prompt."""
    try:
        model = genai.GenerativeModel('gemini-1.5-pro')

        prompt = f"""
        You are a voice analysis expert. Given the following normalized vocal features, determine the risk of Parkinson's disease.

        Features: {str(features)}

        Output only one of the following risk levels: "High Risk", "Medium Risk", "Low Risk".

        Examples:
        If features are: {{'MDVP:Fo(Hz)': -1.0, 'MDVP:Fhi(Hz)': -0.5, 'MDVP:Flo(Hz)': 0.2, 'MDVP:Jitter(%)': -0.8, 'MFCC_mean':-0.3,'MFCC_std':0.5}} then Output: Low Risk
        If features are: {{'MDVP:Fo(Hz)': 1.2, 'MDVP:Fhi(Hz)': 0.8, 'MDVP:Flo(Hz)': -0.9, 'MDVP:Jitter(%)': 1.5, 'MFCC_mean':1.1,'MFCC_std':-0.9}} then Output: High Risk
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error in Gemini prediction: {e}")
        return None

def save_uploaded_file(uploadedfile):
    """Saves the uploaded file to the server."""
    file_path = os.path.join(UPLOAD_DIR, uploadedfile.name)
    with open(file_path, "wb") as f:
        f.write(uploadedfile.getbuffer())
    return file_path

# Streamlit UI
st.set_page_config(page_title="Parkinson's Risk Assessment (Demo)", layout="wide")
st.title("🧠 Parkinson's Risk Assessment (Demo)")

uploaded_file = st.file_uploader("Upload a voice recording (.wav or .mp3)", type=["wav", "mp3"])
if uploaded_file:
    audio_path = save_uploaded_file(uploaded_file)
    st.audio(audio_path, format="audio/mpeg")

    features = extract_features(audio_path)
    if features:
        normalized_features = normalize_features(features)
        if normalized_features:
            prediction = predict_with_gemini(normalized_features)
            if prediction:
                st.subheader("Risk Assessment (Demo):")
                st.write(prediction)

# Important Disclaimers
st.markdown("---")
st.markdown("### Important Disclaimers:")
st.markdown("This application is for demonstration purposes only and is not a substitute for professional medical advice.")
st.markdown("The risk assessment provided is a simplified demonstration and should not be used for diagnostic purposes.")
st.markdown("Consult with a qualified healthcare professional for any health concerns.")
