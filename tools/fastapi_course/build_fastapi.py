"""FastAPI kursini yig'uvchi.

Qayta yozilgan mavzular shu papkadagi fNNN.py fayllarida (f003.py — 3-mavzu). Har bir FastAPI misoli haqiqiy ilova sifatida
ishga tushiriladi va "http" ro'yxatidagi so'rovlar TestClient orqali yuboriladi — javob darsdagi natija bilan solishtiriladi.
Qayta yozilmagan mavzular course.json'da avvalgidek qoladi (birlashtirish rejimi).

FastAPI o'rnatilgan muhitda ishga tushiring (loyiha ildizidan):
    backend\\.venv\\Scripts\\python.exe tools\\fastapi_course\\build_fastapi.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "python_course"))

import build as core  # noqa: E402  (tools/python_course/build.py — umumiy yig'uvchi)

core.configure("fastapi", HERE, "f[0-9][0-9][0-9].py", merge=True)
raise SystemExit(core.main())
