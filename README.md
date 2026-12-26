# Grammar-correction-agent

## Run locally

1. Create `backend/.env` and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

2. From the project root, install dependencies and start the Flask server:

   ```powershell
   cd backend
   python -m pip install -r requirements.txt
   python app.py
   ```

3. Open `http://127.0.0.1:5000` in your browser.

If the primary Gemini model is temporarily unavailable, the backend retries the
correction using `gemini-3.5-flash-lite`. Set `GEMINI_FALLBACK_MODEL` in
`backend/.env` to use a different fallback model.