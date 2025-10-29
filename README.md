# DonAI — Django + Gemini Chatbot

A friendly AI chatbot built with Python, Django, and Google's Gemini API.

This guide is written for beginners. Follow the steps exactly and you’ll have DonAI running in minutes.

---

## 1) What you need

- Python 3.10+ installed
- An internet connection
- A Google Gemini API key (get one from `https://ai.google.dev/`)

Tip: On Linux/macOS use your terminal. On Windows use PowerShell.

---

## 2) Open the project folder

If you already have the project, open your terminal in:

`/home/paul/Downloads/AI_Chatbot`

If you don’t, download/clone it first, then open this folder.

---

## 3) Create a virtual environment (one-time)

```bash
python3 -m venv .venv
```

Activate it:

- Linux/macOS
  ```bash
  source .venv/bin/activate
  ```
- Windows (PowerShell)
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

If activation worked, your prompt will start with `(.venv)`.

---

## 4) Install dependencies

```bash
pip install -r requirements.txt
```

---

## 5) Add your Gemini API key

Create a file named `.env` in the project root with:

```bash
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY_HERE
```

Replace the value with your real Gemini API key. Keep it secret.

---

## 6) Initialize the database (one-time)

```bash
python manage.py migrate
```

---

## 7) Run DonAI

```bash
python manage.py runserver 0.0.0.0:8000
```

Open your browser at:

`http://127.0.0.1:8000/`

Type a message and press Send.

Stop the server with `Ctrl + C` in the terminal.

---

## Easiest 1-command start (recommended)

You can do everything in one go with the helper script:

```bash
bash run_donai.sh "YOUR_GEMINI_API_KEY_HERE"
```

What it does:
- Creates/activates `.venv`
- Installs dependencies
- Writes `.env` with your key (if provided)
- Runs migrations
- Starts the server at `http://127.0.0.1:8000/`

---

## Troubleshooting

- Missing GOOGLE_API_KEY in environment
  - Ensure `.env` exists and has `GOOGLE_API_KEY=...`
  - Restart the server after changing `.env`

- Model not found / 404 for model
  - The app tries several model names and also auto-discovers available models
  - If it still fails, your key/region may not have access yet

- Static files warning
  - Harmless in development; the app creates `static/` as needed

- Virtual environment didn’t activate
  - Use the correct activation command for your OS (see step 3)

---

## Customize DonAI

- Change model selection: `chatbot/services.py`
- Change styles/animations: `static/chatbot/styles.css`
- Frontend behavior (typing dots, theme): `static/chatbot/app.js`
- Page HTML: `templates/chatbot/chat.html`

---

## Useful commands

- Start server
  ```bash
  python manage.py runserver 0.0.0.0:8000
  ```
- Apply migrations
  ```bash
  python manage.py migrate
  ```
- Create superuser (optional)
  ```bash
  python manage.py createsuperuser
  ```

---

## Project structure

```
chatbot/
  services.py        # Gemini client logic
  views.py           # Web views + API endpoint
  urls.py

donai_site/
  settings.py        # Django settings (.env loading, static, templates)
  urls.py

templates/chatbot/chat.html   # Chat UI
static/chatbot/styles.css     # Styles and animations
static/chatbot/app.js         # Frontend logic
requirements.txt              # Python dependencies
.env                           # Your GOOGLE_API_KEY (you create this)
```

