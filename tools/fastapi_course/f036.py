"""36-mavzu: Xavfsizlik — birinchi qadamlar (FastAPI hujjati: Security - First Steps).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Security Intro, Security - First Steps), OAuth2 (RFC 6749, 6750) umumiy tushunchalari.
Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 36,
    "group": "6-qism: Xavfsizlik",
    "title": "Xavfsizlik: birinchi qadamlar",
    "emoji": "🔐",
    "description": "Autentifikatsiya va avtorizatsiya farqi, OAuth2 \"password\" oqimi qanday ishlaydi, OAuth2PasswordBearer tokenni Authorization header'idan qanday oladi, 401 va WWW-Authenticate, /docs dagi Authorize tugmasi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 36.1
    {
        "id": "36.1",
        "title": "Token qanday ishlaydi va OAuth2PasswordBearer",
        "body": [
            ("p", "Xavfsizlikda ikki savol bor: **autentifikatsiya** — \"siz kimsiz?\" va **avtorizatsiya** — \"sizga bu mumkinmi?\". "
                  "Har so'rovda login va parol yuborish xavfli va noqulay. Shuning uchun keng tarqalgan usul — **token**:"),
            ("steps", [
                "Mijoz login va parolni bir marta maxsus manzilga (masalan, `/token`) yuboradi.",
                "Server ularni tekshiradi va **token** — uzun maxfiy matn qaytaradi.",
                "Keyingi har bir so'rovda mijoz tokenni `Authorization: Bearer <token>` header'ida yuboradi.",
                "Server tokenni tekshirib, foydalanuvchini aniqlaydi.",
            ]),
            ("p", "Bu sxema OAuth2 standartidagi **password** oqimi deyiladi. FastAPI'da 3–4-qadamlar uchun tayyor vosita bor — `OAuth2PasswordBearer`. "
                  "U 31.2-darsdagi kabi sozlanadigan bog'liqlik: header'dan tokenni ajratib beradi yoki 401 qaytaradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_sxema = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/kurslarim")
def kurslarim(token: Annotated[str, Depends(oauth2_sxema)]):
    return {"token": token}''',
                "http": [("GET", "/kurslarim", {"show_headers": ["www-authenticate"]}),
                         ("GET", "/kurslarim", {"headers": {"Authorization": "Basic YXppejoxMjM="}}),
                         ("GET", "/kurslarim", {"headers": {"Authorization": "Bearer abc123"}})],
                "out": '''→ GET /kurslarim
← 401
  www-authenticate: Bearer
{"detail": "Not authenticated"}

→ GET /kurslarim
  Authorization: Basic YXppejoxMjM=
← 401
{"detail": "Not authenticated"}

→ GET /kurslarim
  Authorization: Bearer abc123
← 200
{"token": "abc123"}''',
                "lines": [(8, "`tokenUrl=\"token\"` — mijoz tokenni qayerdan olishini bildiradi (38-mavzuda shu manzilni yozamiz). Bu yerda u faqat hujjat uchun, endpoint yaratmaydi."),
                          (12, "Bog'liqlik `Authorization` header'ini o'qiydi, `Bearer` so'zini olib tashlaydi va qolgan token matnini beradi."),
                          (13, "Diqqat: token hali **tekshirilmagan** — bu shunchaki mijoz yuborgan matn. Uni tekshirish — 37-mavzu.")],
            }),
            ("p", "Header bo'lmasa yoki u `Bearer` bilan boshlanmasa — 401 va `WWW-Authenticate: Bearer` header'i. Bu header standart talabi: u mijozga "
                  "\"bu yerga Bearer token bilan kirish kerak\" deb aytadi. Endpoint funksiyasi bunday so'rovlarda umuman chaqirilmaydi."),
            ("warn", "Token parolga teng: kim uni qo'lga kiritsa, o'sha foydalanuvchi nomidan ishlaydi. Shuning uchun tokenli API faqat **HTTPS** orqali ishlashi shart, "
                     "tokenni esa URL'da (`?token=...`) yubormang — u server loglari va brauzer tarixida qoladi."),
            ("summary", [
                "Autentifikatsiya — kimligini aniqlash, avtorizatsiya — ruxsatni tekshirish.",
                "Token oqimi: login/parol → token → har so'rovda `Authorization: Bearer <token>`.",
                "`OAuth2PasswordBearer(tokenUrl=...)` tokenni header'dan oladi; yo'q bo'lsa 401 + `WWW-Authenticate: Bearer`.",
                "Bog'liqlik tokenni tekshirmaydi — faqat ajratib beradi.",
            ]),
        ],
        "exercises": [
            ("Token yuboriladigan HTTP header nomi?", ["Authorization", "authorization"]),
            ("`Authorization` header'ida token oldidan yoziladigan so'z?", ["Bearer", "bearer"]),
            ("Token yo'q bo'lsa `OAuth2PasswordBearer` qaysi status kodni qaytaradi?", ["401"]),
        ],
        "quiz": [
            ("Autentifikatsiya nima?", ["Foydalanuvchi kimligini aniqlash", "Ruxsatni tekshirish", "Shifrlash", "Ro'yxatdan o'tish"], "Kimsiz?"),
            ("Avtorizatsiya nima?", ["Ruxsatni tekshirish", "Kimligini aniqlash", "Parol tiklash", "Token yaratish"], "Mumkinmi?"),
            ("`OAuth2PasswordBearer` tokenni tekshiradimi?", ["Yo'q, faqat header'dan ajratib beradi", "Ha, to'liq", "Bazadan qidiradi", "JWT ni ochadi"], "Tekshiruv — o'zimiz."),
            ("`tokenUrl=\"token\"` endpoint yaratadimi?", ["Yo'q, faqat hujjat uchun", "Ha", "Faqat /docs da", "Faqat POST"], "Endpoint'ni o'zimiz yozamiz."),
            ("`Authorization: Basic ...` yuborilsa?", ["401", "200", "422", "403"], "Bearer kutiladi."),
            ("Tokenni URL'da yuborish nega yomon?", ["Loglar va brauzer tarixida qoladi", "Sekin", "Ishlamaydi", "Uzun"], "Oshkor bo'ladi."),
        ],
    },
    # ------------------------------------------------------------------ 36.2
    {
        "id": "36.2",
        "title": "Hujjatdagi Authorize tugmasi va ixtiyoriy token",
        "body": [
            ("p", "`OAuth2PasswordBearer` OpenAPI sxemasiga **xavfsizlik sxemasi** sifatida yoziladi. Shu tufayli `/docs` sahifasining yuqorisida **Authorize** tugmasi paydo bo'ladi: "
                  "u yerga login va parol kiritib, keyin himoyalangan endpoint'larni brauzerdan sinab ko'rish mumkin. Sxemada nima yozilganini ko'ramiz:"),
            ("code", {
                "code": '''import json
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
oauth2_sxema = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/kurslarim")
def kurslarim(token: Annotated[str, Depends(oauth2_sxema)]):
    return []


@app.get("/kurslar")
def kurslar():
    return []


sxema = TestClient(app).get("/openapi.json").json()
print(json.dumps(sxema["components"]["securitySchemes"]))
print(sxema["paths"]["/kurslarim"]["get"]["security"])
print(sxema["paths"]["/kurslar"]["get"].get("security"))''',
                "out": '''{"OAuth2PasswordBearer": {"type": "oauth2", "flows": {"password": {"scopes": {}, "tokenUrl": "token"}}}}
[{'OAuth2PasswordBearer': []}]
None''',
                "lines": [(23, "Xavfsizlik sxemasi: turi `oauth2`, oqimi `password`, token manzili `token`. Authorize oynasi shu ma'lumotdan chiziladi."),
                          (24, "Himoyalangan endpoint'da `security` belgisi — `/docs` da uning yonida qulf belgisi ko'rinadi."),
                          (25, "Himoyalanmagan endpoint'da bunday belgi yo'q.")],
            }),
            ("h3", "Token ixtiyoriy bo'lsa: auto_error=False"),
            ("p", "Ba'zi sahifalar mehmonga ham, tizimga kirganga ham ochiq, lekin kirganga ko'proq ma'lumot ko'rsatadi. Bunda token yo'qligi xato emas. "
                  "`auto_error=False` bilan bog'liqlik 401 o'rniga `None` qaytaradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()
ixtiyoriy_token = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)


@app.get("/bosh-sahifa")
def bosh_sahifa(token: Annotated[str | None, Depends(ixtiyoriy_token)]):
    if token is None:
        return {"salom": "mehmon"}
    return {"salom": "qaytganingiz bilan", "token": token}''',
                "http": [("GET", "/bosh-sahifa"), ("GET", "/bosh-sahifa", {"headers": {"Authorization": "Bearer abc123"}})],
                "out": '''→ GET /bosh-sahifa
← 200
{"salom": "mehmon"}

→ GET /bosh-sahifa
  Authorization: Bearer abc123
← 200
{"salom": "qaytganingiz bilan", "token": "abc123"}''',
                "lines": [(7, "`auto_error=False` — token yo'q bo'lsa 401 ko'tarmaydi, `None` beradi."),
                          (11, "Tur `str | None` — token bo'lmasligi mumkinligini ochiq ko'rsatamiz."),
                          (12, "Qaror endi endpoint'da: mehmonga bitta javob, tizimga kirganga boshqasi.")],
            }),
            ("summary", [
                "`OAuth2PasswordBearer` OpenAPI'ga xavfsizlik sxemasi sifatida yoziladi — `/docs` da Authorize tugmasi.",
                "Himoyalangan endpoint'lar sxemada `security` belgisi oladi.",
                "`auto_error=False` — token yo'q bo'lsa `None` (ixtiyoriy autentifikatsiya).",
                "Keyingi mavzu: tokendan joriy foydalanuvchini olish.",
            ]),
        ],
        "exercises": [
            ("Token yo'q bo'lganda 401 o'rniga `None` olish uchun `OAuth2PasswordBearer` argumenti? (`...=False`)", ["auto_error", "auto_error=False"]),
            ("OpenAPI'dagi `OAuth2PasswordBearer` sxemasining oqim (flow) nomi?", ["password"]),
        ],
        "quiz": [
            ("/docs dagi Authorize tugmasi qayerdan paydo bo'ladi?", ["OpenAPI'dagi xavfsizlik sxemasidan", "Har doim bor", "middleware'dan", "CORS'dan"], "securitySchemes."),
            ("`auto_error=False` va token yo'q?", ["None qaytadi", "401", "422", "403"], "Ixtiyoriy."),
            ("Himoyalangan endpoint /docs da qanday belgilanadi?", ["Qulf belgisi", "Qizil rang", "Yashiriladi", "Ustidan chiziladi"], "security."),
            ("Ixtiyoriy token qachon kerak?", ["Sahifa mehmonga ham, kirganga ham ochiq bo'lsa", "Har doim", "Hech qachon", "Admin uchun"], "Turli javob."),
            ("`str | None` turi nimani bildiradi?", ["Token bo'lmasligi mumkin", "Token majburiy", "Xato", "Faqat raqam"], "Ochiq ko'rsatish."),
        ],
    },
]

HOMEWORK = [
    "1) `/profil` (token majburiy) va `/yangiliklar` (token ixtiyoriy) endpoint'larini yozing. `/docs` da qaysi biri qulf belgisi bilan ko'rinishini tekshiring.",
    "2) `Authorization` header'ini `Header()` bilan o'zingiz o'qib, `Bearer` ni ajratadigan bog'liqlik yozing va natijani `OAuth2PasswordBearer` bilan solishtiring.",
]

EXTRA = [
    ("Token header'i?", ["Authorization", "X-Token", "Cookie", "Token"], "Standart."),
    ("Token oldidagi so'z?", ["Bearer", "Basic", "Token", "JWT"], "OAuth2."),
    ("Token yo'q — status?", ["401", "403", "422", "404"], "Unauthorized."),
    ("401 bilan keladigan header?", ["WWW-Authenticate", "Location", "Set-Cookie", "Retry-After"], "Standart talabi."),
    ("`OAuth2PasswordBearer` tokenni tekshiradimi?", ["Yo'q", "Ha", "Faqat JWT", "Faqat bazada"], "Ajratib beradi."),
]
