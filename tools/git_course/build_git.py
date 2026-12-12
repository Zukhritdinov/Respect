"""«Git va GitHub» kursini yig'uvchi. Darslar tools/git_course/darslar/*.md da — HTML/CSS kursi bilan bir xil
format (Markdown + @test), lekin Git brauzerda ishlamagani uchun jonli misol/mashq (@demo, @task) ishlatilmaydi:
darslar nazariya + buyruq bloklari (```bash) + test savollaridan iborat. Yig'ish tools/css_course/build_css.py
dagi build() bilan:

    backend/.venv/Scripts/python.exe -X utf8 tools/git_course/build_git.py
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_css", HERE.parent / "css_course" / "build_css.py")
build_css = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_css)

EMOJI = {
    "Boshlash": "🚀",
    "Git asoslari": "📦",
    "Vetvlar (branch)": "🌿",
    "GitHub va hamkorlik": "🐙",
    "Foydali vositalar": "🧰",
    "Yakun": "🏁",
}

if __name__ == "__main__":
    sys.exit(build_css.build("git", HERE / "darslar", EMOJI, "git"))
