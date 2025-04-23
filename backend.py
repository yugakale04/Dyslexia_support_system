from flask import Flask, request, jsonify
from flask_cors import CORS
from gtts import gTTS
import speech_recognition as sr
import time
import json, os
import threading
from datetime import datetime
from plyer import notification
from playsound import playsound  # You can also use simpleaudio if preferred

app = Flask(__name__)
CORS(app)  # Enable CORS

DATA_FILE = "med_schedule.json"

# === Google Text to Speech (Speak Once) ===
@app.route("/speak", methods=["POST"])
def speak_once():
    data = request.json
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400

    try:
        tts = gTTS(text=text, lang="en")
        filename = "speak_output.mp3"
        tts.save(filename)
        playsound(filename)
        os.remove(filename)
        return jsonify({"message": f"Spoken: {text}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === Speech to Text ===
@app.route("/listen", methods=["GET"])
def listen_and_return():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    try:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎙️ Listening...")
            audio = recognizer.listen(source, timeout=5)
        spoken_text = recognizer.recognize_google(audio)
        return jsonify({"spoken": spoken_text})
    except sr.WaitTimeoutError:
        return jsonify({"error": "Listening timed out"}), 408
    except sr.UnknownValueError:
        return jsonify({"error": "Could not understand"}), 400
    except sr.RequestError:
        return jsonify({"error": "Speech recognition error"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === Medicine Reminder Features ===
def load_schedule():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_schedule(schedule):
    with open(DATA_FILE, "w") as f:
        json.dump(schedule, f, indent=4)

@app.route("/reminders", methods=["GET"])
def get_reminders():
    return jsonify(load_schedule())

@app.route("/reminders", methods=["POST"])
def add_reminder():
    data = request.json
    name = data.get("name")
    time_str = data.get("time")
    if not name or not time_str:
        return jsonify({"error": "Missing name or time"}), 400
    schedule = load_schedule()
    schedule.append({"name": name, "time": time_str})
    save_schedule(schedule)
    return jsonify({"message": f"Reminder for '{name}' at {time_str} added."})

def notify_user(medicine_name):
    message = f"Time to take your medicine: {medicine_name}"
    print(f"🔔 Reminder triggered for {medicine_name}")

    # System notification
    notification.notify(
        title="💊 Medicine Reminder",
        message=message,
        timeout=10
    )

    # Use gTTS for audio reminder
    try:
        tts = gTTS(text=message, lang='en')
        filename = "reminder.mp3"
        tts.save(filename)
        playsound(filename)
        os.remove(filename)
    except Exception as e:
        print(f"🔕 Could not play TTS audio: {e}")

def reminder_loop():
    notified_today = set()
    while True:
        now = datetime.now().strftime("%H:%M")
        schedule = load_schedule()
        for med in schedule:
            med_time = med["time"]
            key = f"{med['name']}_{med_time}"
            if med_time == now and key not in notified_today:
                notify_user(med["name"])
                notified_today.add(key)
        time.sleep(30)  # Check every 30 seconds

threading.Thread(target=reminder_loop, daemon=True).start()


# Start reminder loop in background
threading.Thread(target=reminder_loop, daemon=True).start()

# Start Flask server
if __name__ == "__main__":
    app.run(debug=True)
