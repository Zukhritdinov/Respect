"""38-mavzu: Login va parol bilan token olish (FastAPI hujjati: Simple OAuth2 with Password and Bearer).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Simple OAuth2 with Password and Bearer, OAuth2 with Password (and hashing)),
pwdlib hujjati (PasswordHash.recommended — Argon2). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 38,
    "group": "6-qism: Xavfsizlik",
    "title": "Login va parol bilan token olish",
    "emoji": "🗝️",
    "description": "OAuth2PasswordRequestForm bilan /token endpoint'i, parolni xesh ko'rinishida saqlash va tekshirish (pwdlib, Argon2), xato login va xato parolga bir xil javob, faol bo'lmagan foydalanuvchi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 38.1
    {
        "id": "38.1",
        "title": "/token endpoint'i va OAuth2PasswordRequestForm",
        "body": [
            ("p", "36-mavzuda `tokenUrl=\"token\"` deb yozdik, lekin endpoint'ning o'zi yo'q edi. OAuth2 standarti bu endpoint qanday bo'lishini aniq belgilaydi: "
                  "login va parol **forma** sifatida (JSON emas!) `username` va `password` nomli maydonlarda keladi, javobda esa `access_token` va `token_type` bo'ladi. "
                  "FastAPI'da formani o'qish uchun tayyor klass bor — `OAuth2PasswordRequestForm`:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm

app = FastAPI()


@app.post("/token")
def token(forma: Annotated[OAuth2PasswordRequestForm, Depends()]):
    print("login:", forma.username, "| scope'lar:", forma.scopes)
    return {"access_token": "hali-soxta-" + forma.username, "token_type": "bearer"}''',
                "http": [("POST", "/token", {"data": {"username": "aziz", "password": "maxfiy123", "scope": "kurslar:oqish profil"}}),
                         ("POST", "/token", {"json": {"username": "aziz", "password": "maxfiy123"}})],
                "out": '''login: aziz | scope'lar: ['kurslar:oqish', 'profil']
→ POST /token
  forma: username=aziz, password=maxfiy123, scope=kurslar:oqish profil
← 200
{"access_token": "hali-soxta-aziz", "token_type": "bearer"}

→ POST /token
  body: {"username": "aziz", "password": "maxfiy123"}
← 422
{"detail": [{"type": "missing", "loc": ["body", "username"], "msg": "Field required", "input": null}, {"type": "missing", "loc": ["body", "password"], "msg": "Field required", "input": null}]}''',
                "lines": [(10, "`OAuth2PasswordRequestForm` — klass bog'liqlik (31-mavzu), shuning uchun `Depends()` qisqartmasi. U `username`, `password`, `scope` forma maydonlarini o'qiydi."),
                          (11, "`scope` maydoni bo'shliq bilan ajratilgan matn sifatida keladi; `forma.scopes` uni tayyor ro'yxatga aylantiradi."),
                          (12, "Javob shakli standart: `access_token` va `token_type` (\"bearer\"). `/docs` dagi Authorize oynasi aynan shu kalitlarni kutadi.")],
            }),
            ("p", "JSON bilan yuborilgan so'rov 422 oldi: `username` va `password` forma maydonlari sifatida topilmadi. Bu standart talabi, va `/docs` dagi Authorize oynasi ham formani yuboradi. "
                  "Forma bilan ishlash uchun `python-multipart` paketi kerak (22-mavzu)."),
            ("table", [
                ["Forma maydoni", "Majburiy", "Obyektda"],
                ["`username`", "Ha", "`forma.username`"],
                ["`password`", "Ha", "`forma.password`"],
                ["`scope`", "Yo'q", "`forma.scopes` (ro'yxat)"],
                ["`grant_type`", "Yo'q (`OAuth2PasswordRequestFormStrict` da majburiy)", "`forma.grant_type`"],
            ]),
            ("tip", "Maydon nomi aynan `username` bo'lishi shart — standart shunday. Foydalanuvchilar email bilan kirsa ham, email shu `username` maydonida yuboriladi."),
            ("summary", [
                "`/token` login/parolni **forma** sifatida qabul qiladi: `username`, `password`, ixtiyoriy `scope`.",
                "`Annotated[OAuth2PasswordRequestForm, Depends()]` — tayyor forma bog'liqligi.",
                "Javob: `{\"access_token\": ..., \"token_type\": \"bearer\"}`.",
            ]),
        ],
        "exercises": [
            ("Login va parol forma maydonlarini o'qiydigan FastAPI klassi?", ["OAuth2PasswordRequestForm"]),
            ("`/token` javobidagi tokenning kalit nomi?", ["access_token"]),
            ("`token_type` qiymati qanday bo'ladi?", ["bearer", "\"bearer\"", "Bearer"]),
        ],
        "quiz": [
            ("`/token` ga login/parol qanday formatda keladi?", ["Forma (form data)", "JSON", "Query", "Header"], "OAuth2 standarti."),
            ("Login maydonining nomi?", ["username", "login", "email", "user"], "Email bo'lsa ham."),
            ("`forma.scopes` turi?", ["Ro'yxat", "Matn", "Lug'at", "To'plam"], "Bo'shliq bo'yicha bo'lingan."),
            ("Nega `Depends()` bo'sh?", ["OAuth2PasswordRequestForm klass, tur shu", "Xato", "Majburiy", "Tezlik uchun"], "31-mavzu qisqartmasi."),
            ("JSON bilan `/token` ga yuborilsa?", ["422", "200", "401", "415"], "Forma kutiladi."),
        ],
    },
    # ------------------------------------------------------------------ 38.2
    {
        "id": "38.2",
        "title": "Parolni xeshlash va tekshirish",
        "body": [
            ("p", "Parolni bazada ochiq holda saqlash — eng og'ir xatolardan biri: baza sizib chiqsa, barcha parollar oshkor bo'ladi (odamlar bir parolni ko'p joyda ishlatadi). "
                  "To'g'ri yo'l — parolning **xeshini** saqlash. Xesh bir tomonlama: paroldan xesh olish oson, xeshdan parolni tiklash amalda imkonsiz. "
                  "20-mavzudagi oddiy SHA-256 parollar uchun **yaramaydi** — u juda tez, hujumchi soniyasiga milliardlab parolni sinab ko'ra oladi. Parollar uchun ataylab sekin algoritmlar bor, eng tavsiya etilgani — **Argon2**:"),
            ("code", {
                "code": '''from pwdlib import PasswordHash

xesher = PasswordHash.recommended()

xesh1 = xesher.hash("maxfiy123")
xesh2 = xesher.hash("maxfiy123")

print(xesh1.split("$")[1:4])
print(xesh1 == xesh2)
print(xesher.verify("maxfiy123", xesh1))
print(xesher.verify("maxfiy124", xesh1))''',
                "out": '''['argon2id', 'v=19', 'm=65536,t=3,p=4']
False
True
False''',
                "lines": [(3, "`PasswordHash.recommended()` — `pwdlib` kutubxonasining tavsiya etilgan sozlamasi: Argon2 algoritmi. Paket: `pip install \"pwdlib[argon2]\"`."),
                          (8, "Xesh boshida algoritm nomi va sozlamalari yozilgan: `argon2id`, versiya, xotira/vaqt sarfi. Shuning uchun keyin sozlamani o'zgartirish mumkin."),
                          (9, "Bir xil parolning ikki xeshi **har xil**: har safar tasodifiy \"tuz\" (salt) qo'shiladi. Ikki foydalanuvchining paroli bir xil bo'lsa ham, bazada buni bilib bo'lmaydi."),
                          (10, "Tekshirish: xesh qayta hisoblanmaydi va solishtirilmaydi — `verify` xeshdagi tuz va sozlamalar bilan o'zi tekshiradi.")],
            }),
            ("p", "Endi `/token` ni to'liq yozamiz. Ikki muhim qoida bor. Birinchisi: noto'g'ri login va noto'g'ri parolga **bir xil** javob — aks holda hujumchi qaysi loginlar mavjudligini aniqlab oladi. "
                  "Ikkinchisi: foydalanuvchi topilmasa ham parol tekshiruvini bajarish — aks holda javob vaqtidan (mavjud loginda Argon2 sekin ishlaydi) yana loginlar ma'lum bo'lib qoladi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pwdlib import PasswordHash

app = FastAPI()
xesher = PasswordHash.recommended()
SOXTA_XESH = xesher.hash("vaqtni-tenglash-uchun")

BAZA = {
    "aziz": {"login": "aziz", "parol_xesh": xesher.hash("maxfiy123"), "faol": True},
    "olim": {"login": "olim", "parol_xesh": xesher.hash("olim2026!"), "faol": False},
}


def tasdiqlash(login: str, parol: str) -> dict | None:
    f = BAZA.get(login)
    if f is None:
        xesher.verify(parol, SOXTA_XESH)
        return None
    if not xesher.verify(parol, f["parol_xesh"]):
        return None
    return f


@app.post("/token")
def token(forma: Annotated[OAuth2PasswordRequestForm, Depends()]):
    f = tasdiqlash(forma.username, forma.password)
    if f is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login yoki parol noto'g'ri",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not f["faol"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Hisob faol emas")
    return {"access_token": "hali-soxta-" + f["login"], "token_type": "bearer"}''',
                "http": [("POST", "/token", {"data": {"username": "aziz", "password": "maxfiy123"}}),
                         ("POST", "/token", {"data": {"username": "aziz", "password": "noto'g'ri"}}),
                         ("POST", "/token", {"data": {"username": "yoq_odam", "password": "maxfiy123"}}),
                         ("POST", "/token", {"data": {"username": "olim", "password": "olim2026!"}})],
                "out": '''→ POST /token
  forma: username=aziz, password=maxfiy123
← 200
{"access_token": "hali-soxta-aziz", "token_type": "bearer"}

→ POST /token
  forma: username=aziz, password=noto'g'ri
← 401
{"detail": "Login yoki parol noto'g'ri"}

→ POST /token
  forma: username=yoq_odam, password=maxfiy123
← 401
{"detail": "Login yoki parol noto'g'ri"}

→ POST /token
  forma: username=olim, password=olim2026!
← 400
{"detail": "Hisob faol emas"}''',
                "lines": [(9, "Soxta xesh — mavjud bo'lmagan login uchun ham bir xil sekin tekshiruv bajarish uchun."),
                          (12, "Bazada parol emas, faqat uning xeshi saqlanadi. Misolda xesh ishga tushganda hisoblanadi; haqiqiy loyihada u ro'yxatdan o'tishda bir marta yoziladi."),
                          (20, "Foydalanuvchi yo'q — baribir `verify` ni chaqiramiz: javob vaqti mavjud login bilan bir xil bo'ladi."),
                          (29, "Login xato ham, parol xato ham — bitta `None`, bitta xabar. Hujumchi qaysi biri xato ekanini bilmaydi."),
                          (36, "Faol bo'lmagan (bloklangan) hisob — parol to'g'ri bo'lsa ham token berilmaydi."),
                          (38, "Token hozircha **soxta** — uni har kim yasay oladi. 39-mavzuda uni imzolangan JWT bilan almashtiramiz.")],
            }),
            ("warn", "Bu darsdagi `\"hali-soxta-\" + login` tokeni xavfsiz **emas**: `hali-soxta-aziz` ni bilgan har kim Aziz nomidan kira oladi. U faqat oqimni tushuntirish uchun. "
                     "Haqiqiy loyihada token tasodifiy (`secrets.token_urlsafe`) yoki imzolangan (JWT, 39-mavzu) bo'lishi shart."),
            ("h", "Mavzu xulosasi (36–38-mavzular)"),
            ("table", [
                ["Bosqich", "Vosita"],
                ["Login/parolni qabul qilish", "`Annotated[OAuth2PasswordRequestForm, Depends()]`"],
                ["Parolni saqlash", "`PasswordHash.recommended().hash(parol)` (Argon2)"],
                ["Parolni tekshirish", "`xesher.verify(parol, xesh)`"],
                ["Tokenni header'dan olish", "`OAuth2PasswordBearer(tokenUrl=\"token\")`"],
                ["Token → foydalanuvchi", "`joriy_foydalanuvchi` bog'liqligi + taxallus"],
                ["Xato javoblar", "401 + `WWW-Authenticate: Bearer`; faol emas — 400"],
            ]),
            ("summary", [
                "Parolning faqat xeshi saqlanadi; parollar uchun sekin algoritm — Argon2 (`pwdlib`).",
                "Bir xil parolning xeshlari har xil (tuz); tekshirish — `verify`.",
                "Xato login va xato parolga bir xil javob va bir xil vaqt.",
                "Keyingi mavzu: imzolangan token — JWT.",
            ]),
        ],
        "exercises": [
            ("Parollarni xeshlash uchun tavsiya etilgan algoritm?", ["Argon2", "argon2", "argon2id"]),
            ("Parolni xesh bilan solishtiradigan `PasswordHash` metodi?", ["verify"]),
            ("Bir xil parolning xeshlari har xil chiqishiga sabab bo'lgan tasodifiy qo'shimcha nima deyiladi? (inglizcha)", ["salt", "tuz"]),
        ],
        "quiz": [
            ("Parol bazada qanday saqlanadi?", ["Xesh ko'rinishida", "Ochiq matn", "Base64", "Shifrlangan, kalit yonida"], "Bir tomonlama."),
            ("Nega SHA-256 parollar uchun yaramaydi?", ["Juda tez — tez sinab ko'rish mumkin", "Xavfli emas", "Sekin", "Uzun"], "Parollar uchun sekin algoritm kerak."),
            ("Xato login va xato parolga javob?", ["Bir xil xabar", "Turli xabar", "Login xato — 404", "Parol xato — 403"], "Loginlarni oshkor qilmaslik."),
            ("Mavjud bo'lmagan loginda ham `verify` chaqirilishi nega kerak?", ["Javob vaqtidan login mavjudligi bilinmasligi uchun", "Majburiy", "Tezlik", "Xato"], "Vaqt hujumi."),
            ("Faol bo'lmagan hisobga token?", ["Berilmaydi", "Beriladi", "Cheklangan token", "Parolsiz beriladi"], "Bloklangan."),
            ("`xesher.hash(\"a\") == xesher.hash(\"a\")`?", ["False", "True", "Xato", "None"], "Tuz har xil."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /royxat` yozing: login va parolni qabul qilsin, parol kamida 8 belgi bo'lsin, bazaga faqat xeshni saqlasin. Keyin `/token` bilan kirib ko'ring.",
    "2) Soxta tokenni `secrets.token_urlsafe(32)` bilan yaratiladigan tasodifiy tokenga almashtiring: `/token` uni `TOKENLAR` lug'atiga yozsin, 37-mavzudagi `joriy_foydalanuvchi` esa o'sha lug'atdan o'qisin.",
]

EXTRA = [
    ("Login forma klassi?", ["OAuth2PasswordRequestForm", "OAuth2PasswordBearer", "Form", "LoginForm"], "Forma."),
    ("Parol xeshlash algoritmi?", ["Argon2", "MD5", "SHA-1", "Base64"], "Sekin va xavfsiz."),
    ("Tekshirish metodi?", ["verify", "check", "compare", "=="], "pwdlib."),
    ("Faol emas hisob?", ["400", "200", "404", "500"], "Token berilmaydi."),
    ("Xato login javobi?", ["401, umumiy xabar", "404 Topilmadi", "403", "200"], "Oshkor qilmaslik."),
]
