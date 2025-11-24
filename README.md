# 📰 Tech News Web App (Python‑only)

This project is a simple web application built entirely with **Python**.  
It fetches recent technology news from public RSS feeds and shows them in two ways:

- **API endpoint** → `/api/news` returns JSON data
- **Frontend page** → `/` returns an HTML page generated directly in Python


---

## 📂 Project Files

- `app.py` → main application (backend + frontend)
- `requirements.txt` → list of Python dependencies

---

## 🚀 Step‑by‑Step Instructions

### 1. Save the code
- Put the `app.py` file in a new folder (e.g. `technews_app`).
- Save `requirements.txt` in the same folder.

### 2. Create a virtual environment
This keeps dependencies tidy.

**Windows (PowerShell):**
```powershell
cd technews_app
python -m venv .venv
.\.venv\Scripts\Activate
```

**macOS/Linux (bash/zsh):**
```cd technews_app
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Run the app
```
python app.py
```

### 5. Open in your browser
Frontend: http://127.0.0.1:5000/
API: http://127.0.0.1:5000/api/news

Important: use http:// not https://

### 6. Stop the app
Press CTRL+C in the terminal to stop the server.

Have fun!