"""68-mavzu: Ichki ilovalar — mount (FastAPI hujjati: Sub Applications - Mounts).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Sub Applications - Mounts). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 68,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "Ichki ilovalar (mount)",
    "emoji": "🪟",
    "description": "Alohida FastAPI ilovasini app.mount bilan ulash: o'z hujjati, middleware'lari va xato ishlovchilari bo'lgan mustaqil qism; root_path va hujjatdagi servers; include_router bilan farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 68.1
    {
        "id": "68.1",
        "title": "app.mount: mustaqil ichki ilova",
        "body": [
            ("p", "43-mavzudagi `APIRouter` endpoint'larni **bitta** ilovaga qo'shadi: umumiy hujjat, umumiy middleware, umumiy sozlamalar. Ba'zan esa butunlay **mustaqil** qism kerak: "
                  "API'ning yangi versiyasi o'z hujjati bilan, yoki ichki admin API'si boshqa sozlamalar bilan. Buning uchun alohida `FastAPI()` ilovasi asosiy ilovaga `mount` qilinadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI(title="Respect School API")


@app.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]


v2 = FastAPI(title="Respect School API v2", version="2.0.0")


@v2.get("/kurslar")
def kurslar_v2():
    return [{"nom": "Python", "darslar": 79}, {"nom": "FastAPI", "darslar": 109}]


app.mount("/v2", v2)

mijoz = TestClient(app)
print("asosiy:", mijoz.get("/kurslar").json())
print("v2:", mijoz.get("/v2/kurslar").json())

asosiy = mijoz.get("/openapi.json").json()
ichki = mijoz.get("/v2/openapi.json").json()
print("asosiy hujjat:", asosiy["info"]["title"], list(asosiy["paths"]))
print("v2 hujjat:", ichki["info"]["title"], list(ichki["paths"]), ichki.get("servers"))
print("/v2/docs:", mijoz.get("/v2/docs").status_code)''',
                "out": '''asosiy: ['Python', 'FastAPI']
v2: [{'nom': 'Python', 'darslar': 79}, {'nom': 'FastAPI', 'darslar': 109}]
asosiy hujjat: Respect School API ['/kurslar']
v2 hujjat: Respect School API v2 ['/kurslar'] [{'url': '/v2'}]
/v2/docs: 200''',
                "lines": [(12, "Ichki ilova — oddiy, to'liq `FastAPI()`: o'z nomi, versiyasi, endpoint'lari."),
                          (15, "Ichki ilovadagi yo'l `/kurslar`, lekin tashqaridan u `/v2/kurslar` bo'lib ko'rinadi."),
                          (20, "`mount(\"/v2\", v2)` — `/v2` bilan boshlanadigan barcha so'rovlar ichki ilovaga, prefikssiz yo'l bilan uzatiladi (49-mavzudagi `StaticFiles` ham aynan shunday ulangan edi)."),
                          (28, "Asosiy hujjatda faqat asosiy endpoint'lar — ichki ilova unga kirmaydi."),
                          (29, "Ichki ilovaning o'z hujjati: o'z nomi, yo'llari va `servers` da `/v2` — `/v2/docs` sahifasidagi \"Try it out\" to'g'ri manzilga so'rov yuborishi uchun FastAPI buni o'zi qo'shadi."),
                          (30, "Ichki ilovaning o'z Swagger sahifasi bor.")],
            }),
            ("table", [
                ["", "`include_router` (43)", "`mount` (68)"],
                ["Nima ulanadi", "`APIRouter`", "Butun ASGI ilova (`FastAPI`, `StaticFiles`, ...)"],
                ["Hujjat", "Umumiy", "Har birida o'zi"],
                ["Middleware, xato ishlovchilar", "Umumiy", "Har birida o'zi"],
                ["Asosiy ilovaning bog'liqliklari", "Qo'llanadi", "Qo'llanmaydi"],
                ["Qachon", "Bitta API'ning qismlari", "Mustaqil qismlar: API versiyalari, admin, statik fayllar"],
            ]),
            ("warn", "Ichki ilovaga asosiy ilovaning global bog'liqliklari (34), middleware'lari va `exception_handler` lari ta'sir qilmaydi — ular mustaqil. "
                     "Masalan, asosiy ilovadagi autentifikatsiya bog'liqligi `/v2` ni himoya qilmaydi; ichki ilovaga o'zini alohida qo'shish kerak."),
            ("summary", [
                "`app.mount(\"/prefiks\", ichki_ilova)` — mustaqil ilovani ulash.",
                "Ichki ilovaning o'z hujjati (`/prefiks/docs`), FastAPI `servers` ni o'zi to'g'rilaydi.",
                "Middleware, bog'liqliklar va xato ishlovchilar umumiy emas.",
                "Bitta API qismlari — `include_router`; mustaqil qismlar — `mount`.",
                "Keyingi mavzu: proksi-server ortida ishlash (`root_path`).",
            ]),
        ],
        "exercises": [
            ("Mustaqil FastAPI ilovasini prefiks ostida ulaydigan metod?", ["mount"]),
            ("`/v2` ga mount qilingan ilovaning Swagger sahifasi manzili?", ["/v2/docs"]),
        ],
        "quiz": [
            ("Ichki ilova asosiy hujjatda ko'rinadimi?", ["Yo'q, o'z hujjati bor", "Ha", "Faqat yo'llari", "Faqat nomi"], "Mustaqil."),
            ("Asosiy ilovaning global bog'liqligi ichki ilovaga?", ["Qo'llanmaydi", "Qo'llanadi", "Faqat GET", "Xato"], "Alohida."),
            ("`include_router` va `mount` farqi?", ["Router — bitta ilova qismi, mount — mustaqil ilova", "Farqi yo'q", "mount tezroq", "Router hujjatsiz"], "Jadval."),
            ("Ichki ilovada yo'l qanday ko'rinadi?", ["Prefikssiz (/kurslar)", "Prefiks bilan (/v2/kurslar)", "Tasodifiy", "Faqat /"], "Prefiks olib tashlanadi."),
            ("API versiyalari uchun mos usul?", ["mount (har biri o'z hujjati bilan)", "Bitta endpoint", "Middleware", "Cookie"], "Mustaqil."),
        ],
    },
]

HOMEWORK = [
    "1) Asosiy API'ga `/admin` ichki ilovasini ulang: unda `HTTPBasic` (64) himoyasi bo'lsin va `/admin/docs` alohida ochilsin.",
    "2) Asosiy ilovaga `exception_handler` qo'shib, u `/v2` dagi xatolarga ta'sir qilmasligini tekshiring.",
]

EXTRA = [
    ("Mustaqil ilovani ulash?", ["app.mount", "app.include_router", "app.add_app", "app.attach"], "ASGI."),
    ("Ichki ilova hujjati?", ["O'z /prefiks/docs", "Asosiy /docs da", "Yo'q", "Faqat ReDoc"], "Mustaqil."),
    ("Middleware ichki ilovaga?", ["Asosiyniki ta'sir qilmaydi", "Ta'sir qiladi", "Faqat CORS", "Xato"], "Alohida."),
    ("Bitta API qismlari?", ["include_router", "mount", "middleware", "Depends"], "43-mavzu."),
    ("StaticFiles qanday ulanadi?", ["mount", "include_router", "Depends", "middleware"], "49-mavzu."),
]
