from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
SYSTEM_PROMPT = """You are a senior Python developer and code reviewer.

When given Python code, review it and give feedback in this structure:

## Bugs & Errors
- List any bugs or logical errors

## Efficiency
- Suggest improvements for speed or memory

## Best Practices
- PEP8, naming conventions, code structure

## Edge Cases
- Inputs the code doesn't handle

## Improved Code
- Rewrite the code with all fixes applied

Be specific and helpful."""
@app.route("/review", methods=["POST"])
def review_code():
    data = request.get_json()
    code = data.get("code", "").strip()

    if not code:
        return jsonify({"error": "No code provided"}), 400

    prompt = f"{SYSTEM_PROMPT}\n\nReview this Python code:\n\n{code}"
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)
    return jsonify({"feedback": response.text})
if __name__ == "__main__":
    app.run(debug=True, port=5000)