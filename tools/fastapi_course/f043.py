"""43-mavzu: Katta ilovalar — APIRouter va fayllarga bo'lish (FastAPI hujjati: Bigger Applications - Multiple Files).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Bigger Applications). Ko'p faylli misollar vaqtinchalik papkada haqiqiy paket sifatida yaratilib,
TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 43,
    "group": "7-qism: Ilova infratuzilmasi",
    "title": "Katta ilovalar: APIRouter",
    "emoji": "🏗️",
    "description": "Endpoint'larni APIRouter bilan guruhlash (prefix, tags, dependencies), ilovani paket va fayllarga bo'lish, nisbiy importlar va include_router.",
}

_BOGLIQLIK = '''from typing import Annotated

from fastapi import Header, HTTPException


async def admin_kaliti(x_admin_kalit: Annotated[str, Header()]):
    if x_admin_kalit != "maxfiy":
        raise HTTPException(status_code=403, detail="Faqat admin uchun")
'''

_KITOBLAR = '''from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/kitoblar", tags=["kitoblar"])

KITOBLAR = {1: "Sarob", 2: "Ufq"}


@router.get("/")
def royxat():
    return KITOBLAR


@router.get("/{kid}")
def bitta(kid: int):
    if kid not in KITOBLAR:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    return {"id": kid, "nom": KITOBLAR[kid]}
'''

_ADMIN = '''from fastapi import APIRouter, Depends

from ..bogliqliklar import admin_kaliti

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(admin_kaliti)])


@router.get("/statistika")
def statistika():
    return {"foydalanuvchilar": 1250}
'''

_MAIN = '''from fastapi import FastAPI

from .routers import admin, kitoblar

app = FastAPI(title="Kitob do'koni")
app.include_router(kitoblar.router)
app.include_router(admin.router)


@app.get("/")
def bosh():
    return {"xabar": "Kitob do'koni API"}
'''

LESSONS = [
    # ------------------------------------------------------------------ 43.1
    {
        "id": "43.1",
        "title": "APIRouter: endpoint'larni guruhlash",
        "body": [
            ("p", "Ilova o'sib, endpoint'lar o'nlab bo'lganda hammasini bitta faylda saqlash qiyinlashadi. `APIRouter` — \"kichik FastAPI\": unga ham `@router.get(...)` bilan endpoint'lar yoziladi, "
                  "keyin router butunligicha ilovaga ulanadi. Guruhdagi barcha endpoint'lar uchun umumiy narsalar — yo'l boshi (`prefix`), teglar — bir marta yoziladi:"),
            ("code", {
                "code": '''from fastapi import APIRouter, FastAPI

kitoblar = APIRouter(prefix="/kitoblar", tags=["kitoblar"])


@kitoblar.get("/")
def royxat():
    return ["Sarob", "Ufq"]


@kitoblar.get("/{kid}")
def bitta(kid: int):
    return {"id": kid}


app = FastAPI()
app.include_router(kitoblar)

for yol, metodlar in app.openapi()["paths"].items():
    print(yol, {metod: op["tags"] for metod, op in metodlar.items()})''',
                "http": [("GET", "/kitoblar/"), ("GET", "/kitoblar/7")],
                "out": '''/kitoblar/ {'get': ['kitoblar']}
/kitoblar/{kid} {'get': ['kitoblar']}
→ GET /kitoblar/
← 200
["Sarob", "Ufq"]

→ GET /kitoblar/7
← 200
{"id": 7}''',
                "lines": [(3, "Router: barcha endpoint'lar `/kitoblar` bilan boshlanadi va `/docs` da \"kitoblar\" guruhida ko'rinadi."),
                          (6, "`@app.get` o'rniga `@kitoblar.get` — yozilishi bir xil. Yo'l prefiksga qo'shiladi: `/kitoblar` + `/` = `/kitoblar/`."),
                          (17, "`include_router` — routerdagi barcha endpoint'larni ilovaga qo'shadi. Ulanmagan router hech narsa qilmaydi."),
                          (19, "Ilova sxemasidagi yo'llar: router'dan kelganlar prefiks qo'shilgan to'liq yo'l va teg bilan ko'rinadi.")],
            }),
            ("tip", "`prefix` oxirida `/` bo'lmasligi kerak (`\"/kitoblar\"`, `\"/kitoblar/\"` emas) — FastAPI buni tekshiradi va xato beradi."),
            ("summary", [
                "`APIRouter(prefix=..., tags=[...])` — endpoint'lar guruhi.",
                "`@router.get(...)` — `@app.get` bilan bir xil yoziladi.",
                "`app.include_router(router)` — guruhni ilovaga ulash.",
            ]),
        ],
        "exercises": [
            ("Routerni ilovaga ulaydigan metod? (`app....(router)`)", ["include_router"]),
            ("Routerdagi barcha yo'llar boshiga qo'shiladigan qism parametri?", ["prefix"]),
        ],
        "quiz": [
            ("`APIRouter` nima?", ["Endpoint'lar guruhi — \"kichik FastAPI\"", "Middleware", "Model", "Server"], "Guruhlash."),
            ("`prefix=\"/kitoblar\"` va `@router.get(\"/{kid}\")` — to'liq yo'l?", ["/kitoblar/{kid}", "/{kid}", "/kitoblar", "/kitoblar/kitoblar/{kid}"], "Qo'shiladi."),
            ("`include_router` qilinmagan router?", ["Endpoint'lari ishlamaydi", "Avtomatik ulanadi", "Xato", "Faqat /docs da"], "Ulash kerak."),
            ("Router `tags` nima qiladi?", ["/docs da guruhlaydi", "Himoya", "Kesh", "Tezlik"], "27-mavzu."),
            ("`prefix` oxirida `/`?", ["Bo'lmasligi kerak", "Majburiy", "Farqi yo'q", "Faqat GET uchun"], "FastAPI tekshiradi."),
        ],
    },
    # ------------------------------------------------------------------ 43.2
    {
        "id": "43.2",
        "title": "Ilovani paketga bo'lish: fayl tuzilishi va importlar",
        "body": [
            ("p", "Endi routerlarni alohida fayllarga ajratamiz. Odatiy tuzilish:"),
            ("shell", """loyiha/
