"""63-mavzu: OAuth2 scope'lari — tokendagi ruxsatlar (FastAPI hujjati: OAuth2 scopes).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — OAuth2 scopes), OAuth2 (RFC 6749, 6750) scope tushunchasi.
Barcha misollar TestClient bilan (PyJWT, 39-mavzudagi tizim asosida).
"""

STYLE = 2

TOPIC = {
    "id": 63,
    "group": "11-qism: Ilg'or qo'llanma — bog'liqliklar va xavfsizlik",
    "title": "OAuth2 scope'lari (ruxsatlar)",
    "emoji": "🎚️",
    "description": "Tokenga ruxsatlar ro'yxatini yozish: OAuth2PasswordBearer(scopes=...), Security() va SecurityScopes, yetishmayotgan ruxsatga 401 va WWW-Authenticate scope, foydalanuvchiga faqat ruxsat etilgan scope'larni berish.",
}

_TIZIM = '''from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Security, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes

KALIT = "misol-kaliti-haqiqiy-loyihada-muhit-ozgaruvchisidan-olinadi"
oauth2 = OAuth2PasswordBearer(
    tokenUrl="token",
    scopes={"kitob:oqish": "Kitoblarni ko'rish", "kitob:yozish": "Kitob qo'shish va o'zgartirish"},
)
app = FastAPI()
RUXSATLAR = {"aziz": {"kitob:oqish"}, "malika": {"kitob:oqish", "kitob:yozish"}}


@app.post("/token")
def token(forma: Annotated[OAuth2PasswordRequestForm, Depends()]):
    if forma.username not in RUXSATLAR or forma.password != "maxfiy123":
        raise HTTPException(status_code=401, detail="Login yoki parol noto'g'ri")
    berilgan = [s for s in forma.scopes if s in RUXSATLAR[forma.username]]
    yuk = {"sub": forma.username, "scope": " ".join(berilgan), "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
    return {"access_token": jwt.encode(yuk, KALIT, algorithm="HS256"), "token_type": "bearer"}


def joriy_foydalanuvchi(kerakli: SecurityScopes, token: Annotated[str, Depends(oauth2)]) -> str:
    sarlavha = f'Bearer scope="{kerakli.scope_str}"' if kerakli.scopes else "Bearer"
    try:
        yuk = jwt.decode(token, KALIT, algorithms=["HS256"], options={"require": ["exp", "sub"]})
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token yaroqsiz", headers={"WWW-Authenticate": sarlavha})
    tokendagi = set(yuk.get("scope", "").split())
    for s in kerakli.scopes:
        if s not in tokendagi:
            raise HTTPException(status_code=401, detail=f"Ruxsat yetarli emas: {s}", headers={"WWW-Authenticate": sarlavha})
    return yuk["sub"]


@app.get("/kitoblar")
def kitoblar(login: Annotated[str, Security(joriy_foydalanuvchi, scopes=["kitob:oqish"])]):
    return {"kim": login, "kitoblar": ["Sarob", "Ufq"]}


@app.post("/kitoblar")
def kitob_qosh(login: Annotated[str, Security(joriy_foydalanuvchi, scopes=["kitob:yozish"])]):
    return {"kim": login, "qoshildi": True}
'''

