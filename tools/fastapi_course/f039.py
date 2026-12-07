"""39-mavzu: JWT token bilan autentifikatsiya (FastAPI hujjati: OAuth2 with Password (and hashing), Bearer with JWT tokens).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — OAuth2 with JWT), PyJWT hujjati, RFC 7519 (JWT) umumiy tushunchalari.
Barcha misollar haqiqatan ishga tushirib tekshiriladi (PyJWT 2.x, pwdlib).
"""

STYLE = 2

TOPIC = {
    "id": 39,
    "group": "6-qism: Xavfsizlik",
    "title": "JWT token bilan autentifikatsiya",
    "emoji": "🎫",
    "description": "JWT tuzilishi (header.payload.imzo), PyJWT bilan yaratish va tekshirish, muddat (exp) va soxtalashtirishni aniqlash, to'liq login tizimi, maxfiy kalitni saqlash va JWT'ning cheklovlari (bekor qilish, eskirgan ma'lumot).",
}

LESSONS = [
    # ------------------------------------------------------------------ 39.1
    {
        "id": "39.1",
        "title": "JWT nima: o'qiladigan, lekin soxtalashtirib bo'lmaydigan token",
        "body": [
            ("p", "38-mavzudagi `hali-soxta-aziz` tokenini har kim yasay olardi. Ikki yechim bor: tasodifiy token yaratib, uni bazada saqlash yoki tokenni **imzolash**. "
                  "JWT (JSON Web Token) — ikkinchi yo'l: token ichida ma'lumot (kim, qachongacha) yoziladi va server faqat o'zi biladigan **maxfiy kalit** bilan imzolanadi. "
                  "Kalitni bilmagan odam tokendagi bitta harfni ham o'zgartira olmaydi — imzo mos kelmay qoladi. Python'da JWT bilan `PyJWT` kutubxonasi ishlaydi (`pip install pyjwt`):"),
            ("code", {
                "code": '''import base64
import json

import jwt

KALIT = "bu-faqat-misol-uchun-kalit-32-baytdan-uzun"

token = jwt.encode({"sub": "aziz", "rol": "talaba"}, KALIT, algorithm="HS256")
print(token.count("."), "ta nuqta, 3 qism")

sarlavha, yuk, imzo = token.split(".")
print(base64.urlsafe_b64decode(yuk + "==").decode())

print(jwt.decode(token, KALIT, algorithms=["HS256"]))''',
                "out": '''2 ta nuqta, 3 qism
{"sub":"aziz","rol":"talaba"}
{'sub': 'aziz', 'rol': 'talaba'}''',
                "lines": [(8, "`jwt.encode` — lug'atni (\"yuk\", payload) tokenga aylantiradi va `HS256` algoritmi bilan imzolaydi. `sub` (subject) — standart kalit: token kimga tegishli."),
                          (11, "Token uch qismdan iborat: sarlavha (algoritm), yuk (ma'lumot) va imzo — nuqta bilan ajratilgan."),
                          (12, "Diqqat: yuk **shifrlanmagan**, faqat base64 bilan kodlangan. Uni kalitsiz har kim o'qiy oladi — tokenga parol yoki maxfiy ma'lumot yozmang!"),
                          (14, "`jwt.decode` — imzoni tekshiradi va yukni qaytaradi. `algorithms` ro'yxati majburiy: server faqat o'zi kutgan algoritmni qabul qilishi kerak.")],
            }),
            ("p", "JWT'ning kuchi — tekshiruvda. Kimdir tokendagi yukni o'zgartirsa (`talaba` → `admin`), yoki tokenning muddati o'tgan bo'lsa, `decode` xato ko'taradi:"),
            ("code", {
                "code": '''import base64
import json
from datetime import datetime, timedelta, timezone

import jwt

KALIT = "bu-faqat-misol-uchun-kalit-32-baytdan-uzun"
token = jwt.encode({"sub": "aziz", "rol": "talaba"}, KALIT, algorithm="HS256")

sarlavha, yuk, imzo = token.split(".")
soxta_yuk = base64.urlsafe_b64encode(json.dumps({"sub": "aziz", "rol": "admin"}).encode()).decode().rstrip("=")
try:
    jwt.decode(f"{sarlavha}.{soxta_yuk}.{imzo}", KALIT, algorithms=["HS256"])
except jwt.InvalidTokenError as e:
    print("1)", type(e).__name__)

try:
    jwt.decode(token, "boshqa-kalit-ham-32-baytdan-uzun-bolsin!", algorithms=["HS256"])
except jwt.InvalidTokenError as e:
    print("2)", type(e).__name__)

eski = jwt.encode({"sub": "aziz", "exp": datetime.now(timezone.utc) - timedelta(minutes=1)}, KALIT, algorithm="HS256")
try:
    jwt.decode(eski, KALIT, algorithms=["HS256"])
except jwt.InvalidTokenError as e:
    print("3)", type(e).__name__)''',
                "out": '''1) InvalidSignatureError
2) InvalidSignatureError
3) ExpiredSignatureError''',
                "lines": [(11, "Hujumchi yukni o'zgartiradi: `rol` endi `admin`. Sarlavha va eski imzo o'sha-o'sha."),
                          (14, "Imzo yangi yukka mos emas — token rad etildi. Barcha JWT xatolari `jwt.InvalidTokenError` dan meros oladi, shuning uchun bitta `except` yetarli."),
                          (18, "Boshqa kalit bilan tekshirish — ham imzo xatosi. Kalit qancha maxfiy bo'lsa, tizim shuncha xavfsiz."),
                          (22, "`exp` (expiration) — standart kalit: token amal qilish muddati. `decode` uni o'zi tekshiradi."),
                          (25, "Muddati o'tgan token — `ExpiredSignatureError`. Shuning uchun tokenlar qisqa muddatli bo'ladi (masalan, 30 daqiqa).")],
            }),
            ("warn", "Maxfiy kalitni kodga yozmang va GitHub'ga yuklamang. U muhit o'zgaruvchisida (`.env`, `pydantic-settings`) saqlanadi va kamida 32 bayt tasodifiy bo'lishi kerak: "
                     "`python -c \"import secrets; print(secrets.token_hex(32))\"`. Qisqa kalit bilan PyJWT ogohlantirish beradi — bunday kalitni kuch bilan topish oson."),
            ("summary", [
                "JWT = sarlavha.yuk.imzo; yuk o'qiladi (base64), lekin imzosiz o'zgartirib bo'lmaydi.",
                "`jwt.encode(yuk, KALIT, algorithm=\"HS256\")` va `jwt.decode(token, KALIT, algorithms=[\"HS256\"])`.",
                "`sub` — kimga tegishli, `exp` — muddat; `decode` muddatni o'zi tekshiradi.",
                "Barcha xatolar — `jwt.InvalidTokenError` (`ExpiredSignatureError`, `InvalidSignatureError`...).",
                "Tokenga maxfiy ma'lumot yozmang; kalitni muhit o'zgaruvchisida saqlang.",
            ]),
        ],
        "exercises": [
            ("JWT necha qismdan iborat?", ["3", "uch"]),
            ("Token egasini bildiruvchi standart JWT kaliti?", ["sub"]),
            ("Token muddatini bildiruvchi standart JWT kaliti?", ["exp"]),
            ("Barcha PyJWT tekshiruv xatolarining umumiy klassi? (`jwt....`)", ["InvalidTokenError", "jwt.InvalidTokenError"]),
        ],
        "quiz": [
            ("JWT yuki shifrlanganmi?", ["Yo'q, base64 — har kim o'qiy oladi", "Ha, AES bilan", "Ha, kalit bilan", "Faqat parol shifrlanadi"], "Imzolangan, shifrlanmagan."),
            ("Yuk o'zgartirilsa `decode`?", ["Imzo xatosi beradi", "Yangi yukni qaytaradi", "Eski yukni qaytaradi", "None"], "Imzo mos emas."),
            ("Muddati o'tgan token?", ["ExpiredSignatureError", "Qabul qilinadi", "None", "ValueError"], "exp tekshiriladi."),
            ("Nega `algorithms=[...]` majburiy?", ["Server faqat kutgan algoritmni qabul qilishi uchun", "Tezlik uchun", "Ixtiyoriy", "Kalit uzunligi uchun"], "Algoritm almashtirish hujumi."),
            ("Maxfiy kalit qayerda saqlanadi?", ["Muhit o'zgaruvchisida", "Kodda", "Tokenda", "Frontendda"], ".env / settings."),
            ("Tokenga parol yozish mumkinmi?", ["Yo'q — yukni har kim o'qiydi", "Ha, imzolangan", "Faqat xesh", "Faqat HS256 da"], "Ochiq."),
        ],
    },
    # ------------------------------------------------------------------ 39.2
    {
        "id": "39.2",
        "title": "To'liq tizim: /token JWT beradi, joriy_foydalanuvchi uni tekshiradi",
        "body": [
            ("p", "Endi 36–38-mavzulardagi bo'laklarni bitta tizimga yig'amiz. O'zgaradigan joylar faqat ikkita: `/token` soxta matn o'rniga JWT qaytaradi, `joriy_foydalanuvchi` esa jadval o'rniga JWT'ni tekshiradi. "
                  "Endpoint'lar umuman o'zgarmaydi — 37-mavzuda aytilgan \"almashtirish osonligi\" shu. Token har safar yangi vaqt bilan yaratilgani uchun, natijada token matni emas, so'rovlar natijasi chop etiladi:"),
            ("code", {
                "code": '''from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.testclient import TestClient
from pwdlib import PasswordHash

MAXFIY_KALIT = "misol-kaliti-haqiqiy-loyihada-muhit-ozgaruvchisidan-olinadi"
ALGORITM = "HS256"
MUDDAT = timedelta(minutes=30)

app = FastAPI()
oauth2_sxema = OAuth2PasswordBearer(tokenUrl="token")
xesher = PasswordHash.recommended()
BAZA = {"aziz": {"login": "aziz", "ism": "Aziz Karimov", "parol_xesh": xesher.hash("maxfiy123")}}

XATO_401 = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Token yaroqsiz yoki muddati o'tgan",
    headers={"WWW-Authenticate": "Bearer"},
)


def token_yarat(login: str) -> str:
    yuk = {"sub": login, "exp": datetime.now(timezone.utc) + MUDDAT}
    return jwt.encode(yuk, MAXFIY_KALIT, algorithm=ALGORITM)


@app.post("/token")
def token(forma: Annotated[OAuth2PasswordRequestForm, Depends()]):
    f = BAZA.get(forma.username)
    if f is None or not xesher.verify(forma.password, f["parol_xesh"]):
        raise HTTPException(status_code=401, detail="Login yoki parol noto'g'ri", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": token_yarat(f["login"]), "token_type": "bearer"}


def joriy_foydalanuvchi(token: Annotated[str, Depends(oauth2_sxema)]) -> dict:
    try:
        yuk = jwt.decode(token, MAXFIY_KALIT, algorithms=[ALGORITM], options={"require": ["exp", "sub"]})
    except jwt.InvalidTokenError:
        raise XATO_401
    f = BAZA.get(yuk["sub"])
    if f is None:
        raise XATO_401
    return f


@app.get("/men")
def men(f: Annotated[dict, Depends(joriy_foydalanuvchi)]):
    return {"login": f["login"], "ism": f["ism"]}


mijoz = TestClient(app)
javob = mijoz.post("/token", data={"username": "aziz", "password": "maxfiy123"}).json()
print("token turi:", javob["token_type"], "| qismlar:", len(javob["access_token"].split(".")))

sarlavha = {"Authorization": f"Bearer {javob['access_token']}"}
print(mijoz.get("/men", headers=sarlavha).json())

soxta = javob["access_token"][:-3] + "abc"
r = mijoz.get("/men", headers={"Authorization": f"Bearer {soxta}"})
print(r.status_code, r.json())''',
                "out": '''token turi: bearer | qismlar: 3
{'login': 'aziz', 'ism': 'Aziz Karimov'}
401 {'detail': "Token yaroqsiz yoki muddati o'tgan"}''',
                "lines": [(10, "Haqiqiy loyihada bu qiymat kodda emas, `.env` va `pydantic-settings` orqali olinadi (39.3-dars oxiridagi jadval)."),
                          (27, "Token yuki: kim (`sub`) va qachongacha (`exp`). Vaqt doim UTC'da — serverlar turli vaqt mintaqalarida bo'lishi mumkin."),
                          (34, "Parol tekshiruvi 38-mavzudagidek; xato login va xato parolga bitta javob."),
                          (41, "`options={\"require\": [...]}` — `exp` yoki `sub` bo'lmagan tokenni ham rad etadi. Muddatsiz token abadiy amal qilardi."),
                          (42, "Har qanday JWT xatosi (imzo, muddat, format) — bitta 401 javobi. Tafsilotni mijozga aytmaymiz."),
                          (44, "Imzo to'g'ri, lekin foydalanuvchi bazadan o'chirilgan bo'lishi mumkin — shuning uchun bazani baribir tekshiramiz."),
                          (62, "Tokenning oxirgi uch belgisini (imzo qismi) o'zgartiramiz — server buni darhol sezadi.")],
            }),
            ("tip", "`/docs` sahifasida **Authorize** tugmasini bosib, `aziz` / `maxfiy123` kiritsangiz, brauzer `/token` dan JWT olib, keyingi so'rovlarga o'zi qo'shadi."),
            ("summary", [
                "`/token` — parol tekshiruvi, keyin `jwt.encode({\"sub\", \"exp\"})`.",
                "`joriy_foydalanuvchi` — `jwt.decode` + `require` + bazadan foydalanuvchini topish.",
                "Har qanday token xatosi — bitta 401 + `WWW-Authenticate: Bearer`.",
                "Endpoint'lar token turiga bog'liq emas — faqat bog'liqlik o'zgardi.",
            ]),
        ],
        "exercises": [
            ("Token muddatini qo'shish uchun yukka qaysi kalit yoziladi?", ["exp"]),
            ("`exp` va `sub` bo'lmagan tokenlarni rad etish uchun `jwt.decode` ga beriladigan argument? (`options={\"...\": [...]}`)", ["require"]),
        ],
        "quiz": [
            ("JWT ga o'tganda endpoint'lar o'zgaradimi?", ["Yo'q, faqat token yaratish va joriy_foydalanuvchi", "Ha, hammasi", "Faqat GET lar", "Faqat /token"], "Bog'liqlik ajratilgan."),
            ("Nega `exp` vaqti UTC'da?", ["Serverlar turli vaqt mintaqalarida bo'lishi mumkin", "JWT talabi emas", "Qisqaroq", "Tezroq"], "Bir xil vaqt."),
            ("Imzo to'g'ri, foydalanuvchi o'chirilgan?", ["401", "200", "403", "404"], "Bazani tekshiramiz."),
            ("Muddatsiz (`exp` siz) token xavfi?", ["Abadiy amal qiladi", "Ishlamaydi", "Sekin", "Xavf yo'q"], "require exp."),
            ("Token xatosi turlariga turli xabar berish kerakmi?", ["Yo'q, bitta 401", "Ha, har biriga", "Faqat muddat uchun", "500"], "Tafsilot bermaslik."),
        ],
    },
    # ------------------------------------------------------------------ 39.3
    {
        "id": "39.3",
        "title": "JWT cheklovlari: bekor qilish va eskirgan ma'lumot, mavzu xulosasi",
        "body": [
            ("p", "JWT'ning afzalligi — server tokenni **bazaga murojaatsiz** tekshiradi: imzo va muddat yetarli. Lekin shu afzallikning teskari tomoni bor: "
                  "berilgan tokenni muddati tugamaguncha \"qaytarib olish\" qiyin. Foydalanuvchi \"chiqish\" tugmasini bossa ham, token o'g'irlangan bo'lsa ham, u `exp` gacha amal qiladi. Uchta amaliy yechim:"),
            ("list", [
                "**Qisqa muddat** (15–30 daqiqa) + uzoq muddatli **refresh token** — yangi kirish tokenini olish uchun. Refresh token bazada saqlanadi va uni bekor qilish mumkin.",
                "**Qora ro'yxat**: har tokenga noyob `jti` (JWT ID) beriladi; chiqishda u ro'yxatga yoziladi va tekshiruvda qaraladi.",
                "**Versiya raqami**: foydalanuvchida `token_versiya` maydoni; parol almashtirilganda u oshiriladi va eski versiyali tokenlar rad etiladi.",
            ]),
            ("p", "Qora ro'yxatning oddiy ko'rinishi (haqiqiy loyihada ro'yxat Redis yoki bazada, muddati o'tgan yozuvlar o'chirilib turiladi):"),
            ("code", {
                "code": '''import secrets
from datetime import datetime, timedelta, timezone

import jwt

KALIT = "bu-faqat-misol-uchun-kalit-32-baytdan-uzun"
QORA_ROYXAT: set[str] = set()


def token_yarat(login: str) -> str:
    yuk = {"sub": login, "jti": secrets.token_hex(8), "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
    return jwt.encode(yuk, KALIT, algorithm="HS256")


def tekshir(token: str) -> str | None:
    try:
        yuk = jwt.decode(token, KALIT, algorithms=["HS256"], options={"require": ["exp", "sub", "jti"]})
    except jwt.InvalidTokenError:
        return None
    if yuk["jti"] in QORA_ROYXAT:
        return None
    return yuk["sub"]


def chiqish(token: str) -> None:
    yuk = jwt.decode(token, KALIT, algorithms=["HS256"])
    QORA_ROYXAT.add(yuk["jti"])


t = token_yarat("aziz")
print("chiqishdan oldin:", tekshir(t))
chiqish(t)
print("chiqishdan keyin:", tekshir(t))
print("yangi kirish:", tekshir(token_yarat("aziz")))''',
                "out": '''chiqishdan oldin: aziz
chiqishdan keyin: None
yangi kirish: aziz''',
                "lines": [(11, "`jti` — har token uchun noyob identifikator. Ikki marta kirsangiz, ikki xil `jti` bo'ladi."),
                          (20, "Imzo va muddat to'g'ri bo'lsa ham, qora ro'yxatdagi token rad etiladi."),
                          (26, "Chiqish — tokenning `jti` sini ro'yxatga yozish. Faqat shu token bekor bo'ladi, boshqa qurilmalardagi kirishlar saqlanadi."),
                          (34, "Yangi kirishda yangi `jti` — u qora ro'yxatda yo'q, token ishlaydi.")],
            }),
            ("p", "Ikkinchi cheklov — **eskirgan ma'lumot**. Tokenga `rol: admin` yozsangiz va keyin foydalanuvchini adminlikdan olsangiz, eski token hali ham \"admin\" deydi. "
                  "Shuning uchun ruxsatlarni tokendan emas, bazadan (yoki qisqa muddatli tokendan) oling — 39.2-darsda `joriy_foydalanuvchi` bazani shu sababli ham tekshiradi."),
            ("h", "Mavzu xulosasi (36–39-mavzular)"),
            ("table", [
                ["Qism", "Vosita", "Muhim qoida"],
                ["Login", "`OAuth2PasswordRequestForm`", "Forma, `username`/`password`"],
                ["Parol", "`pwdlib` (Argon2)", "Faqat xesh saqlanadi"],
                ["Token yaratish", "`jwt.encode({\"sub\", \"exp\"})`", "Qisqa muddat, UTC"],
                ["Token olish", "`OAuth2PasswordBearer`", "`Authorization: Bearer ...`"],
                ["Token tekshirish", "`jwt.decode(..., algorithms=[...], options={\"require\": [...]})`", "Har xato — 401"],
                ["Kalit", "`pydantic-settings`, muhit o'zgaruvchisi", "≥ 32 bayt, kodda emas"],
                ["Bekor qilish", "refresh token, `jti` qora ro'yxati", "JWT o'zi bekor bo'lmaydi"],
            ]),
            ("summary", [
                "JWT muddati tugaguncha amal qiladi — bekor qilish uchun qisqa muddat, refresh token yoki `jti` qora ro'yxati.",
                "Tokendagi ma'lumot eskirishi mumkin — ruxsatlarni bazadan tekshiring.",
                "Keyingi mavzu: middleware — har bir so'rov uchun umumiy ishlov.",
            ]),
        ],
        "exercises": [
            ("Har bir JWT uchun noyob identifikator kaliti?", ["jti"]),
            ("Qisqa muddatli kirish tokenini yangilash uchun ishlatiladigan uzoq muddatli token qanday ataladi? (inglizcha, ikki so'z)", ["refresh token", "refresh"]),
        ],
        "quiz": [
            ("JWT'ni muddatidan oldin bekor qilish?", ["Faqat qo'shimcha mexanizm bilan (qora ro'yxat, versiya)", "jwt.revoke()", "Imkonsiz va keraksiz", "Kalitni o'chirish bilan har doim"], "O'zi bekor bo'lmaydi."),
            ("Tokendagi `rol` eskirishi mumkinmi?", ["Ha — rol o'zgarsa ham token eski rolni saqlaydi", "Yo'q", "Faqat exp bilan", "Faqat HS256 da"], "Bazadan tekshiring."),
            ("Kirish tokeni muddati odatda?", ["15–30 daqiqa", "1 yil", "Muddatsiz", "1 soniya"], "Qisqa."),
            ("`jti` qora ro'yxati chiqishda nimani bekor qiladi?", ["Faqat o'sha tokenni", "Barcha tokenlarni", "Parolni", "Hisobni"], "Noyob ID."),
            ("JWT'ning asosiy afzalligi?", ["Bazaga murojaatsiz tekshiriladi", "Shifrlangan", "Bekor qilish oson", "Qisqa"], "Imzo yetarli."),
        ],
    },
]

