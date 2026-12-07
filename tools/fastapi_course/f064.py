"""64-mavzu: HTTP Basic autentifikatsiya (FastAPI hujjati: HTTP Basic Auth).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — HTTP Basic Auth), Python secrets.compare_digest hujjati. Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 64,
    "group": "11-qism: Ilg'or qo'llanma — bog'liqliklar va xavfsizlik",
    "title": "HTTP Basic autentifikatsiya",
    "emoji": "🔑",
    "description": "Login va parolni har so'rovda Authorization: Basic header'ida yuborish: HTTPBasic, HTTPBasicCredentials, secrets.compare_digest bilan vaqtga chidamli solishtirish, 401 va brauzer oynasi, qachon ishlatish mumkinligi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 64.1
    {
        "id": "64.1",
        "title": "HTTPBasic va compare_digest",
        "body": [
            ("p", "HTTP Basic — eng oddiy autentifikatsiya: mijoz **har bir** so'rovda `Authorization: Basic <login:parol base64'da>` header'ini yuboradi. Token, `/token` endpoint'i, JWT — hech biri yo'q. "
                  "Brauzer bunday javobni ko'rsa, o'zi login-parol oynasini chiqaradi. Ichki admin panel, monitoring sahifasi yoki tezkor prototip uchun qulay:"),
            ("code", {
                "code": '''import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI()
basic = HTTPBasic()

ADMIN_LOGIN = b"admin"
ADMIN_PAROL = b"juda-uzun-va-maxfiy-parol"


def admin(kirish: Annotated[HTTPBasicCredentials, Depends(basic)]) -> str:
    login_togri = secrets.compare_digest(kirish.username.encode("utf8"), ADMIN_LOGIN)
    parol_togri = secrets.compare_digest(kirish.password.encode("utf8"), ADMIN_PAROL)
    if not (login_togri and parol_togri):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login yoki parol noto'g'ri",
            headers={"WWW-Authenticate": "Basic"},
        )
    return kirish.username


@app.get("/admin/statistika")
def statistika(login: Annotated[str, Depends(admin)]):
    return {"kim": login, "foydalanuvchilar": 1250}''',
                "http": [("GET", "/admin/statistika", {"show_headers": ["www-authenticate"]}),
                         ("GET", "/admin/statistika", {"headers": {"Authorization": "Basic YWRtaW46eGF0bw=="}}),
                         ("GET", "/admin/statistika", {"headers": {"Authorization": "Basic YWRtaW46anVkYS11enVuLXZhLW1heGZpeS1wYXJvbA=="}})],
                "out": '''→ GET /admin/statistika
← 401
  www-authenticate: Basic
{"detail": "Not authenticated"}

→ GET /admin/statistika
  Authorization: Basic YWRtaW46eGF0bw==
← 401
{"detail": "Login yoki parol noto'g'ri"}

→ GET /admin/statistika
  Authorization: Basic YWRtaW46anVkYS11enVuLXZhLW1heGZpeS1wYXJvbA==
← 200
{"kim": "admin", "foydalanuvchilar": 1250}''',
                "lines": [(8, "`HTTPBasic()` — `Authorization: Basic ...` header'ini o'qib, base64'dan ochib, `username` va `password` ga ajratadi. Header yo'q bo'lsa — 401."),
                          (14, "`HTTPBasicCredentials` — `username` va `password` maydonli obyekt. Ular hali **tekshirilmagan**."),
                          (15, "`secrets.compare_digest` — solishtirish vaqti mos kelgan belgilar soniga bog'liq emas. Oddiy `==` birinchi farqda to'xtaydi va javob vaqtidan parolni harfma-harf taxmin qilish mumkin bo'ladi."),
                          (17, "Ikkalasini tekshirib, keyin qaror qilamiz — login xato bo'lsa ham parol solishtiriladi, vaqt farqi qolmaydi."),
                          (21, "`WWW-Authenticate: Basic` — brauzer shu header'ni ko'rib login-parol oynasini chiqaradi.")],
            }),
            ("p", "Ikkinchi va uchinchi so'rovdagi header'lar — `admin:xato` va `admin:juda-uzun-va-maxfiy-parol` ning base64 ko'rinishi. Base64 shifrlash **emas**: "
                  "`base64.b64decode(\"YWRtaW46eGF0bw==\")` darhol `admin:xato` beradi. Ya'ni parol har so'rovda ochiq holda yuboriladi."),
            ("warn", "HTTP Basic faqat **HTTPS** orqali ishlatiladi. Parol har so'rovda yuboriladi, \"chiqish\" tugmasi yo'q (brauzer parolni eslab qoladi) va parolni almashtirmasdan kirishni bekor qilib bo'lmaydi. "
                     "Oddiy foydalanuvchilar uchun 36–39-mavzulardagi token tizimi to'g'ri tanlov. Haqiqiy loyihada parolni kodda emas, muhit o'zgaruvchisida saqlang."),
            ("table", [
                ["", "HTTP Basic", "Token (OAuth2 + JWT)"],
                ["Har so'rovda", "Login va parol", "Token"],
                ["Muddati", "Yo'q", "`exp`"],
                ["Chiqish", "Yo'q (brauzer eslab qoladi)", "Tokenni o'chirish / bekor qilish"],
                ["Qachon", "Ichki vosita, monitoring, prototip", "Foydalanuvchilar, mobil/frontend ilovalar"],
            ]),
            ("summary", [
                "`HTTPBasic()` + `HTTPBasicCredentials` — login va parolni header'dan olish.",
                "Solishtirish — `secrets.compare_digest` (baytlarda), ikkalasini ham tekshirib.",
                "401 javobida `WWW-Authenticate: Basic` — brauzer oynasi.",
                "Faqat HTTPS; foydalanuvchilar uchun token tizimi afzal.",
                "Keyingi mavzu: `Request` obyekti bilan to'g'ridan-to'g'ri ishlash.",
            ]),
        ],
        "exercises": [
            ("Basic autentifikatsiya login va parolni qaysi kodlashda yuboradi?", ["base64", "Base64"]),
            ("Vaqtga chidamli solishtirish funksiyasi? (`secrets....`)", ["compare_digest", "secrets.compare_digest"]),
            ("Brauzer login oynasini chiqarishi uchun 401 javobidagi header qiymati?", ["Basic", "WWW-Authenticate: Basic"]),
        ],
        "quiz": [
            ("Base64 shifrlashmi?", ["Yo'q, oddiy kodlash", "Ha", "Faqat parol uchun", "HTTPS bilan bir xil"], "Darhol ochiladi."),
            ("Nega `==` emas, `compare_digest`?", ["== vaqtidan parolni taxmin qilish mumkin", "Tezroq", "Qisqaroq", "Majburiy"], "Vaqt hujumi."),
            ("HTTP Basic'da chiqish?", ["Yo'q — brauzer parolni eslab qoladi", "/logout", "Token o'chirish", "Cookie o'chirish"], "Kamchilik."),
            ("HTTP Basic qachon mos?", ["Ichki vosita, monitoring", "Mobil ilova foydalanuvchilari", "Ommaviy sayt", "To'lov tizimi"], "Oddiy holatlar."),
            ("Header yo'q bo'lsa HTTPBasic?", ["401", "422", "403", "200"], "Not authenticated."),
        ],
    },
]

HOMEWORK = [
    "1) Login va parolni `pydantic-settings` orqali `.env` dan o'qing va `/admin/...` routeriga `dependencies=[Depends(admin)]` qo'shing.",
    "2) Bir nechta admin bo'lsin: lug'atda login → Argon2 xesh (38-mavzu); parolni `xesher.verify` bilan tekshiring, noma'lum loginda ham soxta xesh bilan tekshiruv bajaring.",
]

EXTRA = [
    ("Basic header?", ["Authorization: Basic ...", "X-Basic", "Cookie", "Bearer"], "base64."),
    ("Ma'lumot klassi?", ["HTTPBasicCredentials", "BasicUser", "Credentials", "LoginForm"], "username, password."),
    ("Solishtirish?", ["secrets.compare_digest", "==", "hash()", "is"], "Vaqtga chidamli."),
    ("Brauzer oynasi uchun?", ["WWW-Authenticate: Basic", "Location", "Retry-After", "Set-Cookie"], "401 bilan."),
    ("Qaysi protokolda?", ["Faqat HTTPS", "HTTP yetarli", "Farqi yo'q", "FTP"], "Ochiq parol."),
]
