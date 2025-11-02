from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sys
import os
from pathlib import Path


from backend.llm_client import client, extra_body, sys_turn, model
from backend.rag import kb_search
from backend.session_manager import get_or_create_session, save_session_message, delete_session


app = FastAPI(title="RAG Chat API", version="1.0.0")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    topk: Optional[int] = 3

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: Optional[List[dict]] = None

class HealthResponse(BaseModel):
    status: str
    message: str

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Kiểm tra health của API"""
    return HealthResponse(status="ok", message="API is running")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Endpoint chat với RAG"""
    try:
        
        session_id, messages = get_or_create_session(request.session_id, sys_turn)
        
        
        user_message = {"role": "user", "content": request.message}
        save_session_message(session_id, user_message)
        
        
        docs = kb_search(request.message, topk=request.topk)
        
        
        if not docs:
            context = "Không tìm thấy thông tin liên quan trong kho tri thức."
            sources = []
        else:
            context = "\n".join([d.page_content for d in docs])
            sources = [
                {
                    "content": doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                    "source": doc.metadata.get("source", "Unknown")
                }
                for doc in docs
            ]
        
       
        rag_turn = {"role": "system", "content": f"Thông tin từ kho tri thức:\n{context}"}
        save_session_message(session_id, rag_turn)
        
        
        chat_completion = client.chat.completions.create(
            model=model,
            messages=messages,
            extra_body=extra_body
        )
        
        model_output = chat_completion.choices[0].message.content
        
        
        response_message = {"role": "assistant", "content": model_output}
        save_session_message(session_id, response_message)
        
        return ChatResponse(
            response=model_output,
            session_id=session_id,
            sources=sources
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.delete("/chat/{session_id}")
async def clear_session(session_id: str):
    """Xóa session"""
    if delete_session(session_id):
        return {"message": "Session cleared"}
    return {"message": "Session not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

