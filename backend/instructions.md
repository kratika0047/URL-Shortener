# Frontend
Don't run in venv
cd frontend
python -m http.server 5500
Open http://127.0.0.1:5500/index.html.

# Backend
python -m venv myvenv
myvenv\Scripts\Activate

cd backend
uvicorn app:app --reload
→ Runs at http://127.0.0.1:8000