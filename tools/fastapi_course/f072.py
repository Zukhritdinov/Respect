"""72-mavzu: Lifespan — ilovaning ishga tushishi va to'xtashi (FastAPI hujjati: Lifespan Events).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Lifespan Events), Python contextlib.asynccontextmanager.
Barcha misollar TestClient bilan. Eski darsdagi @app.on_event o'rniga faqat lifespan o'rgatiladi.
"""

STYLE = 2

TOPIC = {
    "id": 72,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "Lifespan: ishga tushish va to'xtash",
    "emoji": "🌅",
    "description": "Ilova so'rov qabul qilishdan oldin va to'xtashda bajariladigan kod: asynccontextmanager bilan lifespan, resursni yuklab, request.state orqali endpoint'larga berish, eskirgan on_event va ichki ilovalardagi lifespan.",
}

LESSONS = [
    # ------------------------------------------------------------------ 72.1
    {
        "id": "72.1",
        "title": "lifespan: yield'dan oldin va keyin",
        "body": [
            ("p", "Ba'zi ishlar har so'rovda emas, butun ilova uchun **bir marta** bajarilishi kerak: katta ML modelini xotiraga yuklash, ma'lumotlar bazasi ulanishlar hovuzini ochish, "
                  "keshni isitish. Va ilova to'xtaganda — ulanishlarni yopish, navbatdagi ishlarni saqlash. 42-mavzuda jadvallarni yaratish uchun shu vosita — **lifespan** — ishlatilgan edi. Endi batafsil:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.testclient import TestClient


def model_yukla():
    print("model yuklanmoqda (bir marta)...")
    return {"salom": "Assalomu alaykum", "rahmat": "Katta rahmat"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    lugat = model_yukla()
    yield {"lugat": lugat}
    print("ilova to'xtadi: resurslar yopildi")


app = FastAPI(lifespan=lifespan)


@app.get("/tarjima/{soz}")
def tarjima(soz: str, request: Request):
    return {"soz": soz, "tarjima": request.state.lugat.get(soz, "?")}


print("TestClient yaratilmoqda")
with TestClient(app) as mijoz:
    print("so'rovlar:")
    print(mijoz.get("/tarjima/salom").json())
    print(mijoz.get("/tarjima/rahmat").json())
print("tamom")''',
                "out": '''TestClient yaratilmoqda
model yuklanmoqda (bir marta)...
so'rovlar:
{'soz': 'salom', 'tarjima': 'Assalomu alaykum'}
{'soz': 'rahmat', 'tarjima': 'Katta rahmat'}
ilova to'xtadi: resurslar yopildi
tamom''',
                "lines": [(13, "`@asynccontextmanager` + `async def` + bitta `yield` — 35-mavzudagi `yield` li bog'liqlik g'oyasi, lekin butun ilova uchun."),
                          (14, "`yield` dan oldingi kod — server birinchi so'rovni qabul qilishdan **oldin**."),
                          (15, "`yield` qiymati (lug'at) — har so'rovning `request.state` iga tushadi. Global o'zgaruvchisiz resurs berish usuli."),
                          (16, "`yield` dan keyingi kod — server to'xtaganda (Ctrl+C, qayta joylash)."),
                          (24, "`request.state.lugat` — lifespan bergan resurs."),
                          (28, "`TestClient` bilan lifespan faqat `with` ichida ishlaydi (50.2-dars).")],
            }),
            ("p", "Chop etilgan tartibga qarang: model **bir marta**, birinchi so'rovdan oldin yuklandi; ikki so'rov uni qayta yuklamasdan ishlatdi; yopish kodi esa `with` tugaganda bajarildi."),
            ("warn", "Eski maqolalardagi `@app.on_event(\"startup\")` va `@app.on_event(\"shutdown\")` **eskirgan**. Bundan tashqari, `lifespan` berilsa, `on_event` ishlovchilari umuman chaqirilmaydi — "
                     "ikkalasini aralashtirmang. Ishga tushirish va to'xtatish kodi bitta funksiyada turishi ham qulay: ochilgan resurs o'sha yerda yopiladi."),
            ("tip", "Ichki ilovalarning (68, `mount`) o'z `lifespan` i chaqirilmaydi — faqat asosiy ilovaniki. Umumiy resurslarni asosiy ilovaning lifespan'ida oching."),
            ("summary", [
                "`@asynccontextmanager async def lifespan(app): ...; yield ...; ...` va `FastAPI(lifespan=lifespan)`.",
                "`yield` dan oldin — ishga tushish, keyin — to'xtash; bir marta.",
                "`yield {\"nom\": resurs}` — resurs `request.state.nom` orqali endpoint'larga keladi.",
                "`@app.on_event` eskirgan; lifespan bilan aralashtirmang.",
                "Keyingi mavzu: OpenTelemetry — ilovani kuzatish.",
            ]),
        ],
        "exercises": [
            ("Lifespan funksiyasini kontekst menejeriga aylantiradigan dekorator? (`@contextlib....`)", ["asynccontextmanager", "@asynccontextmanager"]),
            ("Lifespan `yield` qilgan lug'atdagi resurs endpoint'da qayerdan olinadi? (`request....`)", ["state", "request.state"]),
        ],
        "quiz": [
            ("Lifespan'dagi `yield` dan oldingi kod qachon?", ["Server so'rov qabul qilishdan oldin, bir marta", "Har so'rovda", "To'xtashda", "Hech qachon"], "Ishga tushish."),
            ("`yield` dan keyingi kod?", ["Server to'xtaganda", "Har so'rovdan keyin", "Darhol", "Xatoda"], "To'xtash."),
            ("`@app.on_event(\"startup\")` hozir?", ["Eskirgan", "Tavsiya etiladi", "Majburiy", "Yangi"], "lifespan."),
            ("lifespan berilsa on_event?", ["Chaqirilmaydi", "Ikkalasi ishlaydi", "Xato", "on_event ustun"], "Aralashtirmang."),
            ("Ichki (mount qilingan) ilova lifespan'i?", ["Chaqirilmaydi", "Chaqiriladi", "Ikki marta", "Xato"], "Faqat asosiy."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi ilovada `engine` ni lifespan'da yarating va `yield {\"engine\": engine}` bilan bering; to'xtashda `engine.dispose()` chaqiring.",
    "2) Lifespan'da `httpx.AsyncClient()` oching (tashqi API uchun bitta umumiy mijoz), endpoint'lar uni `request.state` dan olsin, to'xtashda `aclose()` qiling.",
]

EXTRA = [
    ("Ilova darajasidagi ishga tushish kodi?", ["lifespan", "middleware", "Depends", "on_request"], "Bir marta."),
    ("Dekorator?", ["@asynccontextmanager", "@lifespan", "@startup", "@app.on"], "contextlib."),
    ("Resurs endpoint'ga?", ["request.state", "global", "Header", "Cookie"], "yield lug'ati."),
    ("Eskirgan usul?", ["@app.on_event", "lifespan", "Depends", "yield"], "startup/shutdown."),
    ("TestClient'da lifespan?", ["with ichida", "Avtomatik har doim", "Mumkin emas", "await bilan"], "50.2."),
]
