import logging

import httpx

from app.config import get_settings

log = logging.getLogger("respect.mail")
OUTBOX: list[dict] = []  # dev/test uchun: yuborilgan xatlar


async def send_email(to: str, subject: str, html: str) -> None:
    s = get_settings()
    OUTBOX.append({"to": to, "subject": subject, "html": html})
    if not s.resend_api_key:
        log.warning("RESEND_API_KEY yo'q — xat yuborilmadi (faqat logda): %s | %s", to, subject)
        return
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {s.resend_api_key}"},
                json={"from": s.mail_from, "to": [to], "subject": subject, "html": html},
            )
            r.raise_for_status()
    except Exception:
        log.exception("Email yuborilmadi: %s", to)


async def send_reset_email(to: str, username: str, link: str) -> None:
    html = (
        f"<p>Salom, {username}!</p>"
        f"<p>Respect School parolingizni tiklash uchun havola (30 daqiqa amal qiladi):</p>"
        f'<p><a href="{link}">{link}</a></p>'
        f"<p>Agar siz so'ramagan bo'lsangiz, bu xatni e'tiborsiz qoldiring.</p>"
    )
    await send_email(to, "Parolni tiklash — Respect School", html)
