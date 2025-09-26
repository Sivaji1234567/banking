from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import json
from datetime import datetime

app = FastAPI(title="Chat Application API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class Message(BaseModel):
    content: str
    sender: str
    timestamp: datetime

class ChatRoom(BaseModel):
    id: str
    name: str
    participants: List[str]

# In-memory storage (replace with database in production)
chat_rooms: Dict[str, ChatRoom] = {}
messages: Dict[str, List[Message]] = {}
active_connections: Dict[str, WebSocket] = {}

# Create default chat room
default_room = ChatRoom(
    id="general",
    name="General Chat",
    participants=[]
)
chat_rooms["general"] = default_room
messages["general"] = []

@app.get("/chat-rooms")
async def get_chat_rooms():
    return list(chat_rooms.values())

@app.get("/messages/{room_id}")
async def get_messages(room_id: str):
    if room_id not in messages:
        return []
    return messages[room_id]

@app.websocket("/ws/{room_id}/{username}")
async def websocket_endpoint(websocket: WebSocket, room_id: str, username: str):
    await websocket.accept()
    
    if room_id not in chat_rooms:
        await websocket.close(code=4004, reason="Chat room not found")
        return
    
    # Store connection
    connection_id = f"{username}_{room_id}"
    active_connections[connection_id] = websocket
    
    # Add user to room if not already there
    if username not in chat_rooms[room_id].participants:
        chat_rooms[room_id].participants.append(username)
    
    # Send welcome message
    welcome_message = {
        "type": "system",
        "content": f"{username} joined the chat",
        "timestamp": datetime.utcnow().isoformat()
    }
    await websocket.send_text(json.dumps(welcome_message))
    
    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Create message
            message = Message(
                content=message_data["content"],
                sender=username,
                timestamp=datetime.utcnow()
            )
            
            # Store message
            if room_id not in messages:
                messages[room_id] = []
            messages[room_id].append(message)
            
            # Broadcast to all connections in the room
            broadcast_message = {
                "type": "message",
                "content": message.content,
                "sender": username,
                "timestamp": message.timestamp.isoformat()
            }
            
            for conn_id, conn in active_connections.items():
                if conn_id.endswith(f"_{room_id}"):
                    try:
                        await conn.send_text(json.dumps(broadcast_message))
                    except:
                        # Remove broken connections
                        del active_connections[conn_id]
                        
    except WebSocketDisconnect:
        # Remove connection
        if connection_id in active_connections:
            del active_connections[connection_id]
        
        # Remove user from room participants
        if username in chat_rooms[room_id].participants:
            chat_rooms[room_id].participants.remove(username)
        
        # Broadcast leave message
        leave_message = {
            "type": "system",
            "content": f"{username} left the chat",
            "timestamp": datetime.utcnow().isoformat()
        }
        
        for conn_id, conn in active_connections.items():
            if conn_id.endswith(f"_{room_id}"):
                try:
                    await conn.send_text(json.dumps(leave_message))
                except:
                    del active_connections[conn_id]

@app.get("/")
async def read_root():
    return {"message": "Chat Application API", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)