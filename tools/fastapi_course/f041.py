"""41-mavzu: CORS (FastAPI hujjati: CORS (Cross-Origin Resource Sharing)).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — CORS), MDN: CORS. Barcha misollar TestClient bilan (Origin header'i qo'lda yuboriladi).
"""

STYLE = 2

TOPIC = {
    "id": 41,
    "group": "7-qism: Ilova infratuzilmasi",
    "title": "CORS",
    "emoji": "🌍",
    "description": "Origin nima, brauzer nega boshqa domenga so'rovni cheklaydi, CORSMiddleware sozlamalari, preflight (OPTIONS) so'rovi va allow_origins=[\"*\"] bilan allow_credentials xavfi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 41.1
    {
        "id": "41.1",
        "title": "Origin va brauzer tekshiruvi",
        "body": [
            ("p", "Frontend `https://respect.uz` da, API esa `https://api.respect.uz` da ishlaydi deylik. Frontend'dagi JavaScript API'ga `fetch` qiladi — va brauzer javobni **bloklaydi**. "
                  "Sababi — brauzerning \"bir xil manba\" (same-origin) siyosati. **Origin** — protokol + domen + port: `https://respect.uz:443`. Ulardan biri farq qilsa, origin boshqa:"),
            ("table", [
                ["Sahifa", "So'rov manzili", "Bir xil origin?"],
                ["`https://respect.uz`", "`https://respect.uz/api`", "Ha"],
                ["`https://respect.uz`", "`https://api.respect.uz`", "Yo'q (domen)"],
                ["`http://localhost:5173`", "`http://localhost:8000`", "Yo'q (port)"],
                ["`http://respect.uz`", "`https://respect.uz`", "Yo'q (protokol)"],
            ]),
            ("p", "Boshqa origin'ga so'rovda brauzer `Origin` header'ini qo'shadi. Server javobida `Access-Control-Allow-Origin` header'i bo'lsa va u shu origin'ga mos kelsa, brauzer javobni JavaScript'ga beradi. "
                  "FastAPI'da bu header'larni `CORSMiddleware` qo'yadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://respect.uz", "http://localhost:5173"],
)


@app.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]''',
                "http": [("GET", "/kurslar", {"headers": {"Origin": "https://respect.uz"}, "show_headers": ["access-control-allow-origin"]}),
                         ("GET", "/kurslar", {"headers": {"Origin": "https://yomon-sayt.com"}, "show_headers": ["access-control-allow-origin"]})],
                "out": '''→ GET /kurslar
  Origin: https://respect.uz
← 200
  access-control-allow-origin: https://respect.uz
["Python", "FastAPI"]

→ GET /kurslar
  Origin: https://yomon-sayt.com
← 200
["Python", "FastAPI"]''',
                "lines": [(6, "`add_middleware` — tayyor middleware klassini qo'shish (40.2-dars)."),
                          (8, "Ruxsat etilgan origin'lar ro'yxati — protokol va port bilan, oxirida `/` siz. Ishlab chiqishdagi Vite serveri ham qo'shilgan.")],
            }),
            ("p", "Diqqat qiling: ikkinchi so'rovga ham server **200 va to'liq javob** qaytardi — faqat `Access-Control-Allow-Origin` header'i yo'q. "
                  "Javobni `yomon-sayt.com` dagi JavaScript'dan **brauzer** yashiradi, server emas."),
            ("warn", "CORS — serverni himoya qilish vositasi **emas**. U brauzerdagi foydalanuvchini boshqa saytlardan himoya qiladi. `curl`, Postman yoki boshqa server CORS'ga umuman qaramaydi. "
                     "API'ni himoyalash — autentifikatsiya (36–39) vazifasi."),
            ("summary", [
                "Origin = protokol + domen + port.",
                "Brauzer boshqa origin javobini faqat `Access-Control-Allow-Origin` mos bo'lsa JavaScript'ga beradi.",
                "`app.add_middleware(CORSMiddleware, allow_origins=[...])`.",
                "CORS faqat brauzer siyosati; server javobni baribir qaytaradi.",
            ]),
        ],
        "exercises": [
            ("Origin qaysi uch qismdan iborat? (protokol, domen va ...)", ["port"]),
            ("Brauzer javobni beradimi-yo'qligini hal qiladigan javob header'i?", ["Access-Control-Allow-Origin", "access-control-allow-origin"]),
        ],
        "quiz": [
            ("`http://localhost:5173` va `http://localhost:8000` bir xil originmi?", ["Yo'q, port farq qiladi", "Ha", "Faqat GET uchun", "Faqat HTTPS da"], "Port."),
            ("Ruxsat etilmagan origin'ga server javob qaytaradimi?", ["Ha, faqat CORS header'isiz", "Yo'q, 403", "404", "Ulanishni uzadi"], "Brauzer yashiradi."),
            ("CORS nimani himoya qiladi?", ["Brauzerdagi foydalanuvchini", "Serverni", "Bazani", "Parollarni"], "Server himoyasi — autentifikatsiya."),
            ("`Origin` header'ini kim qo'shadi?", ["Brauzer", "Server", "FastAPI", "Dasturchi har doim"], "Avtomatik."),
            ("Postman CORS'ga qaraydimi?", ["Yo'q", "Ha", "Faqat POST", "Faqat cookie bilan"], "Faqat brauzerlar."),
        ],
    },
    # ------------------------------------------------------------------ 41.2
    {
        "id": "41.2",
        "title": "Preflight, sozlamalar va \"*\" xavfi",
        "body": [
            ("p", "Oddiy `GET` dan murakkabroq so'rovlar (`PUT`/`DELETE`, JSON body, `Authorization` header'i) uchun brauzer avval **preflight** — `OPTIONS` so'rovi yuboradi: "
                  "\"shu origin'dan, shu metod va shu header'lar bilan so'rov yuborsam bo'ladimi?\". Ruxsat bo'lmasa, asosiy so'rov umuman yuborilmaydi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://respect.uz"],
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
    allow_credentials=True,
)


@app.post("/izohlar")
def izoh():
    return {"ok": True}''',
                "http": [("OPTIONS", "/izohlar", {"headers": {"Origin": "https://respect.uz", "Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "Authorization"},
                                                  "show_headers": ["access-control-allow-origin", "access-control-allow-methods", "access-control-allow-credentials"]}),
                         ("OPTIONS", "/izohlar", {"headers": {"Origin": "https://respect.uz", "Access-Control-Request-Method": "DELETE"}}),
                         ("OPTIONS", "/izohlar", {"headers": {"Origin": "https://yomon-sayt.com", "Access-Control-Request-Method": "POST"}})],
                "out": '''→ OPTIONS /izohlar
  Origin: https://respect.uz
  Access-Control-Request-Method: POST
  Access-Control-Request-Headers: Authorization
← 200
  access-control-allow-origin: https://respect.uz
  access-control-allow-methods: GET, POST
  access-control-allow-credentials: true
OK

→ OPTIONS /izohlar
  Origin: https://respect.uz
  Access-Control-Request-Method: DELETE
← 400
Disallowed CORS method

→ OPTIONS /izohlar
  Origin: https://yomon-sayt.com
  Access-Control-Request-Method: POST
← 400
Disallowed CORS origin''',
                "lines": [(9, "Ruxsat etilgan metodlar. Standart holatda faqat `GET` — `POST`, `PUT`, `DELETE` ni ochiq yozish kerak."),
                          (10, "Ruxsat etilgan header'lar. Token yuboradigan frontend uchun `Authorization` shart."),
                          (11, "`allow_credentials=True` — brauzer cookie va `Authorization` ni boshqa origin'ga yuborishiga ruxsat."),
                          (15, "Endpoint'ning o'zida `OPTIONS` yo'q — preflight'ga middleware o'zi javob beradi.")],
            }),
            ("p", "Birinchi preflight ruxsat oldi, `DELETE` va begona origin esa 400 bilan rad etildi — brauzer asosiy so'rovni yubormaydi."),
            ("h3", "`allow_origins=[\"*\"]` va cookie: xavfli juftlik"),
            ("p", "\"Hammasiga ruxsat\" — `allow_origins=[\"*\"]` — ommaviy, autentifikatsiyasiz API uchun normal. Lekin uni `allow_credentials=True` bilan birga qo'yish xavfli. "
                  "Haqiqatan nima bo'lishini tekshiramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True)


@app.get("/profil")
def profil():
    return {"balans": 1500000}


r = TestClient(app).get("/profil", headers={"Origin": "https://yomon-sayt.com"})
print(r.headers["access-control-allow-origin"])
print(r.headers["access-control-allow-credentials"])''',
                "out": '''https://yomon-sayt.com
true''',
                "lines": [(6, "\"Hamma origin\" + \"cookie bilan\" — eng ko'p uchraydigan CORS xatosi."),
                          (15, "Middleware `*` emas, so'ragan origin'ning **o'zini** qaytardi — `yomon-sayt.com` ham ruxsat oldi."),
                          (16, "Cookie bilan ham. Ya'ni foydalanuvchi `yomon-sayt.com` ga kirsa, u saytdagi JavaScript foydalanuvchining cookie'si bilan sizning API'dan ma'lumot o'qiy oladi.")],
            }),
            ("warn", "Cookie yoki `Authorization` ishlatadigan API'da `allow_origins` ga aniq domenlar ro'yxatini yozing. Ro'yxatni sozlamalardan (`.env`) o'qish qulay: ishlab chiqishda `localhost`, serverda haqiqiy domen."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Parametr", "Standart", "Vazifasi"],
                ["`allow_origins`", "`[]`", "Ruxsat etilgan origin'lar"],
                ["`allow_origin_regex`", "`None`", "Andoza bilan (masalan, barcha subdomenlar)"],
                ["`allow_methods`", "`[\"GET\"]`", "Ruxsat etilgan metodlar"],
                ["`allow_headers`", "`[]`", "Qo'shimcha header'lar (oddiylari doim ruxsat)"],
                ["`allow_credentials`", "`False`", "Cookie/`Authorization` ga ruxsat"],
                ["`max_age`", "`600`", "Preflight natijasini brauzer necha soniya eslab qoladi"],
            ]),
            ("summary", [
                "Murakkab so'rovlardan oldin brauzer `OPTIONS` preflight yuboradi; rad etilsa (400), asosiy so'rov ketmaydi.",
                "`allow_methods`, `allow_headers` ni kerakli darajada oching.",
                "`[\"*\"]` + `allow_credentials=True` — har qanday sayt foydalanuvchi nomidan so'rov o'qiy oladi. Aniq ro'yxat yozing.",
                "Keyingi mavzu: SQL ma'lumotlar bazasi (SQLModel).",
            ]),
        ],
        "exercises": [
            ("Preflight so'rovining HTTP metodi?", ["OPTIONS"]),
            ("Cookie bilan so'rovlarga ruxsat beradigan `CORSMiddleware` parametri?", ["allow_credentials", "allow_credentials=True"]),
        ],
        "quiz": [
            ("Preflight nima?", ["Brauzerning OPTIONS so'rovi — ruxsat so'rash", "Server javobi", "Kesh", "Autentifikatsiya"], "Oldindan so'rash."),
            ("Ruxsat etilmagan metod uchun preflight?", ["400", "200", "405", "404"], "Disallowed CORS method."),
            ("`allow_origins=[\"*\"]` + credentials?", ["So'ragan har qanday origin'ga cookie bilan ruxsat — xavfli", "Hech kimga ruxsat yo'q", "Faqat localhost", "Xato beradi"], "Origin aks ettiriladi."),
            ("`allow_methods` standart qiymati?", ["Faqat GET", "Hammasi", "GET va POST", "Hech biri"], "Ochiq yozish kerak."),
            ("Preflight'ga kim javob beradi?", ["CORSMiddleware", "Endpoint", "Brauzer", "Uvicorn"], "Endpoint'da OPTIONS shart emas."),
        ],
    },
]

HOMEWORK = [
    "1) `ALLOWED_ORIGINS` ni `.env` dan vergul bilan ajratilgan ro'yxat sifatida o'qing (`pydantic-settings`) va `CORSMiddleware` ga bering.",
    "2) `allow_origin_regex` bilan `https://*.respect.uz` ning barcha subdomenlariga ruxsat bering va `https://yomon-respect.uz` rad etilishini tekshiring.",
]

EXTRA = [
    ("Origin?", ["Protokol + domen + port", "Faqat domen", "IP manzil", "URL yo'li"], "Uchala qism."),
    ("CORS kimni himoya qiladi?", ["Brauzer foydalanuvchisini", "Serverni", "Bazani", "Tarmoqni"], "Brauzer siyosati."),
    ("Preflight metodi?", ["OPTIONS", "HEAD", "GET", "TRACE"], "Oldindan."),
    ("`*` + credentials?", ["Xavfli", "Xavfsiz", "Ishlamaydi", "Tavsiya etiladi"], "Har kimga."),
    ("CORS middleware qo'shish?", ["app.add_middleware(CORSMiddleware, ...)", "@app.cors", "FastAPI(cors=True)", "app.mount"], "Tayyor klass."),
]
