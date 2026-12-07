"""108-mavzu: 4-loyiha — Onlayn do'kon (ko'p faylli tuzilma).

STYLE = 2: qayta yozilgan. Eski yakuniy kodda topilgan va tuzatilgan xatolar: istalgan odam begona buyurtmani raqami bo'yicha ko'rishi va
bekor qilishi mumkin edi (IDOR); email bo'yicha hamma buyurtmalar ochiq edi; ombor poygasi; `PATCH {"price": null}` -> 500; admin kalitining
standart qiymati va `!=` bilan solishtirish. Yakuniy kod: loyihalar/108/.
"""
from pathlib import Path

STYLE = 2

_D = Path(__file__).resolve().parent / "loyihalar" / "108"
_NOMLAR = [
    "app/__init__.py", "app/config.py", "app/database.py", "app/models.py", "app/deps.py", "app/notifications.py", "app/routers/__init__.py",
    "app/routers/products.py", "app/routers/orders.py", "app/main.py", "tests/__init__.py", "tests/conftest.py", "tests/test_products.py", "tests/test_orders.py",
]
_FAYLLAR = {n: (_D / n).read_text(encoding="utf8") for n in _NOMLAR}

TOPIC = {
    "id": 108,
    "group": "17-qism: Amaliy loyihalar",
    "title": "4-loyiha: Onlayn do'kon",
    "emoji": "🏬",
    "description": "Ko'p faylli ilova: APIRouter, umumiy bog'liqliklar, katalog, atomik buyurtma, begona buyurtmani himoyalash, fon vazifasi va to'liq test to'plami.",
}

