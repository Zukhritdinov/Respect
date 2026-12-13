"""«Aiogram» (Telegram botlar) kursini yig'uvchi. Darslar tools/aiogram_course/darslar/*.md da —
HTML/CSS kursi bilan bir xil Markdown + @test format. Bot brauzerda ishlamagani uchun jonli
misol/mashq (@demo/@task) ishlatilmaydi: darslar nazariya + kod bloklari (```python / ```bash,
highlighter'da python yo'q — oddiy <pre>) + @test (5–10 savol). Yig'ish:

    backend/.venv/Scripts/python.exe -X utf8 tools/aiogram_course/build_aiogram.py
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_css", HERE.parent / "css_course" / "build_css.py")
build_css = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_css)

EMOJI = {
    "Kirish va tayyorgarlik": "🚀",
    "Birinchi bot": "🤖",
    "Handlerlar va filtrlar": "🎯",
    "Klaviaturalar": "⌨️",
    "FSM — holatlar mashinasi": "🔄",
    "Ma'lumotlar bazasi": "🗄️",
    "Middleware, media va xatoliklar": "🧩",
    "Admin panel": "🛡️",
    "Ilg'or: PostgreSQL va SQLAlchemy": "🐘",
    "Yakuniy loyiha: ShopBot": "🏆",
    "Yakun": "🏁",
}

if __name__ == "__main__":
    sys.exit(build_css.build("aiogram", HERE / "darslar", EMOJI, "python"))
