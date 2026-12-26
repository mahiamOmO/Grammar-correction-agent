<div align="center">
 
<img width="100%" alt="Grammar Correction Agent banner" src="https://capsule-render.vercel.app/api?type=waving&color=0:8B6FD6,100:C9B6F7&height=220&section=header&text=Grammar%20Correction%20Agent%20%E2%9C%A8&fontSize=44&fontColor=ffffff&fontAlignY=38&desc=Fix%20your%20grammar.%20Keep%20your%20voice.&descAlignY=60&descSize=18" />
 
### 💜 Fix grammar, spelling, and punctuation without changing your meaning
 
<p>
  <a href="https://grammar-correction-agent.onrender.com/"><img alt="Live App" src="https://img.shields.io/badge/🚀_Live_App-Try_it_now-8B6FD6?style=for-the-badge"></a>
  <a href="https://github.com/mahiamOmO/Grammar-correction-agent"><img alt="Source Code" src="https://img.shields.io/badge/💻_Source-Code-FBE88C?style=for-the-badge"></a>
</p>
 
<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white">
  <img alt="Flask" src="https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white">
  <img alt="Google Gemini" src="https://img.shields.io/badge/Google%20Gemini-8E75B2?logo=googlegemini&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black">
  <img alt="Render" src="https://img.shields.io/badge/Deploy-Render-46E3B7?logo=render&logoColor=black">
</p>
 
[✨ Features](#-features) •
[📸 Preview](#-preview) •
[⚙️ How It Works](#️-how-it-works) •
[🔌 API](#-api-reference) •
[🛠️ Setup](#️-run-locally) •
[👩‍💻 Author](#-author)
 
</div>
 
---
 
## 🌸 Overview
 
**Grammar Correction Agent** is a responsive web app powered by **Google's Gemini API**. Write or paste your text, and get a clean corrected version along with a list of what changed.
 
> ✍️ **Better writing, same you.** Edits stay minimal, and your meaning and tone stay intact.
 
---
 
## 📸 Preview
 
<div align="center">
  <img src="frontend/screenshort.png" alt="Grammar Correction Agent showing original text, corrected text, and changes" width="90%">
</div>
 
---
 
## ✨ Features
 
| | Feature | Description |
| :---: | --- | --- |
| 📝 | **Grammar Fixes** | Corrects grammar, spelling, and punctuation |
| 🎯 | **Meaning Preserved** | Improves clarity without rewriting your text |
| 🔍 | **What Changed** | Lists the edits made to your text |
| 📋 | **One-click Copy** | Copies the corrected text |
| 🔢 | **Character Counter** | Accepts up to 10,000 characters |
| 🔁 | **Model Fallback** | Retries with a second model if the first is busy |
| 📱 | **Responsive Design** | Adapts to desktop and mobile screens |
| 🔐 | **Safe API Key** | The Gemini key stays on the backend |
 
---
 
## ⚙️ How It Works
 
```mermaid
flowchart LR
    A["✍️ Your Text"] --> B["🎨 Frontend"]
    B -->|POST /api/correct| C["🌶️ Flask Backend"]
    C --> D["🤖 Gemini API"]
    D --> C
    C --> B
    B --> E["✅ Corrected Text + Notes"]
```
 
The backend uses `gemini-3.8-flash` by default. If it returns a `503` (temporarily unavailable), the request is retried once with `gemini-3.5-flash-lite`.
 
---
 
## 🧰 Tech Stack
 
| Layer | Technologies |
| --- | --- |
| 🎨 **Frontend** | HTML, CSS, JavaScript |
| 🌶️ **Backend** | Python, Flask, Gunicorn |
| 🤖 **AI** | Google Gemini API |
| ☁️ **Hosting** | Render |
 
---
 
## 📁 Project Structure
 
```text
Grammar-correction-agent/
├── backend/
│   ├── agent.py            # Gemini prompt and correction logic
│   ├── app.py              # Flask routes
│   ├── input.txt           # Sample input
│   ├── corrected.json      # Last result (JSON)
│   ├── corrected.txt       # Last result (text)
│   └── requirements.txt
├── frontend/
│   ├── index.html          # Web interface
│   └── screenshort.png
└── README.md
```
 
---
 
## 🔌 API Reference
 
| Method | Endpoint | Purpose |
| :---: | --- | --- |
| `GET` | `/` | Serves the web app |
| `GET` | `/api/data` | Returns the sample input and the last saved result |
| `POST` | `/api/correct` | Corrects the submitted text |
 
**📨 Request**
 
```json
{
  "text": "This agent help user fix grammar mistakes."
}
```
 
**📬 Response**
 
```json
{
  "corrected_text": "This agent helps users fix grammar mistakes.",
  "notes": ["Changed 'help user' to 'helps users'."]
}
```
 
---
 
## 🛠️ Run Locally
 
### 📋 Prerequisites
 
- Python and Git
- A Google Gemini API key
 
### 1️⃣ Clone the repository
 
```bash
git clone https://github.com/mahiamOmO/Grammar-correction-agent.git
cd Grammar-correction-agent
```
 
### 2️⃣ Set up the backend
 
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```
 
### 3️⃣ Add environment variables
 
Create `backend/.env`:
 
```env
GEMINI_API_KEY=your_gemini_api_key_here
 
# Optional
GEMINI_MODEL=gemini-3.8-flash
GEMINI_FALLBACK_MODEL=gemini-3.5-flash-lite
```
 
### 4️⃣ Start the app
 
```powershell
python app.py
```
 
🎉 Visit **http://127.0.0.1:5000**.
 
---
 
## 🚀 Deployment
 
<details>
<summary><b>🟢 Deploy on Render</b></summary>
 
<br>
 
Create a Python web service from this repository and leave the root directory empty.
 
- **Build command:** `pip install -r backend/requirements.txt`
- **Start command:** `gunicorn --chdir backend app:app`
 
Add the `GEMINI_API_KEY` environment variable.
 
</details>
 
> ⚠️ **Security:** Never commit `.env` files or expose API keys in frontend code.
 
---
 
## 👩‍💻 Author
 
<div align="center">
 
<img src="https://github.com/mahiamOmO.png" alt="Mahia Momo" width="110">
 
### **Mahia Momo**
 
<p>
  <a href="https://github.com/mahiamOmO"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-mahiamOmO-181717?style=for-the-badge&logo=github"></a>
  <a href="https://linkedin.com/in/mahiamomo12"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-mahiamomo12-0A66C2?style=for-the-badge"></a>
  <a href="mailto:mahiamomo12@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-Say_Hello-EA4335?style=for-the-badge&logo=gmail&logoColor=white"></a>
</p>
 
⭐ **If you like this project, please give it a star!** ⭐
 
<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:8B6FD6,100:FBE88C&height=110&section=footer" />
 
</div>
 