LESSONS = [
    {
        "id": "108.1",
        "title": "Tuzilma, sozlamalar va admin kaliti",
        "body": [
            ("life", "Kichik do'konda bitta odam hammasini qiladi. Do'kon kattalashgach bo'limlar paydo bo'ladi: kassa, ombor, buxgalteriya. Kod ham shunday: bitta `main.py` endi torlik qiladi."),
            ("table", [
                ["Fayl", "Vazifasi"],
                ["`app/config.py`", "Sozlamalar (`.env` dan)"],
                ["`app/database.py`", "Engine va `SessionDep`"],
                ["`app/models.py`", "Jadvallar va so'rov/javob modellari"],
                ["`app/deps.py`", "Umumiy bog'liqliklar: admin, sahifalash"],
                ["`app/notifications.py`", "Xabar yuborish"],
                ["`app/routers/products.py`, `orders.py`", "Endpoint'lar"],
                ["`app/main.py`", "Hammasini ulaydi"],
                ["`tests/`", "Testlar"],
            ]),
            ("tip", "Importlar **bir tomonga** qaraydi: `main → routers → deps → database → config`. `database.py` hech qachon `routers` ni import qilmasin — aks holda doiraviy import xatosi (43.2). Papkalarda `__init__.py` bo'lsin, ilova `fastapi dev app/main.py` bilan ishga tushadi."),
            ("h3", "Admin kalitini tekshirish"),
            ("p", "Mahsulotni faqat admin qo'shadi. Hozircha oddiy yechim — maxfiy kalit `X-API-Key` header'ida. Ikki tuzoq bor: kalitni `==` bilan solishtirish va kalitga **standart qiymat** berish:"),
            ("code", {
                "code": '''from secrets import compare_digest
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import APIKeyHeader
from fastapi.testclient import TestClient
from pydantic import Field, SecretStr, ValidationError
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    admin_api_key: SecretStr = Field(min_length=20)


try:
    Settings()
except ValidationError as e:
    print("kalitsiz:", e.errors()[0]["type"])
settings = Settings(admin_api_key="juda-uzun-admin-kaliti-123")
api_key = APIKeyHeader(name="X-API-Key")


def require_admin(kalit: Annotated[str, Depends(api_key)]) -> None:
    togri = settings.admin_api_key.get_secret_value()
    if not compare_digest(kalit.encode(), togri.encode()):
        raise HTTPException(status_code=401, detail="Admin kaliti noto'g'ri")


app = FastAPI()


@app.post("/products", status_code=201, dependencies=[Depends(require_admin)])
def create_product():
    return {"ok": True}


mijoz = TestClient(app)
for h in [{}, {"X-API-Key": "admin-dev-key"}, {"X-API-Key": "juda-uzun-admin-kaliti-123"}]:
    r = mijoz.post("/products", headers=h)
    print(h, "->", r.status_code, r.json())
print(app.openapi()["components"]["securitySchemes"])''',
                "out": '''kalitsiz: missing
{} -> 401 {'detail': 'Not authenticated'}
{'X-API-Key': 'admin-dev-key'} -> 401 {'detail': "Admin kaliti noto'g'ri"}
{'X-API-Key': 'juda-uzun-admin-kaliti-123'} -> 201 {'ok': True}
{'APIKeyHeader': {'type': 'apiKey', 'in': 'header', 'name': 'X-API-Key'}}''',
                "lines": [(12, "Standart qiymat yo'q: kalit qo'yilmagan server umuman ishga tushmaydi (107.4)."),
                          (20, "`APIKeyHeader` — kalit yo'q bo'lsa o'zi 401 beradi va `/docs` da **Authorize** tugmasini chiqaradi."),
                          (25, "`compare_digest` — solishtirish vaqti kalitning nechta belgisi to'g'riligini oshkor qilmaydi (64-mavzu). `encode()` — unda lotin bo'lmagan belgi yuborilsa ham xato chiqmaydi."),
                          (32, "Natijasi kerak bo'lmagan bog'liqlik — dekoratorda (33-mavzu).")],
            }),
            ("summary", [
                "Katta ilova bo'limlarga bo'linadi; importlar bir tomonga qaraydi.",
                "Maxfiy kalitga standart qiymat yo'q; `compare_digest` bilan solishtiriladi.",
                "`APIKeyHeader` — 401 va hujjat tayyor.",
                "Keyingi dars: modellar va katalog.",
            ]),
        ],
        "exercises": [
            ("Kalitlarni vaqt sizdirmasdan solishtiruvchi funksiya?", ["compare_digest", "secrets.compare_digest"]),
            ("Header'dagi kalit uchun FastAPI xavfsizlik klassi?", ["APIKeyHeader"]),
        ],
        "quiz": [
            ("`database.py` `routers` ni import qilsa?", ["Doiraviy import xavfi", "Tezlashadi", "Farqi yo'q", "Majburiy"], "Bir tomonga."),
            ("Nega standart kalit xavfli?", ["Unutilsa ham ilova ishlayveradi", "Sekin", "Uzun", "Xavfli emas"], "Hammaga ma'lum."),
            ("`==` bilan solishtirish muammosi?", ["Vaqt orqali sizish", "Xato beradi", "Sekin", "Muammo yo'q"], "compare_digest."),
            ("Natijasi kerak bo'lmagan bog'liqlik qayerda?", ["dependencies=[...]", "return", "Body", "lifespan"], "Dekorator."),
            ("`__init__.py` nima uchun?", ["Papkani paket qiladi", "Ilovani yoqadi", "Baza", "Test"], "Import."),
        ],
    },
    {
        "id": "108.2",
        "title": "Katalog: narx, arxiv va cheklovlar",
        "body": [
            ("p", "Do'kon modellarida uch qaror bor. Birinchisi — **pul butun sonda** (so'm). `float` pul uchun yaramaydi:"),
            ("code", {
                "code": '''from decimal import Decimal

from sqlalchemy import CheckConstraint
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field, Session, SQLModel, create_engine

print("float:", 0.1 + 0.2, "| uch marta 1.1:", 1.1 * 3)
print("int (tiyin):", 10 + 20, "| Decimal:", Decimal("0.1") + Decimal("0.2"))


class Product(SQLModel, table=True):
    __table_args__ = (CheckConstraint("stock >= 0", name="ombor_manfiy_emas"), CheckConstraint("price > 0", name="narx_musbat"))
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: int
    stock: int = 0


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
for maydon in [{"price": 5000, "stock": 10}, {"price": 5000, "stock": -1}, {"price": 0}]:
    with Session(engine) as s:
        s.add(Product(name="Non", **maydon))
        try:
            s.commit()
            print(maydon, "-> saqlandi")
        except IntegrityError as e:
            print(maydon, "->", e.orig)''',
                "out": '''float: 0.30000000000000004 | uch marta 1.1: 3.3000000000000003
int (tiyin): 30 | Decimal: 0.3
{'price': 5000, 'stock': 10} -> saqlandi
{'price': 5000, 'stock': -1} -> CHECK constraint failed: ombor_manfiy_emas
{'price': 0} -> CHECK constraint failed: narx_musbat''',
                "lines": [(7, "Kasrlar ikkilik sanoqda aniq yozilmaydi — million so'rovda tiyinlar yig'ilib xato bo'ladi."),
                          (12, "Baza darajasidagi himoya: kodda xato bo'lsa ham ombor manfiyga tushmaydi. `name` — xato matnida tushunarli ko'rinadi."),
                          (28, "Pydantic tekshiruvi — birinchi chiziq, `CHECK` — oxirgi chiziq.")],
            }),
            ("p", "Ikkinchi qaror — mahsulot **o'chirilmaydi, arxivlanadi** (`is_active=False`): eski buyurtmalar unga bog'langan. Uchinchisi — buyurtma qatorida narx **nusxalanadi** (`unit_price`). Nega kerakligini ko'ramiz:"),
            ("code", {
                "code": '''from sqlmodel import Field, Session, SQLModel, create_engine, select


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: int
    is_active: bool = True


class OrderItem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    product_id: int = Field(foreign_key="product.id")
    quantity: int
    unit_price: int


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    non = Product(id=1, name="Non", price=5000)
    s.add(non)
    s.add(OrderItem(product_id=1, quantity=3, unit_price=non.price))
    s.commit()
    non.price = 9000
    non.is_active = False
    s.add(non)
    s.commit()
    item, p = s.exec(select(OrderItem, Product).join(Product)).one()
    print("mahsulot narxi bilan:", item.quantity * p.price, "| yozib qo'yilgan narx bilan:", item.quantity * item.unit_price)
    print("katalogda:", s.exec(select(Product.name).where(Product.is_active)).all(), "| buyurtmada:", p.name)''',
                "out": '''mahsulot narxi bilan: 27000 | yozib qo'yilgan narx bilan: 15000
katalogda: [] | buyurtmada: Non''',
                "lines": [(15, "Sotib olingan paytdagi narx."),
                          (29, "Narx oshdi: nusxalanmaganda mijozning **eski cheki** o'zgarib qolardi."),
                          (30, "Arxivlangan mahsulot katalogda yo'q, lekin buyurtma tarixida nomi ko'rinadi.")],
            }),
            ("p", "Ro'yxat endpoint'ida qidiruv, `max_price`, `in_stock` filtrlari va umumiy `Pagination` bog'liqligi (31-mavzu) bor. `PATCH` da `null` rad etiladi — 105.3 dagi validator bilan."),
            ("summary", [
                "Pul — butun son (yoki `Decimal`), hech qachon `float`.",
                "`CheckConstraint` — bazadagi oxirgi himoya.",
                "Mahsulot arxivlanadi; narx buyurtmaga nusxalanadi.",
                "Keyingi dars: buyurtma va ombor.",
            ]),
        ],
        "exercises": [
            ("Bazada \"stock >= 0\" shartini qo'yuvchi SQLAlchemy klassi?", ["CheckConstraint"]),
            ("Buyurtma qatorida sotib olingan paytdagi narx ustuni?", ["unit_price"]),
        ],
        "quiz": [
            ("Pul uchun yaramaydigan tur?", ["float", "int", "Decimal", "Hammasi yaraydi"], "Aniqlik."),
            ("Nega narx nusxalanadi?", ["Eski chek o'zgarmasin", "Tezlik", "SQL talabi", "Chiroy"], "Tarix."),
            ("Nega mahsulot o'chirilmaydi?", ["Buyurtmalar unga bog'langan", "Joy ko'p", "Sekin", "Taqiqlangan"], "Arxiv."),
            ("`CHECK` qachon foydali?", ["Kodda xato bo'lsa ham", "Faqat testda", "Faqat GET'da", "Hech qachon"], "Oxirgi chiziq."),
            ("`0.1 + 0.2 == 0.3`?", ["False", "True", "Xato", "None"], "float."),
        ],
    },
    {
        "id": "108.3",
        "title": "Buyurtma: hammasi yoki hech narsa",
        "body": [
            ("p", "Buyurtmada bir nechta mahsulot bo'ladi. Non yetarli, sut yetmaydi — nima qilamiz? To'g'ri javob: **hech narsa** o'zgarmaydi va 409. Har mahsulot atomik kamaytiriladi (106.3), hammasi bitta tranzaksiyada:"),
            ("code", {
                "code": '''from collections import Counter
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sqlalchemy.pool import StaticPool
from sqlmodel import Field as Ustun
from sqlmodel import Session, SQLModel, create_engine, select, update


class Product(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    name: str
    price: int
    stock: int


class Qator(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100)


class OrderCreate(BaseModel):
    items: list[Qator] = Field(min_length=1, max_length=20)


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add_all([Product(id=1, name="Non", price=5000, stock=10), Product(id=2, name="Sut", price=12000, stock=1)])
    s.commit()


def get_session():
    with Session(engine) as s:
        yield s


app = FastAPI()


@app.post("/orders", status_code=201)
def create_order(data: OrderCreate, s: Annotated[Session, Depends(get_session)]):
    kerak: Counter[int] = Counter()
    for q in data.items:
        kerak[q.product_id] += q.quantity
    total = 0
    for pid, soni in sorted(kerak.items()):
        r = s.exec(update(Product).where(Product.id == pid, Product.stock >= soni).values(stock=Product.stock - soni))
        product = s.get(Product, pid)
        if product is None:
            raise HTTPException(status_code=404, detail=f"Mahsulot topilmadi: {pid}")
        if r.rowcount == 0:
            raise HTTPException(status_code=409, detail=f"'{product.name}' yetarli emas")
        total += product.price * soni
    s.commit()
    return {"total": total}


mijoz = TestClient(app)
for items in [[(1, 2), (2, 1)], [(1, 2), (2, 1)], [(1, 6), (1, 6)], [(1, 1), (99, 1)], []]:
    r = mijoz.post("/orders", json={"items": [{"product_id": p, "quantity": n} for p, n in items]})
    with Session(engine) as s:
        ombor = dict(s.exec(select(Product.name, Product.stock)).all())
    print(items, "->", r.status_code, r.json().get("total") or r.json()["detail"] if r.status_code != 422 else "bo'sh ro'yxat", ombor)''',
                "out": '''[(1, 2), (2, 1)] -> 201 22000 {'Non': 8, 'Sut': 0}
[(1, 2), (2, 1)] -> 409 'Sut' yetarli emas {'Non': 8, 'Sut': 0}
[(1, 6), (1, 6)] -> 409 'Non' yetarli emas {'Non': 8, 'Sut': 0}
[(1, 1), (99, 1)] -> 404 Mahsulot topilmadi: 99 {'Non': 8, 'Sut': 0}
[] -> 422 bo'sh ro'yxat {'Non': 8, 'Sut': 0}''',
                "lines": [(45, "Bitta mahsulot ikki qatorda kelishi mumkin — avval qo'shamiz. Aks holda 6 + 6 = 12 ta, omborda esa 8."),
                          (49, "`sorted` — hamma so'rov mahsulotlarni **bir xil tartibda** qulflaydi. Tartib har xil bo'lsa, PostgreSQL'da ikki buyurtma bir-birini kutib qoladi (deadlock)."),
                          (55, "Istisno chiqdi: `commit` ga yetmadi, sessiya yopilganda nonning kamayishi ham **qaytariladi**."),
                          (57, "Yagona `commit` — eng oxirida.")],
            }),
            ("p", "Ikkinchi buyurtmaga qarang: non kamaytirilgan edi, lekin sut yetmadi — non 8 ligicha qoldi. Uchinchisida 12 so'raldi, 8 bor: 409."),
            ("idea", "Yakuniy kodda mahsulot `populate_existing=True` bilan qayta o'qiladi: `UPDATE` dan keyin sessiya xotirasidagi eski nusxa emas, bazadagi haqiqiy qiymat olinadi."),
            ("summary", [
                "Takror qatorlarni birlashtiring, keyin tekshiring.",
                "Atomik `UPDATE`lar + bitta `commit` = hammasi yoki hech narsa.",
                "Qulflash tartibi bir xil bo'lsin (`sorted`).",
                "Keyingi dars: buyurtmani begonalardan himoyalash.",
            ]),
        ],
        "exercises": [
            ("Ikki tranzaksiya bir-birini kutib qolishi nima deyiladi?", ["deadlock"]),
            ("Miqdorlarni yig'ish uchun `collections` klassi?", ["Counter"]),
        ],
        "quiz": [
            ("Sut yetmadi, non yetarli. Natija?", ["Hech narsa o'zgarmaydi, 409", "Non sotiladi", "500", "Sut manfiy bo'ladi"], "Tranzaksiya."),
            ("Takror qatorlar birlashtirilmasa?", ["Ombordan ortiq sotilishi yoki chalkash xato", "Tezroq", "404", "Farqi yo'q"], "Counter."),
            ("`sorted` nega?", ["Deadlock bo'lmasin", "Chiroyli", "Narx uchun", "Majburiy sintaksis"], "Bir xil tartib."),
            ("`commit` nechta va qayerda?", ["Bitta, oxirida", "Har mahsulotdan keyin", "Boshida", "Kerak emas"], "Atomiklik."),
            ("Istisno chiqsa kamaytirilgan ombor?", ["Qaytariladi", "Kam qoladi", "0 bo'ladi", "Xato"], "rollback."),
        ],
    },
    {
        "id": "108.4",
        "title": "Begona buyurtma: raqamni almashtirish hujumi",
        "body": [
            ("life", "Kiyimxonadagi raqamli jeton: paltoni **jeton** ko'rsatgan odam oladi. \"17-raqam meniki\" deyishning o'zi yetmaydi."),
            ("p", "Do'konimizda ro'yxatdan o'tish yo'q — mehmon ham buyurtma beradi. Avvalgi darsimiz kodida `GET /orders/{id}` hech narsani tekshirmasdi: 1, 2, 3 ... deb sanab, **hamma mijozning emaili va xaridlarini** ko'rish, hatto buyurtmasini bekor qilish mumkin edi. Yechim — har buyurtmaga maxfiy jeton:"),
            ("code", {
                "code": '''import hashlib
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
baza: dict[int, dict] = {}


def xesh(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


@app.post("/orders", status_code=201)
def create_order(email: str):
    token = secrets.token_urlsafe(24)
    oid = len(baza) + 1
    baza[oid] = {"email": email, "token_hash": xesh(token)}
    return {"id": oid, "token": token}


@app.get("/sodda/{order_id}")
def sodda(order_id: int):
    return baza[order_id]["email"]


def get_own_order(order_id: int, x_order_token: Annotated[str, Header()] = "") -> dict:
    order = baza.get(order_id)
    if order is None or not secrets.compare_digest(order["token_hash"], xesh(x_order_token)):
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return order


@app.get("/orders/{order_id}")
def read_order(order: Annotated[dict, Depends(get_own_order)]):
    return order["email"]


mijoz = TestClient(app)
ali = mijoz.post("/orders", params={"email": "ali@mail.uz"}).json()
vali = mijoz.post("/orders", params={"email": "vali@mail.uz"}).json()
print("hujumchi:", [mijoz.get(f"/sodda/{i}").json() for i in [1, 2]])
holatlar = {"tokensiz": {}, "o'z tokeni": {"X-Order-Token": ali["token"]}, "boshqa buyurtma tokeni": {"X-Order-Token": vali["token"]}}
for nom, h in holatlar.items():
    r = mijoz.get("/orders/1", headers=h)
    print(f"{nom}: {r.status_code} {r.json()}")
print("token uzunligi:", len(ali["token"]), "| bazada o'zi bormi:", ali["token"] in str(baza))''',
                "out": '''hujumchi: ['ali@mail.uz', 'vali@mail.uz']
tokensiz: 404 {'detail': 'Buyurtma topilmadi'}
o'z tokeni: 200 ali@mail.uz
boshqa buyurtma tokeni: 404 {'detail': 'Buyurtma topilmadi'}
token uzunligi: 32 | bazada o'zi bormi: False''',
                "lines": [(18, "Taxmin qilib bo'lmaydigan tasodifiy jeton. Mijozga **bir marta** — yaratishda beriladi, u brauzerda saqlaydi."),
                          (20, "Bazada jetonning o'zi emas, xeshi. Baza sizib chiqsa ham jetonlar ishlamaydi. (Jeton uzun va tasodifiy — SHA-256 yetadi; parolga esa Argon2 kerak.)"),
                          (31, "Yo'q buyurtma ham, begona buyurtma ham bir xil 404 — qaysi raqamlar borligi bilinmaydi."),
                          (44, "Himoyasiz endpoint'da oddiy sanash hamma emailni ochib berdi.")],
            }),
            ("table", [
                ["Kim", "Nima qila oladi"],
                ["Jeton egasi", "O'z buyurtmasini ko'rish va bekor qilish"],
                ["Admin (`X-API-Key`)", "Hamma buyurtmalar ro'yxati, email bo'yicha qidirish"],
                ["Boshqalar", "Hech narsa — 404"],
            ]),
            ("warn", "Raqam o'rniga UUID ishlatish — yaxshi, lekin **yetarli himoya emas**: manzil logda, brauzer tarixida, yuborilgan havolada qolishi mumkin. Egalik baribir tekshirilsin. Foydalanuvchi hisobi bor tizimda esa 107.5 dagi usul ishlatiladi."),
            ("summary", [
                "Har `/{id}` endpoint'ida savol: \"bu kimniki?\"",
                "Mehmon uchun — tasodifiy jeton, bazada faqat xeshi.",
                "Begona va yo'q resurs bir xil: 404.",
                "Ro'yxatlar faqat adminga.",
                "Keyingi dars: fon vazifasi va bekor qilish.",
            ]),
        ],
        "exercises": [
            ("Havolaga mos tasodifiy jeton yasovchi funksiya? (`secrets....`)", ["token_urlsafe", "secrets.token_urlsafe"]),
            ("Begona buyurtma so'ralganda qaytadigan kod?", ["404"]),
        ],
        "quiz": [
            ("IDOR'ning sababi?", ["Egalik tekshirilmagan", "SQL xato", "Parol kuchsiz", "HTTPS yo'q"], "ID almashtiriladi."),
            ("Jeton bazada qanday saqlanadi?", ["Xeshi", "Ochiq", "Saqlanmaydi", "Base64"], "Sizsa ham xavfsiz."),
            ("UUID egalik tekshiruvini almashtiradimi?", ["Yo'q", "Ha", "Faqat POST'da", "Faqat HTTPS'da"], "Havola sizishi mumkin."),
            ("Jeton mijozga necha marta ko'rsatiladi?", ["Bir marta", "Har so'rovda", "Hech qachon", "Faqat adminga"], "Yaratishda."),
            ("Nega jetonga SHA-256 yetadi, parolga esa yo'q?", ["Jeton uzun va tasodifiy", "Jeton qisqa", "Parol uzun", "Farqi yo'q"], "Taxmin qilib bo'lmaydi."),
        ],
    },
    {
        "id": "108.5",
        "title": "Fon vazifasi va bekor qilish",
        "body": [
            ("p", "Buyurtmadan keyin email yuboriladi. Uni kutib o'tirmaslik uchun `BackgroundTasks` (46-mavzu) ishlatamiz. Uch savolni sinab ko'ramiz: buyurtma rad etilsa xat ketadimi? Xat yuborishda xato bo'lsa nima bo'ladi?"),
            ("code", {
                "code": '''import logging

from fastapi import BackgroundTasks, FastAPI, HTTPException
from fastapi.testclient import TestClient

logging.disable(logging.CRITICAL)
yuborildi = []
smtp_ishlayapti = True


def send_email(kimga: str) -> None:
    if not smtp_ishlayapti:
        raise ConnectionError("SMTP ishlamayapti")
    yuborildi.append(kimga)


def notify(kimga: str) -> None:
    try:
        send_email(kimga)
    except Exception:
        logging.getLogger("dokon").exception("xat yuborilmadi: %s", kimga)


app = FastAPI()


@app.post("/orders", status_code=201)
def create_order(email: str, soni: int, background: BackgroundTasks, himoyali: bool = True):
    background.add_task(notify if himoyali else send_email, email)
    if soni > 10:
        raise HTTPException(status_code=409, detail="yetarli emas")
    return {"ok": True}


mijoz = TestClient(app)
print("oddiy:", mijoz.post("/orders", params={"email": "a@a.uz", "soni": 1}).status_code, yuborildi)
print("rad etildi:", mijoz.post("/orders", params={"email": "b@b.uz", "soni": 99}).status_code, yuborildi)
smtp_ishlayapti = False
print("xat xatosi (himoyali):", mijoz.post("/orders", params={"email": "c@c.uz", "soni": 1}).status_code)
try:
    mijoz.post("/orders", params={"email": "d@d.uz", "soni": 1, "himoyali": False})
except ConnectionError as e:
    print("himoyasiz: server tomonda istisno —", e)''',
                "out": '''oddiy: 201 ['a@a.uz']
rad etildi: 409 ['a@a.uz']
xat xatosi (himoyali): 201
himoyasiz: server tomonda istisno — SMTP ishlamayapti''',
                "lines": [(20, "Fon vazifasi ichidagi xato mijozga yetib bormaydi, shuning uchun uni o'zimiz **logga** yozamiz."),
                          (29, "Vazifa navbatga qo'yildi, lekin endpoint istisno bilan tugasa — bajarilmaydi."),
                          (37, "Ro'yxat o'zgarmadi: rad etilgan buyurtma uchun xat ketmadi."),
                          (43, "Javob allaqachon ketgan, lekin ushlanmagan xato serverda \"portladi\" (TestClient uni ko'rsatadi).")],
            }),
            ("warn", "`BackgroundTasks` server xotirasida yashaydi: server o'sha paytda o'chsa, xat **yo'qoladi**. Yo'qolishi mumkin bo'lmagan ish uchun navbat (Celery, ARQ) yoki bazadagi \"yuborilishi kerak\" jadvali (outbox) ishlatiladi. Vazifaga sessiya yoki model obyektini emas, oddiy qiymatlarni bering — sessiya yopilgan bo'lishi mumkin."),
            ("h3", "Bekor qilish — faqat bir marta"),
            ("p", "Bekor qilishda mahsulotlar omborga qaytadi. Tugma ikki marta bosilsa, ombor ikki marta oshib ketmasin. Avvalgi kodda 6 ta parallel so'rovning hammasi 200 bo'lishi mumkin edi. Holat o'zgarishini ham atomik qilamiz:"),
            ("code", {
                "code": '''import threading

from sqlmodel import Field, Session, SQLModel, create_engine, update


class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    status: str = "new"


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    stock: int


engine = create_engine("sqlite:///dokon.db")
tosiq = threading.Barrier(2)


def sodda(s: Session) -> str:
    order = s.get(Order, 1)
    if order.status != "new":
        return "409"
    tosiq.wait()
    order.status = "cancelled"
    s.exec(update(Product).values(stock=Product.stock + 5))
    s.commit()
    return "200"


def atomik(s: Session) -> str:
    tosiq.wait()
    r = s.exec(update(Order).where(Order.id == 1, Order.status == "new").values(status="cancelled"))
    if r.rowcount == 0:
        return "409"
    s.exec(update(Product).values(stock=Product.stock + 5))
    s.commit()
    return "200"


def ishga_tushir(usul, natija):
    with Session(engine) as s:
        natija.append(usul(s))


for usul in [sodda, atomik]:
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        s.add_all([Order(id=1), Product(id=1, stock=5)])
        s.commit()
    natija = []
    oqimlar = [threading.Thread(target=ishga_tushir, args=(usul, natija)) for _ in range(2)]
    [o.start() for o in oqimlar]
    [o.join() for o in oqimlar]
    with Session(engine) as s:
        print(f"{usul.__name__}: {sorted(natija)} ombor: 5 -> {s.get(Product, 1).stock}")
engine.dispose()''',
                "out": '''sodda: ['200', '200'] ombor: 5 -> 15
atomik: ['200', '409'] ombor: 5 -> 10''',
                "lines": [(21, "Ikkala so'rov ham `new` holatini ko'rdi."),
                          (26, "Ombor atomik oshirilsa ham foydasi yo'q: amal **ikki marta** bajarildi, 5 ta yo'q mahsulot paydo bo'ldi."),
                          (33, "Holatni o'zgartirish — qulf vazifasida: faqat **bittasi** `new → cancelled` qila oladi."),
                          (34, "Qolganlari 0 qator o'zgartiradi → 409.")],
            }),
            ("summary", [
                "Fon vazifasi: muvaffaqiyatdan keyin bajariladi, xatosini o'zi logga yozadi.",
                "Yo'qolmasligi kerak bo'lgan ish — navbat yoki outbox.",
                "Holat almashinuvi atomik: `WHERE status = 'new'`.",
                "Keyingi dars: to'liq kod va testlar.",
            ]),
        ],
        "exercises": [
            ("Endpoint istisno bilan tugasa, fon vazifasi bajariladimi? (ha/yo'q)", ["yo'q", "yoq"]),
            ("Holatni qulf kabi ishlatish uchun `WHERE` sharti: `status = '___'`", ["new"]),
        ],
        "quiz": [
            ("Fon vazifasida xato bo'lsa mijoz?", ["Javobni allaqachon olgan", "500 oladi", "Kutadi", "409 oladi"], "Keyin bajariladi."),
            ("Vazifaga nima beriladi?", ["Oddiy qiymatlar", "Sessiya", "Request", "Ochiq fayl"], "Sessiya yopiladi."),
            ("Server o'chsa navbatdagi BackgroundTasks?", ["Yo'qoladi", "Saqlanadi", "Boshqa serverga o'tadi", "Qayta urinadi"], "Xotirada."),
            ("Ikki parallel bekor (atomik)?", ["200 va 409", "200 va 200", "409 va 409", "500"], "Bittasi yutadi."),
            ("Outbox nima?", ["Yuborilishi kerak ishlar jadvali", "Email papkasi", "Log", "Kesh"], "Bazada."),
        ],
    },
    {
        "id": "108.6",
        "title": "To'liq kod va testlar",
        "body": [
            ("p", "Yakuniy loyiha — hamma fayllari bilan. Testlar ham bo'lingan: umumiy fixture'lar `conftest.py` da, mahsulot va buyurtma testlari alohida. Oxirida har himoyani o'chirib, testlar sezishini tekshiramiz:"),
            ("code", {
                "files": _FAYLLAR,
                "code": '''import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ORDERS, PRODUCTS, MODELS, DEPS = "app/routers/orders.py", "app/routers/products.py", "app/models.py", "app/deps.py"
buzishlar = {
    "asl": ("app/main.py", "", ""),
    "egalik yo'q": (ORDERS, "not secrets.compare_digest(order.token_hash, xesh(x_order_token))", "False"),
    "ro'yxat hammaga": (ORDERS, "response_model=list[OrderPublic], dependencies=[AdminDep]", "response_model=list[OrderPublic]"),
    "ombor sharti": (ORDERS, "Product.is_active, Product.stock >= soni", "Product.is_active"),
    "arxiv sotiladi": (ORDERS, "Product.is_active, Product.stock >= soni", "Product.stock >= soni"),
    "bekor sharti": (ORDERS, 'Order.id == order.id, Order.status == "new"', "Order.id == order.id"),
    "narx muzlamaydi": (ORDERS, "unit_price=product.price", "unit_price=0"),
    "null ruxsat": (MODELS, "if v is None:", "if False:"),
    "admin tekshiruvsiz": (DEPS, "if not compare_digest(kalit.encode(), togri.encode()):", "if False:"),
    "xat himoyasiz": ("app/notifications.py", "except Exception:", "except KeyError:"),
}


def sina(nom: str) -> str:
    fayl, eski, yangi = buzishlar[nom]
    papka = Path(f"nusxa_{list(buzishlar).index(nom)}")
    for qism in ["app", "tests"]:
        shutil.copytree(qism, papka / qism)
    matn = (papka / fayl).read_text(encoding="utf8")
    assert eski in matn, nom
    if eski:
        (papka / fayl).write_text(matn.replace(eski, yangi), encoding="utf8")
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-v", "-p", "no:cacheprovider", "-W", "ignore"], cwd=papka, capture_output=True, text=True, encoding="utf8")
    yiqildi = sorted({re.sub("test_", "", n) for n in re.findall(r"::(\\w+).* FAILED", p.stdout)})
    return f"{nom}: {yiqildi or re.findall(r'[0-9]+ passed', p.stdout)[0]}"


with ThreadPoolExecutor(4) as p:
    for qator in p.map(sina, buzishlar):
        print(qator)''',
                "out": '''asl: 15 passed
egalik yo'q: ['begona_buyurtma_404']
ro'yxat hammaga: ['admin_kaliti_shart']
ombor sharti: ['bittasi_yetmasa_hech_narsa_ozgarmaydi', 'parallel_buyurtma', 'takror_qatorlar_qoshiladi']
arxiv sotiladi: ['arxivlangan_korinmaydi']
bekor sharti: ['bekor_qilish', 'parallel_bekor_bir_marta']
narx muzlamaydi: ['narx_muzlaydi']
null ruxsat: ['patch_null_422']
admin tekshiruvsiz: ['admin_kaliti_shart']
xat himoyasiz: ['xat_ketmasa_ham_buyurtma_qabul']''',
                "lines": [(10, "Asl kod o'zgarishsiz tekshiriladi: solishtirish uchun asos."),
                          (11, "Aynan eski darsdagi xavfli xato. Endi uni test qo'riqlaydi."),
                          (26, "Har buzish alohida papkada, shuning uchun parallel ishlaydi."),
                          (39, "Asl kodda hamma test o'tdi; har buzish kamida bitta testni yiqitdi.")],
            }),
            ("shell", "python -c \"import secrets; print('ADMIN_API_KEY=' + secrets.token_urlsafe(32))\"\nfastapi dev app/main.py\npytest -q"),
            ("tip", "Birinchi buyruq chiqargan qatorni `.env` fayliga yozing — kalitsiz ilova ishga tushmaydi."),
            ("list", [
                "**Oson:** `POST /orders/{id}/pay` (`new → paid`); to'langanini bekor qilish — 409.",
                "**O'rta:** `GET /products?sort=price` va `sort=-price` (`Literal` bilan).",
                "**Qiyin:** `Idempotency-Key` header'i: tugma ikki marta bosilsa, ikkinchi so'rov **yangi buyurtma yaratmasin**, birinchisining javobini qaytarsin. Parallel test yozing.",
            ]),
            ("summary", [
                "Umumiy fixture'lar — `conftest.py`, testlar mavzu bo'yicha fayllarda.",
                "Har xavfsizlik qoidasi — test; har testni buzib sinang.",
                "Keyingi mavzu: 5-loyiha — async, rollar, WebSocket, migratsiya, Docker.",
            ]),
        ],
        "exercises": [
            ("Takror so'rovdan himoya qiluvchi header nomi?", ["Idempotency-Key"]),
            ("Fixture'lar umumiy fayli?", ["conftest.py"]),
        ],
        "quiz": [
            ("Testlar nega fayllarga bo'lingan?", ["Topish va yurgizish oson", "Tezroq", "Majburiy", "Import uchun"], "Tartib."),
            ("\"egalik yo'q\" buzishi nimani sinaydi?", ["IDOR himoyasini", "Tezlikni", "Narxni", "CORS'ni"], "108.4."),
            ("`Idempotency-Key` nima uchun?", ["Takror so'rov ikki marta bajarilmasin", "Parol", "Kesh", "Til"], "Ikki bosish."),
            ("To'langan buyurtmani bekor qilish?", ["409", "200", "404", "401"], "Holat to'qnashuvi."),
            ("`.env` git'ga?", ["Qo'shilmaydi", "Qo'shiladi", "Faqat mainga", "Farqi yo'q"], ".gitignore."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihani yozing, `.env` yarating, testlarni o'tkazing.",
    "2) `POST /orders/{id}/pay`: `new → paid` (atomik), to'langanni bekor qilish — 409; ikkala holatga test.",
    "3) O'zingizning eski loyihangizdagi har `/{id}` endpoint'ni tekshiring: kimniki ekani tekshiriladimi?",
]

EXTRA = [
    ("Pul turi?", ["int (so'm)", "float", "str", "bool"], "Aniq."),
    ("Bir mahsulot yetmasa?", ["Butun buyurtma rad, hech narsa o'zgarmaydi", "Qolgani sotiladi", "500", "Manfiy ombor"], "Tranzaksiya."),
    ("IDOR himoyasi?", ["Egalik tekshiruvi", "UUID yetadi", "HTTPS", "CORS"], "Kimniki?"),
    ("Fon vazifasi xatosi?", ["Ichida ushlab logga", "Mijozga 500", "E'tiborsiz", "Qayta urinish avtomatik"], "Javob ketgan."),
    ("Ikki marta bekor?", ["WHERE status='new'", "sleep", "async", "cache"], "Atomik."),
]
