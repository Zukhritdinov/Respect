"""98-mavzu: Hujjatni sozlamadan boshqarish (FastAPI hujjati: Conditional OpenAPI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Conditional OpenAPI). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 98,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Hujjatni sozlamadan boshqarish",
    "emoji": "🚪",
    "description": "OPENAPI_URL muhit o'zgaruvchisi bilan hujjatni yoqish/o'chirish, nega bu himoya emas va yaxshiroq yo'l — hujjatni parol orqasiga qo'yish.",
}

LESSONS = [
    {
        "id": "98.1",
        "title": "Muhitga qarab va parol orqasida",
        "body": [
            ("life", "Do'kon vitrinasini yopib qo'yish: o'tkinchi ichkarini ko'rmaydi, lekin eshik **ochiq**. Hujjatni yashirish ham shunday — himoya emas, pardadan boshqa narsa emas."),
            ("p", "47-mavzuda `openapi_url=None` hujjatni butunlay o'chirishini ko'rdik. Buni kodga emas, **muhit o'zgaruvchisiga** bog'lasak, bitta kod ishlab chiqishda hujjat bilan, serverda hujjatsiz ishlaydi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic_settings import BaseSettings


class Sozlamalar(BaseSettings):
    openapi_url: str = "/openapi.json"


def ilova(**muhit) -> TestClient:
    app = FastAPI(openapi_url=Sozlamalar(**muhit).openapi_url)

    @app.get("/kurslar")
    def kurslar():
        return ["Python"]

    return TestClient(app)


for nom, muhit in [("standart", {}), ("OPENAPI_URL=", {"openapi_url": ""}), ("OPENAPI_URL=/api.json", {"openapi_url": "/api.json"})]:
    c = ilova(**muhit)
    print(f"{nom:<22}", {yol: c.get(yol).status_code for yol in ["/openapi.json", "/api.json", "/docs", "/redoc", "/kurslar"]})''',
                "out": '''standart               {'/openapi.json': 200, '/api.json': 404, '/docs': 200, '/redoc': 200, '/kurslar': 200}
OPENAPI_URL=           {'/openapi.json': 404, '/api.json': 404, '/docs': 404, '/redoc': 404, '/kurslar': 200}
OPENAPI_URL=/api.json  {'/openapi.json': 404, '/api.json': 200, '/docs': 200, '/redoc': 200, '/kurslar': 200}''',
                "lines": [(7, "Muhit o'zgaruvchisi `OPENAPI_URL` (78-mavzu). Misolda qiymat konstruktorga beriladi — muhitdagidek ta'sir qiladi."),
                          (11, "Bo'sh matn ham `None` kabi ishlaydi — hujjat o'chadi."),
                          (22, "Hujjat o'chganda ham `/kurslar` 200: endpoint'lar ishlayveradi.")],
            }),
            ("shell", """# serverda hujjatsiz ishga tushirish
