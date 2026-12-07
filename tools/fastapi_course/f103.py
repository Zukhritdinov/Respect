"""103-mavzu: Bazani testlash (FastAPI hujjati: Testing a Database → SQLModel hujjati).

STYLE = 2: qayta yozilgan. Manbalar: SQLModel hujjati (Test Applications with FastAPI and SQLModel), pytest fixture hujjati, SQLAlchemy (savepoint).
pytest misol ichida haqiqatan ishga tushiriladi va natijasi o'qiladi.
"""

STYLE = 2

_ILOVA = '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Kitob(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    isbn: str = Field(unique=True)
    nom: str


class KitobYarat(SQLModel):
    isbn: str
    nom: str


engine = create_engine("sqlite:///haqiqiy.db")


def sessiya():
    with Session(engine) as s:
        yield s


SessiyaDep = Annotated[Session, Depends(sessiya)]
app = FastAPI()


@app.post("/kitoblar", status_code=201)
def yarat(k: KitobYarat, s: SessiyaDep) -> KitobYarat:
    s.add(Kitob.model_validate(k))
    try:
        s.commit()
    except IntegrityError:
        s.rollback()
        raise HTTPException(status_code=409, detail="Bu ISBN bor")
    return k


@app.get("/kitoblar")
def royxat(s: SessiyaDep) -> list[str]:
    return list(s.exec(select(Kitob.nom).order_by(Kitob.id)))
'''

_CONFTEST = '''import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

from ilova import app, sessiya


@pytest.fixture
def baza():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        yield s


@pytest.fixture
def mijoz(baza):
    app.dependency_overrides[sessiya] = lambda: baza
    yield TestClient(app)
    app.dependency_overrides.clear()
'''

_TEST = '''from sqlmodel import select

from ilova import Kitob


def test_yaratish_bazaga_yoziladi(mijoz, baza):
    assert mijoz.post("/kitoblar", json={"isbn": "1", "nom": "Sarob"}).status_code == 201
    assert baza.exec(select(Kitob)).one().nom == "Sarob"


def test_oldingi_test_iz_qoldirmaydi(mijoz):
    assert mijoz.get("/kitoblar").json() == []


def test_takror_isbn_409(mijoz, baza):
    baza.add(Kitob(isbn="1", nom="Bor kitob"))
    baza.commit()
    assert mijoz.post("/kitoblar", json={"isbn": "1", "nom": "Boshqa"}).status_code == 409
    assert mijoz.get("/kitoblar").json() == ["Bor kitob"]
'''

TOPIC = {
    "id": 103,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Bazani testlash",
    "emoji": "🧫",
    "description": "Har test uchun toza baza: pytest fixture'lari, ma'lumotni oldindan tayyorlash, bazadagi holatni tekshirish, test haqiqatan xatoni ushlashini sinash va SQLite/PostgreSQL farqi.",
}

LESSONS = [
    {
        "id": "103.1",
        "title": "conftest.py: har testga toza baza",
        "body": [
            ("p", "76-mavzuda bog'liqlikni almashtirib, baza sessiyasini test bazasiga yo'naltirdik. Endi buni pytest **fixture**lari (75) bilan tartibga solamiz: har test yangi, bo'sh bazadan boshlanadi va bir-biriga ta'sir qilmaydi. Quyida haqiqiy uch fayl va haqiqiy `pytest` ishga tushiriladi:"),
            ("code", {
                "files": {"ilova.py": _ILOVA, "conftest.py": _CONFTEST, "test_kitoblar.py": _TEST},
                "code": '''import re
import subprocess
import sys
from pathlib import Path


