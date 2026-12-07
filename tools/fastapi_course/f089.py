"""89-mavzu: Serverni qo'lda ishga tushirish (FastAPI hujjati: Run a Server Manually).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — Run a Server Manually), Uvicorn hujjati.
Misolda haqiqiy Uvicorn serveri ishga tushirilib, tarmoq orqali so'rov yuboriladi.
"""

STYLE = 2

TOPIC = {
    "id": 89,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "Serverni qo'lda ishga tushirish",
    "emoji": "🔌",
    "description": "ASGI server nima va nega kerak, Uvicorn va muqobillari, host/port/reload parametrlari, haqiqiy server bilan TestClient farqi va to'g'ri to'xtatish.",
}

LESSONS = [
    {
        "id": "89.1",
        "title": "ASGI server: Uvicorn",
        "body": [
            ("life", "FastAPI — oshpaz: buyurtmani qanday tayyorlashni biladi. Lekin eshikni ochib, mijozni kutib oladigan va taomni olib boradigan ofitsiant kerak. Bu — **ASGI server**."),
            ("p", "FastAPI'ning o'zi tarmoqni tinglamaydi: u faqat `scope, receive, send` (67.2) bilan chaqiriladigan ilova. Portni ochish, HTTP baytlarini o'qish va javobni yuborish — server ishi. `TestClient` serverni chetlab o'tardi; bu yerda esa **haqiqiy** Uvicorn serverini yoqib, unga tarmoq orqali so'rov yuboramiz:"),
            ("code", {
                "code": '''import threading
import time
from contextlib import asynccontextmanager

import httpx
import uvicorn
from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("1) ilova ishga tushdi")
    yield
    print("3) ilova to'g'ri to'xtadi")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def bosh(request: Request):
    return {"kim": request.client.host, "http": request.scope["http_version"]}


server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=0, log_level="warning"))
oqim = threading.Thread(target=server.run)
oqim.start()
while not server.started:
    time.sleep(0.01)
port = server.servers[0].sockets[0].getsockname()[1]

javob = httpx.get(f"http://127.0.0.1:{port}/")
print("2)", javob.status_code, javob.json(), "| server:", javob.headers["server"])

server.should_exit = True
oqim.join()''',
                "out": '''1) ilova ishga tushdi
2) 200 {'kim': '127.0.0.1', 'http': '1.1'} | server: uvicorn
3) ilova to'g'ri to'xtadi''',
                "lines": [(25, "Buyruq qatoridagi `uvicorn main:app --host 127.0.0.1 --port ...` ning koddagi ko'rinishi. `port=0` — bo'sh portni tizim tanlaydi (misol boshqa serverga xalaqit bermasin)."),
                          (28, "Server lifespan tugaguncha `started` bo'lmaydi — ilova tayyor bo'lmasdan so'rov qabul qilinmaydi."),
                          (32, "Haqiqiy tarmoq so'rovi. `TestClient` da `kim` o'rnida `testclient` edi (65-mavzu), bu yerda — haqiqiy IP."),
                          (35, "To'xtatish so'raladi: yangi ulanishlar qabul qilinmaydi, boshlangan so'rovlar tugatiladi, keyin lifespan yopiladi. `Ctrl+C` ham shunday.")],
            }),
            ("h3", "Buyruq qatorida"),
            ("shell", """pip install "uvicorn[standard]"

uvicorn main:app --host 0.0.0.0 --port 8000      # server uchun
uvicorn main:app --reload                        # faqat ishlab chiqish uchun"""),
            ("table", [
                ["Parametr", "Ma'nosi"],
                ["`main:app`", "`main.py` ichidagi `app` o'zgaruvchisi (85-mavzu)"],
                ["`--host 127.0.0.1`", "Faqat shu kompyuterdan (standart)"],
                ["`--host 0.0.0.0`", "Barcha tarmoq manzillaridan"],
                ["`--port 8000`", "Port"],
                ["`--reload`", "Kod o'zgarsa qayta yuklash — serverda **ishlatmang**"],
                ["`--workers 4`", "Ishchi jarayonlar (92-mavzu)"],
            ]),
            ("p", "Uvicorn yagona emas, ASGI standart bo'lgani uchun boshqasini ham qo'yish mumkin: **Hypercorn** (HTTP/2), **Granian** (Rust asosida), **Daphne** (Django Channels). Ilova kodi o'zgarmaydi."),
            ("warn", "\"Server\" so'zi ikki ma'noda ishlatiladi: masofadagi **kompyuter** va unda ishlaydigan **dastur** (Uvicorn). Xabarlarda qaysi biri haqida gap ketayotganiga e'tibor bering."),
            ("p", "Bu buyruq bilan ilova ishlaydi, lekin hali joylashtirilgan emas: HTTPS yo'q (90), kompyuter qayta yonsa o'zi ko'tarilmaydi (91), bitta jarayon (92)."),
            ("summary", [
                "FastAPI — ilova, portni tinglaydigan — ASGI server (Uvicorn, Hypercorn, Granian).",
                "`uvicorn main:app --host 0.0.0.0 --port 8000`; serverda `--reload` yo'q.",
                "To'g'ri to'xtashda boshlangan so'rovlar tugatiladi va lifespan yopiladi.",
                "Keyingi mavzu: HTTPS.",
            ]),
        ],
        "exercises": [
            ("FastAPI bilan eng ko'p ishlatiladigan ASGI server?", ["Uvicorn", "uvicorn"]),
            ("Barcha tarmoq manzillaridan qabul qilish uchun `--host` qiymati?", ["0.0.0.0"]),
            ("Serverda ishlatilmasligi kerak bo'lgan, kodni kuzatuvchi parametr?", ["--reload", "reload"]),
        ],
        "quiz": [
            ("FastAPI portni o'zi tinglaydimi?", ["Yo'q, ASGI server tinglaydi", "Ha", "Faqat 80-portda", "Faqat HTTPS'da"], "Ilova va server."),
            ("`main:app` ma'nosi?", ["main.py dagi app o'zgaruvchisi", "main papkasi", "app fayli", "Port"], "modul:o'zgaruvchi."),
            ("`--host 127.0.0.1`?", ["Faqat shu kompyuterdan", "Hammadan", "Faqat HTTPS", "Faqat Docker"], "Mahalliy."),
            ("Uvicorn'ni Hypercorn'ga almashtirsak ilova kodi?", ["O'zgarmaydi", "Qayta yoziladi", "Faqat import o'zgaradi", "Mumkin emas"], "ASGI standart."),
            ("Server to'g'ri to'xtaganda boshlangan so'rovlar?", ["Tugatiladi", "Uziladi", "Qayta yuboriladi", "Saqlanadi"], "Graceful."),
        ],
    },
]

HOMEWORK = [
    "1) Ilovangizni `uvicorn` bilan `0.0.0.0` da yoqing va telefoningizdan (bir xil Wi-Fi) kompyuteringizning IP manzili orqali oching.",
    "2) 10 soniya kutadigan endpoint yozing, so'rov yuborib, shu paytda serverda `Ctrl+C` bosing: javob kelgach to'xtaydimi?",
]

EXTRA = [
    ("ASGI server?", ["Uvicorn", "Nginx", "PostgreSQL", "Git"], "Ilovani yuritadi."),
    ("Standart host?", ["127.0.0.1", "0.0.0.0", "8.8.8.8", "localhost:80"], "Mahalliy."),
    ("--reload?", ["Faqat ishlab chiqish", "Faqat server", "Har doim", "Hech qachon"], "Resurs."),
    ("TestClient serverni?", ["Chetlab o'tadi", "Ishga tushiradi", "Almashtiradi", "O'chiradi"], "To'g'ridan-to'g'ri ASGI."),
    ("Rust asosidagi ASGI server?", ["Granian", "Daphne", "Gunicorn", "Caddy"], "Muqobil."),
]
