"""45-mavzu: Server-Sent Events (FastAPI hujjati: Server-Sent Events (SSE)).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Server-Sent Events), HTML standarti (EventSource), fastapi/sse.py manba kodi.
Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 45,
    "group": "8-qism: Oqimlar va fon vazifalari",
    "title": "Server-Sent Events (SSE)",
    "emoji": "📻",
    "description": "Serverdan brauzerga jonli xabarlar: EventSourceResponse, text/event-stream formati, ServerSentEvent maydonlari (event, id, retry, raw_data, comment), Last-Event-ID bilan davom ettirish va avtomatik keep-alive.",
}

LESSONS = [
    # ------------------------------------------------------------------ 45.1
    {
        "id": "45.1",
        "title": "EventSourceResponse: brauzerga jonli xabarlar",
        "body": [
            ("p", "Bildirishnomalar, buyurtma holati, jonli natijalar — server o'zi brauzerga xabar yuborishi kerak. Brauzer har soniyada so'rov yuborib turishi isrof. "
                  "**Server-Sent Events** (SSE) — bitta uzoq HTTP ulanish orqali server xabarlarni ketma-ket yuboradi, brauzerda esa ularni tayyor `EventSource` obyekti qabul qiladi. "
                  "FastAPI'da endpoint `response_class=EventSourceResponse` bilan `yield` qiladi:"),
            ("code", {
                "code": '''from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

app = FastAPI()


class Holat(BaseModel):
    buyurtma: int
    bosqich: str


@app.get("/buyurtma/7/holat", response_class=EventSourceResponse)
async def holat() -> AsyncIterable[Holat]:
    for bosqich in ["qabul qilindi", "tayyorlanmoqda", "yo'lda"]:
        yield Holat(buyurtma=7, bosqich=bosqich)''',
                "http": [("GET", "/buyurtma/7/holat", {"show_headers": ["content-type", "cache-control"]})],
                "out": '''→ GET /buyurtma/7/holat
← 200
  content-type: text/event-stream; charset=utf-8
  cache-control: no-cache
data: {"buyurtma":7,"bosqich":"qabul qilindi"}

data: {"buyurtma":7,"bosqich":"tayyorlanmoqda"}

data: {"buyurtma":7,"bosqich":"yo'lda"}''',
                "lines": [(4, "`EventSourceResponse` — `fastapi.sse` modulidan. U javob turini `text/event-stream` qilib belgilaydi."),
                          (15, "`response_class=EventSourceResponse` — JSON Lines (44-mavzu) o'rniga SSE formatida oqim."),
                          (16, "Tur izohi `AsyncIterable[Holat]` — har xabar `Holat` sifatida tekshiriladi."),
                          (18, "Har `yield` — bitta hodisa. Haqiqiy loyihada bu yerda navbatdan (Redis, baza) yangi holat kutiladi.")],
            }),
            ("p", "SSE formati — oddiy matn: har hodisa `data: ...` qatori va undan keyin **bo'sh qator** bilan tugaydi. Model JSON'ga aylantirilib `data:` ga yozildi. "
                  "FastAPI yana `Cache-Control: no-cache` header'ini qo'ydi — oraliq serverlar oqimni keshlab qo'ymasligi uchun."),
            ("p", "Brauzerda bu oqim bir necha qator JavaScript bilan o'qiladi (ulanish uzilsa, `EventSource` o'zi qayta ulanadi):"),
            ("shell", """const manba = new EventSource("/buyurtma/7/holat");
