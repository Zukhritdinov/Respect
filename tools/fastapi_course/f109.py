"""109-mavzu: 5-loyiha — Do'kon Pro (async, rollar, WebSocket, Alembic, Docker).

STYLE = 2: qayta yozilgan. Eski yakuniy kodda topilgan va tuzatilgan xatolar: parallel bekor qilishda ombor bir necha marta oshardi;
parallel ro'yxatdan o'tish va `PATCH {"price": null}` -> 500; Argon2 `async def` ichida serverni to'xtatardi; standart admin paroli va kalit;
SQLite'ga xos ulanish sozlamasi PostgreSQL'da xato berardi; WebSocket tokeni manzilda edi. Yakuniy kod: loyihalar/109/ (pytest bilan tekshiriladi).
Docker tekshirilmagan (muhitda yo'q) — darsda aytilgan.
"""
from pathlib import Path

STYLE = 2

_D = Path(__file__).resolve().parent / "loyihalar" / "109"
_NOMLAR = [
    "app/__init__.py", "app/config.py", "app/db.py", "app/models.py", "app/security.py", "app/deps.py", "app/live.py", "app/routers/__init__.py",
    "app/routers/auth.py", "app/routers/products.py", "app/routers/orders.py", "app/main.py", "alembic.ini", "migrations/env.py",
    "migrations/script.py.mako", "migrations/versions/0001_boshlangich.py", "pytest.ini", "tests/__init__.py", "tests/conftest.py",
    "tests/test_auth.py", "tests/test_orders.py", "tests/test_live.py", "tests/test_migratsiya.py",
]
_FAYLLAR = {n: (_D / n).read_text(encoding="utf8") for n in _NOMLAR}

_INI = "[alembic]\nscript_location = %(here)s/migrations\nprepend_sys_path = .\npath_separator = os\n"
_ENV = '''from alembic import context
from sqlmodel import SQLModel, create_engine

import models  # noqa: F401 - jadvallar metadata'ga yozilsin

engine = create_engine("sqlite:///dokon.db")
with engine.connect() as ulanish:
    context.configure(connection=ulanish, target_metadata=SQLModel.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
engine.dispose()
'''
_MODEL = '''from sqlmodel import Field, SQLModel


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
'''

TOPIC = {
    "id": 109,
    "group": "17-qism: Amaliy loyihalar",
    "title": "5-loyiha: Do'kon Pro",
    "emoji": "🏭",
    "description": "Async baza, rollar (RBAC), poygasiz buyurtmalar, jonli WebSocket, Alembic migratsiyalari, Docker va ishlab chiqarish ro'yxati. Kursning yakuniy loyihasi.",
}

