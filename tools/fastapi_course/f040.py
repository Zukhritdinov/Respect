"""40-mavzu: Middleware (FastAPI hujjati: Middleware).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Middleware), Starlette hujjati. Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 40,
    "group": "7-qism: Ilova infratuzilmasi",
    "title": "Middleware",
    "emoji": "🧅",
    "description": "Har bir so'rov va javob atrofida ishlaydigan kod: @app.middleware(\"http\"), call_next, javobga header qo'shish, bir nechta middleware tartibi (piyoz qatlamlari) va middleware hamda bog'liqlik farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 40.1
    {
        "id": "40.1",
        "title": "@app.middleware: har bir so'rovning darvozaboni",
        "body": [
            ("p", "Bog'liqliklar endpoint'ga ulanadi. Lekin ba'zi ishlar **har bir** so'rov uchun, hatto mavjud bo'lmagan yo'l (404) uchun ham kerak: so'rov vaqtini o'lchash, "
                  "har so'rovga identifikator berish, log yozish. Buning uchun **middleware** bor — u so'rovni endpoint'dan oldin ushlaydi va javobni mijozga ketishdan oldin ko'radi:"),
            ("code", {
                "code": '''import time
import uuid

from fastapi import FastAPI, Request

app = FastAPI()


@app.middleware("http")
async def vaqt_va_id(request: Request, call_next):
    sorov_id = request.headers.get("x-request-id") or uuid.uuid4().hex[:8]
    boshlanish = time.perf_counter()

    javob = await call_next(request)

    sarflandi = time.perf_counter() - boshlanish
    javob.headers["X-Request-Id"] = sorov_id
    javob.headers["X-Vaqt-Ms"] = f"{sarflandi * 1000:.1f}"
    print(f"{request.method} {request.url.path} -> {javob.status_code} [{sorov_id}]")
    return javob


@app.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]''',
                "http": [("GET", "/kurslar", {"headers": {"X-Request-Id": "abc123"}, "show_headers": ["x-request-id"]}),
                         ("GET", "/yoq-sahifa", {"headers": {"X-Request-Id": "def456"}, "show_headers": ["x-request-id"]})],
                "out": '''GET /kurslar -> 200 [abc123]
GET /yoq-sahifa -> 404 [def456]
→ GET /kurslar
  X-Request-Id: abc123
← 200
  x-request-id: abc123
["Python", "FastAPI"]

→ GET /yoq-sahifa
  X-Request-Id: def456
← 404
  x-request-id: def456
{"detail": "Not Found"}''',
                "lines": [(9, "`@app.middleware(\"http\")` — funksiya har bir HTTP so'rovda chaqiriladi. U `async def` bo'lishi shart."),
                          (11, "Mijoz o'z identifikatorini yuborgan bo'lsa, o'shani olamiz; aks holda yangisini yaratamiz. Log'larda bitta so'rovning izini topish uchun qulay."),
                          (14, "`call_next(request)` — so'rovni ichkariga (keyingi middleware yoki endpoint'ga) uzatadi va tayyor javobni qaytaradi. Bu qatordan oldingi kod — so'rovgacha, keyingisi — javobdan keyin."),
                          (17, "Javobga o'z header'larimizni qo'shamiz. Bu endpoint'lar kodiga tegmasdan barcha javoblarga qo'llanadi."),
                          (19, "Middleware 404 ni ham ko'rdi: u yo'llar tekshirilishidan **oldin** ishlaydi.")],
            }),
            ("p", "Vaqt (`X-Vaqt-Ms`) har ishga tushirishda boshqacha bo'lgani uchun natijada faqat `X-Request-Id` ko'rsatildi. "
                  "E'tibor bering: `/yoq-sahifa` endpoint'i yo'q, lekin middleware uni ham ushladi va javobga identifikator qo'shdi."),
            ("warn", "Middleware'da so'rov tanasini (`await request.body()`) o'qish va katta ishlar qilishdan saqlaning: u **har bir** so'rovda, statik fayllar va `/docs` uchun ham ishlaydi. "
                     "Faqat ba'zi endpoint'larga kerak bo'lgan ishni bog'liqlikka qo'ying."),
            ("summary", [
                "Middleware — har bir so'rov atrofida ishlaydigan `async` funksiya.",
                "`await call_next(request)` dan oldin — so'rovgacha, keyin — javob ustida ishlash.",
                "404 kabi endpoint'ga yetmagan so'rovlar ham middleware'dan o'tadi.",
            ]),
        ],
        "exercises": [
            ("Middleware'da so'rovni ichkariga uzatib, javobni oladigan funksiya nomi (odatda)?", ["call_next"]),
            ("HTTP middleware e'lon qiluvchi dekorator? (`@app....(\"http\")`)", ["middleware", "@app.middleware"]),
        ],
        "quiz": [
            ("Middleware qachon ishlaydi?", ["Har bir so'rovda", "Faqat GET larda", "Faqat xatoda", "Ilova yuklanganda"], "Har biri."),
            ("`call_next` dan keyingi kod?", ["Javob tayyor bo'lgandan keyin", "So'rovdan oldin", "Hech qachon", "Faqat 404 da"], "Javob ustida."),
            ("Mavjud bo'lmagan yo'lga so'rov middleware'dan o'tadimi?", ["Ha", "Yo'q", "Faqat POST", "Faqat async"], "Yo'l tekshiruvidan oldin."),
            ("Middleware funksiyasi qanday bo'lishi kerak?", ["async def", "def", "klass", "lambda"], "await call_next."),
            ("Faqat ba'zi endpoint'larga kerak ish qayerda?", ["Bog'liqlikda", "Middleware'da", "Global o'zgaruvchida", "Frontendda"], "Middleware — hamma uchun."),
        ],
    },
    # ------------------------------------------------------------------ 40.2
    {
        "id": "40.2",
        "title": "Bir nechta middleware tartibi va mavzu xulosasi",
        "body": [
            ("p", "Bir nechta middleware piyoz qatlamlariga o'xshaydi: so'rov tashqi qatlamdan ichkariga kiradi, javob esa teskari tartibda chiqadi. "
                  "Muhim nozik joy: **oxirgi qo'shilgan** middleware eng **tashqi** qatlam bo'ladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException, Request

app = FastAPI()


@app.middleware("http")
async def birinchi(request: Request, call_next):
    print("birinchi: kirish")
    javob = await call_next(request)
    print("birinchi: chiqish")
    return javob


@app.middleware("http")
async def ikkinchi(request: Request, call_next):
    print("ikkinchi: kirish")
    javob = await call_next(request)
    print("ikkinchi: chiqish, status", javob.status_code)
    return javob


@app.get("/kurs/{kid}")
def kurs(kid: int):
    print("endpoint")
    if kid != 1:
        raise HTTPException(status_code=404, detail="Kurs topilmadi")
    return {"kid": kid}''',
                "http": [("GET", "/kurs/1"), ("GET", "/kurs/9")],
                "out": '''ikkinchi: kirish
birinchi: kirish
endpoint
birinchi: chiqish
ikkinchi: chiqish, status 200
ikkinchi: kirish
birinchi: kirish
endpoint
birinchi: chiqish
ikkinchi: chiqish, status 404
→ GET /kurs/1
← 200
{"kid": 1}

→ GET /kurs/9
← 404
{"detail": "Kurs topilmadi"}''',
                "lines": [(6, "Birinchi bo'lib e'lon qilingan — demak ichki qatlam (endpoint'ga yaqinroq)."),
                          (14, "Keyin qo'shilgan — tashqi qatlam: so'rovni birinchi ko'radi, javobni oxirgi."),
                          (26, "Endpoint'dagi `HTTPException` middleware'ga xato sifatida emas, tayyor 404 **javob** sifatida yetib keladi.")],
            }),
            ("p", "Tartib: ikkinchi → birinchi → endpoint → birinchi → ikkinchi. Bu ayniqsa `CORSMiddleware` (41-mavzu) kabi tayyor middleware'lar uchun muhim: "
                  "ular odatda eng tashqi bo'lishi kerak, shuning uchun eng oxirida qo'shiladi."),
            ("h", "Middleware yoki bog'liqlik?"),
            ("table", [
                ["", "Middleware", "Bog'liqlik"],
                ["Qamrovi", "Barcha so'rovlar (404, statik, /docs)", "Ulangan endpoint'lar"],
                ["Endpoint parametrlarini biladimi", "Yo'q", "Ha (tekshirilgan qiymatlar)"],
                ["Javobni o'zgartira oladimi", "Ha (header'lar)", "Bevosita yo'q"],
                ["Qiymat bera oladimi", "Yo'q", "Ha (foydalanuvchi, sessiya)"],
                ["Misollar", "vaqt o'lchash, so'rov ID, CORS, GZip", "autentifikatsiya, baza sessiyasi, sahifalash"],
            ]),
            ("tip", "Tayyor middleware'lar `app.add_middleware(Klass, ...)` bilan qo'shiladi: `CORSMiddleware` (41), `GZipMiddleware` (katta javoblarni siqish), `TrustedHostMiddleware` (ruxsat etilgan domenlar)."),
            ("summary", [
                "Oxirgi qo'shilgan middleware — eng tashqi qatlam.",
                "`HTTPException` middleware'ga tayyor javob sifatida keladi.",
                "Hamma uchun umumiy ish — middleware; endpoint'ga bog'liq ish — bog'liqlik.",
                "Keyingi mavzu: CORS — boshqa domendagi frontend'ga ruxsat berish.",
            ]),
        ],
        "exercises": [
            ("Ikki middleware'dan qaysi biri eng tashqi: birinchi qo'shilganmi yoki oxirgisimi?", ["oxirgisi", "oxirgi", "oxirgi qo'shilgan"]),
            ("Tayyor middleware klassini qo'shish metodi? (`app....(Klass)`)", ["add_middleware"]),
        ],
        "quiz": [
            ("Oxirgi qo'shilgan middleware?", ["Eng tashqi", "Eng ichki", "Ishlamaydi", "Faqat javobda"], "Piyoz."),
            ("Endpoint'dagi HTTPException middleware'da?", ["Tayyor javob (masalan 404)", "Istisno", "Ko'rinmaydi", "500"], "Allaqachon javobga aylangan."),
            ("Autentifikatsiya qayerda yaxshiroq?", ["Bog'liqlikda", "Middleware'da", "Frontendda", "Modelda"], "Endpoint'larga ulanadi va qiymat beradi."),
            ("GZip siqish qayerda?", ["Middleware", "Bog'liqlik", "Endpoint", "Model"], "Barcha javoblar."),
            ("Middleware endpoint parametrlarini biladimi?", ["Yo'q", "Ha", "Faqat path", "Faqat query"], "U yo'l tekshiruvidan oldin."),
        ],
    },
]

HOMEWORK = [
    "1) Har so'rovni `jurnal.txt` ga (vaqt, metod, yo'l, status, millisekund) yozadigan middleware yozing.",
    "2) Uchta middleware qo'shib, bajarilish tartibini `print` bilan ko'rsating va tartibni o'zgartirish uchun nimani almashtirish kerakligini tushuntiring.",
]

EXTRA = [
    ("Middleware dekoratori?", ["@app.middleware(\"http\")", "@app.before", "@app.hook", "@middleware"], "HTTP."),
    ("call_next nima qaytaradi?", ["Javob", "So'rov", "None", "Xato"], "Response."),
    ("Eng tashqi middleware?", ["Oxirgi qo'shilgan", "Birinchi qo'shilgan", "Alifbo bo'yicha", "Tasodifiy"], "Teskari tartib."),
    ("404 middleware'dan o'tadimi?", ["Ha", "Yo'q", "Faqat GET", "Faqat async"], "Hammasi."),
    ("Tayyor middleware qo'shish?", ["app.add_middleware", "app.use", "app.mount", "app.include"], "Klass bilan."),
]
