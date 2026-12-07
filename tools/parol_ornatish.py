"""Foydalanuvchiga yangi parol o'rnatish (mahalliy ishlab chiqish uchun, email yuborilmaganda).

Parol terminalda so'raladi va ekranda ko'rinmaydi; bazaga faqat uning hash'i yoziladi.
Eski kirish tokenlari bekor qilinadi, o'zgarish CRM jurnaliga yoziladi.

    backend\\.venv\\Scripts\\python.exe tools\\parol_ornatish.py AbduvahobZuhritdinov
"""
import asyncio
import getpass
import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)  # backend/.env (ishlab chiqish bazasi manzili) shu papkadan o'qiladi

from sqlmodel import select, update  # noqa: E402
from sqlmodel.ext.asyncio.session import AsyncSession  # noqa: E402

from app.crm.audit import record  # noqa: E402
from app.db import engine  # noqa: E402
from app.models import RefreshToken, User  # noqa: E402
from app.security import password_hash  # noqa: E402


async def main(login: str) -> int:
    async with AsyncSession(engine) as s:
        u = (await s.exec(select(User).where((User.username == login) | (User.email == login.lower())))).first()
        if not u:
            print(f"Foydalanuvchi topilmadi: {login}")
            return 1
        print(f"Foydalanuvchi: {u.username} ({u.email})")
        p1 = getpass.getpass("Yangi parol (kamida 8 belgi, ekranda ko'rinmaydi): ")
        if len(p1) < 8:
            print("Parol juda qisqa — kamida 8 belgi bo'lsin.")
            return 1
        if getpass.getpass("Yana bir marta: ") != p1:
            print("Parollar mos kelmadi, hech narsa o'zgarmadi.")
            return 1
        u.hashed_password = password_hash.hash(p1)
        s.add(u)
        await s.exec(update(RefreshToken).where(RefreshToken.user_id == u.id).values(revoked=True))
        record(s, None, "user.password_set", "user", u.id, {"izoh": "terminal orqali (tools/parol_ornatish.py)"})
        await s.commit()
        print("✅ Parol o'rnatildi. Endi saytga yangi parol bilan kiring.")
        return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Ishlatish: python tools/parol_ornatish.py <login yoki email>")
        raise SystemExit(1)
    raise SystemExit(asyncio.run(main(sys.argv[1])))
