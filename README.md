# AI Document Assistant (Google App Engine)

An AI-powered web application built with Flask and the Groq API, configured for
deployment on Google App Engine (Python 3.12 Standard Environment).

## Local Run
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Open `http://localhost:8080` (or set `PORT` if `8080` is already in use).

## Deploy to Google App Engine
```powershell
gcloud init
gcloud app deploy
gcloud app browse
gcloud app logs tail -s default
```
