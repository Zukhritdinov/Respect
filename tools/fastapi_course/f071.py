"""71-mavzu: WebSocket (FastAPI hujjati: WebSockets).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — WebSockets), Starlette WebSocket hujjati. Barcha misollar TestClient.websocket_connect bilan.
"""

STYLE = 2

TOPIC = {
    "id": 71,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "WebSocket",
    "emoji": "🔌",
    "description": "Ikki tomonlama doimiy aloqa: @app.websocket, accept, receive/send (matn va JSON), path/query parametrlari va Depends, uzilishni ushlash (WebSocketDisconnect), ulanishni kod bilan yopish va ko'p mijozli chat.",
}

LESSONS = [
    # ------------------------------------------------------------------ 71.1
    {
        "id": "71.1",
        "title": "@app.websocket: accept, receive, send",
        "body": [
            ("p", "SSE (45) — serverdan brauzerga bir tomonlama oqim. Chat, onlayn o'yin yoki birgalikda tahrirlashda esa **ikkala** tomon istalgan paytda xabar yuboradi. Buning uchun **WebSocket** bor: "
                  "bitta HTTP so'rov \"yangilanib\", doimiy ikki tomonlama kanalga aylanadi. FastAPI'da WebSocket endpoint'i `@app.websocket` bilan yoziladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.testclient import TestClient

app = FastAPI()


@app.websocket("/ws/{xona}")
async def chat(websocket: WebSocket, xona: str, ism: str = "mehmon"):
    await websocket.accept()
    await websocket.send_json({"tizim": f"{ism}, '{xona}' xonasiga xush kelibsiz"})
    try:
        while True:
            matn = await websocket.receive_text()
            await websocket.send_text(f"{ism}: {matn}")
    except WebSocketDisconnect as e:
        print(f"{ism} chiqdi, kod {e.code}")


mijoz = TestClient(app)
with mijoz.websocket_connect("/ws/python?ism=Aziz") as ws:
    print(ws.receive_json())
    ws.send_text("salom hammaga")
    print(ws.receive_text())
    ws.send_text("yield qanday ishlaydi?")
    print(ws.receive_text())
print("ulanish yopildi")''',
                "out": '''{'tizim': "Aziz, 'python' xonasiga xush kelibsiz"}
Aziz: salom hammaga
Aziz: yield qanday ishlaydi?
Aziz chiqdi, kod 1000
ulanish yopildi''',
                "lines": [(7, "`@app.websocket` — HTTP metodi yo'q, alohida turdagi endpoint. Path (`xona`) va query (`ism`) parametrlari odatdagidek tekshiriladi."),
                          (9, "`accept()` — ulanishni qabul qilish. Usiz hech qanday xabar yuborib bo'lmaydi."),
                          (12, "Ulanish ochiq ekan, xabarlarni kutib turamiz — har bir mijoz uchun shu sikl alohida ishlaydi."),
                          (13, "`receive_text()` keyingi xabar kelguncha kutadi; `send_text` / `send_json` — javob yuborish."),
                          (15, "Mijoz uzilganda `receive_*` `WebSocketDisconnect` ko'taradi — shu yerda tozalash qilinadi (masalan, chatdan o'chirish). `1000` — oddiy yopilish kodi."),
                          (20, "`TestClient.websocket_connect` — test mijozi; `with` tugaganda ulanish yopiladi.")],
            }),
            ("p", "Brauzerda WebSocket bir necha qator JavaScript bilan ochiladi (`https` saytda `wss://` ishlatiladi):"),
            ("shell", """const ws = new WebSocket("wss://respect.uz/ws/python?ism=Aziz");
ws.onmessage = (e) => console.log(e.data);
ws.onopen = () => ws.send("salom hammaga");"""),
            ("table", [
                ["Metod", "Vazifasi"],
                ["`await websocket.accept()`", "Ulanishni qabul qilish"],
                ["`receive_text()` / `receive_json()` / `receive_bytes()`", "Xabar kutish"],
                ["`send_text()` / `send_json()` / `send_bytes()`", "Xabar yuborish"],
                ["`await websocket.close(code=...)`", "Server tomonidan yopish"],
                ["`except WebSocketDisconnect`", "Mijoz uzilganini ushlash"],
            ]),
            ("summary", [
                "`@app.websocket(\"/yol\")` + `websocket: WebSocket` parametri; birinchi qadam — `accept()`.",
                "`while True` + `receive_*` / `send_*` — ikki tomonlama almashinuv.",
                "Uzilish — `WebSocketDisconnect`; tozalashni shu yerda qiling.",
            ]),
        ],
        "exercises": [
            ("WebSocket endpoint dekoratori? (`@app....(\"/ws\")`)", ["websocket", "@app.websocket"]),
            ("Ulanishni qabul qiladigan birinchi chaqiruv? (`await websocket....()`)", ["accept"]),
            ("Mijoz uzilganda ko'tariladigan istisno?", ["WebSocketDisconnect"]),
        ],
        "quiz": [
            ("WebSocket va SSE farqi?", ["WebSocket ikki tomonlama, SSE bir tomonlama", "Farqi yo'q", "SSE ikki tomonlama", "WebSocket faqat matn"], "45-mavzu."),
            ("`accept()` siz xabar yuborish?", ["Mumkin emas", "Mumkin", "Faqat JSON", "Faqat matn"], "Avval qabul."),
            ("`receive_text()` nima qiladi?", ["Keyingi xabar kelguncha kutadi", "Darhol None", "Xabar yuboradi", "Yopadi"], "await."),
            ("HTTPS saytda WebSocket manzili?", ["wss://", "ws://", "https://", "socket://"], "Shifrlangan."),
            ("Oddiy yopilish kodi?", ["1000", "200", "404", "1011"], "Normal closure."),
        ],
    },
    # ------------------------------------------------------------------ 71.2
    {
        "id": "71.2",
        "title": "Ulanishlar menejeri: ko'p mijozli chat, Depends va yopish kodi",
        "body": [
            ("p", "Chatda bitta mijozning xabari **hammaga** yetishi kerak. Buning uchun ochiq ulanishlar ro'yxati saqlanadi. WebSocket endpoint'lari `Depends` ni ham qo'llab-quvvatlaydi — "
                  "masalan, tokenni query'dan olib tekshirish; ruxsat bo'lmasa ulanish maxsus kod bilan yopiladi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status
from fastapi.testclient import TestClient

app = FastAPI()
TOKENLAR = {"t-aziz": "Aziz", "t-malika": "Malika"}


class Menejer:
    def __init__(self):
        self.ulanishlar: list[WebSocket] = []

    async def ulash(self, ws: WebSocket):
        await ws.accept()
        self.ulanishlar.append(ws)

    def uzish(self, ws: WebSocket):
        self.ulanishlar.remove(ws)

    async def hammaga(self, xabar: str):
        for ws in self.ulanishlar:
            await ws.send_text(xabar)


menejer = Menejer()


async def foydalanuvchi(token: str | None = None) -> str:
    if token not in TOKENLAR:
        raise WebSocketException(code=status.WS_1008_POLICY_VIOLATION, reason="Token yaroqsiz")
    return TOKENLAR[token]


@app.websocket("/chat")
async def chat(websocket: WebSocket, ism: Annotated[str, Depends(foydalanuvchi)]):
    await menejer.ulash(websocket)
    await menejer.hammaga(f"[{ism} qo'shildi]")
    try:
        while True:
            await menejer.hammaga(f"{ism}: {await websocket.receive_text()}")
    except WebSocketDisconnect:
        menejer.uzish(websocket)
        await menejer.hammaga(f"[{ism} chiqdi]")


mijoz = TestClient(app)
with mijoz.websocket_connect("/chat?token=t-aziz") as aziz:
    print("Aziz:", aziz.receive_text())
    with mijoz.websocket_connect("/chat?token=t-malika") as malika:
        print("Aziz:", aziz.receive_text())
        print("Malika:", malika.receive_text())
        malika.send_text("Salom!")
        print("Aziz:", aziz.receive_text())
        print("Malika:", malika.receive_text())
    print("Aziz:", aziz.receive_text())

try:
    with mijoz.websocket_connect("/chat?token=soxta") as ws:
        ws.receive_text()
except WebSocketDisconnect as e:
    print("soxta token:", e.code, e.reason)''',
                "out": '''Aziz: [Aziz qo'shildi]
Aziz: [Malika qo'shildi]
Malika: [Malika qo'shildi]
Aziz: Malika: Salom!
Malika: Malika: Salom!
Aziz: [Malika chiqdi]
soxta token: 1008 Token yaroqsiz''',
                "lines": [(10, "Menejer — barcha ochiq ulanishlar ro'yxati va \"hammaga yuborish\" metodi."),
                          (29, "Bog'liqlik WebSocket'da ham ishlaydi. Token query'da — brauzerning `WebSocket` API'si maxsus header yubora olmaydi."),
                          (31, "`WebSocketException` — HTTP'dagi `HTTPException` o'rnida. `1008` — \"siyosat buzilishi\" kodi; ulanish qabul qilinmasdan yopiladi."),
                          (43, "Uzilgan mijozni ro'yxatdan olib tashlaymiz va qolganlarga xabar beramiz."),
                          (56, "Malika `with` dan chiqdi — Aziz `[Malika chiqdi]` xabarini oldi."),
                          (62, "Mijoz tomonida yopilish `WebSocketDisconnect` sifatida keladi: kod va sabab bilan.")],
            }),
            ("warn", "Bu menejer ulanishlarni **bitta jarayon** xotirasida saqlaydi. Server bir nechta ishchi jarayon (`--workers 4`, 92-mavzu) yoki bir nechta serverda ishlasa, "
                     "har biri o'z ro'yxatiga ega bo'ladi va xabarlar hammaga yetmaydi. Bunday holda xabarlar Redis Pub/Sub kabi umumiy kanal orqali tarqatiladi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Endpoint", "`@app.websocket(\"/ws\")` + `websocket: WebSocket`"],
                ["Parametrlar va bog'liqliklar", "path, query, `Depends` — odatdagidek"],
                ["Ruxsatsiz ulanishni rad etish", "`raise WebSocketException(code=1008)`"],
                ["Hammaga yuborish", "ulanishlar ro'yxati (menejer)"],
                ["Bir nechta jarayon/server", "Redis Pub/Sub kabi umumiy kanal"],
                ["Testlash", "`with TestClient(app).websocket_connect(...) as ws:` (74)"],
            ]),
            ("summary", [
                "Ko'p mijozli chat — ochiq ulanishlar ro'yxati va `hammaga()`.",
                "`Depends` WebSocket'da ishlaydi; token odatda query'da.",
                "Rad etish — `WebSocketException(code=1008)`.",
                "Xotiradagi menejer faqat bitta jarayon uchun.",
                "Keyingi mavzu: lifespan — ilovaning ishga tushishi va to'xtashi.",
            ]),
        ],
        "exercises": [
            ("WebSocket'da ruxsatsiz ulanishni rad etish uchun ko'tariladigan istisno?", ["WebSocketException"]),
            ("\"Siyosat buzilishi\" WebSocket yopilish kodi?", ["1008"]),
        ],
        "quiz": [
            ("Brauzer WebSocket'ida token qayerda yuboriladi (odatda)?", ["Query parametrida", "Maxsus header'da", "Cookie'da majburiy", "Body'da"], "API cheklovi."),
            ("WebSocket'da Depends?", ["Ishlaydi", "Ishlamaydi", "Faqat klass", "Faqat global"], "Odatdagidek."),
            ("Xotiradagi menejer 4 ta ishchi jarayonda?", ["Xabarlar hammaga yetmaydi", "Ishlaydi", "Tezlashadi", "Xato beradi"], "Har jarayon o'z ro'yxati."),
            ("Uzilgan mijozni ro'yxatdan olib tashlamasa?", ["Unga yuborishda xato chiqadi", "Hech narsa", "Avtomatik o'chadi", "Tezlashadi"], "Tozalash."),
            ("Ko'p serverli chat uchun?", ["Redis Pub/Sub kabi umumiy kanal", "Global o'zgaruvchi", "Cookie", "CORS"], "Tarqatish."),
        ],
    },
]

HOMEWORK = [
    "1) Chatga xonalar qo'shing: menejer `dict[xona, list[WebSocket]]` saqlasin va xabar faqat o'sha xonaga borsin.",
    "2) Brauzer uchun oddiy HTML sahifa yozing (70-mavzudagi shablon bilan): xabar yozish maydoni va kelgan xabarlar ro'yxati.",
]

EXTRA = [
    ("WebSocket dekoratori?", ["@app.websocket", "@app.ws", "@app.socket", "@app.get"], "Alohida."),
    ("Birinchi qadam?", ["accept()", "send()", "receive()", "open()"], "Qabul."),
    ("Uzilish istisnosi?", ["WebSocketDisconnect", "ConnectionError", "HTTPException", "CloseError"], "Ushlang."),
    ("Rad etish kodi?", ["1008", "403", "1000", "401"], "Policy violation."),
    ("Shifrlangan sxema?", ["wss://", "ws://", "https://", "tls://"], "HTTPS saytda."),
]