LESSONS = [
    {
        "id": "109.1",
        "title": "Async baza va sozlamalar",
        "body": [
            ("life", "Oshpaz bitta qozon qaynashini kutib turmaydi: kutish paytida boshqa taomni boshlaydi. Async server ham bazadan javob **kutayotganda** boshqa so'rovlarga xizmat qiladi."),
            ("p", "4-loyihadagi do'konni professional darajaga olib chiqamiz:"),
            ("table", [
                ["4-loyiha", "5-loyiha"],
                ["Sinxron baza", "Async baza (`AsyncSession`)"],
                ["Bitta admin kaliti", "Foydalanuvchilar va rollar (JWT)"],
                ["`create_all`", "Alembic migratsiyalari"],
                ["Xabar yo'q", "WebSocket orqali jonli xabar"],
                ["Qo'lda ishga tushirish", "Docker"],
            ]),
            ("p", "Async bazaning eng ko'p uchraydigan xatosi: `commit` dan keyin obyekt maydonini o'qish. Standart holatda `commit` obyektni \"eskirgan\" deb belgilaydi va keyingi o'qishda **yashirin so'rov** yuborilishi kerak — async'da bu mumkin emas:"),
            ("code", {
                "code": '''import asyncio

from sqlalchemy.exc import StatementError
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel import Field, SQLModel, select
from sqlmodel.ext.asyncio.session import AsyncSession


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str


async def main():
    engine = create_async_engine("sqlite+aiosqlite://")
    async with engine.begin() as ulanish:
        await ulanish.run_sync(SQLModel.metadata.create_all)

    for eskirsin in [True, False]:
        SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=eskirsin)
        async with SessionLocal() as s:
            p = Product(name="Non")
            s.add(p)
            await s.commit()
            try:
                print("expire_on_commit =", eskirsin, "->", p.id, p.name)
            except StatementError as e:
                print("expire_on_commit =", eskirsin, "->", type(e.orig).__name__)

    async with SessionLocal() as s:
        print((await s.exec(select(Product.name))).all())
    await engine.dispose()


asyncio.run(main())''',
                "out": '''expire_on_commit = True -> MissingGreenlet
expire_on_commit = False -> 2 Non
['Non', 'Non']''',
                "lines": [(15, "`sqlite+aiosqlite` — async drayver. PostgreSQL uchun `postgresql+asyncpg://...`."),
                          (17, "`create_all` sinxron funksiya — `run_sync` uni async ulanishda bajaradi."),
                          (20, "Loyihamizda `expire_on_commit=False`: obyekt `commit` dan keyin ham o'qiladi."),
                          (26, "`True` bo'lganda shu qator yashirin so'rov yubormoqchi bo'ldi — xato."),
                          (31, "`await` **qavs ichida**: avval natija kutiladi, keyin `.all()`.")],
            }),
            ("warn", "Async faqat **kutish** bo'lgan ishni tezlashtiradi (baza, tarmoq). Hisob-kitob (parol xeshi, rasm) `async def` ichida butun serverni to'xtatadi — keyingi darsda o'lchaymiz."),
            ("p", "Sozlamalar 107.4 dagidek: `secret_key` va `admin_password` majburiy, standart qiymatsiz. SQLite'ga xos sozlamalar (tashqi kalit, kutish vaqti) faqat `engine.dialect.name == \"sqlite\"` bo'lganda qo'yiladi — avvalgi kodda ular doim berilgan va PostgreSQL'da xato chiqargan bo'lardi."),
            ("summary", [
                "Async kutishni tezlashtiradi, hisoblashni emas.",
                "`AsyncSession` + `expire_on_commit=False`.",
                "`(await s.exec(...)).all()` — qavsga e'tibor.",
                "Bazaga xos sozlamani dialektga qarab qo'ying.",
                "Keyingi dars: rollar.",
            ]),
        ],
        "exercises": [
            ("Async sessiyada `commit` dan keyin obyekt eskirmasligi uchun parametr? (`...=False`)", ["expire_on_commit", "expire_on_commit=False"]),
            ("SQLite uchun async drayver nomi?", ["aiosqlite"]),
        ],
        "quiz": [
            ("Async nimani tezlashtiradi?", ["Kutishni", "Hisoblashni", "Diskni", "Hammasini"], "I/O."),
            ("`MissingGreenlet` sababi (bu misolda)?", ["Eskirgan maydonni yashirin o'qish", "Paket yo'q", "Parol", "SQL xato"], "expire_on_commit."),
            ("`create_all` async engine'da?", ["run_sync orqali", "await create_all", "Mumkin emas", "print bilan"], "Sinxron funksiya."),
            ("PostgreSQL async drayveri?", ["asyncpg", "aiosqlite", "requests", "pymysql"], "postgresql+asyncpg."),
            ("SQLite PRAGMA'si PostgreSQL'da?", ["Qo'yilmasligi kerak", "Kerak", "Farqi yo'q", "Majburiy"], "Dialektga qarab."),
        ],
    },
    {
        "id": "109.2",
        "title": "Rollar (RBAC) va parol xeshi",
        "body": [
            ("p", "Uch rol: `customer`, `manager`, `admin`. Rol **tokenda emas, bazada**: token 30 daqiqa yashaydi, rol esa hozir olib qo'yilishi mumkin. Har so'rovda bazadan o'qiymiz:"),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

Rol = Literal["customer", "manager", "admin"]
baza: dict[str, Rol] = {"ali": "customer", "vali": "manager", "boss": "admin"}
app = FastAPI()


def joriy(x_kim: Annotated[str | None, Header()] = None) -> str:
    if x_kim not in baza:
        raise HTTPException(status_code=401)
    return x_kim


CurrentUser = Annotated[str, Depends(joriy)]


def require_roles(*rollar: Rol):
    def tekshir(user: CurrentUser) -> str:
        if baza[user] not in rollar:
            raise HTTPException(status_code=403, detail="Bu amal uchun ruxsatingiz yo'q")
        return user

    return tekshir


Staff = Annotated[str, Depends(require_roles("manager", "admin"))]
AdminOnly = Annotated[str, Depends(require_roles("admin"))]


class RoleUpdate(BaseModel):
    role: Rol


@app.post("/products", status_code=201)
def create_product(staff: Staff):
    return {"qoshdi": staff}


@app.patch("/users/{nom}/role")
def set_role(nom: str, data: RoleUpdate, admin: AdminOnly):
    if nom == admin and data.role != "admin":
        raise HTTPException(status_code=409, detail="O'z rolingizni olib tashlay olmaysiz")
    baza[nom] = data.role


mijoz = TestClient(app)


def qosh(kim):
    return mijoz.post("/products", headers={"X-Kim": kim} if kim else {}).status_code


def rol(kim, nom, yangi):
    return mijoz.patch(f"/users/{nom}/role", json={"role": yangi}, headers={"X-Kim": kim}).status_code


print("mahsulot qo'shish:", {k: qosh(k) for k in [None, "ali", "vali", "boss"]})
print("ali o'zini admin qilmoqchi:", rol("ali", "ali", "admin"))
print("boss alini manager qildi:", rol("boss", "ali", "manager"), "-> ali qo'shadi:", qosh("ali"))
print("boss valini tushirdi:", rol("boss", "vali", "customer"), "-> vali qo'shadi:", qosh("vali"))
print("noma'lum rol:", rol("boss", "ali", "podshoh"), "| o'zini tushirish:", rol("boss", "boss", "customer"))''',
                "out": '''mahsulot qo'shish: {None: 401, 'ali': 403, 'vali': 201, 'boss': 201}
ali o'zini admin qilmoqchi: 403
boss alini manager qildi: 200 -> ali qo'shadi: 201
boss valini tushirdi: 200 -> vali qo'shadi: 403
noma'lum rol: 422 | o'zini tushirish: 409''',
                "lines": [(7, "`Literal` — noma'lum rol 422; hujjatda ham ro'yxat ko'rinadi."),
                          (12, "O'rinbosar kirish tekshiruvi (haqiqiysida JWT). Muhimi — rolni **bazadan** olamiz."),
                          (21, "Fabrika: rollar ro'yxatini olib, tekshiruvchi bog'liqlik qaytaradi (62.1)."),
                          (45, "Oxirgi admin o'zini tushirib, tizimni boshqaruvsiz qoldirmasin."),
                          (64, "Rol olib qo'yildi — keyingi so'rovdayoq kuchga kirdi. Rol token ichida bo'lganda 30 daqiqa ishlayverardi.")],
            }),
            ("h3", "Xeshlash serverni to'xtatmasin"),
            ("code", {
                "code": '''import asyncio
import time

from fastapi.concurrency import run_in_threadpool
from pwdlib import PasswordHash

ph = PasswordHash.recommended()


async def togridan():
    ph.hash("parol1234")


async def oqimda():
    await run_in_threadpool(ph.hash, "parol1234")


async def eng_uzun_toxtash(ish) -> float:
    toxtashlar, tugadi = [], asyncio.Event()

    async def yurak():
        oxirgi = time.perf_counter()
        while not tugadi.is_set():
            await asyncio.sleep(0.005)
            hozir = time.perf_counter()
            toxtashlar.append(hozir - oxirgi)
            oxirgi = hozir

    vazifa = asyncio.create_task(yurak())
    await asyncio.sleep(0.02)
    for _ in range(8):
        await ish()
    tugadi.set()
    await vazifa
    return max(toxtashlar)


async def main():
    a = await eng_uzun_toxtash(togridan)
    b = await eng_uzun_toxtash(oqimda)
    print("to'g'ridan chaqirilganda server ancha uzoq qotadimi:", a > 2 * b)


asyncio.run(main())''',
                "out": '''to'g'ridan chaqirilganda server ancha uzoq qotadimi: True''',
                "lines": [(11, "`async def` ichida oddiy chaqiruv: Argon2 tugaguncha event loop hech kimga xizmat qilmaydi."),
                          (15, "Alohida oqimda: event loop bo'sh, boshqa so'rovlar davom etadi (2.7)."),
                          (21, "\"Yurak urishi\" — har 5 ms da tekshiradi; server qotsa, oraliq uzayadi."),
                          (41, "8 ta odam ketma-ket kirsa, avvalgi kod serverni shuncha vaqt **butunlay** to'xtatardi.")],
            }),
            ("summary", [
                "Rol bazadan o'qiladi — o'zgarish darhol kuchga kiradi.",
                "`require_roles(...)` — bog'liqlik fabrikasi.",
                "`async def` da og'ir hisob — `run_in_threadpool`.",
                "Birinchi admin ishga tushishda yaratiladi, paroli majburiy sozlama.",
                "Keyingi dars: poygasiz buyurtma.",
            ]),
        ],
        "exercises": [
            ("Bloklovchi funksiyani oqimda bajaruvchi FastAPI yordamchisi?", ["run_in_threadpool"]),
            ("Rollar asosidagi ruxsat qisqartmasi?", ["RBAC"]),
        ],
        "quiz": [
            ("Nega rol token ichida emas?", ["Darhol olib qo'yish uchun", "Token uzun", "Xavfsiz emas o'qish", "Tezlik"], "Bazadan."),
            ("`Literal` rol uchun foydasi?", ["Noma'lumi 422", "Tezlik", "Tarjima", "Shifr"], "Tekshiruv."),
            ("Argon2 to'g'ridan `async def` da?", ["Butun server qotadi", "Tezroq", "Xato", "Farqi yo'q"], "Event loop."),
            ("Admin o'z rolini tushirsa?", ["409", "200", "403", "500"], "Boshqaruvsiz qolmasin."),
            ("Token to'g'ri, rol yetmaydi?", ["403", "401", "404", "422"], "Ruxsat."),
        ],
    },
    {
        "id": "109.3",
        "title": "Parallel buyurtma va bekor qilish",
        "body": [
            ("p", "\"Async — bitta oqim, demak poyga bo'lmaydi\" — **noto'g'ri**. Har `await` da boshqa so'rov aralashishi mumkin. 10 xaridor 3 ta mahsulotni bir vaqtda oladi:"),
            ("code", {
                "code": '''import asyncio

from sqlalchemy import event
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel import Field, SQLModel, update
from sqlmodel.ext.asyncio.session import AsyncSession


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    stock: int


engine = create_async_engine("sqlite+aiosqlite:///dokon.db")
event.listen(engine.sync_engine, "connect", lambda u, _: u.execute("PRAGMA busy_timeout = 15000"))
SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def sodda(tosiq: asyncio.Barrier) -> str:
    async with SessionLocal() as s:
        p = await s.get(Product, 1)
        if p.stock < 1:
            return "409"
        await tosiq.wait()
        p.stock -= 1
        await s.commit()
        return "201"


async def atomik(tosiq: asyncio.Barrier) -> str:
    async with SessionLocal() as s:
        await tosiq.wait()
        r = await s.exec(update(Product).where(Product.id == 1, Product.stock >= 1).values(stock=Product.stock - 1))
        if r.rowcount == 0:
            return "409"
        await s.commit()
        return "201"


async def main():
    for usul in [sodda, atomik]:
        async with engine.begin() as u:
            await u.run_sync(SQLModel.metadata.drop_all)
            await u.run_sync(SQLModel.metadata.create_all)
        async with SessionLocal() as s:
            s.add(Product(id=1, stock=3))
            await s.commit()
        tosiq = asyncio.Barrier(10)
        natija = await asyncio.gather(*(usul(tosiq) for _ in range(10)))
        async with SessionLocal() as s:
            print(f"{usul.__name__}: sotildi {natija.count('201')}, rad {natija.count('409')}, qoldiq {(await s.get(Product, 1)).stock}")
    await engine.dispose()


asyncio.run(main())''',
                "out": '''sodda: sotildi 10, rad 0, qoldiq 2
atomik: sotildi 3, rad 7, qoldiq 0''',
                "lines": [(15, "SQLite bir vaqtda bitta yozuvchi: qolganlar 15 soniyagacha navbat kutsin."),
                          (21, "`await` — boshqaruv boshqa vazifaga o'tishi mumkin bo'lgan nuqta."),
                          (25, "Hammasi 3 ni ko'rib, 2 ni yozdi: 10 ta sotildi, hisobda esa 2 ta qoldi."),
                          (33, "Shart va kamaytirish bitta SQL buyrug'ida — baza navbatni o'zi tartibga soladi."),
                          (48, "`asyncio.Barrier` — o'ntasini aynan bir joyda to'plab, poygani aniq ko'rsatadi.")],
            }),
            ("p", "Bekor qilish ham xuddi 108.5 dagidek: `UPDATE order SET status='cancelled' WHERE id=... AND status='new'`. Avvalgi darsimizdagi kodda 6 ta parallel bekor qilish so'rovining **hammasi** 200 qaytargan va ombor 5 o'rniga 15 bo'lib qolgan edi."),
            ("table", [
                ["Savol", "Javob"],
                ["Bir nechta mahsulot", "`sorted` tartibda, bitta tranzaksiya (108.3)"],
                ["Boshqaning buyurtmasi", "Mijozga 404, xodimga 200 (`VisibleOrder` bog'liqligi)"],
                ["Ro'yxatlar", "Mijoz — `/orders/my`, xodim — `/orders` (sahifalash bilan)"],
                ["Yo'llar tartibi", "`/orders/my` `/orders/{order_id}` dan **oldin** (4.2)"],
            ]),
            ("tip", "`UPDATE ... WHERE` yetmaydigan murakkab holatda PostgreSQL'da qatorni qulflab o'qish mumkin: `select(...).with_for_update()`. SQLite buni e'tiborsiz qoldiradi."),
            ("summary", [
                "Async kodda ham poyga bor: har `await` — xavfli nuqta.",
                "Atomik `UPDATE ... WHERE` + `rowcount` hamma joyda.",
                "Poygani `Barrier` va `gather` bilan sinang.",
                "Keyingi dars: jonli xabarlar.",
            ]),
        ],
        "exercises": [
            ("Async vazifalarni bir nuqtada to'plovchi klass? (`asyncio....`)", ["Barrier", "asyncio.Barrier"]),
            ("PostgreSQL'da qatorni qulflab o'qish metodi? (`.____()`)", ["with_for_update", "with_for_update()"]),
        ],
        "quiz": [
            ("Async bitta oqimda. Poyga bormi?", ["Ha, har await'da", "Yo'q", "Faqat Windows'da", "Faqat PostgreSQL'da"], "Navbat almashadi."),
            ("`/orders/my` qayerda yoziladi?", ["/orders/{id} dan oldin", "Keyin", "Farqi yo'q", "main.py da"], "4.2."),
            ("Boshqa mijoz buyurtmasi?", ["404", "403", "200", "401"], "Borligi ham sir."),
            ("6 ta parallel bekor, to'g'ri natija?", ["1 ta 200, 5 ta 409", "6 ta 200", "6 ta 409", "500"], "Atomik holat."),
            ("SQLite'da bir vaqtda yozuvchilar?", ["1", "10", "Cheksiz", "CPU soni"], "busy_timeout."),
        ],
    },
    {
        "id": "109.4",
        "title": "WebSocket: menejerga jonli xabar",
        "body": [
            ("p", "Yangi buyurtma kelganda menejer sahifani yangilamasdan ko'rsin. WebSocket (71-mavzu) kerak, lekin ikki xavf bor. Birinchisi — **tokenni manzilga yozish** (`/ws?token=...`): manzillar server va proksi loglarida qoladi. Brauzer WebSocket'ga `Authorization` header'i qo'sha olmaydi, shuning uchun tokenni **birinchi xabar** qilib yuboramiz:"),
            ("code", {
                "code": '''import asyncio

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.testclient import TestClient

TOKENLAR = {"t-vali": "manager", "t-ali": "customer"}
app = FastAPI()


@app.websocket("/ws/orders")
async def orders_feed(ws: WebSocket):
    await ws.accept()
    rol = None
    try:
        async with asyncio.timeout(0.3):
            xabar = await ws.receive_json()
        rol = TOKENLAR.get(str(xabar["token"]))
    except WebSocketDisconnect:
        return
    except (TimeoutError, ValueError, KeyError, TypeError):
        pass
    if rol not in ("manager", "admin"):
        await ws.close(code=1008)
        return
    await ws.send_json({"event": "tayyor"})
    await ws.close()


mijoz = TestClient(app)
for nom, xabar in [("menejer", '{"token": "t-vali"}'), ("mijoz", '{"token": "t-ali"}'), ("JSON emas", "salom"), ("token yo'q", "{}"), ("jim turibdi", None)]:
    with mijoz.websocket_connect("/ws/orders") as ws:
        if xabar:
            ws.send_text(xabar)
        try:
            print(f"{nom}: {ws.receive_json()}")
        except WebSocketDisconnect as e:
            print(f"{nom}: yopildi, kod {e.code}")''',
                "out": '''menejer: {'event': 'tayyor'}
mijoz: yopildi, kod 1008
JSON emas: yopildi, kod 1008
token yo'q: yopildi, kod 1008
jim turibdi: yopildi, kod 1008''',
                "lines": [(12, "Avval ulanishni qabul qilamiz — xabar olish uchun shart."),
                          (15, "Jim turgan ulanish cheksiz joy band qilmasin: loyihada 5 soniya, misolda 0.3."),
                          (20, "Buzuq JSON — `ValueError`, token yo'q — `KeyError`, JSON ro'yxat bo'lsa — `TypeError`. Hech biri serverni yiqitmaydi."),
                          (23, "`1008` — \"qoida buzildi\" kodi.")],
            }),
            ("h3", "Sekin mijoz hammani kuttirmasin"),
            ("p", "Ikkinchi xavf: xabar tarqatishda bitta \"osilib qolgan\" brauzer. Xabarlarni **parallel** va vaqt chegarasi bilan yuboramiz:"),
            ("code", {
                "code": '''import asyncio
import time


class SoxtaWS:
    def __init__(self, nom: str, kechikish: float = 0, xato: bool = False):
        self.nom, self.kechikish, self.xato, self.oldi = nom, kechikish, xato, False

    async def send_json(self, xabar: dict) -> None:
        if self.xato:
            raise RuntimeError("ulanish uzilgan")
        await asyncio.sleep(self.kechikish)
        self.oldi = True


async def sodda(active: set, xabar: dict) -> None:
    for ws in list(active):
        try:
            await ws.send_json(xabar)
        except Exception:
            active.discard(ws)


async def togri(active: set, xabar: dict) -> None:
    async def yubor(ws) -> None:
        try:
            async with asyncio.timeout(0.2):
                await ws.send_json(xabar)
        except Exception:
            active.discard(ws)

    await asyncio.gather(*(yubor(ws) for ws in list(active)))


async def main():
    for usul in [sodda, togri]:
        active = {SoxtaWS("a"), SoxtaWS("b"), SoxtaWS("uzilgan", xato=True), SoxtaWS("osilgan", kechikish=1)}
        boshi = time.perf_counter()
        await usul(active, {"event": "order_created"})
        sek = time.perf_counter() - boshi
        print(f"{usul.__name__}: 0.6 soniyadan tezmi: {sek < 0.6} | ro'yxatda qoldi: {sorted(w.nom for w in active)}")


asyncio.run(main())''',
                "out": '''sodda: 0.6 soniyadan tezmi: False | ro'yxatda qoldi: ['a', 'b', 'osilgan']
togri: 0.6 soniyadan tezmi: True | ro'yxatda qoldi: ['a', 'b']''',
                "lines": [(18, "Ketma-ket: \"osilgan\" mijoz tugaguncha hamma kutadi."),
                          (27, "Har mijozga alohida vaqt chegarasi. `TimeoutError` ham `Exception` — sekin mijoz ro'yxatdan chiqariladi."),
                          (32, "`gather` — hammasiga bir vaqtda."),
                          (36, "Haqiqiy WebSocket o'rnida soxtasi: kechikish va uzilishni aniq boshqaramiz.")],
            }),
            ("warn", "Ulanishlar ro'yxati **bitta jarayon xotirasida**. 2 worker bo'lsa, birinchisiga kelgan buyurtma ikkinchisidagi menejerga yetmaydi (92-mavzu). Yechim — Redis Pub/Sub. Bundan tashqari, rol olib qo'yilsa ham **ochiq** ulanish yopilmaydi: muhim tizimda uni vaqti-vaqti bilan qayta tekshiring."),
            ("p", "Loyihada `broadcast` `BackgroundTasks` ichida chaqiriladi: buyurtma beruvchi menejerlarning internetini kutmaydi."),
            ("summary", [
                "Token manzilda emas — birinchi xabarda, vaqt chegarasi bilan.",
                "Buzuq birinchi xabar — 1008, server yiqilmaydi.",
                "Tarqatish: `gather` + har mijozga `timeout`.",
                "Ko'p worker — Redis Pub/Sub.",
                "Keyingi dars: migratsiyalar.",
            ]),
        ],
        "exercises": [
            ("\"Qoida buzildi\" WebSocket yopilish kodi?", ["1008"]),
            ("Vaqt chegarasi uchun kontekst menejeri? (`asyncio....`)", ["timeout", "asyncio.timeout"]),
        ],
        "quiz": [
            ("Token nega manzilda bo'lmasin?", ["Loglarda qoladi", "Uzun", "Taqiqlangan", "Sekin"], "Sizadi."),
            ("Birinchi xabarni cheksiz kutish xavfi?", ["Jim ulanishlar joy band qiladi", "Xato", "Yo'q", "Tez"], "Timeout."),
            ("Sekin mijoz ketma-ket tarqatishda?", ["Hammani kuttiradi", "O'zi kutadi", "Uziladi", "Farqi yo'q"], "gather."),
            ("2 worker'da xabar?", ["Boshqa worker mijozlariga yetmaydi", "Yetadi", "Ikki marta", "Xato"], "Alohida xotira."),
            ("Buzuq JSON kelsa?", ["1008 bilan yopiladi", "Server to'xtaydi", "E'tiborsiz", "200"], "ValueError ushlangan."),
        ],
    },
    {
        "id": "109.5",
        "title": "Alembic: bazani xavfsiz o'zgartirish",
        "body": [
            ("life", "Ishlab turgan do'konni ta'mirlash: yopmasdan, molni yo'qotmasdan, har ish raqamlangan daftarga yozilib va kerak bo'lsa orqaga qaytariladigan qilib."),
            ("p", "`create_all` faqat **yo'q** jadvalni yaratadi; mavjud jadvalga ustun qo'shmaydi. Bazani o'chirib qayta yaratish esa ma'lumotni yo'q qiladi. Alembic har o'zgarishni **migratsiya** fayli qiladi. Quyida haqiqiy `alembic` buyruqlari ishga tushiriladi:"),
            ("code", {
                "files": {"alembic.ini": _INI, "migrations/env.py": _ENV, "migrations/script.py.mako": _FAYLLAR["migrations/script.py.mako"], "migrations/versions/README.txt": "migratsiyalar shu yerda\n", "models.py": _MODEL},
                "code": '''import os
import re
import sqlite3
import subprocess
import sys
from contextlib import closing
from pathlib import Path

MUHIT = os.environ | {"PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}


def alembic(*buyruq: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "alembic", *buyruq], env=MUHIT, capture_output=True, text=True, encoding="utf8")


def amallar(raqam: str) -> list[str]:
    matn = next(Path("migrations/versions").glob(f"{raqam}_*.py")).read_text(encoding="utf8").split("def downgrade")[0]
    return re.findall(r"(?:batch_op|op)\\.(create_table|add_column|drop_column|alter_column)\\([^\\n']*'(\\w+)'", matn)


def ustunlar() -> list[str]:
    with closing(sqlite3.connect("dokon.db")) as b:
        return [q[1] for q in b.execute("PRAGMA table_info(product)")]


def model(yangi_qator: str) -> None:
    with open("models.py", "a", encoding="utf8") as f:
        f.write(f"    {yangi_qator}\\n")


alembic("revision", "--autogenerate", "--rev-id", "0001", "-m", "jadval")
alembic("upgrade", "head")
print("0001:", amallar("0001"), ustunlar())
with closing(sqlite3.connect("dokon.db")) as b:
    b.execute("INSERT INTO product (name) VALUES ('Non')")
    b.commit()

model("description: str | None = None")
alembic("revision", "--autogenerate", "--rev-id", "0002", "-m", "tavsif")
print("0002:", amallar("0002"), "| chiqish kodi:", alembic("upgrade", "head").returncode, ustunlar())

model("price: int")
alembic("revision", "--autogenerate", "--rev-id", "0003", "-m", "narx")
p = alembic("upgrade", "head")
print("0003 majburiy ustun:", p.returncode, re.findall(r"sqlite3[.]\\w+\\) (.+)", p.stderr)[:1])

fayl = next(Path("migrations/versions").glob("0003_*.py"))
fayl.write_text(fayl.read_text(encoding="utf8").replace("nullable=False", "nullable=False, server_default='1000'"), encoding="utf8")
print("0003 standart qiymat bilan:", alembic("upgrade", "head").returncode, ustunlar())
with closing(sqlite3.connect("dokon.db")) as b:
    print("eski qator:", b.execute("SELECT name, price FROM product").fetchall())
print("orqaga:", alembic("downgrade", "0001").returncode, ustunlar())''',
                "out": '''0001: [('create_table', 'product')] ['id', 'name']
0002: [('add_column', 'description')] | chiqish kodi: 0 ['id', 'name', 'description']
0003 majburiy ustun: 1 ['Cannot add a NOT NULL column with default value NULL']
0003 standart qiymat bilan: 0 ['id', 'name', 'description', 'price']
eski qator: [('Non', 1000)]
orqaga: 0 ['id', 'name']''',
                "lines": [(31, "`--autogenerate` — modellar bilan bazani solishtirib, farqni faylga yozadi."),
                          (32, "`upgrade head` — hamma yangi migratsiyalarni tartib bilan bajaradi."),
                          (38, "Ixtiyoriy ustun — xavfsiz: eski qatorlarda `NULL` bo'ladi."),
                          (42, "**Majburiy** ustun — jadvalda qator bor, unga nima yozilsin? Migratsiya yiqiladi. Bo'sh test bazasida buni sezmaysiz!"),
                          (48, "`server_default` — eski qatorlar uchun qiymat."),
                          (52, "Orqaga qaytish: ustunlar olib tashlanadi — ulardagi **ma'lumot ham** yo'qoladi.")],
            }),
            ("list", [
                "Avtomatik migratsiyani **doim o'qing**: nom o'zgarishini u \"o'chirish + qo'shish\" deb yozadi — ma'lumot yo'qoladi.",
                "Qo'llangan migratsiyani tahrirlamang — yangisini yozing.",
                "Migratsiya fayllari git'da turadi; ishlab chiqarishda avval **zaxira nusxa**.",
                "`alembic check` — \"modellar migratsiyalarga mosmi?\" Uni testga qo'shing (loyihada `test_migratsiya.py`).",
            ]),
            ("tip", "Loyihada `env.py` async yozilgan (o'sha `make_engine` ishlatiladi) va `lifespan` da endi `create_all` yo'q: jadvallarni faqat Alembic boshqaradi. Testlarda esa tezlik uchun `create_all` qolgan — mosligini `alembic check` kafolatlaydi."),
            ("summary", [
                "`create_all` mavjud jadvalni o'zgartirmaydi — Alembic kerak.",
                "`revision --autogenerate` → o'qish → `upgrade head`.",
                "Majburiy yangi ustunga `server_default`.",
                "`downgrade` ma'lumotni ham yo'qotishi mumkin.",
                "Keyingi dars: Docker va ishlab chiqarish.",
            ]),
        ],
        "exercises": [
            ("Hamma yangi migratsiyalarni qo'llash buyrug'i? (`alembic ...`)", ["upgrade head", "alembic upgrade head"]),
            ("Eski qatorlarga qiymat beruvchi ustun parametri?", ["server_default"]),
        ],
        "quiz": [
            ("`create_all` mavjud jadvalga ustun qo'shadimi?", ["Yo'q", "Ha", "Faqat SQLite'da", "Faqat PostgreSQL'da"], "Alembic."),
            ("Majburiy ustun, jadvalda qatorlar bor?", ["server_default kerak", "Muammo yo'q", "Qatorlar o'chadi", "NULL bo'ladi"], "Cheklov."),
            ("Autogenerate nom o'zgarishini?", ["O'chirish + qo'shish deb yozadi", "To'g'ri taniydi", "Xato beradi", "Sezmaydi"], "O'qing!"),
            ("`alembic check`?", ["Model va migratsiya mosligini tekshiradi", "Bazani tozalaydi", "Parolni tekshiradi", "Log"], "Testga."),
            ("`downgrade` xavfi?", ["Ma'lumot yo'qolishi", "Sekin", "Xavf yo'q", "Parol o'zgaradi"], "Ustun o'chadi."),
        ],
    },
    {
        "id": "109.6",
        "title": "Docker va ishlab chiqarish ro'yxati",
        "body": [
            ("warn", "Halollik: bu darsdagi `Dockerfile` va `compose.yaml` ni men **ishga tushirib ko'ra olmadim** — tekshiruv muhitimda Docker yo'q. Ilovaning o'zi, migratsiyalar va testlar esa tekshirilgan. Birinchi ishga tushirishda xato chiqsa, matnini yozib yuboring."),
            ("p", "Konteyner (93-mavzu) hamma joyda bir xil muhit beradi. Qatlamlar tartibi kesh uchun muhim: avval kutubxonalar, keyin kod:"),
            ("code", {
                "run": False,
                "title": "Dockerfile",
                "code": '''FROM python:3.14-slim
WORKDIR /code
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY alembic.ini .
COPY migrations ./migrations
COPY app ./app
RUN useradd --create-home ilova && mkdir /data && chown ilova /data
USER ilova
CMD ["sh", "-c", "alembic upgrade head && exec fastapi run app/main.py --port 8000"]''',
                "lines": [(3, "Kod o'zgarganda kutubxonalar qayta o'rnatilmasin — alohida qatlam."),
                          (9, "Root emas, oddiy foydalanuvchi: buzib kirilsa ham huquqi kam."),
                          (10, "Avval migratsiya, keyin ilova. `exec` — to'xtatish signali ilovaga to'g'ri yetadi (93.2).")],
            }),
            ("code", {
                "run": False,
                "title": "compose.yaml",
                "code": '''services:
  baza:
    image: postgres:18
    environment:
      POSTGRES_DB: dokon
      POSTGRES_PASSWORD: ${DB_PASSWORD:?DB_PASSWORD kerak}
    volumes:
      - baza-data:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
  api:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    environment:
      DATABASE_URL: postgresql+asyncpg://postgres:${DB_PASSWORD}@baza/dokon
      SECRET_KEY: ${SECRET_KEY:?SECRET_KEY kerak}
      ADMIN_PASSWORD: ${ADMIN_PASSWORD:?ADMIN_PASSWORD kerak}
    depends_on:
      baza:
        condition: service_healthy
volumes:
  baza-data:''',
                "lines": [(6, "`:?` — o'zgaruvchi bo'lmasa, Compose ishga tushmaydi. Standart parol yo'q."),
                          (8, "Doimiy xotira: konteyner o'chsa ham ma'lumot qoladi. (PostgreSQL 18 dan boshlab rasm shu papkani kutadi; eski versiyalarda `/var/lib/postgresql/data`.)"),
                          (16, "`127.0.0.1` — port internetga ochilmaydi, oldida HTTPS proksi turadi (90-mavzu)."),
                          (23, "Baza tayyor bo'lguncha API kutadi — migratsiya yiqilmasin.")],
            }),
            ("p", "`requirements.txt`: `fastapi[standard]`, `sqlmodel`, `asyncpg`, `aiosqlite`, `alembic`, `pydantic-settings`, `pwdlib[argon2]`, `pyjwt`, `greenlet`. Versiyalarni qotiring (88-mavzu)."),
            ("warn", "Agar API'ni bir nechta nusxada ishga tushirsangiz, migratsiyani CMD'da emas, **alohida bir martalik** qadamda bajaring — ikki nusxa bir vaqtda migratsiya qilmasin."),
            ("h3", "Ishga tushirishdan oldingi ro'yxat"),
            ("table", [
                ["Savol", "Bu loyihada"],
                ["Maxfiy qiymatlar standart emasmi?", "✅ majburiy sozlamalar"],
                ["Egalik va rollar testlanganmi?", "✅ 109.7"],
                ["Poyga holatlari testlanganmi?", "✅ buyurtma, bekor, ro'yxat"],
                ["Migratsiyalar modelga mosmi?", "✅ `alembic check` testi"],
                ["Sog'lik endpoint'i bormi?", "✅ `/health` (bazani tekshirmaydi)"],
                ["PostgreSQL'da sinalganmi?", "❌ siz sinang"],
                ["Login urinishlari cheklanganmi?", "❌ proksi yoki Redis"],
                ["Zaxira nusxa va tiklash sinovi?", "❌ sozlang"],
                ["Log va kuzatuv?", "❌ 73-mavzu"],
                ["HTTPS?", "❌ proksi (90-mavzu)"],
            ]),
            ("summary", [
                "Kutubxonalar kodidan oldin ko'chiriladi; root emas.",
                "Maxfiy qiymatlar `:?` bilan majburiy.",
                "Baza porti va API porti internetga ochiq emas.",
                "❌ qatorlarni bilib, ataylab hal qiling.",
                "Keyingi dars: to'liq kod va yakun.",
            ]),
        ],
        "exercises": [
            ("Compose'da o'zgaruvchi bo'lmasa to'xtatuvchi belgi: `${NOM__xabar}`", [":?"]),
            ("Konteynerda ilova qaysi foydalanuvchi bilan ishlamasligi kerak?", ["root"]),
        ],
        "quiz": [
            ("Nega `requirements.txt` koddan oldin?", ["Qatlam keshi", "Xavfsizlik", "Majburiy", "Chiroy"], "Qayta o'rnatmaslik."),
            ("`127.0.0.1:8000:8000`?", ["Port faqat shu kompyuterga ochiq", "Hammaga", "Yopiq", "Xato"], "Proksi orqali."),
            ("Bir nechta nusxa va migratsiya?", ["Alohida bir martalik qadam", "Har nusxada", "Kerak emas", "Qo'lda SQL"], "To'qnashmasin."),
            ("Volume bo'lmasa?", ["Ma'lumot yo'qoladi", "Tezroq", "Farqi yo'q", "Xato"], "Doimiy xotira."),
            ("`depends_on: service_healthy`?", ["Baza tayyorligini kutadi", "Tartib beradi xolos", "Bazani o'chiradi", "Port"], "healthcheck."),
        ],
    },
    {
        "id": "109.7",
        "title": "To'liq kod, testlar va kurs yakuni",
        "body": [
            ("p", "Yakuniy loyihaning barcha fayllari. Testlar async: `pytest-asyncio` (`asyncio_mode = auto`) bilan `async def` testlar yoziladi — 77-mavzudagi `anyio` belgisining muqobili. WebSocket esa `TestClient` bilan. Kodni o'n joyda buzib, testlarni sinaymiz:"),
            ("code", {
                "files": _FAYLLAR,
                "code": '''import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ORDERS, AUTH, DEPS, LIVE, MODELS = "app/routers/orders.py", "app/routers/auth.py", "app/deps.py", "app/live.py", "app/models.py"
buzishlar = {
    "asl": ("app/main.py", "", ""),
    "ombor sharti": (ORDERS, "Product.is_active, Product.stock >= soni", "Product.is_active"),
    "bekor sharti": (ORDERS, 'Order.id == order.id, Order.status == "new"', "Order.id == order.id"),
    "egalik yo'q": (ORDERS, '(order.user_id != user.id and user.role == "customer")', "False"),
    "rol tekshiruvsiz": (DEPS, "if user.role not in roles:", "if False:"),
    "band nom ushlanmagan": (AUTH, "except IntegrityError:", "except KeyError:"),
    "xesh event loop'da": ("app/security.py", "await run_in_threadpool(password_hash.hash, parol)", "password_hash.hash(parol)"),
    "o'zini tushirish": (AUTH, 'user.id == admin.id and data.role != "admin"', "False"),
    "null ruxsat": (MODELS, "if v is None:", "if False:"),
    "WS rolsiz": (LIVE, 'user is None or user.role not in ("manager", "admin")', "user is None"),
    "migratsiyasiz ustun": (MODELS, "    unit_price: int\\n\\n\\n# ----", "    unit_price: int\\n    izoh: str | None = None\\n\\n\\n# ----"),
}


def sina(nom: str) -> str:
    fayl, eski, yangi = buzishlar[nom]
    papka = Path(f"nusxa_{list(buzishlar).index(nom)}")
    for qism in ["app", "tests", "migrations"]:
        shutil.copytree(qism, papka / qism)
    for f in ["alembic.ini", "pytest.ini"]:
        shutil.copy(f, papka / f)
    matn = (papka / fayl).read_text(encoding="utf8")
    assert eski in matn, nom
    if eski:
        (papka / fayl).write_text(matn.replace(eski, yangi), encoding="utf8")
    tashla = [] if nom in ("asl", "migratsiyasiz ustun") else ["--ignore=tests/test_migratsiya.py"]
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-v", "-p", "no:cacheprovider", "-W", "ignore", *tashla], cwd=papka, capture_output=True, text=True, encoding="utf8")
    yiqildi = sorted({re.sub("test_", "", n) for n in re.findall(r"::(\\w+).* FAILED", p.stdout)})
    return f"{nom}: {yiqildi or re.findall(r'[0-9]+ passed', p.stdout)[0]}"


with ThreadPoolExecutor(4) as p:
    for qator in p.map(sina, buzishlar):
        print(qator)''',
                "out": '''asl: 18 passed
ombor sharti: ['bittasi_yetmasa_hammasi_qaytadi', 'parallel_buyurtma']
bekor sharti: ['parallel_bekor_bir_marta']
egalik yo'q: ['begona_buyurtma_404']
rol tekshiruvsiz: ['rollar']
band nom ushlanmagan: ['parallel_royxat']
xesh event loop'da: ['xeshlash_serverni_toxtatmaydi']
o'zini tushirish: ['rollar']
null ruxsat: ['patch_null']
WS rolsiz: ['mijoz_kira_olmaydi']
migratsiyasiz ustun: ['migratsiyalar_modelga_mos']''',
                "lines": [(8, "Buziladigan fayllar nomi: har buzish bittasiga tegadi."),
                          (16, "Argon2'ni event loop'ga qaytardik: \"yurak urishi\" testi buni sezadi."),
                          (20, "Modelga ustun qo'shildi, migratsiya yozilmadi — `alembic check` testi ushlaydi."),
                          (36, "Migratsiya testi sekin (alohida jarayonlar), faqat kerak joyda yurgizamiz."),
                          (43, "O'nta buzishning hammasi sezildi.")],
            }),
            ("shell", "alembic upgrade head\nfastapi dev app/main.py\npytest -q"),
            ("tip", "`.env` ga `SECRET_KEY` (kamida 32 belgi) va `ADMIN_PASSWORD` (kamida 12 belgi) yozing. Async testlar uchun: `pip install pytest pytest-asyncio httpx`."),
            ("h3", "Kurs yakuni"),
            ("p", "Siz birinchi `@app.get` dan async do'kongacha keldingiz. Beshala loyihadagi eng muhim saboqlar — kutubxona nomlari emas, **savollar**:"),
            ("list", [
                "`null`, bo'sh, juda uzun, takror kelsa-chi?",
                "Ikki so'rov bir vaqtda kelsa-chi?",
                "Bu resurs kimniki? Borligini bilishga haqqi bormi?",
                "Yarim yo'lda xato bo'lsa, nima qoladi?",
                "Buni qaysi test ushlaydi — va o'sha test haqiqatan yiqiladimi?",
            ]),
            ("p", "**Keyingi qadamlar:** shu loyihani PostgreSQL'da ishga tushiring, Redis bilan urinishlarni cheklang, GitHub Actions'da testlarni avtomatlashtiring va o'z g'oyangizni noldan quring."),
            ("summary", [
                "Async testlar: `pytest-asyncio` yoki `anyio`.",
                "Har himoya — test; har test — buzib sinalgan.",
                "Yaxshi muhandis kod emas, savollar yig'adi.",
                "Tabriklaymiz — FastAPI kursi tugadi! 🎓",
            ]),
        ],
        "exercises": [
            ("`pytest.ini` da async testlarni avtomatik yoquvchi sozlama? (`... = auto`)", ["asyncio_mode", "asyncio_mode = auto"]),
            ("Model va migratsiya mosligini tekshiruvchi buyruq? (`alembic ...`)", ["check", "alembic check"]),
        ],
        "quiz": [
            ("Async testda WebSocket nima bilan sinaldi?", ["TestClient", "AsyncClient", "curl", "Brauzer"], "websocket_connect."),
            ("\"Yurak urishi\" testi nimani ushlaydi?", ["Event loop bloklanishini", "Parolni", "SQL'ni", "Narxni"], "run_in_threadpool."),
            ("Ustun qo'shildi, migratsiya yo'q?", ["alembic check testi yiqiladi", "Hech narsa", "Baza o'zi qo'shadi", "404"], "Moslik."),
            ("Yangi endpoint yozdingiz. Birinchi savol?", ["Kimga ruxsat va kimniki?", "Rangi?", "Nomi uzunmi?", "Qaysi port?"], "Egalik."),
            ("Testni qanday sinaysiz?", ["Kodni buzib", "Ko'z bilan", "Qayta yozib", "Sinab bo'lmaydi"], "Yiqilishi kerak."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /orders/{id}/pay` (`new → paid`, atomik) va `paid_at` ustuni (Alembic). 5 ta parallel to'lovdan aynan bittasi 200 bo'lsin.",
    "2) Loyihani PostgreSQL'da ishga tushiring va testlarning poyga qismini o'sha yerda o'tkazing.",
    "3) `/health` ga bazani ham tekshiradigan (`SELECT 1`) variant qo'shing: baza o'chiq bo'lsa 503.",
]

EXTRA = [
    ("Async kodda poyga?", ["Bor", "Yo'q", "Faqat oqimlarda", "Faqat Windows"], "Har await."),
    ("Og'ir hisob async'da?", ["run_in_threadpool", "await", "sleep", "BackgroundTasks"], "Oqim."),
    ("WebSocket tokeni?", ["Birinchi xabarda", "Manzilda", "Cookie'siz mumkin emas", "Kerak emas"], "Logga tushmasin."),
    ("Yangi majburiy ustun?", ["server_default", "create_all", "DROP TABLE", "Hech narsa"], "Eski qatorlar."),
    ("Rol qayerdan o'qiladi?", ["Bazadan", "Tokendan", "Brauzerdan", "Header'dan"], "Darhol kuchga kiradi."),
]
