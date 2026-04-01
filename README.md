# 💓 PulseAI — Agentic Health Assistant for Students
**Team SynthEx · SUNHacks 2K26 · Sandip University, Nashik**

---

## 🚀 How to Run (Step by Step)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your Gemini API Key
- Open `.env` file
- Replace `your_gemini_api_key_here` with your actual key
- Get free key at: https://aistudio.google.com

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

### 5. For live demo (judges)
```bash
ngrok http 5000
```
Share the ngrok URL with judges!

---

## 📁 Project Structure
```
pulseai/
├── app.py              ← Flask routes
├── agent.py            ← Gemini AI logic
├── database.py         ← SQLite operations
├── .env                ← API key (keep secret!)
├── requirements.txt    ← Dependencies
└── templates/
    └── index.html      ← Full frontend
```

---

## ✨ Features
- 🤒 Symptom Checker
- 🧠 Mental Health Support
- 💊 Smart Remedies
- 📊 Mood Tracker with Chart
- 🚨 Emergency Alert System
- 💬 ChatGPT-style Chat UI

---

## ⚠️ Disclaimer
PulseAI is not a substitute for professional medical advice.
