import json

from flask import Flask, jsonify, request, send_from_directory

import agent

app = Flask(__name__)
MAX_CHARS = 10000
FRONTEND_DIR = agent.BASE_DIR.parent / "frontend"


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/api/data")
def get_data():
    """input.txt ar shesh corrected.json frontend e pathay."""
    try:
        text = agent.read_input()
    except FileNotFoundError:
        text = ""

    try:
        with open(agent.BASE_DIR / "corrected.json", encoding="utf-8") as f:
            result = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        result = None

    return jsonify(input_text=text, result=result)


@app.post("/api/correct")
def correct():
    body = request.get_json(silent=True) or {}
    text = str(body.get("text", "")).strip()

    if not text:
        return jsonify(error="Age kichu text likhun."), 400
    if len(text) > MAX_CHARS:
        return jsonify(error=f"Text {MAX_CHARS} character er moddhe rakhun."), 400
    if agent.CONFIG_ERROR:
        return jsonify(error=agent.CONFIG_ERROR), 503

    try:
        data = agent.correct_text(text)
        agent.save_outputs(data)
    except Exception as error:
        app.logger.exception("Correction failed")
        return jsonify(error=f"Correction hoyni: {error}"), 502

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
