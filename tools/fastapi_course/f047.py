"""47-mavzu: Metama'lumotlar va hujjat manzillari (FastAPI hujjati: Metadata and Docs URLs).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Metadata and Docs URLs). Barcha misollar OpenAPI sxemasini haqiqatan o'qib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 47,
    "group": "9-qism: Hujjat, frontend va sinov",
    "title": "Metama'lumotlar va hujjat manzillari",
    "emoji": "📇",
    "description": "API pasporti: title, summary, description, version, contact, license_info; teglar tavsifi (openapi_tags); /docs, /redoc va /openapi.json manzillarini o'zgartirish yoki o'chirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 47.1
    {
        "id": "47.1",
        "title": "API pasporti: nom, versiya, aloqa, litsenziya",
        "body": [
            ("p", "`/docs` sahifasining yuqori qismida standart holatda \"FastAPI 0.1.0\" yoziladi. API'dan boshqa dasturchilar foydalanadigan bo'lsa, ular nima ekanini, qaysi versiya ekanini va "
                  "muammo bo'lsa kimga yozishni bilishi kerak. Bularning hammasi `FastAPI(...)` parametrlari bilan beriladi:"),
            ("code", {
                "code": '''import json

from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI(
    title="Respect School API",
    summary="O'zbek tilidagi dasturlash kurslari uchun API",
    description="""
Bu API orqali:

