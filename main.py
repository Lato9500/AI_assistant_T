import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from assistant import Assistant
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import FastAPI, Form

load_dotenv() # .env 파일 불러오기

app = FastAPI(title="AI Assistant Web Chat") # FastAPI 앱 생성

templates = Jinja2Templates(directory="templates") # 템플릿 폴더 설정

Assistant = Assistant() # Assistant 인스턴스 생성

# 웹 채팅 화면
@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# API 엔드포인트 (POST/chat)
@app.post("/chat")
def chat(message: str = Form(...)):
    reply = Assistant.generate_reply(message)
    return {"reply": reply}