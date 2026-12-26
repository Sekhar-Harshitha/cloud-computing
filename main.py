import os
import requests
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "ai-doc-assistant"})


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    prompt = (data.get("prompt") or "").strip()
    api_key = (data.get("api_key") or os.environ.get("GROQ_API_KEY") or "").strip()
    doc_type = (data.get("doc_type") or "Technical Report").strip()

    if not prompt:
        return jsonify({"error": "Please enter a prompt to generate a document."}), 400
    if not api_key:
        return jsonify({"error": "Please provide a Groq API key."}), 400

    system_msg = (
        f"You are a helpful AI document assistant. Write a clear, well-structured {doc_type} "
        "based on the user's prompt. Use plain headings and concise paragraphs."
    )

    try:
        resp = requests.post(
            GROQ_API_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": DEFAULT_MODEL,
                "messages": [
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.4,
                "max_tokens": 1024,
            },
            timeout=30,
        )
        if resp.status_code != 200:
            detail = resp.text[:300]
            return jsonify({"error": f"Groq API error ({resp.status_code}): {detail}"}), 502

        result = resp.json()
        content = result["choices"][0]["message"]["content"]
        return jsonify({"document": content, "model": DEFAULT_MODEL})
    except requests.RequestException as exc:
        return jsonify({"error": f"Request failed: {exc}"}), 502


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="127.0.0.1", port=port, debug=False)