def pytest_ishga_tushir() -> list[str]:
    p = subprocess.run([sys.executable, "-m", "pytest", "-v", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")
    return re.findall(r"::(\\w+) (PASSED|FAILED)", p.stdout)


for nom, natija in pytest_ishga_tushir():
    print(natija, nom)
print("haqiqiy baza fayli yaratildimi:", Path("haqiqiy.db").exists())

print("--- ilovani ataylab buzamiz: 409 tekshiruvi olib tashlandi ---")
kod = Path("ilova.py").read_text(encoding="utf8")
Path("ilova.py").write_text(kod.replace("status_code=409", "status_code=400"), encoding="utf8")
print([nom for nom, natija in pytest_ishga_tushir() if natija == "FAILED"])''',
                "out": '''PASSED test_yaratish_bazaga_yoziladi
PASSED test_oldingi_test_iz_qoldirmaydi
PASSED test_takror_isbn_409
haqiqiy baza fayli yaratildimi: False
--- ilovani ataylab buzamiz: 409 tekshiruvi olib tashlandi ---
['test_takror_isbn_409']''',
                "lines": [(8, "Har chaqiruv — alohida jarayondagi haqiqiy pytest."),
                          (14, "Testlar haqiqiy bazaga umuman tegmadi."),
                          (18, "Testning o'zini tekshirish: ilovani ataylab buzamiz. Yaxshi test shu zahoti **yiqilishi** kerak; yiqilmasa, u hech narsani tekshirmayapti.")],
            }),
            ("p", "`conftest.py` dagi ikki fixture bir-biriga tayanadi: `mijoz` `baza` ni so'raydi. Bitta testda ikkalasi ham so'ralsa, pytest **bir xil** `baza` ni beradi — shuning uchun test so'rovdan keyin bazaga to'g'ridan-to'g'ri qarab, yozuv haqiqatan borligini tekshira oladi. "
                  "Uchinchi testda esa teskarisi: ma'lumot avval bazaga qo'yiladi (tayyorgarlik uchun API'ga so'rov shart emas)."),
            ("table", [
                ["Qism", "Nega"],
                ["`sqlite://` + `StaticPool`", "Xotiradagi bitta baza, hamma ulanish shuni ko'radi"],
                ["`check_same_thread=False`", "`TestClient` endpoint'ni boshqa oqimda bajaradi"],
                ["Fixture har testda yangi", "Testlar tartibidan qat'i nazar o'tadi"],
                ["`dependency_overrides.clear()`", "Keyingi testlarga ta'sir qilmasin"],
            ]),
            ("warn", "SQLite va PostgreSQL bir xil emas: PostgreSQL turlarni qat'iy tekshiradi, `ilike` va tashqi kalitlar boshqacha ishlaydi (SQLite'da tashqi kalit standart holatda **tekshirilmaydi**), parallel yozish ham farq qiladi. Serverda PostgreSQL bo'lsa, testlarning bir qismini haqiqiy PostgreSQL'da (masalan, Docker konteynerida) ham yurgizing."),
            ("h3", "Tezroq usul: tranzaksiyani qaytarish"),
            ("p", "PostgreSQL'da har testga jadvallarni qayta yaratish sekin. Muqobil: jadvallar bir marta yaratiladi, har test **tashqi tranzaksiya** ichida ishlaydi va oxirida hammasi qaytariladi — hatto endpoint `commit` qilgan bo'lsa ham:"),
            ("code", {
                "code": '''from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Kitob(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nom: str


engine = create_engine("sqlite://", connect_args={"check_same_thread": False, "autocommit": False}, poolclass=StaticPool)
SQLModel.metadata.create_all(engine)

for test_raqami in (1, 2):
    with engine.connect() as ulanish:
        tashqi = ulanish.begin()
        with Session(ulanish, join_transaction_mode="create_savepoint") as s:
            s.add(Kitob(nom=f"{test_raqami}-test kitobi"))
            s.commit()
            print(test_raqami, "test ichida:", s.exec(select(Kitob.nom)).all())
        tashqi.rollback()

with Session(engine) as s:
    print("oxirida bazada:", s.exec(select(Kitob.nom)).all())''',
                "out": '''1 test ichida: ['1-test kitobi']
2 test ichida: ['2-test kitobi']
oxirida bazada: []''',
                "lines": [(10, "`autocommit: False` — Python 3.12+ SQLite drayverida tranzaksiyalar standart bo'yicha ishlashi uchun (PostgreSQL'da kerak emas)."),
                          (16, "`create_savepoint` — sessiyadagi `commit` faqat **ichki** nuqtani (savepoint) saqlaydi."),
                          (20, "Tashqi tranzaksiya qaytarildi: ikkinchi test birinchisining kitobini ko'rmadi.")],
            }),
            ("summary", [
                "`conftest.py`: `baza` fixture'i — toza baza, `mijoz` — almashtirilgan bog'liqlik bilan.",
                "Testda bazaga to'g'ridan-to'g'ri qarang va ma'lumotni oldindan tayyorlang.",
                "Testni sinang: ilovani ataylab buzib, u yiqilishini ko'ring.",
                "Tez usul: tashqi tranzaksiya + savepoint + rollback.",
                "SQLite ≠ PostgreSQL.",
                "Keyingi mavzu: eski 403 xatti-harakati.",
            ]),
        ],
        "exercises": [
            ("Umumiy fixture'lar yoziladigan fayl?", ["conftest.py"]),
            ("Sessiya `commit` ini ichki nuqtaga aylantiruvchi `join_transaction_mode` qiymati?", ["create_savepoint", "\"create_savepoint\""]),
        ],
        "quiz": [
            ("Nega har testga yangi baza?", ["Testlar bir-biriga ta'sir qilmasin", "Tezlik", "Majburiy", "Xotira"], "Mustaqillik."),
            ("Ilovani ataylab buzish nima uchun?", ["Test haqiqatan ushlashini tekshirish", "Xatoni topish", "Tezlik", "Kerak emas"], "Testning testi."),
            ("SQLite'da tashqi kalit (standart)?", ["Tekshirilmaydi", "Tekshiriladi", "Xato", "Yo'q"], "Farq."),
            ("`check_same_thread=False` nega?", ["Endpoint boshqa oqimda bajariladi", "Tezlik", "Xavfsizlik", "PostgreSQL"], "TestClient."),
            ("Savepoint usulida endpoint `commit` qilsa?", ["Tashqi rollback baribir qaytaradi", "Saqlanib qoladi", "Xato", "Baza o'chadi"], "Ichki nuqta."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi CRUD uchun `conftest.py` va kamida 6 ta test yozing (yaratish, o'qish, 404, PATCH, o'chirish, sahifalash).",
    "2) Har bir testni \"buzib ko'ring\": ilovadan mos qatorni olib tashlab, aynan o'sha test yiqilishini tekshiring.",
]

EXTRA = [
    ("Umumiy fixture fayli?", ["conftest.py", "pytest.ini", "test_all.py", "setup.cfg"], "Avtomatik."),
    ("Test bazasi?", ["sqlite:// + StaticPool", "Haqiqiy baza", "Fayl", "Redis"], "Xotirada."),
    ("Override tozalash?", ["yield dan keyin clear()", "Kerak emas", "Testda", "Boshida"], "Fixture."),
    ("Tez tozalash?", ["Tashqi tranzaksiya rollback", "DROP DATABASE", "Faylni o'chirish", "restart"], "Savepoint."),
    ("Yaxshi test?", ["Buzilganda yiqiladi", "Har doim o'tadi", "Uzun", "Sekin"], "Ushlaydi."),
]