└── app/
    ├── __init__.py          # bo'sh fayl: app — Python paketi
    ├── main.py              # FastAPI() va include_router
    ├── bogliqliklar.py      # umumiy bog'liqliklar
    └── routers/
        ├── __init__.py
        ├── kitoblar.py      # router = APIRouter(prefix="/kitoblar")
        └── admin.py         # router = APIRouter(prefix="/admin")"""),
            ("p", "Quyida misol aynan shunday papkada yaratiladi va ishga tushiriladi. Fayllarni diqqat bilan ko'ring, ayniqsa importlarni:"),
            ("code", {
                "files": {"app/__init__.py": "", "app/routers/__init__.py": "", "app/bogliqliklar.py": _BOGLIQLIK,
                          "app/routers/kitoblar.py": _KITOBLAR, "app/routers/admin.py": _ADMIN, "app/main.py": _MAIN},
                "code": '''from app.main import app''',
                "http": [("GET", "/"), ("GET", "/kitoblar/2"), ("GET", "/kitoblar/9"),
                         ("GET", "/admin/statistika", {"headers": {"X-Admin-Kalit": "maxfiy"}}),
                         ("GET", "/admin/statistika", {"headers": {"X-Admin-Kalit": "boshqa"}})],
                "out": '''→ GET /
← 200
{"xabar": "Kitob do'koni API"}

→ GET /kitoblar/2
← 200
{"id": 2, "nom": "Ufq"}

→ GET /kitoblar/9
← 404
{"detail": "Kitob topilmadi"}

→ GET /admin/statistika
  X-Admin-Kalit: maxfiy
← 200
{"foydalanuvchilar": 1250}

→ GET /admin/statistika
  X-Admin-Kalit: boshqa
← 403
{"detail": "Faqat admin uchun"}''',
                "lines": [(1, "Ilovani `app` paketidagi `main` modulidan olamiz. Server ham xuddi shunday ishga tushiriladi: `fastapi dev app/main.py` yoki `uvicorn app.main:app`.")],
            }),
            ("p", "Importlarga e'tibor bering. `main.py` da `from .routers import admin, kitoblar` — nuqta \"shu paketdan\" degani. `admin.py` da `from ..bogliqliklar import admin_kaliti` — "
                  "ikki nuqta \"bir daraja yuqoridagi paketdan\" (`routers` dan `app` ga). Har bir router faylida o'zgaruvchi nomi bir xil — `router`; "
                  "`main.py` ularni modul nomi orqali ajratadi: `kitoblar.router`, `admin.router`."),
            ("table", [
                ["Import", "Ma'nosi", "Qayerda"],
                ["`from .routers import admin`", "shu paketdagi `routers` dan", "`app/main.py`"],
                ["`from ..bogliqliklar import ...`", "bir daraja yuqoridagi paketdan", "`app/routers/admin.py`"],
                ["`from app.bogliqliklar import ...`", "to'liq (absolyut) yo'l", "istalgan joyda (loyiha ildizidan ishga tushirilsa)"],
            ]),
            ("warn", "Papkada `__init__.py` bo'lmasa yoki serverni noto'g'ri papkadan ishga tushirsangiz, nisbiy importlar `ImportError: attempted relative import...` beradi. "
                     "Serverni doim loyiha ildizidan (`app` papkasini o'z ichiga olgan joydan) ishga tushiring."),
            ("summary", [
                "`app/` paket: `main.py`, `bogliqliklar.py`, `routers/` — har router o'z faylida.",
                "Nisbiy import: `.` — shu paket, `..` — bir daraja yuqori.",
                "Ishga tushirish: `fastapi dev app/main.py` yoki `uvicorn app.main:app`.",
            ]),
        ],
        "exercises": [
            ("Nisbiy importda bir daraja yuqoridagi paketni bildiruvchi belgi?", [".."]),
            ("Papkani Python paketi qiladigan fayl nomi?", ["__init__.py"]),
        ],
        "quiz": [
            ("`from .routers import admin` dagi nuqta?", ["Shu paket", "Bir daraja yuqori", "Loyiha ildizi", "Joriy papka (OS)"], "Nisbiy import."),
            ("`from ..bogliqliklar import x`?", ["Bir daraja yuqoridagi paketdan", "Shu paketdan", "Ikki fayldan", "Xato"], "Ikki nuqta."),
            ("Nega har router faylida nom `router`?", ["main.py ularni modul nomi orqali ajratadi", "Majburiy", "FastAPI talabi", "Tezlik"], "kitoblar.router."),
            ("`uvicorn app.main:app` dagi `app.main`?", ["app paketidagi main moduli", "Funksiya", "Klass", "URL"], "Modul yo'li."),
            ("Nisbiy import ImportError beradi — sabab?", ["__init__.py yo'q yoki noto'g'ri papkadan ishga tushirilgan", "FastAPI versiyasi", "Port band", "CORS"], "Paket tuzilishi."),
        ],
    },
    # ------------------------------------------------------------------ 43.3
    {
        "id": "43.3",
        "title": "Router darajasidagi sozlamalar va mavzu xulosasi",
        "body": [
            ("p", "43.2-darsdagi `admin` routerida `dependencies=[Depends(admin_kaliti)]` bor edi: kalit tekshiruvi routerdagi **har bir** endpoint'ga qo'llandi — 34-mavzudagi global bog'liqlikning guruh darajasi. "
                  "Router sozlamalarini `include_router` paytida ham berish mumkin. Bu, masalan, boshqa jamoa yozgan yoki ko'p joyda ishlatiladigan routerni o'zgartirmasdan ulash uchun qulay:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient


async def admin_kaliti(x_admin_kalit: Annotated[str, Header()]):
    if x_admin_kalit != "maxfiy":
        raise HTTPException(status_code=403, detail="Faqat admin uchun")


hisobotlar = APIRouter()


@hisobotlar.get("/kunlik")
def kunlik():
    return {"sotuv": 42}


app = FastAPI()
app.include_router(hisobotlar, prefix="/v1/hisobot", tags=["hisobot"])
app.include_router(hisobotlar, prefix="/admin/hisobot", tags=["admin"], dependencies=[Depends(admin_kaliti)])

mijoz = TestClient(app)
print(mijoz.get("/v1/hisobot/kunlik").json())
print(mijoz.get("/admin/hisobot/kunlik").status_code)
print(mijoz.get("/admin/hisobot/kunlik", headers={"X-Admin-Kalit": "maxfiy"}).json())''',
                "out": '''{'sotuv': 42}
422
{'sotuv': 42}''',
                "lines": [(12, "Routerning o'zida hech qanday prefiks yoki tekshiruv yo'q — u qayta ishlatiladigan bo'lak."),
                          (21, "Bir router — ochiq manzil ostida ulanadi."),
                          (22, "Xuddi shu router ikkinchi marta — boshqa prefiks va admin tekshiruvi bilan."),
                          (26, "Admin manzili kalitsiz — 422 (majburiy header yo'q); kalit bilan — ishlaydi.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Sozlama", "Router'da", "`include_router` da"],
                ["Yo'l boshi", "`APIRouter(prefix=\"/x\")`", "`include_router(r, prefix=\"/x\")`"],
                ["Teglar", "`tags=[...]`", "`tags=[...]`"],
                ["Bog'liqliklar", "`dependencies=[Depends(f)]`", "`dependencies=[Depends(f)]`"],
                ["Qo'shimcha javoblar hujjati", "`responses={404: {...}}`", "`responses={...}`"],
            ]),
            ("p", "Ikkala joyda berilgan sozlamalar **birlashadi**: prefikslar ketma-ket qo'shiladi, teglar va bog'liqliklar ro'yxati jamlanadi."),
            ("summary", [
                "Router darajasidagi `dependencies` — guruhdagi har bir endpoint uchun (masalan, admin tekshiruvi).",
                "`include_router(r, prefix=..., tags=..., dependencies=...)` — routerni o'zgartirmasdan sozlab ulash.",
                "Bitta routerni turli prefikslar bilan bir necha marta ulash mumkin.",
                "Keyingi mavzu: javobni oqim sifatida yuborish (JSON Lines).",
            ]),
        ],
        "exercises": [
            ("Routerdagi barcha endpoint'larga tekshiruv qo'shadigan `APIRouter` parametri?", ["dependencies"]),
            ("Bitta routerni ikki xil prefiks bilan ulash mumkinmi? (ha/yo'q)", ["ha", "Ha"]),
        ],
        "quiz": [
            ("Router'da va `include_router` da prefiks berilsa?", ["Ketma-ket qo'shiladi", "Faqat birinchisi", "Faqat ikkinchisi", "Xato"], "Birlashadi."),
            ("Admin routeriga kalit tekshiruvi qo'shishning qulay yo'li?", ["APIRouter(dependencies=[...])", "Har endpoint'ga yozish", "Global bog'liqlik", "Middleware"], "Guruh darajasi."),
            ("`include_router(..., dependencies=[...])` qachon qulay?", ["Routerni o'zgartirmasdan sozlash kerak bo'lganda", "Hech qachon", "Faqat testda", "Faqat GET uchun"], "Qayta ishlatish."),
            ("Kalitsiz admin so'rovi (majburiy header)?", ["422", "403", "200", "404"], "Header yo'q."),
            ("Global bog'liqlik va router bog'liqligi farqi?", ["Router — faqat guruh, global — butun ilova", "Farqi yo'q", "Global — faqat guruh", "Router ishlamaydi"], "Qamrov."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi kitoblar CRUD'ini paketga bo'ling: `app/database.py` (engine, sessiya bog'liqligi), `app/models.py`, `app/routers/kitoblar.py`, `app/main.py` (lifespan va include_router).",
    "2) `app/routers/mualliflar.py` qo'shing va ikkala routerni `/api/v1` prefiksi ostida ulang.",
]

EXTRA = [
    ("Endpoint guruhi?", ["APIRouter", "FastAPI", "Depends", "Request"], "Router."),
    ("Ulash?", ["include_router", "mount", "add_router", "register"], "Ilovaga."),
    ("Shu paketdan import?", ["from . import x", "from .. import x", "import x", "from / import x"], "Bitta nuqta."),
    ("Router darajasidagi tekshiruv?", ["APIRouter(dependencies=[...])", "@router.check", "router.guard()", "Mumkin emas"], "Guruh."),
    ("Ishga tushirish?", ["uvicorn app.main:app", "python app", "fastapi app", "run app"], "Modul:ilova."),
]