HOMEWORK = [
    "1) 39.2-darsdagi tizimga `pydantic-settings` qo'shing: `MAXFIY_KALIT` va `MUDDAT_DAQIQA` `.env` faylidan o'qilsin, kalit 32 belgidan qisqa bo'lsa ilova ishga tushmasin.",
    "2) Foydalanuvchiga `token_versiya: int` qo'shing, tokenga `ver` kalitini yozing va `POST /parol-almashtirish` versiyani oshirib, barcha eski tokenlarni bekor qilsin.",
]

EXTRA = [
    ("JWT qismlari?", ["sarlavha.yuk.imzo", "login.parol.vaqt", "kalit.qiymat", "id.imzo"], "3 qism."),
    ("JWT yuki?", ["Base64 — o'qiladi", "Shifrlangan", "Xeshlangan", "Siqilgan"], "Imzolangan, ochiq."),
    ("Muddat kaliti?", ["exp", "ttl", "time", "end"], "Expiration."),
    ("Kalit qayerda?", ["Muhit o'zgaruvchisida", "Kodda", "Tokenda", "README'da"], "Maxfiy."),
    ("Chiqishda tokenni bekor qilish?", ["jti qora ro'yxati", "Token o'zi o'chadi", "Imkonsiz", "Cookie o'chirish yetarli"], "Qo'shimcha mexanizm."),
]
