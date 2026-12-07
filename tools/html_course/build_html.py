"""«HTML» kursini yig'uvchi. Darslar tools/html_course/darslar/*.md da — CSS kursi bilan bir xil format
(@demo, @task, @amaliyot, @test; tekshiruv qatorlarida HTML uchun @soni, @matn, @attr:nom, @bor ham bor —
frontend/src/components/cssLive.ts). Yig'ish tools/css_course/build_css.py dagi build() bilan:

    backend/.venv/Scripts/python.exe -X utf8 tools/html_course/build_html.py
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_css", HERE.parent / "css_course" / "build_css.py")
build_css = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_css)

EMOJI = {
    "Boshlash": "🚀", "Matn": "📝", "Havolalar va media": "🖼️", "Sahifa tuzilmasi": "🧱",
    "Jadvallar": "📊", "Formalar": "📋", "Qo'shimcha imkoniyatlar": "✨", "Yakun": "🏁",
}

if __name__ == "__main__":
    sys.exit(build_css.build("html", HERE / "darslar", EMOJI, "html"))