LESSONS = [
    # ------------------------------------------------------------------ 63.1
    {
        "id": "63.1",
        "title": "scopes, Security va SecurityScopes",
        "body": [
            ("p", "39-mavzudagi JWT faqat \"kim\" ekanini aytadi. Ko'pincha \"nima qila oladi\" ham kerak: bitta foydalanuvchi faqat o'qiy oladi, boshqasi yoza ham oladi; "
                  "tashqi ilovaga esa faqat bir qism ruxsat beriladi (\"bu ilova kitoblaringizni ko'radi, lekin o'zgartirmaydi\"). OAuth2'da bu **scope** deyiladi — tokendagi ruxsatlar ro'yxati, "
                  "odatda `resurs:amal` ko'rinishida. FastAPI'da uchta qism ishlaydi:"),
            ("list", [
                "`OAuth2PasswordBearer(scopes={...})` — mavjud scope'lar va tavsifi (hujjatdagi Authorize oynasida belgilash uchun).",
                "`Security(bog'liqlik, scopes=[...])` — `Depends` ning o'zi, lekin endpoint qaysi scope'larni talab qilishini qo'shadi.",
                "`SecurityScopes` — bog'liqlik ichida shu so'rov uchun talab qilingan **barcha** scope'lar ro'yxati.",
            ]),
            ("p", "Quyidagi `ilova.py` — 39-mavzudagi tizim scope'lar bilan. Fayl misolda yaratiladi va ishlatiladi:"),
            ("code", {
                "files": {"ilova.py": _TIZIM},
                "code": '''from fastapi.testclient import TestClient

from ilova import app

mijoz = TestClient(app)


def token_ol(login: str, scope: str) -> dict:
    t = mijoz.post("/token", data={"username": login, "password": "maxfiy123", "scope": scope}).json()["access_token"]
    return {"Authorization": f"Bearer {t}"}


aziz = token_ol("aziz", "kitob:oqish kitob:yozish")
print("aziz GET:", mijoz.get("/kitoblar", headers=aziz).status_code)
r = mijoz.post("/kitoblar", headers=aziz)
print("aziz POST:", r.status_code, r.json(), r.headers["www-authenticate"])

malika = token_ol("malika", "kitob:oqish kitob:yozish")
print("malika POST:", mijoz.post("/kitoblar", headers=malika).json())

malika_faqat_oqish = token_ol("malika", "kitob:oqish")
print("malika (faqat oqish) POST:", mijoz.post("/kitoblar", headers=malika_faqat_oqish).status_code)''',
                "out": '''aziz GET: 200
aziz POST: 401 {'detail': 'Ruxsat yetarli emas: kitob:yozish'} Bearer scope="kitob:yozish"
malika POST: {'kim': 'malika', 'qoshildi': True}
malika (faqat oqish) POST: 401''',
                "lines": [(9, "OAuth2 standarti bo'yicha scope'lar `/token` ga `scope` forma maydonida, bo'shliq bilan ajratib yuboriladi."),
                          (13, "Aziz ikkala scope'ni so'radi, lekin `/token` faqat unga ruxsat etilganini (`kitob:oqish`) tokenga yozadi."),
                          (15, "`POST` uchun `kitob:yozish` kerak — tokenda yo'q, 401. `WWW-Authenticate` da qaysi scope kerakligi yoziladi."),
                          (18, "Malikada ikkala ruxsat bor va ikkalasini so'radi — yoza oladi."),
                          (21, "Malika o'zi faqat o'qishni so'radi — token cheklangan, `POST` rad etiladi. Tashqi ilovalarga \"minimal ruxsat\" shunday beriladi.")],
            }),
            ("p", "`ilova.py` ning asosiy qatorlari: `/token` da so'ralgan va foydalanuvchiga ruxsat etilgan scope'larning **kesishmasi** tokenga yoziladi (`berilgan = [...]`). "
                  "`joriy_foydalanuvchi` esa `kerakli: SecurityScopes` orqali endpoint talab qilgan scope'larni oladi va tokendagilar bilan solishtiradi. "
                  "Endpoint'lar faqat `Security(joriy_foydalanuvchi, scopes=[...])` yozadi — tekshiruv mantiqi bir joyda."),
            ("tip", "Misol FastAPI hujjatidagidek yetishmayotgan scope uchun 401 qaytaradi. Bearer token standarti (RFC 6750) bu holat uchun aniqroq javobni tavsiya qiladi: "
                    "**403** va `WWW-Authenticate: Bearer error=\"insufficient_scope\", scope=\"...\"` — chunki foydalanuvchi kimligi ma'lum, faqat ruxsati yetmaydi (21-mavzudagi 401/403 farqi)."),
            ("warn", "Tokendagi scope'larni **server** belgilaydi. Mijoz so'ragan scope'larni tekshirmasdan tokenga yozish — har kim o'ziga `admin` ruxsatini berishi degani."),
            ("summary", [
                "Scope — tokendagi ruxsat (`resurs:amal`).",
                "`Security(dep, scopes=[...])` — endpoint talab qiladigan scope'lar; `SecurityScopes` — bog'liqlik ichida ular ro'yxati.",
                "Tokenga faqat so'ralgan **va** ruxsat etilgan scope'lar yoziladi.",
                "Yetishmayotgan scope — 401 va `WWW-Authenticate: Bearer scope=\"...\"`.",
            ]),
        ],
        "exercises": [
            ("Endpoint talab qiladigan scope'larni ko'rsatish uchun `Depends` o'rniga nima ishlatiladi?", ["Security", "Security()"]),
            ("Bog'liqlik ichida talab qilingan scope'larni beradigan klass?", ["SecurityScopes"]),
            ("Scope'lar `/token` ga qaysi forma maydonida yuboriladi?", ["scope"]),
        ],
        "quiz": [
            ("Scope nima?", ["Tokendagi ruxsat", "Foydalanuvchi nomi", "Token muddati", "Parol xeshi"], "resurs:amal."),
            ("`Security` va `Depends` farqi?", ["Security scope'larni ham qo'shadi", "Farqi yo'q", "Security tezroq", "Depends xavfsizroq"], "Talab qilingan scope'lar."),
            ("Tokendagi scope'larni kim belgilaydi?", ["Server, ruxsatlarga qarab", "Mijoz", "Brauzer", "JWT kutubxonasi"], "Kesishma."),
            ("Scope yetishmasa (misoldagidek)?", ["401 va WWW-Authenticate scope", "200", "404", "500"], "Ruxsat yo'q."),
            ("Tashqi ilovaga minimal ruxsat?", ["Faqat kerakli scope'larni so'rash", "Admin token", "Parolni berish", "Scope'siz token"], "Cheklangan token."),
        ],
    },
    # ------------------------------------------------------------------ 63.2
    {
        "id": "63.2",
        "title": "Ichma-ich Security va mavzu xulosasi",
        "body": [
            ("p", "`SecurityScopes` ning foydali xususiyati — u zanjirdagi **barcha** talablarni yig'adi. Agar `faol_foydalanuvchi` bog'liqligi `joriy_foydalanuvchi` ga `Security(..., scopes=[\"profil\"])` bilan tayansa "
                  "va endpoint `Security(faol_foydalanuvchi, scopes=[\"kitob:yozish\"])` talab qilsa, `joriy_foydalanuvchi` ikkalasini ko'radi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Security
from fastapi.security import OAuth2PasswordBearer, SecurityScopes
from fastapi.testclient import TestClient

oauth2 = OAuth2PasswordBearer(tokenUrl="token", scopes={"profil": "Profil", "kitob:yozish": "Yozish"})
app = FastAPI()


def joriy(kerakli: SecurityScopes, token: Annotated[str, Security(oauth2)]) -> list[str]:
    return kerakli.scopes


def faol(scopes: Annotated[list[str], Security(joriy, scopes=["profil"])]) -> list[str]:
    return scopes


@app.post("/kitoblar")
def qosh(scopes: Annotated[list[str], Security(faol, scopes=["kitob:yozish"])]):
    return {"tekshiriladi": scopes}


mijoz = TestClient(app)
print(mijoz.post("/kitoblar", headers={"Authorization": "Bearer t"}).json())
print(mijoz.get("/openapi.json").json()["paths"]["/kitoblar"]["post"]["security"])''',
                "out": '''{'tekshiriladi': ['kitob:yozish', 'profil']}
[{'OAuth2PasswordBearer': ['kitob:yozish', 'profil']}]''',
                "lines": [(11, "`joriy` — zanjirning eng ichki bo'g'ini; `SecurityScopes` unga yuqoridagi barcha talablarni beradi."),
                          (15, "`faol` o'z talabini (`profil`) qo'shadi."),
                          (20, "Endpoint o'z talabini (`kitob:yozish`) qo'shadi — natijada ikkalasi ham tekshiriladi."),
                          (26, "Hujjatda endpoint uchun kerakli scope'lar ro'yxati — Authorize oynasi shunga qarab belgilaydi.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Qism", "Vazifasi"],
                ["`OAuth2PasswordBearer(scopes={...})`", "Mavjud scope'lar va tavsifi (hujjat)"],
                ["`/token` da `forma.scopes`", "So'ralgan scope'lar; ruxsat etilganlar bilan kesishma tokenga"],
                ["`Security(dep, scopes=[...])`", "Endpoint yoki bog'liqlik talabi"],
                ["`SecurityScopes`", "Zanjirdagi barcha talablar (`.scopes`, `.scope_str`)"],
                ["Yetishmasa", "401 + `WWW-Authenticate: Bearer scope=\"...\"`"],
            ]),
            ("summary", [
                "`SecurityScopes` zanjirdagi barcha `Security(..., scopes=...)` talablarini yig'adi.",
                "Talablar hujjatga ham yoziladi.",
                "Keyingi mavzu: HTTP Basic autentifikatsiya.",
            ]),
        ],
        "exercises": [
            ("`SecurityScopes` dagi scope'larni bo'shliq bilan birlashtirilgan matn sifatida beradigan atribut?", ["scope_str"]),
            ("Zanjirdagi talablar yig'iladimi? (ha/yo'q)", ["ha", "Ha"]),
        ],
        "quiz": [
            ("Ichki bog'liqlikdagi SecurityScopes nimani ko'radi?", ["Zanjirdagi barcha talablarni", "Faqat o'zinikini", "Faqat endpoint'nikini", "Hech narsani"], "Yig'iladi."),
            ("`kerakli.scope_str`?", ["Bo'shliq bilan birlashtirilgan matn", "Ro'yxat", "Lug'at", "Token"], "WWW-Authenticate uchun."),
            ("Scope talablari hujjatda?", ["security bo'limida ko'rinadi", "Ko'rinmaydi", "Faqat description'da", "Xato"], "OpenAPI."),
            ("Mavjud scope'lar tavsifi qayerda?", ["OAuth2PasswordBearer(scopes=...)", "Security()", "SecurityScopes", "JWT"], "Hujjat uchun."),
            ("`Security` endpoint'dan tashqari qayerda ishlaydi?", ["Bog'liqliklar ichida ham", "Faqat endpoint'da", "Faqat middleware'da", "Hech qayerda"], "Zanjir."),
        ],
    },
]

HOMEWORK = [
    "1) `kitob:ochirish` scope'ini qo'shing va `DELETE /kitoblar/{id}` uni talab qilsin; faqat `admin` foydalanuvchiga ruxsat bering.",
    "2) `/docs` dagi Authorize oynasida scope'larni belgilab token oling va har bir endpoint'ni sinab ko'ring.",
]

EXTRA = [
    ("Scope ko'rinishi (odatda)?", ["resurs:amal", "raqam", "URL", "email"], "kitob:oqish."),
    ("Scope talab qilish?", ["Security(dep, scopes=[...])", "Depends(scopes=...)", "@scope", "Header"], "Security."),
    ("Talablar ro'yxati bog'liqlikda?", ["SecurityScopes", "Request.scopes", "token.scopes", "Scopes()"], "Klass."),
    ("Tokenga yoziladigan scope'lar?", ["So'ralgan va ruxsat etilgan", "Barcha so'ralgan", "Hammasi", "Hech biri"], "Kesishma."),
    ("Scope yetishmasa header?", ["WWW-Authenticate", "Location", "Retry-After", "Allow"], "scope=\"...\"."),
]
