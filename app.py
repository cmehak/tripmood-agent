from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# @app.route("/")
# def home():
#     return "TripMood Groq Agent is running 🚀"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/plan", methods=["POST"])
def plan_trip():
    try:
        user_input = request.json.get("query")

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # fast & free
            messages=[
                {"role": "system", "content": "You are a smart travel planner."},
                {"role": "user", "content": user_input}
            ]
        )

        result = completion.choices[0].message.content

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({
            "result": f"⚠️ Error: {str(e)}"
        })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)