* **kurslar** ro'yxatini olish,
* **darslar**ni o'qish va testlarni topshirish mumkin.
""",
    version="2.3.0",
    contact={"name": "Texnik yordam", "email": "yordam@misol.uz"},
    license_info={"name": "MIT", "identifier": "MIT"},
)


@app.get("/kurslar")
def kurslar():
    return []


info = TestClient(app).get("/openapi.json").json()["info"]
for kalit in ["title", "summary", "version", "contact", "license"]:
    print(kalit, "=", json.dumps(info[kalit], ensure_ascii=False))
print(info["description"].strip().splitlines()[0])''',
                "out": '''title = "Respect School API"
summary = "O'zbek tilidagi dasturlash kurslari uchun API"
version = "2.3.0"
contact = {"name": "Texnik yordam", "email": "yordam@misol.uz"}
license = {"name": "MIT", "identifier": "MIT"}
Bu API orqali:''',
                "lines": [(7, "`title` — API nomi: `/docs` sarlavhasi va brauzer tab'ida ko'rinadi."),
                          (8, "`summary` — bir qatorli qisqa tavsif."),
                          (9, "`description` — uzun tavsif, **Markdown** bilan: ro'yxatlar, qalin matn, havolalar."),
                          (15, "`version` — **sizning** API'ingiz versiyasi (FastAPI versiyasi emas). O'zgarishlarni mijozlarga bildirish uchun."),
                          (16, "`contact` — aloqa: `name`, `email`, `url`."),
                          (17, "`license_info` — litsenziya: `name` va `identifier` (SPDX kodi) yoki `url`.")],
            }),
            ("h3", "Teglar tavsifi: openapi_tags"),
            ("p", "27-mavzuda endpoint'larni teglarga ajratdik. `openapi_tags` bilan har tegga tavsif berish va `/docs` dagi guruhlar **tartibini** belgilash mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

teglar = [
    {"name": "kurslar", "description": "Kurslar va darslar bilan ishlash."},
    {"name": "foydalanuvchilar", "description": "**Ro'yxatdan o'tish** va profil.",
     "externalDocs": {"description": "Batafsil", "url": "https://misol.uz/hujjat"}},
]

app = FastAPI(openapi_tags=teglar)


@app.get("/men", tags=["foydalanuvchilar"])
def men():
    return {}


@app.get("/kurslar", tags=["kurslar"])
def kurslar():
    return []


for t in TestClient(app).get("/openapi.json").json()["tags"]:
    print(t["name"], "->", t["description"])''',
                "out": '''kurslar -> Kurslar va darslar bilan ishlash.
foydalanuvchilar -> **Ro'yxatdan o'tish** va profil.''',
                "lines": [(4, "Teglar ro'yxati: har biri `name` va `description` (Markdown). Ro'yxat tartibi — `/docs` dagi guruhlar tartibi."),
                          (7, "`externalDocs` — tashqi hujjatga havola, `/docs` da teg yonida ko'rinadi."),
                          (10, "`openapi_tags` — ilova parametri. Teg nomlari endpoint'lardagi `tags=[...]` bilan aynan mos bo'lishi kerak.")],
            }),
            ("summary", [
                "`FastAPI(title=..., summary=..., description=..., version=..., contact=..., license_info=...)` — API pasporti.",
                "`description` va teg tavsiflari Markdown'ni qo'llab-quvvatlaydi.",
                "`openapi_tags` — teglar tavsifi va `/docs` dagi tartibi.",
            ]),
        ],
        "exercises": [
            ("API versiyasini beruvchi `FastAPI(...)` parametri?", ["version"]),
            ("Teglarga tavsif beruvchi `FastAPI(...)` parametri?", ["openapi_tags"]),
        ],
        "quiz": [
            ("`version=\"2.3.0\"` nimaning versiyasi?", ["Sizning API'ingizning", "FastAPI'ning", "Python'ning", "OpenAPI'ning"], "O'z API'ingiz."),
            ("`description` qaysi formatda?", ["Markdown", "HTML", "JSON", "Oddiy matn faqat"], "Ro'yxatlar, qalin."),
            ("`openapi_tags` ro'yxati tartibi?", ["/docs dagi guruhlar tartibi", "Ahamiyatsiz", "Alifbo bo'yicha qayta tartiblanadi", "Teskari"], "Siz belgilaysiz."),
            ("Aloqa ma'lumoti parametri?", ["contact", "author", "email", "support"], "name, email, url."),
            ("Bu parametrlar API ishlashiga ta'sir qiladimi?", ["Yo'q, faqat hujjat", "Ha", "Faqat version", "Faqat title"], "OpenAPI info."),
        ],
    },
    # ------------------------------------------------------------------ 47.2
    {
        "id": "47.2",
        "title": "Hujjat manzillari: o'zgartirish va o'chirish, mavzu xulosasi",
        "body": [
            ("p", "34-mavzuda ko'rdik: global bog'liqlik `/docs` va `/openapi.json` ni yopmaydi. Ishlab chiqarish serverida API tuzilishini begonalarga ko'rsatmaslik yoki "
                  "hujjatni boshqa manzilga ko'chirish uchun uchta parametr bor:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

ishlab_chiqarish = FastAPI(docs_url="/hujjat", redoc_url=None)
yopiq = FastAPI(openapi_url=None)

for nom, app in [("ishlab_chiqarish", ishlab_chiqarish), ("yopiq", yopiq)]:
    mijoz = TestClient(app)
    natija = {yol: mijoz.get(yol).status_code for yol in ["/docs", "/hujjat", "/redoc", "/openapi.json"]}
    print(nom, natija)''',
                "out": '''ishlab_chiqarish {'/docs': 404, '/hujjat': 200, '/redoc': 404, '/openapi.json': 200}
yopiq {'/docs': 404, '/hujjat': 404, '/redoc': 404, '/openapi.json': 404}''',
                "lines": [(4, "`docs_url` — Swagger UI manzilini o'zgartiradi; `redoc_url=None` — ReDoc sahifasini o'chiradi."),
                          (5, "`openapi_url=None` — sxemaning o'zi o'chadi va u bilan birga `/docs` va `/redoc` ham ishlamaydi: ular sxemadan chiziladi."),
                          (9, "Har bir manzilga so'rov yuborib, status kodlarini solishtiramiz.")],
            }),
            ("p", "Ko'pincha hujjat ishlab chiqishda ochiq, serverda esa yopiq bo'ladi. Buni sozlamadan boshqarish qulay: "
                  "`FastAPI(openapi_url=\"/openapi.json\" if sozlamalar.hujjat_ochiq else None)`."),
            ("warn", "Hujjatni yopish — xavfsizlik emas, faqat \"ko'rinmaslik\". Endpoint'lar baribir ishlaydi va ularni topish mumkin. Himoya — autentifikatsiya (36–39)."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Parametr", "Standart", "Vazifasi"],
                ["`title`", "`\"FastAPI\"`", "API nomi"],
                ["`version`", "`\"0.1.0\"`", "API versiyasi"],
                ["`summary`, `description`", "—", "Qisqa va uzun (Markdown) tavsif"],
                ["`contact`, `license_info`", "—", "Aloqa va litsenziya"],
                ["`openapi_tags`", "—", "Teglar tavsifi va tartibi"],
                ["`openapi_url`", "`\"/openapi.json\"`", "Sxema; `None` — hujjat butunlay o'chadi"],
                ["`docs_url`", "`\"/docs\"`", "Swagger UI; `None` — o'chadi"],
                ["`redoc_url`", "`\"/redoc\"`", "ReDoc; `None` — o'chadi"],
            ]),
            ("summary", [
                "`docs_url`, `redoc_url` — sahifa manzillari; `None` — o'chirish.",
                "`openapi_url=None` — sxema va barcha hujjat sahifalari o'chadi.",
                "Hujjatni yopish — himoya emas.",
                "Keyingi mavzu: frontend (React/Vue build) ni FastAPI bilan birga berish.",
            ]),
        ],
        "exercises": [
            ("Swagger UI manzilini belgilovchi parametr?", ["docs_url"]),
            ("Butun OpenAPI hujjatini o'chirish uchun qaysi parametrga `None` beriladi?", ["openapi_url"]),
        ],
        "quiz": [
            ("`openapi_url=None` bo'lsa `/docs`?", ["404 — u ham o'chadi", "Ishlaydi", "Bo'sh sahifa", "500"], "Sxemadan chiziladi."),
            ("`redoc_url=None`?", ["Faqat ReDoc o'chadi", "Hammasi o'chadi", "Xato", "Swagger o'chadi"], "Alohida."),
            ("Hujjatni yopish API'ni himoyalaydimi?", ["Yo'q", "Ha", "Faqat POST'ni", "Faqat HTTPS'da"], "Ko'rinmaslik."),
            ("Hujjatni serverda yopishning qulay yo'li?", ["Sozlamaga qarab openapi_url berish", "Kodni o'chirish", "Middleware", "CORS"], "settings."),
            ("`docs_url=\"/hujjat\"` bo'lsa `/docs`?", ["404", "200", "Yo'naltiradi", "500"], "Ko'chdi."),
        ],
    },
]

HOMEWORK = [
    "1) O'z kurs API'ingizga to'liq pasport bering: nom, versiya, Markdown tavsif, aloqa va uchta teg tavsifi bilan. `/docs` da natijani ko'ring.",
    "2) `HUJJAT_OCHIQ` sozlamasini `.env` dan o'qing va `False` bo'lsa barcha hujjat sahifalari 404 qaytarishini test bilan tekshiring.",
]

EXTRA = [
    ("API nomi?", ["title", "name", "app_name", "label"], "FastAPI(title=...)."),
    ("Teglar tavsifi?", ["openapi_tags", "tags", "tag_info", "groups"], "Ro'yxat."),
    ("ReDoc'ni o'chirish?", ["redoc_url=None", "redoc=False", "docs_url=None", "openapi_url=None"], "Faqat ReDoc."),
    ("Hujjatni butunlay o'chirish?", ["openapi_url=None", "docs_url=None", "redoc_url=None", "debug=False"], "Sxema."),
    ("Standart versiya?", ["0.1.0", "1.0.0", "0.0.1", "FastAPI versiyasi"], "O'zgartiring."),
]
