from fastapi import FastAPI, HTTPException, Depends
from datetime import datetime, timezone
# from pydantic import BaseModel, Field
from app.router import chat, quiz, summarize, flashcards, read, resources, study, profession
from sqlalchemy.orm import Session
from app.database import get_db


app = FastAPI(
    title="Fast Api",
    description="Testing Api for my Ai development",
    version="1.0.0"
)

app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(summarize.router)
app.include_router(flashcards.router)
app.include_router(read.router)
app.include_router(resources.router)
app.include_router(study.router)
app.include_router(profession.router)


@app.get("/")
def root():
    return {
        "message": "FastApi Endpoints",
        "status": "healthy"
    } 
    

@app.get('/about')
def about():
    return {
        "project": "My FastApi backend",
        "purpose": "Expose Python Features through an API",
        "status": "learning backend fundamentals"
    }


@app.get('/health')
def health():
    return {
        "status": "ok",
        "message": "API is running",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version":"1.0.0"
    }
    
@app.get('/db-test')      
def db_test(db: Session = Depends(get_db)): 
    return{"database": "connected"}   
