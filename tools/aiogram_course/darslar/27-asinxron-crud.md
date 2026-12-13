---
title: Asinxron CRUD va botга ulash
module: Ilg'or: PostgreSQL va SQLAlchemy
goal: SQLAlchemy bilan qo'shish/o'qish (CRUD) qilish va asinxron sessionни botга ulashni bilish.
---
O'tган darsда model va engine tayyorladik. Endi eng muhimi: foydalanuvchини **qo'шamiz**, **o'qiymiz**, **sanaймiz** — asinxron usulда. Va buni **botга** ulaymiz.

## CRUD nima

**CRUD** — bazа bilan ishlаshning 4 asosий amalи:

- **C**reate — qo'шиш;
- **R**ead — o'qиш;
- **U**pdate — o'zgaртириш;
- **D**elete — o'chириш.

6-modulда bularني SQL bilan qilган edik (`INSERT`, `SELECT`...). Endi SQLAlchemy bilan — **Python obyektlari** orqали.

## Create — qo'shish

Session'ни `async with` bilan ochиб, obyekt qo'шamiz:

```python
from database import async_session, User

async def user_qosh(user_id: int, ism: str):
    async with async_session() as session:
        session.add(User(user_id=user_id, ism=ism))
        await session.commit()
```

- `async with async_session() as session` — yangi session ochadi (blok tugагач o'зи yopadi — 26-dars);
- `User(user_id=..., ism=...)` — yangi **obyekt** (qator);
- `session.add(obyekt)` — session'ga qo'shamiz;
- `await session.commit()` — bazага **saqлаймiz** (6-moduldagi `conn.commit()` kabi, lekin `await` bilan).

## Read — o'qish

O'qиш uchun `select` ishlатamiz:

```python
from sqlalchemy import select

async def user_ol(user_id: int):
    async with async_session() as session:
        natija = await session.execute(
            select(User).where(User.user_id == user_id)
        )
        return natija.scalar_one_or_none()
```

- `select(User)` — "`User` jadvalидан tanlа" (SQL `SELECT` o'rнида);
- `.where(User.user_id == user_id)` — shart (SQL `WHERE`);
- `await session.execute(...)` — so'rovни bajaradi;
- `natija.scalar_one_or_none()` — **bitta** obyekt qaytаради, topилмаsa `None` (6-moduldagi `fetchone` kabi).

Qaytган `user` — bu `User` obyekti: `user.ism`, `user.user_id` bilan atributlarга kirasiz.

## Barcha yozuvlarni olish

```python
async def barcha_userlar():
    async with async_session() as session:
        natija = await session.execute(select(User))
        return natija.scalars().all()      # User obyektlari ro'yxati
```

`.scalars().all()` — **barcha** obyektlarни ro'yxат qilib qaytаради (6-moduldagi `fetchall`).

## Sanash (COUNT)

```python
from sqlalchemy import func

async def userlar_soni():
    async with async_session() as session:
        natija = await session.execute(select(func.count(User.id)))
        return natija.scalar()              # son
```

`func.count(...)` — SQL `COUNT(*)` ning ORM ko'rinishi.

## Botга ulash

Endi bot kodида — xuddi 6-moduldagidek, lekin `await` bilan (funksiyалар asinxron):

```python
# bot.py (asosiy qismlar)
import database as db

@dp.message(CommandStart())
async def start(message: Message):
    await db.user_qosh(message.from_user.id, message.from_user.first_name)
    await message.answer("Ro'yxatga olindingiz!")


@dp.message(Command("stat"))
async def stat(message: Message):
    son = await db.userlar_soni()
    await message.answer(f"Bazada {son} ta foydalanuvchi.")


async def main():
    await db.jadvallar_yarat()            # 26-dars: jadvallarni ochamiz
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
```

Diqqat: baza funksiyалари endi **asinxron** (`async def`), shuning uchun ularни **`await`** bilan chaqiramiz (1-modul — asinxronlik). 6-modulдаги sinxron `sqlite3` da `await` yo'q edi; bu yerда bor.

::: info Takrorlanishga qarshi: avval tekshirish
26-darsда `user_id` ni `unique=True` qilган edik. Agar bir xil `user_id` ikки marta qo'шishга urинса, SQLAlchemy **xato** beradi (SQLite'dagi `INSERT OR IGNORE` avtomatik emas). Shuning uchun amalда avval tekshирамiz:
```python
async def user_qosh(user_id, ism):
    async with async_session() as session:
        mavjud = await session.execute(
            select(User).where(User.user_id == user_id)
        )
        if mavjud.scalar_one_or_none():
            return                          # allaqachon bor
        session.add(User(user_id=user_id, ism=ism))
        await session.commit()
```
:::

## 6-modul bilan taqqoslash

| Amal | SQLite (6-modul) | SQLAlchemy (9-modul) |
|------|------------------|----------------------|
| Qo'shish | `INSERT INTO ... VALUES (?)` | `session.add(User(...))` |
| O'qish | `SELECT ... WHERE` + `fetchone` | `select(User).where(...)` + `scalar_one_or_none` |
| Saqlash | `conn.commit()` | `await session.commit()` |
| Tur | matn SQL | Python obyekt |

G'oyа **bir xil** — faqat SQLAlchemy'да SQL o'rнида Python obyektlari va `await`. Kichik botда SQLite, katta loyihада SQLAlchemy + PostgreSQL. Endi ikkаласини ham bilasiz!

@pytask Async CRUD
SQLAlchemy bilan ikki asinxron funksiya yozing: `user_qosh(user_id, ism)` va `userlar_soni()`.
--- kod
import os
from sqlalchemy import BigInteger, String, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    ism: Mapped[str] = mapped_column(String(100))


engine = create_async_engine("sqlite+aiosqlite:///shop.db")
async_session = async_sessionmaker(engine, expire_on_commit=False)


# TODO: user_qosh(user_id, ism) va userlar_soni()
--- yechim
import os
from sqlalchemy import BigInteger, String, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    ism: Mapped[str] = mapped_column(String(100))


engine = create_async_engine("sqlite+aiosqlite:///shop.db")
async_session = async_sessionmaker(engine, expire_on_commit=False)


async def user_qosh(user_id, ism):
    async with async_session() as session:
        session.add(User(user_id=user_id, ism=ism))
        await session.commit()


async def userlar_soni():
    async with async_session() as session:
        natija = await session.execute(select(func.count(User.id)))
        return natija.scalar()
--- tekshir
ok("user_qosh" in ns and "userlar_soni" in ns, "ikkala funksiyani yozing")
if "user_qosh" in ns and "userlar_soni" in ns:
    await ns["user_qosh"](1, "Ali")
    await ns["user_qosh"](2, "Vali")
    n = await ns["userlar_soni"]()
    ok(n == 2, "user_qosh ikki marta qo'shgach userlar_soni() 2 qaytarsin")
@end

@test
? CRUD nimani anglatadi?
+ Create, Read, Update, Delete — bazaning 4 asosiy amali
- Faqat o'qish
- Baza turi
- Drayver
> Qo'shish, o'qish, o'zgartirish, o'chirish.

? SQLAlchemy'да yangi yozuv qanday qo'shiladi?
+ `session.add(User(...))` keyin `await session.commit()`
- `INSERT` SQL yozib
- `session.insert()`
- `User.save()`
> Obyekt yaratiladi, add qilinadi, commit bilan saqlanadi.

? Session nega `async with async_session() as session` bilan ochiladi?
+ Blok tugагач ulanishni avtomatik yopadi (xato bo'lса ham)
- Tezroq bo'ladi
- Majburiy emas
- SQL uchun
> `async with` resursni o'zi yopadi (26-dars).

? O'qish uchun SQLAlchemy'да nima ishlatiladi?
+ `select(User).where(...)` + `session.execute`
- `SELECT` SQL
- `session.read()`
- `User.get()`
> `select(...)` SQL SELECT o'rnini bosadi.

? `scalar_one_or_none()` nima qaytaradi?
+ Bitta obyekt, topilmasa `None`
- Hamma qatorlar
- Qatorlar soni
- Xato
> 6-moduldagi `fetchone` kabi; `.scalars().all()` esa hammasini beradi.

? Baza funksiyalari asinxron bo'lsa, botда qanday chaqiriladi?
+ `await` bilan — masalan `await db.userlar_soni()`
- Oddiy chaqiriladi
- `async` bilan
- Chaqirilmaydi
> `async def` funksiyalar `await` talab qiladi (1-modul).

? SQLAlchemy'да `unique=True` ustunга takror qo'shsangiz nima bo'ladi?
+ Xato beradi — avval `select` bilan tekshirish kerak
- Avtomatik o'tkazib yuboradi
- Yangilaydi
- Hech narsa
> SQLite'dagi `INSERT OR IGNORE` avtomatik emas; qo'lda tekshiriladi.

? SQLite va SQLAlchemy'ning asosiy farqi nimada?
+ SQLAlchemy'да SQL o'rniga Python obyektlari va `await` ishlatiladi; g'oya bir xil
- Butunlay boshqacha
- SQLAlchemy'да baza yo'q
- Farqi yo'q
> Kichik botда SQLite, katta loyihада SQLAlchemy+PostgreSQL.
@end
