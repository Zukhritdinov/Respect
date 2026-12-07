"""76-mavzu: Bog'liqliklarni almashtirib testlash (FastAPI hujjati: Testing Dependencies with Overrides; How To — Testing a Database).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Testing Dependencies with Overrides), SQLModel hujjati (testing with in-memory database).
Barcha misollar TestClient va xotiradagi SQLite bilan.
"""

STYLE = 2

TOPIC = {
    "id": 76,
    "group": "13-qism: Ilg'or qo'llanma — sinov va sozlamalar",
    "title": "Bog'liqliklarni almashtirib testlash",
    "emoji": "🔀",
    "description": "dependency_overrides bilan tashqi xizmat, joriy foydalanuvchi va ma'lumotlar bazasi sessiyasini test versiyasiga almashtirish; har test uchun toza xotiradagi baza va almashtirishni tozalash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 76.1
    {
        "id": "76.1",
        "title": "Tashqi xizmat, foydalanuvchi va baza sessiyasini almashtirish",
        "body": [
            ("p", "50.2-darsda `app.dependency_overrides` bilan bitta bog'liqlikni almashtirdik. Haqiqiy ilovada odatda uchta narsa almashtiriladi: **tashqi xizmat** (to'lov, SMS — testda haqiqiy pul yechilmasin), "
                  "**joriy foydalanuvchi** (har testda login qilmaslik uchun) va **baza sessiyasi** (haqiqiy bazani buzmaslik uchun). Hammasi bitta misolda:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Buyurtma(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    egasi: str
    summa: int


haqiqiy_engine = create_engine("sqlite:///haqiqiy.db")


def sessiya_olish():
    with Session(haqiqiy_engine) as s:
        yield s


def joriy_foydalanuvchi() -> str:
    raise HTTPException(status_code=401, detail="Token kerak")


class TolovXizmati:
    def yech(self, summa: int) -> str:
        raise RuntimeError("Haqiqiy bankka ulanish — testda bo'lmasligi kerak!")


def tolov_xizmati() -> TolovXizmati:
    return TolovXizmati()


app = FastAPI()


@app.post("/buyurtma")
def buyurtma(
    summa: int,
    login: Annotated[str, Depends(joriy_foydalanuvchi)],
    s: Annotated[Session, Depends(sessiya_olish)],
    tolov: Annotated[TolovXizmati, Depends(tolov_xizmati)],
):
    chek = tolov.yech(summa)
    b = Buyurtma(egasi=login, summa=summa)
    s.add(b)
    s.commit()
    return {"id": b.id, "chek": chek}


# ---------------- testlar ----------------
test_engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
SQLModel.metadata.create_all(test_engine)


def test_sessiya():
    with Session(test_engine) as s:
        yield s


class SoxtaTolov:
    def __init__(self):
        self.yechilgan = []

    def yech(self, summa: int) -> str:
        self.yechilgan.append(summa)
        return f"TEST-{summa}"


soxta = SoxtaTolov()
app.dependency_overrides[sessiya_olish] = test_sessiya
app.dependency_overrides[joriy_foydalanuvchi] = lambda: "test_aziz"
app.dependency_overrides[tolov_xizmati] = lambda: soxta

mijoz = TestClient(app)
print(mijoz.post("/buyurtma?summa=150000").json())
print(mijoz.post("/buyurtma?summa=89000").json())
print("soxta to'lovlar:", soxta.yechilgan)
with Session(test_engine) as s:
    print("test bazasida:", [(b.egasi, b.summa) for b in s.exec(select(Buyurtma))])
app.dependency_overrides.clear()''',
                "out": '''{'id': 1, 'chek': 'TEST-150000'}
{'id': 2, 'chek': 'TEST-89000'}
soxta to'lovlar: [150000, 89000]
test bazasida: [('test_aziz', 150000), ('test_aziz', 89000)]''',
                "lines": [(15, "Haqiqiy baza fayli. Almashtirish tufayli testlar unga umuman tegmaydi."),
                          (27, "Haqiqiy to'lov xizmati — testda chaqirilsa, ataylab xato beradi."),
                          (54, "Test bazasi — xotirada; har ishga tushirishda toza. `StaticPool` — barcha sessiyalar bitta ulanishni ishlatadi (42-mavzu)."),
                          (60, "Almashtiruvchi bog'liqlik ham `yield` li bo'lishi mumkin — sessiya testdan keyin yopiladi."),
                          (65, "Soxta xizmat chaqiruvlarni yozib boradi — test \"to'lov aynan qancha so'm uchun so'raldi\" ni tekshira oladi."),
                          (75, "Uchala bog'liqlik almashtirildi; endpoint kodi o'zgarmadi."),
                          (83, "Testlar oxirida almashtirishlarni tozalaymiz (75-mavzudagi fixture'da — `yield` dan keyin).")],
            }),
            ("p", "Haqiqiy to'lov xizmati bir marta ham chaqirilmadi (aks holda `RuntimeError` chiqardi), buyurtmalar test bazasiga yozildi va soxta xizmat qaysi summalar so'ralganini eslab qoldi. "
                  "Shu tuzilish tufayli testlar tez, internetsiz va xavfsiz ishlaydi."),
            ("table", [
                ["Nimani almashtirish", "Nima bilan", "Nega"],
                ["Baza sessiyasi", "Xotiradagi SQLite sessiyasi", "Haqiqiy ma'lumot buzilmasin, testlar tez va mustaqil"],
                ["Joriy foydalanuvchi", "Tayyor qiymat qaytaruvchi funksiya", "Har testda token olmaslik"],
                ["Tashqi xizmat (to'lov, SMS, email)", "Chaqiruvlarni yozib boruvchi soxta klass", "Haqiqiy pul/xat ketmasin, nima so'ralganini tekshirish"],
            ]),
            ("warn", "Ba'zi testlar haqiqiy bog'liqlikni ham sinashi kerak: masalan, token bo'lmasa haqiqatan 401 qaytishini. Hamma narsani almashtirib yuborsangiz, xavfsizlik tekshiruvi umuman testlanmay qoladi."),
            ("summary", [
                "`app.dependency_overrides[asl] = soxta` — baza, foydalanuvchi, tashqi xizmat uchun.",
                "Test bazasi: `create_engine(\"sqlite://\", poolclass=StaticPool)` + `create_all`.",
                "Soxta xizmat chaqiruvlarni yozib, tekshirish imkonini beradi.",
                "Har testdan keyin `dependency_overrides.clear()`; xavfsizlikni almashtirmasdan testlaydigan testlar ham bo'lsin.",
                "Keyingi mavzu: asinxron testlar.",
            ]),
        ],
        "exercises": [
            ("Xotiradagi SQLite ulanish manzili?", ["sqlite://"]),
            ("Bog'liqlik almashtirishlarini tozalaydigan chaqiruv? (`app.dependency_overrides....()`)", ["clear", "clear()"]),
        ],
        "quiz": [
            ("Testda to'lov xizmatini almashtirish sababi?", ["Haqiqiy pul yechilmasligi uchun", "Tezlik faqat", "Majburiy", "Kesh uchun"], "Xavfsizlik."),
            ("Almashtiruvchi bog'liqlik yield bilan bo'ladimi?", ["Ha", "Yo'q", "Faqat async", "Faqat klass"], "Sessiya yopiladi."),
            ("Xotiradagi bazada StaticPool nega?", ["Barcha sessiyalar bitta ulanishni ko'rishi uchun", "Tezlik", "Xavfsizlik", "Majburiy emas"], "Aks holda bo'sh baza."),
            ("Hamma bog'liqlikni almashtirsak xavf?", ["Xavfsizlik tekshiruvi testlanmay qoladi", "Hech qanday", "Testlar sekinlashadi", "Xato"], "Haqiqiy 401 testi ham kerak."),
            ("Endpoint kodi almashtirish uchun o'zgaradimi?", ["Yo'q", "Ha", "Faqat import", "Faqat dekorator"], "Injection."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi kitoblar CRUD'i uchun `conftest.py` yozing: `sessiya` fixture'i har test uchun yangi xotiradagi baza yaratsin, `mijoz` fixture'i esa `sessiya_olish` ni unga almashtirsin.",
    "2) SMS xizmati bog'liqligini soxtasiga almashtirib, ro'yxatdan o'tishda aynan bitta SMS to'g'ri raqamga yuborilganini testlang.",
]

EXTRA = [
    ("Bog'liqlikni almashtirish?", ["app.dependency_overrides", "app.mock", "Depends(test=True)", "monkeypatch faqat"], "Lug'at."),
    ("Test bazasi?", ["Xotiradagi SQLite", "Haqiqiy baza", "Fayl har doim", "Bazasiz"], "sqlite://."),
    ("Soxta xizmat foydasi?", ["Chaqiruvlarni tekshirish", "Tezroq internet", "Majburiy", "Kesh"], "Yozib boradi."),
    ("Tozalash?", ["dependency_overrides.clear()", "del app", "reset()", "Kerak emas"], "Har testdan keyin."),
    ("Haqiqiy xavfsizlik testi kerakmi?", ["Ha", "Yo'q", "Faqat prod'da", "Faqat qo'lda"], "401 ni ham."),
]
