"""34-mavzu: Global bog'liqliklar (FastAPI hujjati: Global Dependencies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Global Dependencies). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 34,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Global bog'liqliklar",
    "emoji": "🌐",
    "description": "Bog'liqlikni butun ilovaga qo'llash: FastAPI(dependencies=[...]), u qaysi endpoint'larga ta'sir qiladi (va /docs ga ta'sir qilmaydi), dekorator bog'liqliklari bilan birga ishlash tartibi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 34.1
    {
        "id": "34.1",
        "title": "FastAPI(dependencies=[...]): hamma endpoint uchun",
        "body": [
            ("p", "33-mavzuda tekshiruvni bitta endpoint dekoratoriga qo'shdik. Agar tekshiruv **barcha** endpoint'larga kerak bo'lsa (masalan, ichki API'ga faqat kalit bilan kirish), "
                  "uni har biriga yozish o'rniga ilovaning o'ziga berish mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

tartib = []


def kalit_tekshir(x_kalit: Annotated[str, Header()]):
    tartib.append("global: kalit")
    if x_kalit != "maxfiy-kalit":
        raise HTTPException(status_code=403, detail="Kalit noto'g'ri")


def jurnal():
    tartib.append("dekorator: jurnal")


app = FastAPI(dependencies=[Depends(kalit_tekshir)])


@app.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]


@app.get("/statistika", dependencies=[Depends(jurnal)])
def statistika():
    tartib.append("endpoint")
    return {"tartib": tartib}''',
                "http": [("GET", "/statistika", {"headers": {"X-Kalit": "maxfiy-kalit"}}),
                         ("GET", "/kurslar", {"headers": {"X-Kalit": "maxfiy-kalit"}}),
                         ("GET", "/kurslar")],
                "out": '''→ GET /statistika
  X-Kalit: maxfiy-kalit
← 200
{"tartib": ["global: kalit", "dekorator: jurnal", "endpoint"]}

→ GET /kurslar
  X-Kalit: maxfiy-kalit
← 200
["Python", "FastAPI"]

→ GET /kurslar
← 422
{"detail": [{"type": "missing", "loc": ["header", "x-kalit"], "msg": "Field required", "input": null}]}''',
                "lines": [(18, "Ilova darajasidagi bog'liqlik: shu ilovadagi **har bir** endpoint'dan oldin bajariladi."),
                          (22, "`/kurslar` da hech qanday bog'liqlik yozilmagan, lekin kalitsiz so'rov baribir 422 oldi — global tekshiruv ishladi."),
                          (26, "Global va dekorator bog'liqliklari birlashadi: avval global, keyin dekoratordagi, oxirida endpoint."),
                          (29, "`tartib` ro'yxati bajarilish ketma-ketligini ko'rsatadi.")],
            }),
            ("p", "Global tekshiruv hamma joyda ishlaydimi? Hujjat sahifalarini kalitsiz ochib ko'ramiz:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient


def kalit_tekshir(x_kalit: Annotated[str, Header()]):
    if x_kalit != "maxfiy-kalit":
        raise HTTPException(status_code=403, detail="Kalit noto'g'ri")


app = FastAPI(dependencies=[Depends(kalit_tekshir)])


@app.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]


mijoz = TestClient(app)
for yol in ["/kurslar", "/docs", "/redoc", "/openapi.json"]:
    print(yol, mijoz.get(yol).status_code)''',
                "out": '''/kurslar 422
/docs 200
/redoc 200
/openapi.json 200''',
                "lines": [(21, "Barcha so'rovlar kalitsiz yuboriladi."),
                          (22, "Faqat `/kurslar` rad etildi; hujjat sahifalari ochiq qoldi.")],
            }),
            ("p", "Global bog'liqliklar faqat **sizning** endpoint'laringizga qo'llanadi; FastAPI'ning o'z sahifalari — `/docs`, `/redoc`, `/openapi.json` — ularga bo'ysunmaydi. "
                  "Ya'ni API yopiq bo'lsa ham, uning tuzilishi hujjatda ko'rinib turadi. Hujjatni ham yopmoqchi bo'lsangiz, buni alohida sozlash kerak (47-mavzu)."),
            ("tip", "Ko'pincha tekshiruv butun ilovaga emas, endpoint'lar **guruhiga** kerak bo'ladi: masalan, faqat `/admin/...` yo'llari uchun. Buning uchun `APIRouter(dependencies=[...])` ishlatiladi — "
                    "katta ilovalar mavzusida (43) ko'ramiz."),
            ("warn", "Global bog'liqlikka ommaviy endpoint'lar (masalan, `/login`, salomatlik tekshiruvi) ham bo'ysunadi. Ochiq qolishi kerak bo'lgan yo'llar bo'lsa, tekshiruvni global emas, router darajasida qo'ying."),
            ("h", "Bog'liqliklar qayerga yoziladi — umumiy jadval"),
            ("table", [
                ["Daraja", "Yozilishi", "Ta'sir doirasi", "Qiymat endpoint'ga"],
                ["Parametr", "`x: Annotated[T, Depends(f)]`", "Bitta endpoint", "Keladi"],
                ["Dekorator", "`@app.get(..., dependencies=[Depends(f)])`", "Bitta endpoint", "Kelmaydi"],
                ["Router", "`APIRouter(dependencies=[Depends(f)])`", "Router'dagi barcha endpoint'lar", "Kelmaydi"],
                ["Ilova", "`FastAPI(dependencies=[Depends(f)])`", "Ilovadagi barcha endpoint'lar", "Kelmaydi"],
            ]),
            ("summary", [
                "`FastAPI(dependencies=[...])` — ilovadagi har bir endpoint'dan oldin bajariladi.",
                "Tartib: global → dekorator → parametr bog'liqliklari → endpoint.",
                "`/docs` va `/openapi.json` global bog'liqliklarga bo'ysunmaydi.",
                "Keyingi mavzu: `yield` bilan bog'liqlik — resursni ochish va albatta yopish.",
            ]),
        ],
        "exercises": [
            ("Butun ilovaga bog'liqlik qo'shish uchun `FastAPI(...)` ga qaysi parametr beriladi?", ["dependencies"]),
            ("Global bog'liqlik `/docs` sahifasiga ham qo'llanadimi? (ha/yo'q)", ["yo'q", "yoq", "Yo'q", "Yoq"]),
        ],
        "quiz": [
            ("Global bog'liqlik qaysi endpoint'larga ta'sir qiladi?", ["Ilovadagi barcha endpoint'larga", "Faqat GET larga", "Faqat dekoratorda belgilanganlarga", "Hech biriga"], "Hammasiga."),
            ("Global va dekorator bog'liqliklari tartibi?", ["Avval global, keyin dekorator", "Avval dekorator", "Tasodifiy", "Faqat bittasi ishlaydi"], "Tashqaridan ichkariga."),
            ("Endpoint guruhiga bog'liqlik qo'shish uchun?", ["APIRouter(dependencies=[...])", "FastAPI(dependencies=[...])", "Mumkin emas", "@app.group"], "43-mavzu."),
            ("Global kalit tekshiruvi bo'lsa, `/login` endpoint'i?", ["U ham tekshiruvdan o'tadi", "Avtomatik ochiq", "404", "Faqat POST ochiq"], "Ehtiyot bo'ling."),
            ("Global bog'liqlik qaytargan qiymat?", ["Tashlab yuboriladi", "Har endpoint'ga beriladi", "Javobga qo'shiladi", "Xato"], "Dekoratordagidek."),
        ],
    },
]

HOMEWORK = [
    "1) Ilovaga `X-Sorov-Id` header'ini majburiy qiladigan global bog'liqlik qo'shing va uchta endpoint'da tekshiring.",
    "2) Global bog'liqlik va ikkita dekorator bog'liqligi bilan bajarilish tartibini `print` orqali ko'rsating.",
]

EXTRA = [
    ("Global bog'liqlik?", ["FastAPI(dependencies=[...])", "@app.global", "app.depends()", "Mumkin emas"], "Ilova darajasi."),
    ("/docs global bog'liqlikka bo'ysunadimi?", ["Yo'q", "Ha", "Faqat POST", "Faqat ishlab chiqarishda"], "FastAPI'ning o'z sahifasi."),
    ("Tartib?", ["Global → dekorator → endpoint", "Endpoint → global", "Dekorator → global", "Tasodifiy"], "Tashqaridan."),
    ("Guruh uchun?", ["APIRouter(dependencies=...)", "FastAPI(...)", "Middleware", "Mumkin emas"], "Router."),
    ("Global bog'liqlik qiymati endpoint'ga?", ["Kelmaydi", "Keladi", "Faqat async", "Faqat klass"], "Faqat tekshiruv."),
]
