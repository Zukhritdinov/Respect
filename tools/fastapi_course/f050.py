"""50-mavzu: Ilovani testlash (FastAPI hujjati: Testing).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Testing; Advanced — Testing Dependencies with Overrides, Testing Events), pytest hujjati.
Test funksiyalari misol ichida haqiqatan chaqiriladi; pytest chiqishi namuna sifatida ko'rsatilgan.
"""

STYLE = 2

TOPIC = {
    "id": 50,
    "group": "9-qism: Hujjat, frontend va sinov",
    "title": "Ilovani testlash",
    "emoji": "🧪",
    "description": "TestClient va pytest bilan API testlari: test fayllari tuzilishi, status va javobni tekshirish, xato holatlarni testlash, dependency_overrides bilan bog'liqlikni almashtirish va lifespan bilan ishlash.",
}

_ILOVA = '''from typing import Annotated

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()
KITOBLAR = {"k1": {"id": "k1", "nom": "Sarob"}}


class Kitob(BaseModel):
    id: str
    nom: str


@app.get("/kitoblar/{kid}")
def bitta(kid: str, x_token: Annotated[str, Header()]):
    if x_token != "maxfiy":
        raise HTTPException(status_code=400, detail="X-Token noto'g'ri")
    if kid not in KITOBLAR:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    return KITOBLAR[kid]


@app.post("/kitoblar", status_code=201)
def yarat(kitob: Kitob, x_token: Annotated[str, Header()]):
    if x_token != "maxfiy":
        raise HTTPException(status_code=400, detail="X-Token noto'g'ri")
    if kitob.id in KITOBLAR:
        raise HTTPException(status_code=409, detail="Bunday kitob bor")
    KITOBLAR[kitob.id] = kitob.model_dump()
    return kitob
'''

_TESTLAR = '''from fastapi.testclient import TestClient

from ilova import app

mijoz = TestClient(app)


def test_kitob_olish():
    javob = mijoz.get("/kitoblar/k1", headers={"X-Token": "maxfiy"})
    assert javob.status_code == 200
    assert javob.json() == {"id": "k1", "nom": "Sarob"}


def test_notogri_token():
    javob = mijoz.get("/kitoblar/k1", headers={"X-Token": "boshqa"})
    assert javob.status_code == 400
    assert javob.json() == {"detail": "X-Token noto'g'ri"}


def test_yoq_kitob():
    javob = mijoz.get("/kitoblar/k9", headers={"X-Token": "maxfiy"})
    assert javob.status_code == 404


def test_yaratish_va_takror():
    yangi = {"id": "k2", "nom": "Ufq"}
    birinchi = mijoz.post("/kitoblar", headers={"X-Token": "maxfiy"}, json=yangi)
    assert birinchi.status_code == 201
    takror = mijoz.post("/kitoblar", headers={"X-Token": "maxfiy"}, json=yangi)
    assert takror.status_code == 409


def test_token_yoq():
    javob = mijoz.get("/kitoblar/k1")
    assert javob.status_code == 422
'''

