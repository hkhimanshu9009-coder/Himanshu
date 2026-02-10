import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app) # Enable CORS for all routes

# Retrieve API key from environment variable
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["GET", "POST"], strict_slashes=False)
def chat():
    if request.method == "GET":
        from flask import redirect, url_for
        return redirect(url_for("home"))
    
    user_msg = request.json.get("message", "")

    completion = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "llama3-8b-8192"),
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant for Himanshu's portfolio website. Keep your answers very brief, concise, and friendly."},
            {"role": "user", "content": user_msg}
        ]
    )

    reply = completion.choices[0].message.content
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
