from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.llm.rag_pipeline import run_rag_pipeline
from app.core.rate_limtter import rate_limit


router = APIRouter(prefix="/chat", tags=["AI Chat"])

@router.post("", response_model=ChatResponse, dependencies=[Depends(rate_limit)])
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    answer = run_rag_pipeline(payload.question, db)
    return {"answer": answer}
