from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
import json
import random
from typing import List, Dict

websocket_router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {
            "live-data": [],
            "performance-metrics": [],
            "notifications": []
        }

    async def connect(self, websocket: WebSocket, client_type: str):
        await websocket.accept()
        if client_type in self.active_connections:
            self.active_connections[client_type].append(websocket)

    def disconnect(self, websocket: WebSocket, client_type: str):
        if client_type in self.active_connections:
            if websocket in self.active_connections[client_type]:
                self.active_connections[client_type].remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str, client_type: str):
        if client_type in self.active_connections:
            for connection in self.active_connections[client_type]:
                try:
                    await connection.send_text(message)
                except Exception:
                    pass

manager = ConnectionManager()

@websocket_router.websocket("/live-data")
async def ws_live_data(websocket: WebSocket):
    await manager.connect(websocket, "live-data")
    try:
        # Loop and broadcast mock real-time telemetry racing details (or listen)
        while True:
            # Generate mock live telemetry
            telemetry_data = {
                "speed": 280 + random.randint(-40, 50),
                "rpm": 11000 + random.randint(-1000, 1500),
                "gear": random.randint(5, 8),
                "lap": 12,
                "position": 1,
                "tire_temp": {
                    "fl": 95 + random.randint(-5, 5),
                    "fr": 96 + random.randint(-5, 5),
                    "rl": 102 + random.randint(-5, 5),
                    "rr": 104 + random.randint(-5, 5)
                }
            }
            await websocket.send_text(json.dumps(telemetry_data))
            await asyncio.sleep(0.5)
    except WebSocketDisconnect:
        manager.disconnect(websocket, "live-data")

@websocket_router.websocket("/performance-metrics")
async def ws_performance_metrics(websocket: WebSocket):
    await manager.connect(websocket, "performance-metrics")
    try:
        while True:
            metrics_data = {
                "cpu": 20 + random.uniform(0, 15),
                "memory": 60 + random.uniform(0, 5),
                "latency": 15 + random.uniform(-5, 10),
                "rps": 12 + random.randint(-3, 5)
            }
            await websocket.send_text(json.dumps(metrics_data))
            await asyncio.sleep(1.0)
    except WebSocketDisconnect:
        manager.disconnect(websocket, "performance-metrics")

@websocket_router.websocket("/notifications")
async def ws_notifications(websocket: WebSocket):
    await manager.connect(websocket, "notifications")
    try:
        while True:
            # Echo keepalive or heartbeat
            data = await websocket.receive_text()
            await websocket.send_text(json.dumps({"status": "received", "data": data}))
    except WebSocketDisconnect:
        manager.disconnect(websocket, "notifications")
