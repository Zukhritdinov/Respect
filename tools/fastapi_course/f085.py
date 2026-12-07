"""85-mavzu: FastAPI buyruq qatori — CLI (FastAPI hujjati: FastAPI CLI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (FastAPI CLI), `fastapi --help` / `dev --help` / `run --help` chiqishlari.
Buyruqlar alohida muhitda (fastapi[standard] 0.162.0, fastapi-cli 0.0.34) ishga tushirilgan; loyiha muhitida CLI o'rnatilmagan.
"""

STYLE = 2

TOPIC = {
    "id": 85,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "FastAPI buyruq qatori (CLI)",
    "emoji": "🚗",
    "description": "fastapi dev va fastapi run farqi, ilova qanday topiladi, pyproject.toml dagi entrypoint, asosiy parametrlar va uvicorn bilan solishtirish.",
}

LESSONS = [
    {
        "id": "85.1",
        "title": "fastapi dev, fastapi run va entrypoint",
        "body": [
            ("p", "Kurs davomida serverni `uvicorn app.main:app` bilan ishga tushirdik. `fastapi` buyrug'i — uning ustidagi qulay qobiq: ilovani o'zi topadi va muhitga mos sozlamalarni tanlaydi. U alohida o'rnatiladi:"),
            ("shell", """pip install "fastapi[standard]"
fastapi --version"""),
            ("warn", "Oddiy `pip install fastapi` dan keyin `fastapi dev` yozsangiz, \"please install fastapi[standard]\" degan xato chiqadi. Kursdagi loyiha muhitida ham shunday — u yerda `uvicorn` ishlatiladi."),
            ("table", [
                ["", "`fastapi dev`", "`fastapi run`"],
                ["Maqsad", "Ishlab chiqish", "Ishlab chiqarish (server)"],
                ["Avto-qayta yuklash", "Yoqilgan", "O'chirilgan"],
                ["Tinglaydigan manzil", "`127.0.0.1` — faqat shu kompyuter", "`0.0.0.0` — tarmoqdagi hamma"],
                ["Port", "8000", "8000 (yoki `PORT` muhit o'zgaruvchisi)"],
                ["`--workers`", "Yo'q", "Bor (92-mavzu)"],
            ]),
            ("h3", "Ilova qanday topiladi?"),
            ("p", "Yo'l berilmasa, CLI shu fayllarni navbat bilan qidiradi: `main.py`, `app.py`, `api.py`, `app/main.py`, `app/app.py`, `app/api.py`; ichidan `app` yoki `api` nomli o'zgaruvchini (bo'lmasa — birinchi topilgan FastAPI obyektini) oladi. "
                  "Ishonchliroq yo'l — `pyproject.toml` da bir marta yozib qo'yish:"),
            ("shell", """# pyproject.toml
[tool.fastapi]
entrypoint = "app.main:app"      # app/main.py ichidagi app o'zgaruvchisi"""),
            ("p", "Shundan keyin loyiha papkasida `fastapi run` yoki `fastapi dev` yetarli. Quyida — shu sozlama bilan ishga tushirilgan haqiqiy chiqish (qisqartirilgan):"),
            ("shell", """fastapi run --port 8123

 Starting FastAPI in production mode
 Using import string: app.main:app
 Server started at http://0.0.0.0:8123
    Documentation at http://0.0.0.0:8123/docs

INFO:     Started server process
INFO:     Application startup complete.
INFO:     127.0.0.1 - "GET / HTTP/1.1" 200 OK"""),
            ("p", "`app.main:app` matnini kod qanday ma'noga aylantirishini ko'rish oson — `:` dan oldin modul, keyin o'zgaruvchi:"),
            ("code", {
                "files": {"app/__init__.py": "", "app/main.py": "from fastapi import FastAPI\n\napp = FastAPI(title=\"Kitob do'koni\")\n"},
                "code": '''from importlib import import_module


def ilovani_top(entrypoint: str):
    modul, _, nom = entrypoint.partition(":")
    return getattr(import_module(modul), nom)


print(ilovani_top("app.main:app").title)
ilovani_top("app.main:server")''',
                "error": "AttributeError: module 'app.main' has no attribute 'server'",
                "lines": [(5, "`partition(\":\")` — modul va o'zgaruvchi nomini ajratadi."),
                          (6, "Modul import qilinadi, o'zgaruvchi olinadi. Uvicorn ham, CLI ham mohiyatan shuni bajaradi."),
                          (10, "O'zgaruvchi nomi xato — eng ko'p uchraydigan ishga tushirish xatosi. Modul topilmasa, `ModuleNotFoundError` — odatda buyruq noto'g'ri papkadan berilgan.")],
            }),
            ("table", [
                ["Parametr", "Vazifasi"],
                ["`--port`, `--host`", "Port va manzil"],
                ["`--entrypoint`, `-e`", "`modul:ilova` ni buyruqda berish"],
                ["`--app`", "O'zgaruvchi nomi (`app` bo'lmasa)"],
                ["`--workers` (run)", "Ishchi jarayonlar soni"],
                ["`--root-path`", "Proksi prefiksi (69.2)"],
                ["`--forwarded-allow-ips`", "Ishonchli proksilar (69.1)"],
            ]),
            ("warn", "`fastapi dev` ni serverda ishlatmang: avto-qayta yuklash ko'p resurs oladi va barqaror emas. `fastapi run` ni esa umumiy Wi-Fi'dagi noutbukda o'ylamasdan ishlatmang: `0.0.0.0` tufayli tarmoqdagi boshqalar ham kira oladi."),
            ("summary", [
                "`pip install \"fastapi[standard]\"` — CLI shu bilan keladi.",
                "`fastapi dev`: qayta yuklash, 127.0.0.1; `fastapi run`: barqaror, 0.0.0.0, `--workers`.",
                "`pyproject.toml`: `[tool.fastapi] entrypoint = \"app.main:app\"`.",
                "Ichkarida — Uvicorn; `uvicorn app.main:app` ham to'liq yetarli.",
                "Keyingi mavzu: muharrirlarda ishlash.",
            ]),
        ],
        "exercises": [
            ("Ishlab chiqish rejimida ishga tushiruvchi buyruq?", ["fastapi dev"]),
            ("CLI'ni o'rnatadigan paket yozuvi? (`pip install \"...\"`)", ["fastapi[standard]", "\"fastapi[standard]\""]),
            ("`fastapi run` standart holatda qaysi manzilda tinglaydi?", ["0.0.0.0"]),
        ],
        "quiz": [
            ("`fastapi dev` avto-qayta yuklashi?", ["Yoqilgan", "O'chirilgan", "Faqat --reload bilan", "Yo'q"], "Ishlab chiqish."),
            ("`fastapi dev` manzili?", ["127.0.0.1", "0.0.0.0", "localhost:80", "Tasodifiy"], "Faqat shu kompyuter."),
            ("`app.main:app` dagi birinchi qism?", ["Modul (app/main.py)", "O'zgaruvchi", "Papka", "Port"], "modul:o'zgaruvchi."),
            ("Serverda qaysi buyruq?", ["fastapi run", "fastapi dev", "python main.py --reload", "fastapi test"], "Barqaror."),
            ("`--workers` qaysi buyruqda?", ["run", "dev", "Ikkalasida", "Hech birida"], "Ishchi jarayonlar."),
            ("CLI ichkarida nimani ishlatadi?", ["Uvicorn", "Nginx", "Gunicorn majburiy", "Flask"], "ASGI server."),
        ],
    },
]

HOMEWORK = [
    "1) Yangi muhitda `fastapi[standard]` o'rnatib, 43.2-darsdagi paketni `pyproject.toml` entrypoint bilan ishga tushiring.",
    "2) `fastapi dev` ishlab turganda kodni o'zgartiring va terminaldagi qayta yuklash xabarini kuzating; `fastapi run` da xuddi shuni takrorlang.",
]

EXTRA = [
    ("Ishlab chiqish?", ["fastapi dev", "fastapi run", "fastapi start", "fastapi serve"], "Reload."),
    ("Server?", ["fastapi run", "fastapi dev", "fastapi prod", "fastapi go"], "0.0.0.0."),
    ("Entrypoint fayli?", ["pyproject.toml", "setup.py", ".env", "main.ini"], "[tool.fastapi]."),
    ("O'rnatish?", ["fastapi[standard]", "fastapi", "fastapi-full", "uvicorn"], "CLI bilan."),
    ("Modul topilmasa xato?", ["ModuleNotFoundError", "AttributeError", "404", "KeyError"], "Papkani tekshiring."),
]