LESSONS = [
    # ------------------------------------------------------------------ 50.1
    {
        "id": "50.1",
        "title": "TestClient va pytest: birinchi testlar",
        "body": [
            ("p", "Har o'zgarishdan keyin barcha endpoint'larni brauzerda qo'lda tekshirib chiqish — sekin va ishonchsiz. **Avtomatik testlar** buni bir soniyada qiladi. "
                  "Butun kurs davomida misollarda ishlatgan `TestClient` aynan shu uchun yaratilgan: u serverni ishga tushirmasdan ilovaga to'g'ridan-to'g'ri so'rov yuboradi. "
                  "Testlarni esa **pytest** topib ishga tushiradi (`pip install pytest`). Odatiy tuzilish — ilova va testlar alohida fayllarda:"),
            ("code", {
                "files": {"ilova.py": _ILOVA, "test_ilova.py": _TESTLAR},
                "code": '''import test_ilova

testlar = [nom for nom in dir(test_ilova) if nom.startswith("test_")]
for nom in testlar:
    getattr(test_ilova, nom)()
    print("OK ", nom)
print(len(testlar), "ta test o'tdi")''',
                "out": '''OK  test_kitob_olish
OK  test_notogri_token
OK  test_token_yoq
OK  test_yaratish_va_takror
OK  test_yoq_kitob
5 ta test o'tdi''',
                "lines": [(1, "Misolda testlarni qo'lda chaqiramiz — pytest ham xuddi shunday qiladi: `test_` bilan boshlanadigan funksiyalarni topib, bittadan chaqiradi."),
                          (5, "`assert` bajarilmasa, funksiya `AssertionError` bilan to'xtaydi — test \"yiqildi\". Xatosiz tugasa — o'tdi.")],
            }),
            ("p", "Test faylidagi qoidalar:"),
            ("list", [
                "Fayl nomi `test_*.py`, funksiya nomi `test_*` — pytest ularni shu nom bo'yicha topadi.",
                "Har test **bitta** holatni tekshiradi va nomi shu holatni aytadi: `test_yoq_kitob` yiqilsa, nima buzilgani darhol tushunarli.",
                "Faqat muvaffaqiyatni emas, **xato holatlarni** ham testlang: noto'g'ri token (400), yo'q yozuv (404), takror (409), yetishmayotgan header (422).",
                "Test funksiyalari oddiy `def` — `TestClient` ichida asinxron ilovani o'zi boshqaradi.",
            ]),
            ("p", "Terminalda `pytest` buyrug'i shu papkadagi barcha testlarni topadi. Bitta test yiqilsa, chiqish taxminan shunday bo'ladi (vaqt va tafsilotlar har safar biroz farq qiladi):"),
            ("shell", """$ pytest -q
....F                                                        [100%]
=========================== FAILURES ===========================
_______________________ test_token_yoq _________________________
>       assert javob.status_code == 401
E       assert 422 == 401
FAILED test_ilova.py::test_token_yoq - assert 422 == 401
1 failed, 4 passed in 0.41s"""),
            ("summary", [
                "`TestClient(app)` — serversiz so'rovlar; `pytest` — `test_*` funksiyalarni topib ishga tushiradi.",
                "Javobni tekshirish: `assert javob.status_code == ...`, `assert javob.json() == ...`.",
                "Xato holatlarni ham testlang: 400, 404, 409, 422.",
            ]),
        ],
        "exercises": [
            ("pytest test funksiyalarini qanday nom boshlanishi bo'yicha topadi?", ["test_"]),
            ("Testda shart bajarilmasa xato beradigan kalit so'z?", ["assert"]),
            ("Test fayllarini topib ishga tushiradigan buyruq?", ["pytest"]),
        ],
        "quiz": [
            ("`TestClient` serverni ishga tushiradimi?", ["Yo'q, ilovaga to'g'ridan-to'g'ri so'rov yuboradi", "Ha, uvicorn'ni", "Faqat Docker'da", "Faqat portda"], "Serversiz."),
            ("pytest qaysi fayllarni topadi?", ["test_*.py", "*.test", "tests.json", "Hammasini"], "Nom qoidasi."),
            ("Xato holatlarni testlash kerakmi?", ["Ha — 400, 404, 409, 422", "Yo'q", "Faqat 500", "Faqat 200"], "Hammasini."),
            ("`assert` bajarilmasa?", ["Test yiqiladi", "O'tkazib yuboriladi", "Ogohlantirish", "Hech narsa"], "AssertionError."),
            ("Test funksiyasi async bo'lishi shartmi (TestClient bilan)?", ["Yo'q, oddiy def", "Ha", "Faqat POST uchun", "Faqat pytest-asyncio bilan"], "TestClient boshqaradi."),
        ],
    },
    # ------------------------------------------------------------------ 50.2
    {
        "id": "50.2",
        "title": "Bog'liqlikni almashtirish (dependency_overrides) va lifespan",
        "body": [
            ("p", "Haqiqiy ilovada endpoint'lar bazaga, tashqi API'ga, joriy foydalanuvchiga bog'liq. Testda haqiqiy bazaga yozish yoki har safar login qilish noqulay. "
                  "FastAPI'da bog'liqlikni test uchun **almashtirish** mumkin — `app.dependency_overrides` lug'ati orqali:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def joriy_foydalanuvchi() -> dict:
    raise HTTPException(status_code=401, detail="Token kerak")


@app.get("/men")
def men(f: Annotated[dict, Depends(joriy_foydalanuvchi)]):
    return {"salom": f["ism"]}


mijoz = TestClient(app)
print("haqiqiy:", mijoz.get("/men").status_code)

app.dependency_overrides[joriy_foydalanuvchi] = lambda: {"ism": "Test Foydalanuvchi"}
print("almashtirilgan:", mijoz.get("/men").json())

app.dependency_overrides.clear()
print("tozalangandan keyin:", mijoz.get("/men").status_code)''',
                "out": '''haqiqiy: 401
almashtirilgan: {'salom': 'Test Foydalanuvchi'}
tozalangandan keyin: 401''',
                "lines": [(9, "Haqiqiy bog'liqlik: tokensiz so'rovga 401. Testda har safar token olish shart bo'lmasligi kerak."),
                          (21, "Kalit — asl bog'liqlik funksiyasi, qiymat — uning o'rniga chaqiriladigan funksiya. Endpoint kodi o'zgarmaydi."),
                          (24, "Har testdan keyin tozalang, aks holda almashtirish keyingi testlarga ham ta'sir qiladi.")],
            }),
            ("p", "Xuddi shu usul bilan baza sessiyasi ham test bazasiga almashtiriladi: `app.dependency_overrides[sessiya_olish] = test_sessiyasi` (xotiradagi SQLite bilan — 42-mavzu)."),
            ("h3", "lifespan testlarda"),
            ("p", "`TestClient(app)` oddiy holatda `lifespan` ni ishga tushirmaydi. Jadvallarni yaratish kabi ishga tushish kodi kerak bo'lsa, `with` bilan ishlating:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.testclient import TestClient

holat = {"tayyor": False}


@asynccontextmanager
async def lifespan(app: FastAPI):
    holat["tayyor"] = True
    yield
    holat["tayyor"] = False


app = FastAPI(lifespan=lifespan)


@app.get("/holat")
def holatni_ber():
    return holat


print("with siz:", TestClient(app).get("/holat").json())
with TestClient(app) as mijoz:
    print("with ichida:", mijoz.get("/holat").json())
print("with dan keyin:", holat)''',
                "out": '''with siz: {'tayyor': False}
with ichida: {'tayyor': True}
with dan keyin: {'tayyor': False}''',
                "lines": [(24, "`with` siz — `lifespan` ishga tushmadi, `tayyor` hali `False`."),
                          (25, "`with TestClient(app) as mijoz:` — kirishda `yield` gacha bo'lgan kod, chiqishda keyingisi bajariladi."),
                          (27, "`with` tugagach yopish kodi ishladi.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["So'rov yuborish", "`mijoz = TestClient(app)`; `mijoz.get(...)`"],
                ["Tekshirish", "`assert r.status_code == 200`; `assert r.json() == {...}`"],
                ["Bog'liqlikni almashtirish", "`app.dependency_overrides[asl] = soxta`"],
                ["Tozalash", "`app.dependency_overrides.clear()`"],
                ["lifespan bilan", "`with TestClient(app) as mijoz:`"],
                ["Ishga tushirish", "`pytest` (yoki `pytest -q`)"],
            ]),
            ("summary", [
                "`dependency_overrides` — testda bog'liqlikni (foydalanuvchi, baza) soxtasiga almashtirish.",
                "Har testdan keyin `dependency_overrides.clear()`.",
                "`lifespan` faqat `with TestClient(app)` ichida ishlaydi.",
                "Keyingi mavzu: xatolarni topish (debugging).",
            ]),
        ],
        "exercises": [
            ("Bog'liqlikni testda almashtirish uchun ishlatiladigan ilova atributi? (`app....`)", ["dependency_overrides"]),
            ("`TestClient` bilan `lifespan` ni ishga tushirish uchun qaysi kalit so'z ishlatiladi?", ["with"]),
        ],
        "quiz": [
            ("`dependency_overrides` kaliti nima?", ["Asl bog'liqlik funksiyasi", "Endpoint nomi", "URL", "Matn"], "Almashtiriladigan narsa."),
            ("Almashtirishni tozalamasa?", ["Keyingi testlarga ham ta'sir qiladi", "Avtomatik tozalanadi", "Xato", "Hech narsa"], "clear()."),
            ("`TestClient(app)` (with siz) lifespan?", ["Ishga tushmaydi", "Ishga tushadi", "Xato beradi", "Ikki marta ishlaydi"], "with kerak."),
            ("Testda baza bilan ishlashning yaxshi yo'li?", ["Sessiya bog'liqligini test bazasiga almashtirish", "Haqiqiy bazaga yozish", "Bazasiz test", "Mock'siz"], "Xotiradagi SQLite."),
            ("Endpoint kodi almashtirish uchun o'zgaradimi?", ["Yo'q", "Ha", "Faqat import", "Faqat dekorator"], "Injection afzalligi."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi kitoblar CRUD'i uchun `test_kitoblar.py` yozing: `sessiya_olish` ni xotiradagi SQLite sessiyasiga almashtiring va yaratish, o'qish, yangilash, o'chirish, 404 holatlarini testlang.",
    "2) 39-mavzudagi JWT tizimi uchun testlar: to'g'ri parol — token keladi, xato parol — 401, soxta token — 401, `/men` — token bilan 200.",
]

EXTRA = [
    ("Test mijozi?", ["TestClient", "Requests", "curl", "Uvicorn"], "fastapi.testclient."),
    ("Test funksiyasi nomi?", ["test_ bilan boshlanadi", "check_", "_test", "Istalgan"], "pytest qoidasi."),
    ("Bog'liqlikni almashtirish?", ["app.dependency_overrides", "app.mock", "Depends(test=True)", "Mumkin emas"], "Lug'at."),
    ("lifespan testda?", ["with TestClient(app)", "Avtomatik", "Mumkin emas", "await"], "Kontekst."),
    ("Ishga tushirish buyrug'i?", ["pytest", "python test", "fastapi test", "unittest run"], "Topadi."),
]
