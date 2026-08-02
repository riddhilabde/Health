# 🏥 Health+ – AI Powered Healthcare Platform

Health+ is an AI-powered healthcare platform designed to help users access intelligent healthcare services through disease prediction, hospital information, appointment management, and an AI health assistant. The platform combines modern web technologies with machine learning models to provide a seamless healthcare experience.

---

## ✨ Features

- 🤖 AI-powered Healthcare Chatbot
- 🩺 Disease Prediction System
- 🫁 Lung Cancer Prediction
- 🧠 Parkinson's Disease Prediction
- 🏥 Hospital Information & Search
- 📅 Appointment Booking
- 🔐 Secure User Authentication
- 📍 Google Maps Integration
- 📄 PDF Report Generation
- 📱 Responsive User Interface

---

## 🛠️ Tech Stack

### Frontend
- Next.js
- React.js
- Chakra UI
- Bootstrap
- Tailwind CSS
- Axios

### Backend
- Node.js
- Express.js
- MongoDB
- Mongoose
- JWT Authentication
- REST APIs

### Machine Learning
- Python
- TensorFlow / Keras
- Scikit-Learn
- Pandas
- NumPy

### APIs
- OpenAI API
- Google Gemini API
- Google Maps API

---

## 📂 Project Structure

```text
Health+
│── app/                              # Frontend (Next.js)
│── backend/                          # Express Backend
│── LungCancer/                       # Lung Cancer Prediction Model
│── Parkinsons-Disease-Detection-main/ # Parkinson's Prediction Model
│── port2/
│── README.md
│── .gitignore
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/riddhilabde/Health.git
```

### Navigate to Project

```bash
cd Health
```

### Install Frontend Dependencies

```bash
cd app
npm install
npm run dev
```

### Install Backend Dependencies

```bash
cd backend
npm install
npm start
```

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file and add the following:

```env
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
MONGODB_URI=your_mongodb_connection_string
JWT_SECRET=your_secret_key
GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

> **Note:** Never commit your `.env` file to GitHub. Make sure `.env` is included in your `.gitignore`.

---

## 📸 Screenshots

### Home Page

<p align="center">
  <img src="assets/homepage.png" width="900">
</p>


### Login Page

<p align="center">
  <img src="assets/login.png" width="900">
</p>

### Dashboard

<p align="center">
  <img src="assets/dashboard.png" width="900">
</p>

### Lung Cancer Prediction

<p align="center">
  <img src="assets/lungcancer.png" width="900">
</p>

### Lung Cancer Results

<p align="center">
  <img src="assets/lungcancerresult.png" width="900">
</p>


### Parkinson Prediction

<p align="center">
  <img src="assets/parkinson.png" width="900">
</p>

### Parkinson Results

<p align="center">
  <img src="assets/parkinsonresult.png" width="900">
</p>

### Appointments

<p align="center">
  <img src="assets/appointments.png" width="900">
</p>

---

## 🔮 Future Enhancements

- Doctor Dashboard
- Patient Dashboard
- Online Video Consultation
- Electronic Medical Records
- Medicine Recommendation System
- Email & SMS Notifications
- Cloud Deployment
- Docker Support

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push to your branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---