OPENAPI_URL= uvicorn app.main:app"""),
            ("warn", "Hujjatni o'chirish API'ni **himoya qilmaydi**: yo'llarni frontend kodidan yoki taxmin qilib topish mumkin. Haqiqiy himoya: aniq modellar (19–20), ruxsat bog'liqliklari (37, 63), xeshlangan parollar (38), HTTPS (90)."),
            ("h3", "Yaxshiroq yo'l: hujjat parol orqasida"),
            ("p", "Jamoangizga serverdagi hujjat ham kerak — nosozlikni topishda. Uni o'chirish o'rniga faqat jamoaga ko'rsatamiz: tayyor sahifalarni o'chirib, o'z endpoint'larimizni `HTTPBasic` (64) bilan yozamiz:"),
            ("code", {
                "code": '''import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.testclient import TestClient

app = FastAPI(title="Respect School API", openapi_url=None)
basic = HTTPBasic()


def jamoa(k: Annotated[HTTPBasicCredentials, Depends(basic)]):
    login = secrets.compare_digest(k.username.encode(), b"jamoa")
    parol = secrets.compare_digest(k.password.encode(), b"uzun-va-maxfiy-parol")
    if not (login and parol):
        raise HTTPException(status_code=401, detail="Ruxsat yo'q", headers={"WWW-Authenticate": "Basic"})


@app.get("/ichki/openapi.json", include_in_schema=False, dependencies=[Depends(jamoa)])
def sxema():
    return app.openapi()


@app.get("/ichki/docs", include_in_schema=False, dependencies=[Depends(jamoa)])
def hujjat():
    return get_swagger_ui_html(openapi_url="/ichki/openapi.json", title=app.title)


@app.get("/kurslar")
def kurslar():
    return ["Python"]


mijoz = TestClient(app)
begona, biz = ("x", "y"), ("jamoa", "uzun-va-maxfiy-parol")
print("tayyor /docs:", mijoz.get("/docs").status_code)
print("parolsiz:", mijoz.get("/ichki/docs").status_code, "| xato parol:", mijoz.get("/ichki/openapi.json", auth=begona).status_code)
r = mijoz.get("/ichki/docs", auth=biz)
print("jamoa:", r.status_code, r.headers["content-type"], "/ichki/openapi.json" in r.text)
print("sxemadagi yo'llar:", list(mijoz.get("/ichki/openapi.json", auth=biz).json()["paths"]))''',
                "out": '''tayyor /docs: 404
parolsiz: 401 | xato parol: 401
jamoa: 200 text/html; charset=utf-8 True
sxemadagi yo'llar: ['/kurslar']''',
                "lines": [(9, "`openapi_url=None` — tayyor `/docs`, `/redoc`, `/openapi.json` o'chadi."),
                          (20, "Sxemani ham himoyalash **shart**: faqat sahifani yopib, sxemani ochiq qoldirish foydasiz."),
                          (27, "`get_swagger_ui_html` — Swagger UI sahifasini yasaydigan tayyor funksiya (101-mavzuda batafsil)."),
                          (41, "Ichki endpoint'lar `include_in_schema=False` tufayli hujjatda ko'rinmaydi (27.2).")],
            }),
            ("table", [
                ["Yo'l", "Kim ko'radi", "Qachon"],
                ["Standart", "Hamma", "Ommaviy API, ishlab chiqish"],
                ["`OPENAPI_URL=`", "Hech kim", "Hujjat umuman kerak bo'lmasa"],
                ["Parol/token orqasida", "Faqat jamoa", "Ichki API'lar — ko'pincha eng yaxshi tanlov"],
            ]),
            ("summary", [
                "`openapi_url` ni sozlamadan oling; bo'sh matn — hujjat o'chadi.",
                "O'chirish — himoya emas, endpoint'lar ishlayveradi.",
                "Yaxshiroq: `openapi_url=None` + o'z endpoint'laringiz + `HTTPBasic`.",
                "Sxema ham, sahifa ham himoyalansin.",
                "Keyingi mavzu: OpenAPI sxemasini kengaytirish.",
            ]),
        ],
        "exercises": [
            ("Hujjat manzilini boshqaradigan muhit o'zgaruvchisi (misoldagi)?", ["OPENAPI_URL", "openapi_url"]),
            ("Swagger UI sahifasini yasaydigan tayyor funksiya?", ["get_swagger_ui_html"]),
            ("Hujjat o'chirilganda `/kurslar` endpoint'i qaysi status qaytaradi?", ["200"]),
        ],
        "quiz": [
            ("`openapi_url=\"\"`?", ["Hujjat o'chadi", "Standart manzil", "Xato", "Faqat /redoc qoladi"], "Bo'sh = o'chiq."),
            ("Hujjatni o'chirish himoyami?", ["Yo'q", "Ha", "Faqat HTTPS'da", "Faqat prod'da"], "Endpoint'lar ochiq."),
            ("Faqat `/docs` yopilib, `openapi.json` ochiq qolsa?", ["Sxema baribir ko'rinadi", "Xavfsiz", "Xato", "Docs ishlaydi"], "Ikkalasi ham."),
            ("Jamoaga hujjat kerak bo'lsa?", ["Parol orqasiga qo'yish", "O'chirish", "Email qilish", "Ochiq qoldirish"], "HTTPBasic."),
            ("Nega sozlamadan?", ["Bitta kod turli muhitda", "Tezlik", "Majburiy", "Xavfsizlik"], "Muhit o'zgaruvchisi."),
        ],
    },
]

HOMEWORK = [
    "1) 98.1-darsdagi ikkinchi misolni sozlamaga bog'lang: `MUHIT=dev` da hujjat ochiq, `prod` da parol orqasida bo'lsin; parol muhit o'zgaruvchisidan.",
    "2) `/ichki/redoc` sahifasini ham qo'shing (`get_redoc_html`).",
]

EXTRA = [
    ("O'chirish?", ["openapi_url bo'sh/None", "docs=False", "debug=False", "hide=True"], "Sxema."),
    ("Himoya?", ["Autentifikatsiya", "Yashirish", "CORS", "Port"], "Parda emas."),
    ("Sahifa funksiyasi?", ["get_swagger_ui_html", "get_docs", "swagger()", "docs_html"], "fastapi.openapi.docs."),
    ("Ichki endpoint hujjatda?", ["include_in_schema=False", "tags", "deprecated", "summary"], "Yashiriladi."),
    ("Sxema olish?", ["app.openapi()", "app.docs", "app.json()", "app.schema()"], "dict."),
]
