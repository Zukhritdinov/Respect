"""56-mavzu: Javobni to'g'ridan-to'g'ri qaytarish (FastAPI hujjati: Return a Response Directly).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Return a Response Directly). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 56,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Javobni to'g'ridan-to'g'ri qaytarish",
    "emoji": "📨",
    "description": "FastAPI javobni qanday yasaydi va Response obyektini o'zingiz qaytarsangiz nima o'zgaradi: JSONResponse va jsonable_encoder, istalgan formatdagi (XML) Response va bu usulning cheklovlari.",
}

LESSONS = [
    # ------------------------------------------------------------------ 56.1
    {
        "id": "56.1",
        "title": "Response obyekti: FastAPI'ni chetlab o'tish",
        "body": [
            ("p", "Endpoint lug'at yoki model qaytarsa, FastAPI uni tekshiradi (`response_model`), JSON'ga aylantiradi va `JSONResponse` ichiga o'raydi. "
                  "Agar endpoint **o'zi** `Response` (yoki uning avlodi) qaytarsa, FastAPI hech narsa qilmaydi — javob o'sha holicha yuboriladi. Bu JSON bo'lmagan formatlar uchun foydali, masalan, eski tizim kutayotgan XML:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Response

app = FastAPI()


@app.get("/kurs/{kid}.xml")
def kurs_xml(kid: int):
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<kurs id="{kid}">
  <nom>FastAPI</nom>
  <darslar>109</darslar>
</kurs>"""
    return Response(content=xml, media_type="application/xml")''',
                "http": [("GET", "/kurs/7.xml", {"show_headers": ["content-type"]})],
                "out": '''→ GET /kurs/7.xml
← 200
  content-type: application/xml
<?xml version="1.0" encoding="UTF-8"?>
<kurs id="7">
  <nom>FastAPI</nom>
  <darslar>109</darslar>
</kurs>''',
                "lines": [(8, "XML'ni oddiy matn sifatida yasaymiz. Haqiqiy loyihada `xml.etree.ElementTree` kabi kutubxona bilan — qo'lda yasalgan XML'da maxsus belgilar (`<`, `&`) xato beradi."),
                          (13, "`Response(content=..., media_type=...)` — tanasi va turi to'liq bizning qo'limizda. FastAPI uni tekshirmaydi va o'zgartirmaydi.")],
            }),
            ("p", "JSON'ni qo'lda qaytarishda ham xuddi shunday: `JSONResponse(content=...)` ga faqat JSON'ga mos qiymat berish mumkin. Pydantic modeli yoki `datetime` bo'lsa, "
                  "avval 28-mavzudagi `jsonable_encoder` bilan aylantiriladi:"),
            ("code", {
                "code": '''from datetime import datetime

from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Hodisa(BaseModel):
    nom: str
    vaqt: datetime


h = Hodisa(nom="Dars", vaqt=datetime(2026, 11, 23, 10, 0))


@app.get("/xom")
def xom():
    return JSONResponse(content=h)


@app.get("/tayyor")
def tayyor():
    return JSONResponse(content=jsonable_encoder(h), headers={"X-Manba": "qolda"})


mijoz = TestClient(app, raise_server_exceptions=False)
print("/xom:", mijoz.get("/xom").status_code)
r = mijoz.get("/tayyor")
print("/tayyor:", r.status_code, r.json(), r.headers["x-manba"])''',
                "out": '''/xom: 500
