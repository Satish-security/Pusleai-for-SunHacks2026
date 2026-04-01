from flask import Flask, render_template, request, jsonify, session
from agent import ask_pulseai
from database import init_db, save_mood, get_moods
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Initialize database on startup
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please describe how you're feeling."}), 400

    # Store in session history
    if "history" not in session:
        session["history"] = []
    session["history"].append({"role": "user", "text": user_message})

    # Get AI response
    reply = ask_pulseai(user_message, session.get("history", []))

    session["history"].append({"role": "ai", "text": reply})
    session.modified = True

    return jsonify({"reply": reply})

@app.route("/mood", methods=["GET", "POST"])
def mood():
    if request.method == "POST":
        data = request.get_json()
        mood_val  = data.get("mood", "")
        emoji     = data.get("emoji", "")
        note      = data.get("note", "")
        save_mood(mood_val, emoji, note)
        return jsonify({"status": "saved"})
    else:
        moods = get_moods()
        return jsonify({"moods": moods})

if __name__ == "__main__":
    app.run(debug=True)
