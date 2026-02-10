import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file (for local dev)
load_dotenv()

# Explicitly set template and static folders for Vercel
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')
CORS(app)

# Retrieve API key safely
def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"], strict_slashes=False)
def chat():
    user_msg = request.json.get("message", "")
    
    client = get_groq_client()
    if not client:
        return jsonify({"reply": "I'm sorry,แต่ the AI service is not configured correctly (API key missing). Please check Vercel environment variables. 😊"}), 500

    try:
        completion = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama3-8b-8192"),
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant for Himanshu's portfolio website. Keep your answers very brief, concise, and friendly."},
                {"role": "user", "content": user_msg}
            ]
        )
        reply = completion.choices[0].message.content
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"An error occurred: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