/tayyor: 200 {'nom': 'Dars', 'vaqt': '2026-11-23T10:00:00'} qolda''',
                "lines": [(22, "Pydantic modelini to'g'ridan-to'g'ri `JSONResponse` ga berish — u JSON'ga aylantira olmaydi, server xatosi (500)."),
                          (27, "`jsonable_encoder` modelni (va `datetime` ni) JSON'ga mos lug'atga aylantiradi. `headers` bilan o'z header'larimizni ham qo'shamiz."),
                          (30, "`raise_server_exceptions=False` — testda server xatosi istisno sifatida emas, 500 javob sifatida qaytsin.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["", "Qiymat qaytarish (`return dict/model`)", "`Response` qaytarish"],
                ["`response_model` tekshiruvi va filtri", "Ha", "Yo'q"],
                ["JSON'ga aylantirish", "Avtomatik", "O'zingiz (`jsonable_encoder`)"],
                ["Hujjat (`/docs`)", "Model sxemasi bilan", "Sxemasiz"],
                ["Format", "JSON", "Istalgan (XML, matn, baytlar)"],
                ["Header'lar, status", "Dekorator / `Response` parametri", "To'liq nazorat"],
            ]),
            ("summary", [
                "`Response` (yoki avlodi) qaytarilsa, FastAPI javobga tegmaydi.",
                "JSON bo'lmagan format: `Response(content=..., media_type=...)`.",
                "`JSONResponse` ga model/`datetime` berishdan oldin `jsonable_encoder`.",
                "Narxi: tekshiruv, filtr va hujjat yo'q — faqat kerak bo'lganda ishlating.",
                "Keyingi mavzu: tayyor javob klasslari (HTML, matn, yo'naltirish, fayl).",
            ]),
        ],
        "exercises": [
            ("JSON bo'lmagan javobning turini belgilovchi `Response` parametri?", ["media_type"]),
            ("XML uchun `media_type` qiymati?", ["application/xml"]),
            ("Modelni `JSONResponse` ga berishdan oldin qaysi funksiya bilan aylantirish kerak?", ["jsonable_encoder"]),
        ],
        "quiz": [
            ("Endpoint `Response` qaytarsa FastAPI?", ["Uni o'zgartirmasdan yuboradi", "JSON'ga aylantiradi", "response_model bilan tekshiradi", "Xato beradi"], "To'g'ridan-to'g'ri."),
            ("`JSONResponse(content=model)`?", ["Xato (500) — avval jsonable_encoder", "Ishlaydi", "422", "Bo'sh javob"], "JSON'ga mos emas."),
            ("Qo'lda Response qaytarishning kamchiligi?", ["Tekshiruv, filtr va hujjat yo'q", "Sekin", "Xavfsiz emas har doim", "Header qo'shib bo'lmaydi"], "Narxi."),
            ("XML'ni qo'lda f-string bilan yasash xavfi?", ["Maxsus belgilar (<, &) XML'ni buzadi", "Sekin", "Xavf yo'q", "FastAPI taqiqlaydi"], "Kutubxona ishlating."),
            ("`raise_server_exceptions=False` nima uchun?", ["Server xatosi 500 javob sifatida qaytishi uchun", "Xatolarni yashirish", "Tezlik", "Majburiy"], "TestClient sozlamasi."),
        ],
    },
]

HOMEWORK = [
    "1) `/kitoblar.xml` endpoint'ini `xml.etree.ElementTree` bilan yozing: barcha kitoblar `<kitob id=\"...\">` elementlari sifatida chiqsin.",
    "2) `Accept` header'iga qarab bitta endpoint JSON yoki XML qaytarsin (`application/xml` so'ralsa — XML).",
]

EXTRA = [
    ("Response qaytarilsa?", ["FastAPI tegmaydi", "Tekshiriladi", "JSON'ga aylantiriladi", "Xato"], "To'g'ridan-to'g'ri."),
    ("XML media_type?", ["application/xml", "text/json", "application/json", "text/csv"], "XML."),
    ("Model → JSONResponse?", ["jsonable_encoder orqali", "To'g'ridan-to'g'ri", "str()", "repr()"], "Aylantirish."),
    ("Response qaytarishda hujjat?", ["Sxemasiz", "Model bilan", "Avtomatik", "Xato"], "Tekshiruv yo'q."),
    ("Istalgan formatdagi javob klassi?", ["Response", "BaseModel", "Request", "Depends"], "Asos klass."),
]
