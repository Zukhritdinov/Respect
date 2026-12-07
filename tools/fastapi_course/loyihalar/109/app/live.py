import asyncio

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app import db
from app.deps import user_by_token

router = APIRouter()


class ConnectionManager:
    def __init__(self) -> None:
        self.active: set[WebSocket] = set()

    async def broadcast(self, xabar: dict) -> None:
        async def yubor(ws: WebSocket) -> None:
            try:
                async with asyncio.timeout(2):
                    await ws.send_json(xabar)
            except Exception:
                self.active.discard(ws)

        await asyncio.gather(*(yubor(ws) for ws in list(self.active)))


manager = ConnectionManager()


@router.websocket("/ws/orders")
async def orders_feed(ws: WebSocket):
    await ws.accept()
    user = None
    try:
        async with asyncio.timeout(5):
            xabar = await ws.receive_json()
        async with db.SessionLocal() as session:
            user = await user_by_token(str(xabar["token"]), session)
    except WebSocketDisconnect:
        return
    except (TimeoutError, ValueError, KeyError, TypeError):
        pass
    if user is None or user.role not in ("manager", "admin"):
        await ws.close(code=1008)
        return
    manager.active.add(ws)
    try:
        await ws.send_json({"event": "tayyor"})
        while True:
            await ws.receive_text()
    except (WebSocketDisconnect, KeyError):
        pass
    finally:
        manager.active.discard(ws)
