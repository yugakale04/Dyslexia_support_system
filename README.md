# 🧠 Dyslexia Support System

An assistive web-based platform designed to support individuals with dyslexia through speech-based tools and daily organization features.

## 📌 Overview

The **Dyslexia Support System** is a web application developed to make everyday reading, communication, and routine management easier for individuals with dyslexia.

The platform provides speech assistance through Text-to-Speech and Speech-to-Text functionality, along with a smart medicine reminder system that helps users manage their daily medication schedules.

The goal is to create a simple and accessible digital environment that supports users in their everyday activities.

## ✨ Features

### 1. 🔊 Text-to-Speech (TTS)
- Converts written text into spoken audio.
- Allows users to enter text and listen to it.
- Uses Google Text-to-Speech (gTTS).
- Helps users access written content through audio.

### 2. 🎤 Speech-to-Text (STT)
- Captures speech through a microphone.
- Converts spoken words into text.
- Uses the SpeechRecognition library and Google Speech Recognition.
- Displays recognized speech directly on the interface.

### 3. 💊 Smart Medicine Reminder
- Allows users to add medicine names and reminder times.
- Stores reminder schedules in a JSON file.
- Checks scheduled times automatically.
- Sends desktop notifications when it is time to take medicine.
- Provides audio reminders using text-to-speech.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Web application structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend functionality |
| Tailwind CSS | Responsive UI styling |
| Python | Backend development |
| Flask | REST API development |
| Flask-CORS | Frontend-backend communication |
| SpeechRecognition | Speech-to-text conversion |
| gTTS | Text-to-speech conversion |
| Plyer | Desktop notifications |
| JSON | Medicine schedule storage |

## 🏗️ Project Structure

```text
Dyslexia_support_system/
│
├── backend.py           # Flask backend and API endpoints
├── index.html           # Main user interface
├── styles.css           # Custom styling
├── script.js            # JavaScript file
├── med_schedule.json    # Medicine reminder data
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or above
- pip (Python package manager)
- A modern web browser
- Microphone access for speech recognition
- Internet connection for Google speech services

### Step 1: Clone the Repository

```bash
git clone https://github.com/yugakale04/Dyslexia_support_system.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Dyslexia_support_system
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** PyAudio may require additional system dependencies depending on your operating system.

### Step 5: Start the Backend Server

```bash
python backend.py
```

The Flask server will run at:

```text
http://localhost:5000
```

### Step 6: Launch the Application

Open `index.html` in your web browser.

The application communicates with the Flask backend running locally on port 5000.

## 🔌 API Endpoints

The Flask backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/speak` | Converts text into speech |
| GET | `/listen` | Captures and converts speech into text |
| GET | `/reminders` | Retrieves saved medicine reminders |
| POST | `/reminders` | Adds a new medicine reminder |

## 🔄 How It Works

1. The user interacts with the web interface.
2. JavaScript sends requests to the Flask backend.
3. Flask processes speech-related requests and medicine reminder operations.
4. The backend returns results to the frontend.
5. Scheduled medicine reminders trigger desktop notifications and audio alerts.

## 🎯 Project Objectives

- Make digital content more accessible through audio assistance.
- Support users who find reading and written communication challenging.
- Provide an easy-to-use speech interaction system.
- Help users maintain consistent daily medication routines.
- Explore how web technologies and speech-processing tools can support accessibility.

## 🚀 Future Enhancements

- Reading assistance with adjustable reading speed and voice options.
- Dyslexia-friendly fonts and customizable interface settings.
- Text highlighting synchronized with speech output.
- AI-powered reading and spelling assistance.
- Personalized learning exercises.
- User profiles and progress tracking.
- Improved reminder management with editing and deletion options.

## ⚠️ Limitations

- Speech recognition and Google Text-to-Speech require an internet connection.
- The backend currently uses local JSON storage for medicine reminders.
- The application requires microphone and audio permissions for speech features.
- The current implementation is a prototype and is not a replacement for professional dyslexia assessment or treatment.

## 👨‍💻 Author

**Yuga Kale**

- GitHub: [@yugakale04](https://github.com/yugakale04)
- Project Repository: [Dyslexia Support System](https://github.com/yugakale04/Dyslexia_support_system)

---

⭐ If you find this project useful, consider giving the repository a star!

