from typing import Any

from fastapi import Request

from app.crm.models import AuditLog
from app.ratelimit import client_ip
from app.security import now


def record(session, actor_id: int | None, action: str, entity: str, entity_id: Any = None,
           data: dict | None = None, request: Request | None = None) -> AuditLog:
    """Jurnalga yozuv qo'shadi. Commit qilmaydi: o'zgarish bilan BIR tranzaksiyada saqlansin
    (o'zgarish saqlanib, jurnal yozilmay qolishi mumkin bo'lmasin)."""
    log = AuditLog(
        at=now(), actor_id=actor_id, action=action, entity=entity,
        entity_id=None if entity_id is None else str(entity_id),
        data=data or {}, ip=client_ip(request) if request else None,
    )
    session.add(log)
    return log
