import uuid
from typing import List, Optional, Dict, Any

sessions: Dict[str, List[Dict[str, Any]]] = {}

def get_or_create_session(session_id: Optional[str] = None, sys_turn: Dict[str, Any] = None) -> (str, List[Dict[str, Any]]):
    """Lấy hoặc tạo session mới"""
    if session_id and session_id in sessions:
        return session_id, sessions[session_id]
    
    
    new_session_id = str(uuid.uuid4())
    messages = [sys_turn.copy()] if sys_turn else []
    sessions[new_session_id] = messages
    return new_session_id, messages

def save_session_message(session_id: str, message: Dict[str, Any]):
    """Lưu tin nhắn vào session"""
    if session_id in sessions:
        sessions[session_id].append(message)
    else:
        
        print(f"Warning: Session {session_id} not found when trying to save message.")

def delete_session(session_id: str) -> bool:
    """Xóa session"""
    if session_id in sessions:
        del sessions[session_id]
        return True
    return False
