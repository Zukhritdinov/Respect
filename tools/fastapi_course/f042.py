"""42-mavzu: SQL ma'lumotlar bazasi — SQLModel (FastAPI hujjati: SQL (Relational) Databases).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — SQL (Relational) Databases), SQLModel hujjati, FastAPI hujjati (Advanced — Lifespan Events).
Barcha misollar xotiradagi SQLite bilan haqiqatan ishga tushiriladi. Eski darsdagi on_event o'rniga lifespan ishlatildi.
"""

STYLE = 2

TOPIC = {
    "id": 42,
    "group": "7-qism: Ilova infratuzilmasi",
    "title": "SQL ma'lumotlar bazasi (SQLModel)",
    "emoji": "🗄️",
    "description": "SQLModel bilan jadval modeli, engine va lifespan'da jadvallarni yaratish, yield bilan Session bog'liqligi, CRUD endpoint'lar, kirish/chiqish/yangilash modellari, sqlmodel_update va sahifalash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 42.1
    {
        "id": "42.1",
        "title": "Jadval, engine, sessiya: birinchi CRUD",
        "body": [
            ("p", "Shu paytgacha \"baza\" o'rnida lug'at ishlatdik — dastur to'xtasa, hamma narsa yo'qoladi. Haqiqiy ilovada ma'lumot **SQL bazasida** (SQLite, PostgreSQL) saqlanadi. "
                  "FastAPI muallifi yozgan **SQLModel** kutubxonasi Pydantic va SQLAlchemy'ni birlashtiradi: bitta klass ham jadval, ham Pydantic modeli bo'ladi (`pip install sqlmodel`). "
                  "Misollarda xotiradagi SQLite ishlatiladi — u o'rnatishsiz ishlaydi:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Kitob(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nom: str = Field(index=True)
    narx: int


class KitobJavob(SQLModel):
    id: int
    nom: str
    narx: int


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


def sessiya_olish():
    with Session(engine) as sessiya:
        yield sessiya


SessiyaDep = Annotated[Session, Depends(sessiya_olish)]
app = FastAPI(lifespan=lifespan)


@app.post("/kitoblar")
def yarat(kitob: Kitob, sessiya: SessiyaDep) -> KitobJavob:
    sessiya.add(kitob)
    sessiya.commit()
    sessiya.refresh(kitob)
    return kitob


@app.get("/kitoblar")
def royxat(sessiya: SessiyaDep) -> list[KitobJavob]:
    return sessiya.exec(select(Kitob)).all()


@app.get("/kitoblar/{kid}")
def bitta(kid: int, sessiya: SessiyaDep) -> KitobJavob:
    kitob = sessiya.get(Kitob, kid)
    if kitob is None:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    return kitob''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob", "narx": 70000}}),
                         ("POST", "/kitoblar", {"json": {"nom": "Ufq", "narx": 55000}}),
                         ("GET", "/kitoblar"), ("GET", "/kitoblar/2"), ("GET", "/kitoblar/9")],
                "out": '''→ POST /kitoblar
  body: {"nom": "Sarob", "narx": 70000}
← 200
{"id": 1, "nom": "Sarob", "narx": 70000}

→ POST /kitoblar
  body: {"nom": "Ufq", "narx": 55000}
← 200
{"id": 2, "nom": "Ufq", "narx": 55000}

→ GET /kitoblar
← 200
[{"id": 1, "nom": "Sarob", "narx": 70000}, {"id": 2, "nom": "Ufq", "narx": 55000}]

→ GET /kitoblar/2
← 200
{"id": 2, "nom": "Ufq", "narx": 55000}

→ GET /kitoblar/9
← 404
{"detail": "Kitob topilmadi"}''',
                "lines": [(9, "`table=True` — klass bazadagi **jadval**. U bir vaqtda Pydantic modeli ham: so'rov tanasini tekshiradi va javobga aylanadi."),
                          (10, "`id` — asosiy kalit. Yaratishda `None`, baza o'zi raqam beradi (1, 2, ...)."),
                          (11, "`index=True` — nom bo'yicha qidiruv tez ishlashi uchun indeks."),
                          (15, "Javob uchun alohida oddiy model (`table=True` siz). Endpoint'lar `-> KitobJavob` orqali shu shaklda javob beradi; nega jadval va javob modellarini ajratish to'g'ri ekanini 42.2-darsda batafsil ko'ramiz."),
                          (21, "`engine` — bazaga ulanish. `\"sqlite://\"` — xotiradagi baza; `StaticPool` barcha so'rovlar bitta ulanishni ishlatishi uchun (xotiradagi baza aks holda har ulanishda bo'sh). Faylda: `\"sqlite:///baza.db\"`."),
                          (25, "`lifespan` — ilova ishga tushganda bir marta bajariladigan kod (eski `@app.on_event(\"startup\")` o'rniga). Bu yerda jadvallar yaratiladi."),
                          (30, "35-mavzudagi `yield` li bog'liqlik: har so'rovga yangi sessiya, so'rov tugagach `with` uni yopadi."),
                          (41, "`add` → `commit` (bazaga yozish) → `refresh` (baza bergan `id` ni o'qib olish)."),
                          (49, "`select(Kitob)` — `SELECT * FROM kitob` so'rovi; `exec(...).all()` — natijalar ro'yxati."),
                          (54, "`sessiya.get(Model, id)` — asosiy kalit bo'yicha bitta yozuv yoki `None`.")],
            }),
            ("tip", "Ishlab chiqishda `create_all` qulay, lekin u faqat **yangi** jadvallarni yaratadi — mavjud jadvalga ustun qo'shmaydi. Haqiqiy loyihada jadval o'zgarishlari **Alembic** migratsiyalari bilan boshqariladi."),
            ("summary", [
                "`class X(SQLModel, table=True)` — jadval va Pydantic modeli bitta klassda.",
                "`create_engine(url)` — ulanish; jadvallar `lifespan` da `SQLModel.metadata.create_all(engine)` bilan.",
                "Sessiya — `yield` li bog'liqlik: `with Session(engine) as s: yield s`.",
                "Yozish: `add` → `commit` → `refresh`; o'qish: `exec(select(X)).all()`, `get(X, id)`.",
            ]),
        ],
        "exercises": [
            ("SQLModel klassini bazadagi jadval qilish uchun klass argumenti? (`class X(SQLModel, ...)`)", ["table=True"]),
            ("O'zgarishlarni bazaga yozadigan sessiya metodi?", ["commit", "commit()"]),
            ("Asosiy kalit bo'yicha bitta yozuvni olish metodi? (`sessiya....(Kitob, 5)`)", ["get"]),
        ],
        "quiz": [
            ("`table=True` bo'lmagan SQLModel klassi?", ["Oddiy Pydantic modeli, jadval emas", "Jadval", "Xato", "Indeks"], "42.2-dars."),
            ("`refresh(obj)` nima uchun?", ["Baza bergan qiymatlarni (id) o'qib olish", "O'chirish", "Saqlash", "Tozalash"], "id paydo bo'ladi."),
            ("Jadvallar qachon yaratiladi?", ["lifespan'da, ilova ishga tushganda", "Har so'rovda", "Hech qachon", "Model e'lon qilinganda"], "create_all."),
            ("`create_all` mavjud jadvalga ustun qo'shadimi?", ["Yo'q — buning uchun Alembic", "Ha", "Faqat SQLite'da", "Faqat PostgreSQL'da"], "Migratsiya."),
            ("Sessiya bog'liqligi nega `yield` bilan?", ["So'rov tugagach sessiya yopilishi uchun", "Tezlik", "Majburiy emas", "Kesh uchun"], "35-mavzu."),
        ],
    },
    # ------------------------------------------------------------------ 42.2
    {
        "id": "42.2",
        "title": "Kirish, chiqish va jadval modellari",
        "body": [
            ("p", "42.1-darsda bitta `Kitob` klassi hamma ishni qildi. Bu ikki muammo tug'diradi: mijoz `POST` da `id` ni o'zi yuborishi mumkin, va jadvalda maxfiy ustun bo'lsa "
                  "(masalan, kirish narxi), u javobga ham chiqib ketadi. 20-mavzudagi g'oya — har vazifaga alohida model — SQLModel'da meros bilan qulay yoziladi:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine


class KitobAsos(SQLModel):
    nom: str = Field(min_length=1, max_length=100)
    narx: int = Field(gt=0)


class Kitob(KitobAsos, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tannarx: int = 0


class KitobYarat(KitobAsos):
    tannarx: int = Field(default=0, ge=0)


class KitobOmmaviy(KitobAsos):
    id: int


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


def sessiya_olish():
    with Session(engine) as sessiya:
        yield sessiya


app = FastAPI(lifespan=lifespan)


@app.post("/kitoblar", response_model=KitobOmmaviy, status_code=201)
def yarat(malumot: KitobYarat, sessiya: Annotated[Session, Depends(sessiya_olish)]):
    kitob = Kitob.model_validate(malumot)
    sessiya.add(kitob)
    sessiya.commit()
    sessiya.refresh(kitob)
    print("bazada:", kitob.id, kitob.nom, kitob.narx, kitob.tannarx)
    return kitob''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob", "narx": 70000, "tannarx": 42000, "id": 999}}),
                         ("POST", "/kitoblar", {"json": {"nom": "", "narx": 0}})],
                "out": '''bazada: 1 Sarob 70000 42000
→ POST /kitoblar
  body: {"nom": "Sarob", "narx": 70000, "tannarx": 42000, "id": 999}
← 201
{"nom": "Sarob", "narx": 70000, "id": 1}

→ POST /kitoblar
  body: {"nom": "", "narx": 0}
← 422
{"detail": [{"type": "string_too_short", "loc": ["body", "nom"], "msg": "String should have at least 1 character", "input": "", "ctx": {"min_length": 1}}, {"type": "greater_than", "loc": ["body", "narx"], "msg": "Input should be greater than 0", "input": 0, "ctx": {"gt": 0}}]}''',
                "lines": [(9, "Asos — barcha modellarda umumiy maydonlar va ularning qoidalari. `table=True` yo'q — bu oddiy model."),
                          (14, "Jadval modeli asosdan meros oladi va bazaga xos maydonlarni qo'shadi: `id`, maxfiy `tannarx`."),
                          (19, "Kirish modeli: mijoz yuborishi mumkin bo'lgan maydonlar. `id` yo'q — mijoz uni belgilay olmaydi."),
                          (23, "Chiqish modeli: mijozga ko'rsatiladigan maydonlar. `tannarx` yo'q, `id` esa majburiy."),
                          (44, "`response_model=KitobOmmaviy` — javob shu model orqali filtrlanadi (19-mavzu)."),
                          (46, "Kirish modelidan jadval obyektini yasaymiz. Mijoz yuborgan `id: 999` kirish modelida yo'q edi — u allaqachon tashlab yuborilgan.")],
            }),
            ("p", "Natijada uch narsa ko'rinadi: mijoz yuborgan `id: 999` e'tiborsiz qoldi (baza `1` berdi), `tannarx` bazaga yozildi, lekin javobga chiqmadi, "
                  "`Field` qoidalari esa (`min_length`, `gt`) asos modeldan meros bo'lib, kirishda ishladi."),
            ("table", [
                ["Model", "`table=True`", "Vazifasi"],
                ["`KitobAsos`", "Yo'q", "Umumiy maydonlar va qoidalar"],
                ["`Kitob`", "Ha", "Bazadagi jadval (`id`, maxfiy maydonlar)"],
                ["`KitobYarat`", "Yo'q", "`POST` tanasi"],
                ["`KitobOmmaviy`", "Yo'q", "Javob (`id` bilan, maxfiysiz)"],
                ["`KitobYangilash`", "Yo'q", "`PATCH` tanasi — hammasi ixtiyoriy (42.3)"],
            ]),
            ("summary", [
                "Asos model + jadval modeli + kirish/chiqish modellari — meros bilan.",
                "Kirish modelida `id` yo'q — mijoz uni belgilay olmaydi.",
                "Chiqish modelida maxfiy maydonlar yo'q; `response_model` bilan ulanadi.",
                "`Kitob.model_validate(kirish)` — kirish modelidan jadval obyekti.",
            ]),
        ],
        "exercises": [
            ("Kirish modelidan jadval obyektini yaratadigan metod? (`Kitob....(malumot)`)", ["model_validate"]),
            ("Mijoz `POST` da `id` yubora olmasligi uchun `id` qaysi modelda bo'lmasligi kerak? (kirish/chiqish)", ["kirish"]),
        ],
        "quiz": [
            ("Asos modelda `table=True` bormi?", ["Yo'q", "Ha", "Faqat id bilan", "Ixtiyoriy"], "Oddiy model."),
            ("Maxfiy ustun javobga chiqmasligi uchun?", ["Chiqish modelida bo'lmasin + response_model", "Jadvaldan o'chirish", "exclude_unset", "Middleware"], "Filtr."),
            ("Mijoz `id: 999` yuborsa (kirish modelida id yo'q)?", ["E'tiborsiz qoldiriladi", "999 yoziladi", "422", "500"], "Kirish modeli."),
            ("`Field` qoidalarini qayerga yozish qulay?", ["Asos modelga — meros bo'ladi", "Har modelga alohida", "Faqat jadvalga", "Endpoint'ga"], "Bir joy."),
            ("Chiqish modelida `id` qanday?", ["Majburiy `int`", "`int | None`", "Yo'q", "Matn"], "Bazadan keladi."),
        ],
    },
    # ------------------------------------------------------------------ 42.3
    {
        "id": "42.3",
        "title": "Yangilash, o'chirish, sahifalash va mavzu xulosasi",
        "body": [
            ("p", "CRUD'ning qolgan qismlari: `PATCH` (29-mavzu g'oyasi bilan — faqat yuborilgan maydonlar) va `DELETE`. Ro'yxatga esa sahifalash qo'shamiz — bazada million yozuv bo'lsa, hammasini bir so'rovda qaytarib bo'lmaydi:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine, select


class KitobAsos(SQLModel):
    nom: str = Field(min_length=1)
    narx: int = Field(gt=0)


class Kitob(KitobAsos, table=True):
    id: int | None = Field(default=None, primary_key=True)


class KitobOmmaviy(KitobAsos):
    id: int


class KitobYangilash(SQLModel):
    nom: str | None = Field(default=None, min_length=1)
    narx: int | None = Field(default=None, gt=0)


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        s.add_all([Kitob(nom="Sarob", narx=70000), Kitob(nom="Ufq", narx=55000), Kitob(nom="Kecha va kunduz", narx=60000)])
        s.commit()
    yield


def sessiya_olish():
    with Session(engine) as sessiya:
        yield sessiya


SessiyaDep = Annotated[Session, Depends(sessiya_olish)]
app = FastAPI(lifespan=lifespan)


def topish(sessiya: Session, kid: int) -> Kitob:
    kitob = sessiya.get(Kitob, kid)
    if kitob is None:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    return kitob


@app.get("/kitoblar")
def royxat(sessiya: SessiyaDep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 2) -> list[KitobOmmaviy]:
    return sessiya.exec(select(Kitob).order_by(Kitob.id).offset(offset).limit(limit)).all()


@app.patch("/kitoblar/{kid}")
def yangila(kid: int, ozgarish: KitobYangilash, sessiya: SessiyaDep) -> KitobOmmaviy:
    kitob = topish(sessiya, kid)
    kitob.sqlmodel_update(ozgarish.model_dump(exclude_unset=True))
    sessiya.add(kitob)
    sessiya.commit()
    sessiya.refresh(kitob)
    return kitob


@app.delete("/kitoblar/{kid}", status_code=204)
def ochir(kid: int, sessiya: SessiyaDep):
    sessiya.delete(topish(sessiya, kid))
    sessiya.commit()''',
                "http": [("GET", "/kitoblar"), ("GET", "/kitoblar?offset=2"),
                         ("PATCH", "/kitoblar/1", {"json": {"narx": 65000}}),
                         ("DELETE", "/kitoblar/2"), ("DELETE", "/kitoblar/2"),
                         ("GET", "/kitoblar?limit=10")],
                "out": '''→ GET /kitoblar
← 200
[{"nom": "Sarob", "narx": 70000, "id": 1}, {"nom": "Ufq", "narx": 55000, "id": 2}]

→ GET /kitoblar?offset=2
← 200
[{"nom": "Kecha va kunduz", "narx": 60000, "id": 3}]

→ PATCH /kitoblar/1
  body: {"narx": 65000}
← 200
{"nom": "Sarob", "narx": 65000, "id": 1}

→ DELETE /kitoblar/2
← 204

→ DELETE /kitoblar/2
← 404
{"detail": "Kitob topilmadi"}

→ GET /kitoblar?limit=10
← 200
[{"nom": "Sarob", "narx": 65000, "id": 1}, {"nom": "Kecha va kunduz", "narx": 60000, "id": 3}]''',
                "lines": [(22, "Yangilash modeli — hammasi ixtiyoriy, lekin qoidalar saqlangan: `narx` yuborilsa, u musbat bo'lishi shart."),
                          (34, "Misol uchun boshlang'ich ma'lumotlar: ilova ishga tushganda uchta kitob qo'shiladi."),
                          (48, "Takrorlanuvchi \"topish yoki 404\" mantiqi — oddiy yordamchi funksiya."),
                          (57, "`offset` — nechta yozuvni o'tkazib yuborish, `limit` — nechtasini olish. `order_by` siz tartib kafolatlanmaydi — sahifalashda doim tartiblang."),
                          (63, "`sqlmodel_update(lug'at)` — faqat yuborilgan maydonlarni obyektga yozadi (29-mavzudagi `exclude_unset` bilan)."),
                          (72, "O'chirish: obyektni topib, `delete` → `commit`. Ikkinchi marta o'chirishda — 404.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Amal", "SQLModel"],
                ["Jadvallarni yaratish", "`SQLModel.metadata.create_all(engine)` (lifespan'da)"],
                ["Yaratish", "`s.add(obj)`; `s.commit()`; `s.refresh(obj)`"],
                ["Bittasini o'qish", "`s.get(Model, id)`"],
                ["Ro'yxat", "`s.exec(select(Model).order_by(...).offset(o).limit(l)).all()`"],
                ["Qisman yangilash", "`obj.sqlmodel_update(m.model_dump(exclude_unset=True))`"],
                ["O'chirish", "`s.delete(obj)`; `s.commit()`"],
            ]),
            ("tip", "PostgreSQL'ga o'tish uchun faqat ulanish manzili o'zgaradi: `create_engine(\"postgresql+psycopg2://foydalanuvchi:parol@host/baza\")`. Manzil (parol bilan!) `.env` da saqlanadi."),
            ("summary", [
                "Sahifalash: `offset` + `limit` + doim `order_by`.",
                "`PATCH`: `sqlmodel_update` + `exclude_unset=True`.",
                "Keyingi mavzu: katta ilovani fayllarga bo'lish (`APIRouter`).",
            ]),
        ],
        "exercises": [
            ("Obyektga faqat berilgan maydonlarni yozadigan SQLModel metodi?", ["sqlmodel_update"]),
            ("Sahifalashda nechta yozuvni o'tkazib yuborishni bildiruvchi parametr (odatda)?", ["offset", "skip"]),
        ],
        "quiz": [
            ("Sahifalashda `order_by` nega kerak?", ["Tartibsiz natija sahifalar orasida aralashadi", "Tezlik", "Majburiy emas", "Xavfsizlik"], "Barqaror tartib."),
            ("`sessiya.delete(obj)` dan keyin nima kerak?", ["commit", "refresh", "add", "Hech narsa"], "Yozish."),
            ("O'chirilgan yozuvni qayta o'chirish?", ["404", "204", "500", "200"], "topish()."),
            ("`limit` ga `Query(le=100)` nega?", ["Bitta so'rovda juda ko'p yozuv so'ralmasligi uchun", "Majburiy", "Tezlik", "SQLite talabi"], "Himoya."),
            ("PostgreSQL'ga o'tishda nima o'zgaradi?", ["Ulanish manzili", "Barcha modellar", "Endpoint'lar", "FastAPI versiyasi"], "Engine URL."),
        ],
    },
]

HOMEWORK = [
    "1) `Talaba` jadvali uchun to'liq CRUD yozing: asos, jadval, yaratish, ommaviy va yangilash modellari bilan. Talabaning `parol_xesh` ustuni javobga chiqmasin.",
    "2) Ro'yxatga `q` (nom bo'yicha qidiruv) parametrini qo'shing: `select(Kitob).where(Kitob.nom.contains(q))`.",
]

EXTRA = [
    ("Jadval klassi?", ["SQLModel, table=True", "BaseModel", "dict", "Enum"], "Jadval + model."),
    ("Saqlash?", ["add + commit", "save()", "insert()", "write()"], "Sessiya."),
    ("Jadvallarni yaratish joyi?", ["lifespan", "Har endpoint", "Middleware", "Model ichida"], "Bir marta."),
    ("id ni o'qib olish?", ["refresh", "reload", "get_id", "fetch"], "Bazadan."),
    ("Sxema o'zgarishlari?", ["Alembic migratsiyalari", "create_all", "Qo'lda SQL har doim", "drop_all"], "Migratsiya."),
]
