from flask import Flask, request, jsonify, send_from_directory
import os
import datetime

app = Flask(__name__)

# Simple in-memory storage
memory = {}

def generate_reply(user_input):
    text = user_input.lower().strip()

    # NAME MEMORY
    if text.startswith("my name is"):
        name = user_input[10:].strip()  # keep original case
        memory["name"] = name
        return f"Nice to meet you, {name}. I will remember your name."

    if "what is my name" in text:
        if "name" in memory:
            return f"Your name is {memory['name']}."
        else:
            return "I do not know your name yet. You can say: My name is ..."

    # TIME
    if "time" in text:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}."

    # PROJECT
    if "project" in text:
        return ("This project demonstrates a web based chatbot built using Python and Flask. "
                "It shows how frontend and backend communicate using APIs.")

    # API
    if text == "api" or "what is an api" in text:
        return ("An API (Application Programming Interface) allows two software systems to communicate. "
                "In this project, the website sends user messages to a backend API, which returns a response.")

    # GREETING
    if "hello" in text or "hi" in text:
        return "Hello! How can I help you today?"

    # FALLBACK
    return "I am generating a response based on your input for demonstration."

@app.route("/")
def home():
    return send_from_directory(os.getcwd(), "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    reply = generate_reply(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
