# AI-Powered Python Code Reviewer

## What it does
Paste any Python code and get instant AI-powered feedback on bugs, efficiency, best practices, and edge cases. Built using Google Gemini API.

## Tech Stack
- Frontend: React + Vite
- Backend: Python + Flask
- AI: Google Gemini 2.5 Flash API

## How to run locally

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install flask flask-cors google-genai python-dotenv
```
Create a `.env` file in backend folder:
```
GEMINI_API_KEY=your_key_here
```
```bash
python app.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

## Features
- Detects bugs and logical errors
- Suggests efficiency improvements
- Checks PEP8 and best practices
- Identifies unhandled edge cases
- Provides improved version of your code
