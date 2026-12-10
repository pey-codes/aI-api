from fastapi.responses import FileResponse
import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from google import genai

load_dotenv()

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class RewriteRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/rewrite")
def rewrite(request: RewriteRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    prompt = "Rewrite this text so it is clear and professional: " + request.text
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
    except Exception:
        raise HTTPException(status_code=502, detail="The AI service failed. Try again.")
    return {"original": request.text, "rewritten": response.text}