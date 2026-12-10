# AI Rewriter

Paste any text and get a clear, professional version, powered by Gemini.

**Live demo:** https://ai-api-hhtu.onrender.com

> The free server sleeps when idle, so the first load can take about 30 seconds.

## What it does
- Takes text in a simple web form
- Validates the input (rejects empty text)
- Rewrites it with the Gemini API and shows the result
- Shows a clear error message if something fails

## Built with
Python, FastAPI, Gemini API, HTML and JavaScript, deployed on Render

## Run it locally
1. Clone the repo and create a virtual environment
2. `pip install -r requirements.txt`
3. Create a `.env` file with `GEMINI_API_KEY=your_key`
4. `fastapi dev main.py`