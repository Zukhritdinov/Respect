"""104-mavzu: Eski 403 xatti-harakati (FastAPI hujjati: Use Old 403 Authentication Error Status Codes).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Use Old 403 Authentication Error Status Codes), RFC 9110 (401/403).
Barcha misollar TestClient bilan; versiya tarixi hujjatdan.
"""

STYLE = 2

TOPIC = {
    "id": 104,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Token yo'q bo'lsa: 401 yoki 403",
    "emoji": "🚦",
    "description": "FastAPI xavfsizlik vositalari token yo'q bo'lsa nima qaytaradi, eski mijozlar uchun 403 ga qaytarish (make_not_authenticated_error) va 401 bilan 403 ni to'g'ri ishlatish.",
}

LESSONS = [
    {
        "id": "104.1",
        "title": "make_not_authenticated_error",
        "body": [
            ("life", "Eshikdagi qorovul: \"Siz kimsiz?\" — **401**, kimligingiz noma'lum. \"Sizni taniyman, lekin bu xonaga kirolmaysiz\" — **403**, ruxsat yo'q."),
            ("p", "Eski FastAPI versiyalarida ba'zi xavfsizlik vositalari token **yo'q** bo'lganda ham 403 qaytarardi. 0.122 dan boshlab hammasi 401 va `WWW-Authenticate` header'ini qaytaradi. To'rt vositani tekshiramiz:"),
            ("code", {
                "code": '''from fastapi import Depends, FastAPI
from fastapi.security import APIKeyHeader, HTTPBasic, HTTPBearer, OAuth2PasswordBearer
from fastapi.testclient import TestClient

vositalar = [OAuth2PasswordBearer(tokenUrl="token"), HTTPBearer(), HTTPBasic(), APIKeyHeader(name="X-Kalit")]
for v in vositalar:
    app = FastAPI()

    @app.get("/men")
    def men(k=Depends(v)):
        return "ok"

    r = TestClient(app).get("/men")
    print(f"{type(v).__name__:<21} {r.status_code} {r.headers['www-authenticate']}")''',
                "out": '''OAuth2PasswordBearer  401 Bearer
HTTPBearer            401 Bearer
HTTPBasic             401 Basic
APIKeyHeader          401 APIKey''',
                "lines": [(5, "Token (36), Bearer, login-parol (64) va API kalit header'i."),
                          (14, "Hammasi 401 va mijozga qanday kirish kerakligini aytuvchi header bilan.")],
            }),
            ("h3", "Eski mijoz 403 kutsa"),
            ("p", "Yangilanmagan mobil ilova aynan 403 ga qarab login oynasini ochadigan bo'lishi mumkin. Bunday holda vositadan meros olib, bitta metodni almashtirasiz:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.testclient import TestClient


class Bearer403(HTTPBearer):
    def make_not_authenticated_error(self) -> HTTPException:
        return HTTPException(status_code=403, detail="Not authenticated")


app = FastAPI()
Kirish = Annotated[HTTPAuthorizationCredentials, Depends(Bearer403())]


@app.get("/men")
def men(k: Kirish):
    return {"sxema": k.scheme, "token": k.credentials}


mijoz = TestClient(app)
for sarlavha in [None, "Basic YTpi", "Bearer", "Bearer abc123"]:
    r = mijoz.get("/men", headers={"Authorization": sarlavha} if sarlavha else {})
    print(f"{str(sarlavha):<14} -> {r.status_code} {r.json()}")''',
                "out": '''None           -> 403 {'detail': 'Not authenticated'}
Basic YTpi     -> 403 {'detail': 'Not authenticated'}
Bearer         -> 403 {'detail': 'Not authenticated'}
Bearer abc123  -> 200 {'sxema': 'Bearer', 'token': 'abc123'}''',
                "lines": [(9, "Metod istisnoni **qaytaradi** (`return`), ko'tarmaydi (`raise` emas) — ko'tarishni FastAPI bajaradi."),
                          (23, "`Bearer` so'zi bor, token yo'q — `HTTPBearer` uni rad etadi. (Solishtiring: `OAuth2PasswordBearer` bo'sh tokenni o'tkazib yuboradi — 36.1 simulyatori.)")],
            }),
            ("table", [
                ["Holat", "Status", "Kim qaytaradi"],
                ["Token yo'q yoki yaroqsiz", "401 + `WWW-Authenticate`", "Xavfsizlik vositasi yoki `joriy_foydalanuvchi` (37)"],
                ["Token to'g'ri, ruxsat yo'q", "403", "Rol/scope tekshiruvi (63)"],
                ["Resurs borligini ham yashirish kerak", "404", "Egalik tekshiruvi"],
                ["Eski mijoz uchun", "403 (vaqtincha)", "`make_not_authenticated_error`"],
            ]),
            ("tip", "Yangi loyihada 401 ni qoldiring. 403 ga qaytarish — vaqtinchalik yechim: mijozlar yangilangach, klassni olib tashlang va buni kodda izoh bilan yozib qo'ying."),
            ("summary", [
                "Hozirgi FastAPI: token yo'q — 401 + `WWW-Authenticate`.",
                "Eski xatti-harakat: meros + `make_not_authenticated_error` (istisno `return` qilinadi).",
                "401 — kimligi noma'lum, 403 — ruxsat yo'q.",
                "Keyingi qism: amaliy loyihalar.",
            ]),
        ],
        "exercises": [
            ("Xavfsizlik klassida almashtiriladigan metod nomi?", ["make_not_authenticated_error"]),
            ("Token umuman yo'q bo'lsa hozirgi FastAPI qaysi status qaytaradi?", ["401"]),
        ],
        "quiz": [
            ("`make_not_authenticated_error` istisnoni?", ["return qiladi", "raise qiladi", "print qiladi", "yutadi"], "FastAPI ko'taradi."),
            ("401 bilan keladigan header?", ["WWW-Authenticate", "Location", "Retry-After", "Allow"], "Qanday kirish."),
            ("Token to'g'ri, lekin rol yetmaydi?", ["403", "401", "404", "422"], "Ruxsat."),
            ("403 ga qaytarish qachon?", ["Eski mijozlar uchun vaqtincha", "Har doim", "Yangi loyihada", "Hech qachon mumkin emas"], "Moslik."),
            ("Boshqaning maxfiy resursi borligini yashirish?", ["404", "403", "401", "200"], "Mavjudligini ham bildirmaymiz."),
        ],
    },
]

HOMEWORK = [
    "1) `APIKeyHeader` uchun ham 403 qaytaradigan avlod yozing va testlang.",
    "2) Loyihangizdagi barcha 401/403/404 holatlarini jadvalga yozing: har biri to'g'ri tanlanganmi?",
]

EXTRA = [
    ("Token yo'q?", ["401", "403", "404", "400"], "Noma'lum."),
    ("Ruxsat yo'q?", ["403", "401", "422", "500"], "Forbidden."),
    ("Metod?", ["make_not_authenticated_error", "on_error", "reject", "unauthorized"], "Meros."),
    ("Yangi loyihada?", ["401", "403", "200", "302"], "Standart."),
    ("HTTPBearer va `Bearer` (tokensiz)?", ["Rad etadi", "O'tkazadi", "500", "None"], "credentials kerak."),
]