manba.onmessage = (hodisa) => {
  const holat = JSON.parse(hodisa.data);
  console.log(holat.bosqich);
};"""),
            ("table", [
                ["", "JSON Lines (44)", "SSE (45)"],
                ["Kim o'qiydi", "Dastur, skript, boshqa server", "Brauzer (`EventSource`)"],
                ["Content-Type", "`application/jsonl`", "`text/event-stream`"],
                ["Format", "Har qatorda JSON", "`data: ...` + bo'sh qator"],
                ["Qayta ulanish", "Qo'lda", "Brauzer avtomatik"],
            ]),
            ("summary", [
                "SSE — serverdan brauzerga bir tomonlama jonli oqim.",
                "`@app.get(..., response_class=EventSourceResponse)` + `yield`.",
                "Format: `data: <JSON>` va bo'sh qator; `Cache-Control: no-cache` avtomatik.",
                "Brauzerda: `new EventSource(url)` va `onmessage`.",
            ]),
        ],
        "exercises": [
            ("SSE javobining Content-Type qiymati?", ["text/event-stream"]),
            ("SSE uchun endpoint'ga beriladigan javob klassi?", ["EventSourceResponse"]),
            ("Brauzerda SSE oqimini o'qiydigan JavaScript obyekti?", ["EventSource"]),
        ],
        "quiz": [
            ("SSE qaysi yo'nalishda?", ["Serverdan brauzerga", "Brauzerdan serverga", "Ikki tomonlama", "Serverlar orasida"], "Bir tomonlama."),
            ("Har SSE hodisasi nima bilan tugaydi?", ["Bo'sh qator", "Nuqta-vergul", "`}`", "EOF"], "Format."),
            ("Model yield qilinsa `data:` da?", ["JSON", "repr()", "Pickle", "XML"], "Avtomatik."),
            ("Ulanish uzilsa brauzer?", ["Avtomatik qayta ulanadi", "Xato beradi va to'xtaydi", "Sahifani yangilaydi", "Hech narsa"], "EventSource."),
            ("Nega `Cache-Control: no-cache`?", ["Oraliq serverlar oqimni keshlamasligi uchun", "Tezlik", "Xavfsizlik", "CORS uchun"], "Jonli ma'lumot."),
        ],
    },
    # ------------------------------------------------------------------ 45.2
    {
        "id": "45.2",
        "title": "ServerSentEvent, Last-Event-ID va mavzu xulosasi",
        "body": [
            ("p", "Oddiy model faqat `data` ni beradi. Hodisa turini, raqamini va qayta ulanish vaqtini boshqarish uchun `ServerSentEvent` yield qilinadi. "
                  "Raqam (`id`) ayniqsa muhim: ulanish uzilganda brauzer oxirgi olgan raqamni `Last-Event-ID` header'ida qaytarib yuboradi va server qolgan joyidan davom ettiradi:"),
            ("code", {
                "code": '''from collections.abc import AsyncIterable
from typing import Annotated

from fastapi import FastAPI, Header
from fastapi.sse import EventSourceResponse, ServerSentEvent

app = FastAPI()

XABARLAR = ["Dars boshlandi", "Uyga vazifa qo'shildi", "Test natijasi: 92"]


@app.get("/bildirishnomalar", response_class=EventSourceResponse)
async def bildirishnomalar(last_event_id: Annotated[int | None, Header()] = None) -> AsyncIterable[ServerSentEvent]:
    boshlash = 0 if last_event_id is None else last_event_id + 1
    if boshlash == 0:
        yield ServerSentEvent(comment="ulanish o'rnatildi", retry=5000)
    for i in range(boshlash, len(XABARLAR)):
        yield ServerSentEvent(data={"matn": XABARLAR[i]}, event="bildirishnoma", id=str(i))
    yield ServerSentEvent(raw_data="tamom", event="yakun")''',
                "http": [("GET", "/bildirishnomalar"), ("GET", "/bildirishnomalar", {"headers": {"Last-Event-ID": "1"}})],
                "out": '''→ GET /bildirishnomalar
← 200
: ulanish o'rnatildi
retry: 5000

event: bildirishnoma
data: {"matn": "Dars boshlandi"}
id: 0

event: bildirishnoma
data: {"matn": "Uyga vazifa qo'shildi"}
id: 1

event: bildirishnoma
data: {"matn": "Test natijasi: 92"}
id: 2

event: yakun
data: tamom



→ GET /bildirishnomalar
  Last-Event-ID: 1
← 200
event: bildirishnoma
data: {"matn": "Test natijasi: 92"}
id: 2

event: yakun
data: tamom''',
                "lines": [(13, "Brauzer qayta ulanganda `Last-Event-ID` header'ini yuboradi. Birinchi ulanishda u yo'q — `None`."),
                          (14, "Oxirgi olingan raqamdan keyingisidan boshlaymiz — mijoz hech narsani ikki marta olmaydi va yo'qotmaydi."),
                          (16, "`comment` — `:` bilan boshlanadigan izoh qatori, brauzer uni e'tiborsiz qoldiradi. `retry` — uzilganda necha millisekunddan keyin qayta ulanish."),
                          (18, "`event` — hodisa turi: brauzerda `manba.addEventListener(\"bildirishnoma\", ...)` bilan alohida ushlanadi. `id` — matn bo'lishi kerak."),
                          (19, "`raw_data` — JSON'ga aylantirilmaydigan oddiy matn (`data` da esa hatto matn ham qo'shtirnoqqa olinadi).")],
            }),
            ("p", "Ikkinchi so'rov `Last-Event-ID: 1` bilan keldi — server 0 va 1-xabarlarni qayta yubormadi, faqat 2-dan davom etdi."),
            ("tip", "Hodisalar orasida uzoq pauza bo'lsa, ba'zi proksi-serverlar \"jim\" ulanishni uzib qo'yadi. FastAPI buni o'zi hal qiladi: 15 soniya davomida hodisa bo'lmasa, oqimga `: ping` izoh qatorini qo'shadi. "
                    "Bundan tashqari, `EventSourceResponse` faqat `GET` emas, istalgan metod (masalan, `POST`) bilan ishlaydi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["`ServerSentEvent` maydoni", "SSE qatori", "Vazifasi"],
                ["`data=...`", "`data: <JSON>`", "Hodisa ma'lumoti (JSON'ga aylantiriladi)"],
                ["`raw_data=\"...\"`", "`data: ...`", "Oddiy matn, aylantirmasdan"],
                ["`event=\"tur\"`", "`event: tur`", "Hodisa turi (`addEventListener`)"],
                ["`id=\"5\"`", "`id: 5`", "Raqam → `Last-Event-ID`"],
                ["`retry=5000`", "`retry: 5000`", "Qayta ulanish kutishi (ms)"],
                ["`comment=\"...\"`", "`: ...`", "Izoh (brauzer e'tiborsiz qoldiradi)"],
            ]),
            ("summary", [
                "`ServerSentEvent` — hodisa turi, raqami, qayta ulanish vaqti va izohni boshqarish.",
                "`id` + `Last-Event-ID` header'i — uzilishdan keyin qolgan joydan davom ettirish.",
                "`data` doim JSON, `raw_data` — oddiy matn; ikkalasi birga bo'lmaydi.",
                "Keyingi mavzu: javobdan keyin bajariladigan fon vazifalari.",
            ]),
        ],
        "exercises": [
            ("Brauzer qayta ulanganda oxirgi hodisa raqamini qaysi header'da yuboradi?", ["Last-Event-ID", "last-event-id"]),
            ("JSON'ga aylantirmasdan oddiy matn yuborish uchun `ServerSentEvent` maydoni?", ["raw_data"]),
            ("FastAPI jim oqimga necha soniyada `: ping` qo'shadi?", ["15"]),
        ],
        "quiz": [
            ("`id` maydoni nima uchun?", ["Qayta ulanganda Last-Event-ID orqali davom ettirish", "Tartiblash", "Xavfsizlik", "Kesh"], "Davom ettirish."),
            ("`event=\"yakun\"` brauzerda qanday ushlanadi?", ["addEventListener(\"yakun\", ...)", "onmessage", "onerror", "Ushlanmaydi"], "Hodisa turi."),
            ("`retry` birligi?", ["Millisekund", "Soniya", "Daqiqa", "Urinishlar soni"], "ms."),
            ("`comment` brauzerda?", ["E'tiborsiz qoldiriladi", "onmessage ga keladi", "Xato", "Sahifada ko'rinadi"], "Izoh."),
            ("`data` va `raw_data` birga?", ["Mumkin emas — xato", "Mumkin", "raw_data ustun", "data ustun"], "Biri."),
            ("SSE POST bilan ishlaydimi?", ["Ha, istalgan metod", "Faqat GET", "Faqat WebSocket", "Yo'q"], "EventSourceResponse."),
        ],
    },
]

HOMEWORK = [
    "1) `/test/{id}/natijalar` SSE endpoint'ini yozing: har talaba javob berganda `event=\"javob\"` va jami natija bilan hodisa yuborsin; har hodisaga `id` bering.",
    "2) HTML sahifa yozing: `EventSource` bilan oqimni o'qib, `bildirishnoma` hodisalarini ro'yxatga qo'shsin va `yakun` hodisasida ulanishni yopsin (`manba.close()`).",
]

EXTRA = [
    ("SSE javob klassi?", ["EventSourceResponse", "StreamingResponse", "JSONResponse", "WebSocket"], "fastapi.sse."),
    ("SSE Content-Type?", ["text/event-stream", "application/jsonl", "text/plain", "application/json"], "Hodisalar oqimi."),
    ("Davom ettirish header'i?", ["Last-Event-ID", "If-None-Match", "Range", "Retry-After"], "id dan."),
    ("Hodisa turi maydoni?", ["event", "type", "name", "kind"], "addEventListener."),
    ("Jim oqimda FastAPI?", ["`: ping` izoh qo'shadi", "Ulanishni uzadi", "Hech narsa", "Xato"], "Keep-alive."),
]
