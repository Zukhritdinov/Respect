"""57-mavzu: Maxsus javob klasslari (FastAPI hujjati: Custom Response - HTML, Stream, File, others).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Custom Response), fastapi/responses.py (ORJSONResponse/UJSONResponse eskirganligi).
Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 57,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Maxsus javob klasslari",
    "emoji": "🎁",
    "description": "response_class bilan HTMLResponse va PlainTextResponse, RedirectResponse (307 va 301/302/303), o'z javob klassingiz, default_response_class va ORJSONResponse nega eskirgani.",
}

LESSONS = [
    # ------------------------------------------------------------------ 57.1
    {
        "id": "57.1",
        "title": "HTMLResponse, PlainTextResponse va response_class",
        "body": [
            ("p", "56-mavzuda `Response` ni qo'lda qaytardik. Tez-tez uchraydigan formatlar uchun tayyor klasslar bor. Ularni ikki usulda ishlatish mumkin: "
                  "javobni qaytarish yoki dekoratorda `response_class=` deb ko'rsatish. Ikkinchi usul yaxshiroq — `/docs` hujjatida to'g'ri tur ko'rinadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/sahifa", response_class=HTMLResponse)
def sahifa():
    return "<h1>Respect School</h1><p>Xush kelibsiz!</p>"


@app.get("/robots.txt", response_class=PlainTextResponse)
def robots():
    return "User-agent: *\\nDisallow: /admin/"


@app.get("/qolda")
def qolda():
    return HTMLResponse("<b>qo'lda qaytarilgan</b>")


mijoz = TestClient(app)
for yol in ["/sahifa", "/robots.txt", "/qolda"]:
    r = mijoz.get(yol)
    print(yol, "|", r.headers["content-type"], "|", r.text.replace(chr(10), " / "))

yollar = mijoz.get("/openapi.json").json()["paths"]
print(list(yollar["/sahifa"]["get"]["responses"]["200"]["content"]))
print(list(yollar["/qolda"]["get"]["responses"]["200"]["content"]))''',
                "out": '''/sahifa | text/html; charset=utf-8 | <h1>Respect School</h1><p>Xush kelibsiz!</p>
/robots.txt | text/plain; charset=utf-8 | User-agent: * / Disallow: /admin/
/qolda | text/html; charset=utf-8 | <b>qo'lda qaytarilgan</b>
['text/html']
['application/json']''',
                "lines": [(8, "`response_class=HTMLResponse` — endpoint oddiy matn qaytaradi, FastAPI uni HTML javobiga o'raydi."),
                          (13, "`PlainTextResponse` — oddiy matn (`text/plain`), masalan `robots.txt` uchun."),
                          (20, "Javob obyektini qaytarish ham ishlaydi, lekin hujjat bundan bexabar."),
                          (29, "`response_class` bilan — hujjatda `text/html`."),
                          (30, "Qo'lda qaytarilganda hujjat standart `application/json` deb o'ylaydi — noto'g'ri.")],
            }),
            ("warn", "HTML'ga foydalanuvchi kiritgan matnni to'g'ridan-to'g'ri qo'ymang — bu XSS hujumiga yo'l ochadi. `html.escape(matn)` ishlating yoki Jinja2 shablonlaridan foydalaning (70-mavzu): ular avtomatik ekranlaydi."),
            ("summary", [
                "`response_class=HTMLResponse` / `PlainTextResponse` — endpoint matn qaytaradi, FastAPI o'raydi.",
                "`response_class` hujjatda to'g'ri turni ko'rsatadi; qo'lda qaytarish — yo'q.",
                "Foydalanuvchi matnini HTML'ga ekranlab qo'ying.",
            ]),
        ],
        "exercises": [
            ("HTML javob uchun dekorator parametri? (`...=HTMLResponse`)", ["response_class"]),
            ("Oddiy matn javob klassi?", ["PlainTextResponse"]),
        ],
        "quiz": [
            ("`response_class` ning qo'lda qaytarishdan afzalligi?", ["Hujjatda to'g'ri tur ko'rinadi", "Tezroq", "Xavfsizroq", "Farqi yo'q"], "OpenAPI."),
            ("`HTMLResponse` content-type?", ["text/html", "application/json", "text/plain", "application/xml"], "HTML."),
            ("Foydalanuvchi matnini HTML'ga qo'yish xavfi?", ["XSS", "SQL injection", "CORS", "DDoS"], "Ekranlang."),
            ("`robots.txt` uchun mos klass?", ["PlainTextResponse", "HTMLResponse", "JSONResponse", "FileResponse"], "text/plain."),
            ("Qo'lda HTMLResponse qaytarilsa hujjat?", ["application/json deb o'ylaydi", "text/html", "Ko'rsatmaydi", "Xato"], "Bexabar."),
        ],
    },
    # ------------------------------------------------------------------ 57.2
    {
        "id": "57.2",
        "title": "Yo'naltirish, o'z klassingiz, default_response_class va mavzu xulosasi",
        "body": [
            ("p", "`RedirectResponse` mijozni boshqa manzilga yo'naltiradi. Status kodga e'tibor bering: standart **307** — \"vaqtincha, metod saqlanadi\". "
                  "Doimiy ko'chish uchun 301, forma yuborilgandan keyin sahifaga qaytarish uchun 303 ishlatiladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Form
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/eski-kurslar")
def eski():
    return RedirectResponse("/kurslar", status_code=301)


@app.get("/docs-ga")
def docs_ga():
    return RedirectResponse("/docs")


@app.post("/izoh")
def izoh(matn: str = Form()):
    return RedirectResponse("/izohlar", status_code=303)''',
                "http": [("GET", "/eski-kurslar", {"follow_redirects": False, "show_headers": ["location"]}),
                         ("GET", "/docs-ga", {"follow_redirects": False, "show_headers": ["location"]}),
                         ("POST", "/izoh", {"data": {"matn": "Zo'r dars!"}, "follow_redirects": False, "show_headers": ["location"]})],
                "out": '''→ GET /eski-kurslar
← 301
  location: /kurslar

→ GET /docs-ga
← 307
  location: /docs

→ POST /izoh
  forma: matn=Zo'r dars!
← 303
  location: /izohlar''',
                "lines": [(9, "301 — doimiy ko'chish: brauzer va qidiruv tizimlari yangi manzilni eslab qoladi."),
                          (14, "Standart 307 — vaqtincha; mijoz xuddi shu metod bilan yangi manzilga boradi."),
                          (19, "303 — \"POST/Redirect/GET\" andozasi: forma yuborilgach brauzer yangi sahifani `GET` bilan ochadi va sahifa yangilanganda forma qayta yuborilmaydi.")],
            }),
            ("h3", "O'z javob klassingiz va default_response_class"),
            ("p", "Javob klassi — `Response` avlodi, unda `media_type` va `render()` metodi bor. Shuning uchun o'z formatingizni yasash oson. "
                  "`FastAPI(default_response_class=...)` esa barcha endpoint'lar uchun standart klassni almashtiradi:"),
            ("code", {
                "code": '''import json

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient


class ChiroyliJSON(JSONResponse):
    def render(self, content) -> bytes:
        return json.dumps(content, ensure_ascii=False, indent=2).encode("utf-8")


app = FastAPI(default_response_class=ChiroyliJSON)


@app.get("/kurs")
def kurs():
    return {"nom": "FastAPI", "til": "o'zbek"}


print(TestClient(app).get("/kurs").text)''',
                "out": '''{
  "nom": "FastAPI",
  "til": "o'zbek"
}''',
                "lines": [(8, "Mavjud `JSONResponse` dan meros olamiz — `media_type` (`application/json`) o'sha-o'sha qoladi."),
                          (9, "`render` — qiymatni baytlarga aylantiradi. Bu yerda chiroyli (`indent=2`) va o'zbekcha harflarni o'zgartirmasdan."),
                          (13, "`default_response_class` — klass ilovadagi barcha endpoint'larga qo'llanadi.")],
            }),
            ("tip", "Eski maqolalarda tezlik uchun `ORJSONResponse` yoki `UJSONResponse` tavsiya qilinadi. FastAPI 0.162 da ikkalasi **eskirgan** (deprecated): endpoint'da return turi yoki `response_model` bo'lsa, "
                    "FastAPI ma'lumotni Pydantic orqali to'g'ridan-to'g'ri JSON baytlarga aylantiradi — bu tezroq va qo'shimcha kutubxona talab qilmaydi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Klass", "Content-Type / status", "Qachon"],
                ["`JSONResponse`", "`application/json`", "Standart"],
                ["`HTMLResponse`", "`text/html`", "HTML sahifa"],
                ["`PlainTextResponse`", "`text/plain`", "Oddiy matn"],
                ["`RedirectResponse`", "307 (301, 302, 303)", "Yo'naltirish"],
                ["`StreamingResponse`", "o'zingiz", "Oqim (53)"],
                ["`FileResponse`", "fayldan", "Fayl (53)"],
                ["`EventSourceResponse`", "`text/event-stream`", "SSE (45)"],
                ["`Response`", "o'zingiz", "Istalgan format (56)"],
            ]),
            ("summary", [
                "`RedirectResponse`: 307 standart; 301 — doimiy, 303 — formadan keyin.",
                "O'z klassingiz: `Response` avlodi + `render()`; `default_response_class` — hamma uchun.",
                "`ORJSONResponse`/`UJSONResponse` eskirgan — return turi yoki `response_model` yetarli.",
                "Keyingi mavzu: qo'shimcha javoblarni hujjatga yozish (`responses=`).",
            ]),
        ],
        "exercises": [
            ("`RedirectResponse` ning standart status kodi?", ["307"]),
            ("Forma yuborilgandan keyin sahifaga yo'naltirish uchun status kod?", ["303"]),
            ("Barcha endpoint'lar uchun javob klassini beruvchi `FastAPI(...)` parametri?", ["default_response_class"]),
        ],
        "quiz": [
            ("Doimiy ko'chish status kodi?", ["301", "307", "303", "200"], "Moved Permanently."),
            ("307 da metod?", ["Saqlanadi", "GET ga o'zgaradi", "O'chadi", "POST ga o'zgaradi"], "Vaqtincha."),
            ("POST/Redirect/GET uchun?", ["303", "301", "307", "404"], "See Other."),
            ("O'z javob klassida qaysi metod qayta yoziladi?", ["render", "send", "__call__", "dumps"], "Baytlarga aylantirish."),
            ("ORJSONResponse FastAPI 0.162 da?", ["Eskirgan", "Tavsiya etiladi", "Majburiy", "Yangi"], "Pydantic to'g'ridan-to'g'ri."),
        ],
    },
]

HOMEWORK = [
    "1) `/` endpoint'i `HTMLResponse` bilan kurslar ro'yxatini (har biri havola) chiqarsin; kurs nomlari `html.escape` bilan ekranlansin.",
    "2) Forma orqali izoh qo'shiladigan sahifa yozing: `POST /izoh` saqlab, 303 bilan `GET /izohlar` ga qaytarsin.",
]

EXTRA = [
    ("HTML javob?", ["HTMLResponse", "TextResponse", "WebResponse", "PageResponse"], "text/html."),
    ("Yo'naltirish standart kodi?", ["307", "301", "302", "200"], "Vaqtincha."),
    ("Formadan keyin yo'naltirish?", ["303", "307", "301", "201"], "PRG."),
    ("Hamma endpoint uchun javob klassi?", ["default_response_class", "response_class", "global_response", "base_response"], "FastAPI(...)."),
    ("ORJSONResponse?", ["Eskirgan", "Tavsiya", "Majburiy", "Yangi"], "Deprecated."),
]
