# Stage & Sounds — FastAPI Backend

A simple, beginner-friendly FastAPI backend for the Music Festival Management System.

## Folder Structure

- `backend/main.py`: All FastAPI routes (`/auth/login`, `/festivals`, `/concerts`, `/artists`, `/tickets`, `/users`, `/roles`, `/reports`).
- `backend/schemas.py`: Pydantic models that validate incoming JSON data.
- `backend/database.py`: Data functions that use demo data in memory by default, and switch to Supabase automatically when `.env` is configured.
- `backend/schema.sql`: SQL tables and seed data ready to paste into the Supabase SQL Editor.

## How to Run Locally

From the project root folder:

```bash
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

Then open **http://127.0.0.1:8000/docs** to test every endpoint visually with Swagger UI.

## How to Connect Supabase Later

1. Create a project in [Supabase](https://supabase.com).
2. Open the **SQL Editor** in Supabase, paste the contents of `backend/schema.sql`, and click **Run**.
3. Copy `backend/.env.example` to `.env` in the project root (or inside `backend/`) and add your Supabase Project URL and API key (`SUPABASE_URL` and `SUPABASE_KEY`).
4. Restart `uvicorn backend.main:app --reload`. Check `GET /` — `database_mode` will now show `"Supabase"`.
