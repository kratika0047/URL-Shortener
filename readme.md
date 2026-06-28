# 🔗 Smart URL Shortener

A full‑stack URL shortening application built with **FastAPI (Python)**, **SQLite**, and a **HTML/CSS/JavaScript frontend**.  

## ✨ Features
- Shorten long URLs using multiple techniques (**Hash**, **Random**, **Base62**).
- Retrieve the original URL from a short code.
- Automatic redirect when visiting a short URL.
- Clean, user‑friendly UI with clickable links.
- Warning pop‑ups for invalid input or missing database entries (auto‑dismiss after 5 seconds).
- Persistent storage with SQLite database.

## 🛠 Tech Stack
- **Backend**: FastAPI, SQLite, Pydantic
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite (URLs table with long_url, short_url, technique)

## 🚀 Usage
   - Enter a long URL → choose technique → get a short URL.
   - Enter a short code → retrieve original URL.

## 📂 Project Structure
```
project/
│── backend/
|   │── app.py                # FastAPI backend
|   │── shorten_technique.py  # URL shortening logic
|   │── database/
|   │   └── database_models.py # Pydantic models
|   │   └── URLs.db            # SQLite database
│── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
```
