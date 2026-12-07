"""75-mavzu: Hodisalar va bog'liqliklarni testlash (FastAPI hujjati: Testing Events, Testing Dependencies with Overrides).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Testing Events: lifespan; Testing Dependencies with Overrides), pytest fixture hujjati.
Fixture'lar misolda pytest'siz, generator sifatida qo'lda chaqiriladi — pytest ham ularni xuddi shunday bajaradi.
"""

STYLE = 2

TOPIC = {
    "id": 75,
    "group": "13-qism: Ilg'or qo'llanma — sinov va sozlamalar",
    "title": "Lifespan'ni testlash",
    "emoji": "🎬",
    "description": "lifespan kodini testlash: with TestClient(app) bilan ishga tushish va to'xtash, pytest fixture (yield) orqali har test uchun toza mijoz, ishga tushishdagi xatoni testlash.",
}

_ILOVA = '''from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

JURNAL = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    JURNAL.append("ishga tushdi")
    yield {"kesh": {"python": 79, "fastapi": 109}}
    JURNAL.append("to'xtadi")


app = FastAPI(lifespan=lifespan)


@app.get("/darslar/{kurs}")
def darslar(kurs: str, request: Request):
    return {"kurs": kurs, "soni": request.state.kesh.get(kurs, 0)}
'''

_TESTLAR = '''import pytest
from fastapi.testclient import TestClient

from ilova import JURNAL, app


@pytest.fixture
def mijoz():
    with TestClient(app) as m:
        yield m


def test_kesh_lifespandan(mijoz):
    assert mijoz.get("/darslar/fastapi").json() == {"kurs": "fastapi", "soni": 109}
    assert JURNAL[-1] == "ishga tushdi"


def test_lifespansiz_xato():
    m = TestClient(app, raise_server_exceptions=False)
    assert m.get("/darslar/fastapi").status_code == 500
'''

LESSONS = [
    # ------------------------------------------------------------------ 75.1
    {
        "id": "75.1",
        "title": "with TestClient va fixture",
        "body": [
            ("p", "50.2-darsda ko'rdik: `lifespan` faqat `with TestClient(app)` ichida ishlaydi. Agar endpoint'lar lifespan bergan resursga tayansa (`request.state`), lifespan'siz testlar "
                  "server xatosi bilan yiqiladi. Har testda `with` yozmaslik uchun pytest **fixture** ishlatiladi: u `yield` dan oldin mijozni ochadi va testdan keyin yopadi (35-mavzudagi `yield` g'oyasi):"),
            ("code", {
                "files": {"ilova.py": _ILOVA, "test_ilova.py": _TESTLAR},
                "code": '''import test_ilova
from ilova import JURNAL

fixture = test_ilova.mijoz.__wrapped__()
mijoz = next(fixture)
test_ilova.test_kesh_lifespandan(mijoz)
print("OK  test_kesh_lifespandan")
next(fixture, None)
print("jurnal:", JURNAL)

test_ilova.test_lifespansiz_xato()
print("OK  test_lifespansiz_xato")''',
                "out": '''OK  test_kesh_lifespandan
jurnal: ['ishga tushdi', "to'xtadi"]
OK  test_lifespansiz_xato''',
                "lines": [(4, "pytest fixture'ni o'zi chaqiradi; misolda uning asl generator funksiyasini (`__wrapped__`) qo'lda ishlatamiz."),
                          (5, "`next` — `yield` gacha bajariladi: `with TestClient(app)` ochiladi, lifespan ishga tushadi."),
                          (6, "pytest testga fixture'ni nomi bo'yicha (`mijoz` parametri) beradi."),
                          (8, "Test tugagach generator davom ettiriladi: `with` yopiladi va lifespan'ning to'xtash qismi ishlaydi."),
                          (11, "Lifespan'siz mijoz: `request.state.kesh` yo'q — 500. Bu test lifespan haqiqatan kerakligini hujjatlaydi.")],
            }),
            ("p", "`test_ilova.py` da fixture shunday yozilgan:"),
            ("shell", """@pytest.fixture
def mijoz():
    with TestClient(app) as m:
        yield m          # test shu yerda bajariladi

def test_kesh_lifespandan(mijoz):   # pytest fixture'ni nomi bo'yicha beradi
    ..."""),
            ("tip", "Fixture'ni `conftest.py` fayliga qo'ysangiz, u papkadagi barcha test fayllarida importsiz ishlaydi. Bog'liqliklarni almashtirish (50.2, `dependency_overrides`) ham fixture'da qulay: "
                    "`yield` dan oldin o'rnatiladi, keyin `app.dependency_overrides.clear()`."),
            ("summary", [
                "Lifespan resurslariga tayangan endpoint'lar faqat `with TestClient(app)` ichida ishlaydi.",
                "pytest fixture: `with TestClient(app) as m: yield m` — har test uchun ochish va yopish.",
                "Fixture'lar `conftest.py` da umumiy bo'ladi.",
                "Keyingi mavzu: asinxron testlar (`AsyncClient`).",
            ]),
        ],
        "exercises": [
            ("pytest'da test uchun resurs tayyorlaydigan funksiya dekoratori? (`@pytest....`)", ["fixture", "@pytest.fixture"]),
            ("Barcha test fayllari uchun umumiy fixture'lar yoziladigan fayl nomi?", ["conftest.py"]),
        ],
        "quiz": [
            ("Fixture'dagi `yield` dan keyingi kod qachon?", ["Test tugagandan keyin", "Testdan oldin", "Hech qachon", "Har assert'da"], "Tozalash."),
            ("Lifespan resursiga tayangan endpoint, with siz TestClient?", ["Xato (500)", "Ishlaydi", "404", "422"], "state yo'q."),
            ("pytest fixture'ni testga qanday beradi?", ["Parametr nomi bo'yicha", "Global o'zgaruvchi", "Import orqali", "Header orqali"], "Nom mosligi."),
            ("conftest.py foydasi?", ["Fixture'lar importsiz hamma testlarda", "Tezlik", "Majburiy", "Konfiguratsiya YAML"], "Umumiy."),
            ("dependency_overrides tozalash fixture'da qayerda?", ["yield dan keyin", "yield dan oldin", "Test ichida", "Kerak emas"], "Har testdan keyin."),
        ],
    },
]

HOMEWORK = [
    "1) `conftest.py` ga `mijoz` fixture'ini ko'chiring va ikki xil test faylida ishlating.",
    "2) Lifespan ichida xato ko'tarilsa (masalan, sozlama yetishmasa) `with TestClient(app)` qanday istisno berishini `pytest.raises` bilan testlang.",
]

EXTRA = [
    ("Fixture dekoratori?", ["@pytest.fixture", "@fixture", "@pytest.setup", "@before"], "pytest."),
    ("Umumiy fixture fayli?", ["conftest.py", "fixtures.py", "pytest.ini", "setup.py"], "Avtomatik."),
    ("Lifespan testda?", ["with TestClient(app)", "await app.start()", "Avtomatik", "Mumkin emas"], "Kontekst."),
    ("Fixture'da tozalash?", ["yield dan keyin", "return dan keyin", "finally har doim", "Kerak emas"], "Generator."),
    ("Lifespansiz state resursi?", ["Yo'q — xato", "Bor", "None", "Bo'sh lug'at"], "500."),
]
