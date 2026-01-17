from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app)

# 👉 PUT YOUR GROQ KEY IN RENDER ENV, NOT HERE
# Render → Environment → Add GROQ_API_KEY

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


@app.route("/")
def home():
    return "Backend is running 🚀"


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json()
        user_msg = data.get("message", "")

        if not user_msg:
            return jsonify({"reply": "Please ask something."})

        completion = client.chat.completions.create(
            model="llama-3.1-70b-versatile",
",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7,
            max_tokens=500,
        )

        reply = completion.choices[0].message.content
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Server error: {str(e)}"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
