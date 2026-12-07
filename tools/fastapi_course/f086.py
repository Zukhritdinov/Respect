"""86-mavzu: Muharrirlarda ishlash — PyCharm va VS Code (FastAPI hujjati: Editor Support; Debugging).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Editor Support, Debugging), PyCharm va VS Code umumiy imkoniyatlari.
Muharrir oynalaridagi qadamlar qo'lda sinalmagan (menyu nomlari versiyaga qarab farq qilishi mumkin); kod misollari ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 86,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "Muharrirlarda ishlash (PyCharm, VS Code)",
    "emoji": "🧭",
    "description": "PyCharm va VS Code'da loyihani ochish, muhitni tanlash, serverni ishga tushirish va debug qilish; tur izohlari nega avtokomplit beradi va ko'p uchraydigan sozlash xatolari.",
}

LESSONS = [
    {
        "id": "86.1",
        "title": "Sozlash, ishga tushirish va avtokomplit",
        "body": [
            ("p", "Muharrirning yarmi — to'g'ri sozlashda. Ko'p \"kod ishlamayapti\" muammolari aslida ikki narsadan: noto'g'ri **Python muhiti** yoki noto'g'ri **ishchi papka** (working directory). Ikkalasini kod bilan tekshirish oson:"),
            ("code", {
                "code": '''import sys
from importlib.util import find_spec
from pathlib import Path


def tekshir() -> dict:
    return {
        "virtual_muhit": sys.prefix != sys.base_prefix,
        "fastapi_bor": find_spec("fastapi") is not None,
        "main_py_korinadi": Path("app/main.py").exists(),
    }


print(tekshir())''',
                "files": {"app/main.py": "app = None\n"},
                "out": '''{'virtual_muhit': True, 'fastapi_bor': True, 'main_py_korinadi': True}''',
                "lines": [(8, "`True` — virtual muhitdasiz. `False` bo'lsa, muharrir umumiy Python'ni tanlagan: paketlar topilmaydi."),
                          (9, "`fastapi` shu muhitda o'rnatilganmi. `False` — `No module named 'fastapi'` xatosining sababi."),
                          (10, "Ishchi papka to'g'rimi. `False` — `No module named 'app'` xatosining sababi.")],
            }),
            ("h3", "PyCharm"),
            ("steps", [
                "**File → Open** — `app` papkasini **o'z ichiga olgan** papkani oching (masalan, `backend`).",
                "**Settings → Python → Interpreter** — loyihaning `.venv\\Scripts\\python.exe` faylini tanlang.",
                "**Run → Edit Configurations → + → Python**: `script` o'rniga `module` ni tanlab, `uvicorn` yozing; parametrlar: `app.main:app --reload --port 8000`; ishchi papka — loyiha papkasi.",
                "▶ (Shift+F10) — ishga tushirish, 🐞 (Shift+F9) — debug.",
            ]),
            ("h3", "VS Code"),
            ("steps", [
                "Loyiha papkasini oching, **Python** kengaytmasini o'rnating.",
                "`Ctrl+Shift+P` → **Python: Select Interpreter** → `.venv`.",
                "**Run and Debug → create a launch.json → Python Debugger → FastAPI** — sozlama avtomatik yaratiladi; F5 — debug.",
                "Rasmiy **FastAPI** kengaytmasi (FastAPI Labs) barcha endpoint'larni daraxt ko'rinishida ko'rsatadi va yo'l bo'yicha qidiradi.",
            ]),
            ("tip", "Menyu nomlari muharrir versiyasiga qarab biroz farq qilishi mumkin. Debug paytida to'xtash nuqtasi ishlamasa, `--reload` ni olib tashlang: u serverni alohida jarayonda ochadi va muharrir har doim ham unga ulana olmaydi."),
            ("h3", "Nega FastAPI'da avtokomplit yaxshi ishlaydi?"),
            ("p", "Muharrir kodni ishga tushirmaydi — u **tur izohlarini** o'qiydi. `dict` qaytarsangiz, u ichida nima borligini bilmaydi; model qaytarsangiz, har maydonni biladi. Xato nom yozilganda farq:"),
            ("code", {
                "code": '''from pydantic import BaseModel


class Kitob(BaseModel):
    nom: str
    narx: int


def chegirma_lugat(k: dict) -> float:
    return k["narhx"] * 0.9


def chegirma_model(k: Kitob) -> float:
    return k.narhx * 0.9


for f, qiymat in [(chegirma_lugat, {"nom": "Sarob", "narx": 70000}), (chegirma_model, Kitob(nom="Sarob", narx=70000))]:
    try:
        f(qiymat)
    except (KeyError, AttributeError) as e:
        print(f.__name__, "->", type(e).__name__)''',
                "out": '''chegirma_lugat -> KeyError
chegirma_model -> AttributeError''',
                "lines": [(10, "Xato kalit. Muharrir jim turadi — lug'at kalitlarini bilmaydi; xato faqat ishga tushganda."),
                          (14, "Xato atribut. Muharrir **yozayotganingizdayoq** tagiga chizadi: `Kitob` da `narhx` yo'q.")],
            }),
            ("table", [
                ["Xato xabari", "Sabab", "Yechim"],
                ["`No module named 'fastapi'`", "Boshqa Python muhiti tanlangan", "Interpreter sifatida `.venv` ni tanlash"],
                ["`No module named 'app'`", "Ishchi papka noto'g'ri", "Working directory = `app` ning ota papkasi"],
                ["`attempted relative import...`", "Fayl `python app/main.py` bilan ishga tushirilgan", "Modul sifatida: `uvicorn app.main:app`"],
                ["`[Errno 10048]` / `address already in use`", "Port band", "Eski serverni to'xtatish yoki boshqa port"],
            ]),
            ("summary", [
                "Ikki narsani tekshiring: Python muhiti va ishchi papka.",
                "PyCharm: module `uvicorn`, parametr `app.main:app --reload`.",
                "VS Code: interpreter `.venv`, F5 bilan debug.",
                "Tur izohlari va modellar — avtokomplit va erta xato.",
                "Keyingi bo'lim: ilovani serverga joylashtirish.",
            ]),
        ],
        "exercises": [
            ("`No module named 'app'` xatosida PyCharm'ning qaysi maydoni noto'g'ri? (ingliz tilida)", ["Working directory", "working directory"]),
            ("PyCharm'da script o'rniga module tanlanganda qaysi modul yoziladi?", ["uvicorn"]),
        ],
        "quiz": [
            ("`No module named 'fastapi'` sababi?", ["Boshqa Python muhiti tanlangan", "Ishchi papka", "Port band", "CORS"], "Interpreter."),
            ("`No module named 'app'` sababi?", ["Ishchi papka noto'g'ri", "fastapi yo'q", "Port band", "JWT"], "Working directory."),
            ("Muharrir avtokomplitni nimadan oladi?", ["Tur izohlaridan", "Kodni ishga tushirib", "Log'dan", "Bazadan"], "Statik tahlil."),
            ("Lug'at o'rniga model foydasi (muharrirda)?", ["Xato nom yozayotgandayoq ko'rinadi", "Tezroq ishlaydi", "Kam xotira", "Farqi yo'q"], "narhx."),
            ("Port band xatosida?", ["Eski serverni to'xtatish yoki boshqa port", "Python'ni qayta o'rnatish", "Bazani o'chirish", "CORS yoqish"], "10048."),
        ],
    },
]

HOMEWORK = [
    "1) O'z muharriringizda serverni debug rejimida yoqing, bitta endpoint'ga to'xtash nuqtasi qo'ying va `/docs` dan so'rov yuborib, o'zgaruvchilarni ko'ring.",
    "2) Loyihangizdagi `dict` qaytaradigan uchta funksiyani model qaytaradigan qiling va avtokomplit farqini kuzating.",
]

EXTRA = [
    ("Muhit tekshiruvi?", ["sys.prefix != sys.base_prefix", "sys.path", "os.name", "sys.argv"], "Virtual muhit."),
    ("PyCharm module?", ["uvicorn", "fastapi.main", "app", "python"], "Parametr app.main:app."),
    ("VS Code interpreter?", ["Python: Select Interpreter", "Python: Run", "FastAPI: Start", "Git: Clone"], "Ctrl+Shift+P."),
    ("Debug nuqtasi ishlamasa?", ["--reload ni olib tashlash", "Portni o'zgartirish", "CORS", "Qayta o'rnatish"], "Alohida jarayon."),
    ("Avtokomplit manbai?", ["Tur izohlari", "Izohlar (#)", "Test", "README"], "Turlar."),
]
