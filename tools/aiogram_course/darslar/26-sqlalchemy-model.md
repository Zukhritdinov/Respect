---
title: SQLAlchemy — model va engine
module: Ilg'or: PostgreSQL va SQLAlchemy
goal: Model (jadval klassi) yozish, engine va async session yaratishni va jadvallarni ochishni bilish.
---
O'tган darsда ORM g'oyаsini ko'rдik: jadval → klass, qator → obyekt. Endi buni **amalда** yozаmiz: foydalanuvchилар modeli, bazага ulanиш (engine) va **asinxron session**.

## Model — jadval klassi

Avval barcha modellar uchun **asosий klass** (Base) yaratamiz:

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

`Base` — SQLAlchemy'nинг "bu klass jadval" degan belgisини beradi. Har model shundan **meros** oladi.

Endi `User` modeli:

```python
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import BigInteger, String

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    ism: Mapped[str] = mapped_column(String(100))
```

Tushunтириш:

- `class User(Base)` — `Base` dan meros (ya'ni "bu jadval");
- `__tablename__ = "users"` — bazадаги jadval **nomi**;
- har atribut — bitta **ustun**:
  - `Mapped[int]` / `Mapped[str]` — ustun **turи** (son / matn);
  - `mapped_column(...)` — ustun sozlамалари;
  - `primary_key=True` — asosий kalit (6-moduldagi `id` kabi);
  - `BigInteger` — katta son (Telegram ID'lar katta!);
  - `unique=True` — takrorlanмаsин (8-modul, `UNIQUE`);
  - `String(100)` — eng ko'п 100 belgили matn.

Taqqoslang: 6-modulда SQL `CREATE TABLE` yozган edик. Bu yerда **Python klass** — o'qиshга osonroq va baza-mustaqил.

## Engine — bazaga ulanish

**Engine** — bazага ulanишni boshqaradigan asosий obyekt. Asinxron versiyаsини yaratamiz:

```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    "postgresql+asyncpg://user:parol@localhost:5432/mydb"
)
```

Bu uzun satr — **ulanиш manzили** (connection string):

- `postgresql+asyncpg` — Postgres, `asyncpg` drayveri bilan (25-dars);
- `user:parol` — baza foydalanuvchиsи va paroli;
- `localhost:5432` — server manzили va porti (5432 — Postgres standart porti);
- `mydb` — baza nomi.

::: warn Ulanish manzilini .env'da saqlang
Ulanиш satrида **parol** bor — uni kodга yozмаng! Tokenны kabi (3-dars) `.env` da saqlang:
```
DB_URL=postgresql+asyncpg://user:parol@localhost:5432/mydb
```
Kodда:
```python
engine = create_async_engine(os.getenv("DB_URL"))
```
:::

## Session — baza bilan muloqot

**Session** — baza bilan bitta "suhbat". Har amal (qo'шиш, o'qиш) session orqали bajarilади. Asinxron session "fabrikа"sini yaratamiz:

```python
from sqlalchemy.ext.asyncio import async_sessionmaker

async_session = async_sessionmaker(engine, expire_on_commit=False)
```

- `async_sessionmaker(engine)` — shu engine uchun session yasovчи;
- `expire_on_commit=False` — commit'dan keyин obyektlar ishlаyverсин (qulай sozlama);
- `async_session` — endi har safар yangи session ochamiz (keyинgi darsда).

## Jadvallarni yaratish

Dastlab jadvallarни bazада **ochиш** kerak (6-moduldagi `CREATE TABLE` o'rнида). Modellardan avtomatик:

```python
async def jadvallar_yarat():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

- `Base.metadata.create_all` — `Base` dan meros olган **barcha** modellar uchun jadval yaratади (yo'q bo'lса);
- `async with engine.begin()` — asinxron ulanиш ochиб, ish tugагач o'зи yopадi;
- bu funksiyани bot ishga tushganда bir marta chaqiramiz.

::: info async with — asinxron "with"
`async with` — oddий `with` ning asinxron versiyаsи. Resursни (ulanиш) ochади va blok tugагач **avtomatik yopади** — hatто xato bo'lса ham. Bu baza ulanишларини "ochиq qolдириб" ketмаslik uchun muhim. Keyингi darsда session'ни ham `async with` bilan ochаmiz.
:::

## To'liq misol (database.py)

```python
import os
from dotenv import load_dotenv
from sqlalchemy import BigInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

load_dotenv()


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    ism: Mapped[str] = mapped_column(String(100))


engine = create_async_engine(os.getenv("DB_URL"))
async_session = async_sessionmaker(engine, expire_on_commit=False)


async def jadvallar_yarat():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

Keyингi darsда shu model bilan foydalanuvchи **qo'шamiz** va **o'qiymiz** — asinxron CRUD.

@pytask SQLAlchemy User modeli
SQLAlchemy'da `User` modelini yozing (`id`, `user_id` — noyob `BigInteger`, `ism`), engine va `async_session` yarating.
--- kod
import os
from sqlalchemy import BigInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


class Base(DeclarativeBase):
    pass


# TODO: User modeli, engine, async_session
--- yechim
import os
from sqlalchemy import BigInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    ism: Mapped[str] = mapped_column(String(100))


engine = create_async_engine(os.getenv("DB_URL", "sqlite+aiosqlite:///shop.db"))
async_session = async_sessionmaker(engine, expire_on_commit=False)
--- tekshir
U = ns.get("User")
ok(U is not None, "User modelini yozing")
ok(getattr(U, "__tablename__", None) == "users", "__tablename__ = 'users' bo'lsin")
ok(U is not None and hasattr(U, "id") and hasattr(U, "user_id") and hasattr(U, "ism"), "id, user_id, ism ustunlari bo'lsin")
uid = getattr(U, "user_id", None)
ok(uid is not None and getattr(uid, "kw", {}).get("unique") is True, "user_id unique=True bo'lsin")
ok("async_session" in ns, "async_session (async_sessionmaker) yarating")
@end

@test
? Barcha modellar uchun asosiy klass qanday yaratiladi?
+ `DeclarativeBase` dan meros olган `Base` klassi
- Oddiy klass
- Funksiya
- Lug'at
> Har model `Base` dan meros oladi — "bu jadval" belgisi.

? `__tablename__` nima belgilaydi?
+ Bazadagi jadval nomini
- Klass nomini
- Ustun turini
- Fayl nomini
> `__tablename__ = "users"` jadval nomini beradi.

? Modelда ustun qanday e'lon qilinadi?
+ `atribut: Mapped[tur] = mapped_column(...)`
- `atribut = Column`
- `def atribut`
- SQL bilan
> `Mapped[int]`/`Mapped[str]` tur, `mapped_column(...)` sozlama.

? Telegram ID uchun nega `BigInteger` ishlatiladi?
+ Telegram ID'lar katta sonlar — oddiy Integer yetmasligi mumkin
- Tezlik uchun
- Matn bo'lgani uchun
- Majburiy
> BigInteger katta sonlarni sig'diradi.

? Engine nima?
+ Bazaga ulanishni boshqaradigan asosiy obyekt
- Jadval
- Session
- Model
> `create_async_engine(DB_URL)` bilan yaratiladi.

? Ulanish manzilidagi parol qayerda saqlanishi kerak?
+ `.env` faylida (DB_URL sifatида)
- Kodда to'g'ridan-to'g'ri
- Bazада
- Modelда
> Parol bor — token kabi .env da saqlanadi.

? Session nima?
+ Baza bilan bitta "suhbat" — amallar shu orqali bajariladi
- Ulanish manzili
- Jadval nomi
- Drayver
> `async_sessionmaker(engine)` session yasovchi yaratadi.

? `Base.metadata.create_all` nima qiladi?
+ Base'dan meros olган barcha modellar uchun jadvallarни yaratadi
- Bazani o'chiradi
- Ma'lumot qo'shadi
- Session ochadi
> 6-moduldagi CREATE TABLE o'rnini bosadi; `async with engine.begin()` ichida chaqiriladi.
@end
