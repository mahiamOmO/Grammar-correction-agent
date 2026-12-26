import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from datetime import date
from google import genai
from google.genai import errors

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
FALLBACK_MODEL = os.getenv("GEMINI_FALLBACK_MODEL", "gemini-3.5-flash-lite")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    CONFIG_ERROR = "GEMINI_API_KEY is missing. Add a valid Gemini API key to .env."
elif " " in api_key or "your_" in api_key.lower():
    CONFIG_ERROR = (
        "GEMINI_API_KEY is still a placeholder. Add your real Gemini API key to .env."
    )
else:
    CONFIG_ERROR = None
client = genai.Client(api_key=api_key) if CONFIG_ERROR is None else None

SYSTEM_PROMPT = """
You are a Grammar Correction Agent.

Rules:
- Correct grammar, spelling, and punctuation
- Improve clarity while preserving original meaning
- Do NOT rewrite content or change tone
- Do NOT add new information
- Keep edits minimal

Return ONLY valid JSON with this schema:

{
  "corrected_text": "",
  "notes": []
}
"""

def read_input(path=None):
    path = BASE_DIR / "input.txt" if path is None else Path(path)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def correct_text(raw_text):
    if client is None:
        raise RuntimeError("Gemini client is not configured.")

    config = {
        "system_instruction": SYSTEM_PROMPT,
        "temperature": 0.1,
        "response_mime_type": "application/json",
    }
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=raw_text,
            config=config,
        )
    except errors.APIError as error:
        if error.code != 503 or FALLBACK_MODEL == MODEL:
            raise
        response = client.models.generate_content(
            model=FALLBACK_MODEL,
            contents=raw_text,
            config=config,
        )

    return json.loads(response.text)

def save_outputs(data):
    with open(BASE_DIR / "corrected.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with open(BASE_DIR / "corrected.txt", "w", encoding="utf-8") as f:
        f.write(f"Corrected Text ({date.today()})\n")
        f.write("=" * 45 + "\n\n")
        f.write(data["corrected_text"] + "\n")

def main():
    if CONFIG_ERROR is not None:
        print(f"Configuration error: {CONFIG_ERROR}", file=sys.stderr)
        print("Example: GEMINI_API_KEY=AIz... in .env", file=sys.stderr)
        return 1

    raw_text = read_input()
    try:
        corrected = correct_text(raw_text)
    except errors.APIError as error:
        print(
            "Gemini API request failed. Check that GEMINI_API_KEY is valid "
            "and enabled in Google AI Studio.",
            file=sys.stderr,
        )
        print(f"Details: {error}", file=sys.stderr)
        return 1

    save_outputs(corrected)
    print("Grammar correction complete.")
    print(corrected["corrected_text"])

if __name__ == "__main__":
    raise SystemExit(main())
