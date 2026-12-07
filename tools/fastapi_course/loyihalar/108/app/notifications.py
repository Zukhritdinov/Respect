import logging

logger = logging.getLogger("dokon")
SENT: list[dict] = []


def send_email(email: str, order_id: int, total: int) -> None:
    """Haqiqiy loyihada bu yerda SMTP yoki email xizmati bo'ladi."""
    SENT.append({"to": email, "subject": f"Buyurtma #{order_id}", "total": total})


def notify_order(email: str, order_id: int, total: int) -> None:
    try:
        send_email(email, order_id, total)
    except Exception:
        logger.exception("Buyurtma %s uchun xat yuborilmadi", order_id)
