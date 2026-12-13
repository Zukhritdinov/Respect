"""«Docker» kursini yig'uvchi. Darslar tools/docker_course/darslar/*.md da —
HTML/CSS/aiogram kursi bilan bir xil Markdown + @test format. Docker brauzerda ishlamagani
uchun jonli misol/mashq (@demo/@task) ishlatilmaydi: darslar nazariya + buyruq bloklari
(```bash / ```dockerfile / ```yaml) + @test (5–10 savol). To'liq reja: REJA.md. Yig'ish:

    backend/.venv/Scripts/python.exe -X utf8 tools/docker_course/build_docker.py
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_css", HERE.parent / "css_course" / "build_css.py")
build_css = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_css)

EMOJI = {
    "Nega Docker?": "🐳",
    "O'rnatish va birinchi konteyner": "⚙️",
    "Image va Container": "📦",
    "Konteynerlar bilan ishlash": "🧰",
    "Image'lar bilan ishlash": "🏗️",
    "Dockerfile": "📝",
    "Volumes — ma'lumot saqlash": "💾",
    "Network": "🌐",
    "Docker Compose": "🧩",
    "Ko'p-konteynerli loyiha": "🏆",
    "Productionga chiqarish": "🚢",
}

if __name__ == "__main__":
    sys.exit(build_css.build("docker", HERE / "darslar", EMOJI, "bash"))
