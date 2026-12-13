---
title: ShopBot — arxitektura va tuzilma
module: Yakuniy loyiha: ShopBot
goal: Katta botning papka tuzilmasini, config fayllarini va modellarni loyihalashni bilish.
---
Tabriklaymiz — kursning **yakuniy loyihasига** yetдik! Bu modulда **ShopBot** — oddий onlине-do'kon botini quramiz. U avvalги **barcha** bilimni birlаштiradi: handlerlar, klaviaturалар, FSM, baza, admin, middleware. Avval — loyihани **to'g'rи tashkil qiliш**.

## ShopBot nima qiladi

Botning imkoniyатlari:

- foydalanuvchи **katalog**ни ko'ради (mahsulotlар);
- mahsulotни **savatchaga** qo'шади;
- savatchани ko'rиб, **buyurtma** beradi;
- admin yangи mahsulot **qo'шади** va buyurtmalarни **ko'ради**.

Oddий, lekin **real** do'kon botининг asosи. Shuни bosqичма-bosqич yasaymiz.

## Nega tuzilma muhim

Hozиргача ba'zi misollarни bitta `bot.py` da yozдik. Katta loyihада bu **ishlамайди** — fayl 1000 qatorga chiqиб, chalkaшиб ketади. Professional loyiha **papkаlarга** bo'linади, har qism o'з fayliда (9-dars — Router g'oyаsining davomi).

## Papka tuzilmasi

ShopBot'ни shunday tashkil qilamiz:

```
shopbot/
├── bot.py                  # asosiy ishga tushirish fayli
├── config.py               # sozlamalar (token, admin id)
├── database.py             # baza: model va funksiyalar
├── .env                    # maxfiy qiymatlar
├── handlers/
│   ├── user.py             # foydalanuvchi handlerlari
│   └── admin.py            # admin handlerlari
└── keyboards/
    └── kb.py               # klaviaturalar
```

Har papka/fayl bitta **vazifа** uchun:

- `bot.py` — hamмасини yig'иб ishga tushirади;
- `config.py` — barcha sozlама bir joyда;
- `database.py` — baza bilan ishlаш;
- `handlers/` — handlerlar (user / admin alohida);
- `keyboards/` — klaviaturалар alohida.

::: info Nega bunday bo'linish?
Har narsа **o'з o'rнида** bo'lса, kodні topиш va o'zgaртириш oson. Klaviaturани o'zgaртирмоqchi bo'lsangiz — `keyboards/` ga borasiz, admin mantиg'иni — `handlers/admin.py` ga. Jamoада ishlаш ham oson (har kim o'з fayliда). Bu — **barcha** jiddий Python loyihаlarининг uslubи, faqat botда emas.
:::

## config.py — sozlamalar bir joyda

Barcha sozlамаni `config.py` da yig'аmiz:

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
DB_URL = os.getenv("DB_URL", "sqlite+aiosqlite:///shop.db")
```

Endi har faylда `os.getenv(...)` yozиш o'rнига `from config import BOT_TOKEN` qilasiz. Sozlама o'zgarса — **bitta** joyни tahrирlaysiz.

Diqqat: `DB_URL` da ikkинchи argument — **standart qiymat**. `.env` da `DB_URL` bo'лмаsа, SQLite ishlатilади (9-modulда SQLAlchemy'ni SQLite bilan ham ishlатiш mumkin — `aiosqlite` drayveri bilan). Bu — o'rganиш uchun qulай: Postgres o'rнатмаsдан ham ishlaydi.

## database.py — modellar

9-modul uslubida ikки model: **mahsulot** va **buyurtma**:

```python
# database.py (model qismi)
from sqlalchemy import BigInteger, String, Integer, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config import DB_URL


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nom: Mapped[str] = mapped_column(String(100))
    narx: Mapped[int] = mapped_column(Integer)


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger)
    mahsulot: Mapped[str] = mapped_column(Text)
    telefon: Mapped[str] = mapped_column(String(20))


engine = create_async_engine(DB_URL)
async_session = async_sessionmaker(engine, expire_on_commit=False)


async def jadvallar_yarat():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

- `Product` — mahsulot (nom, narx);
- `Order` — buyurtma (kim, nima, telefon);
- qolgani — 26-dars bilan bir xil.

## bot.py — hammasini yig'ish

```python
# bot.py
import asyncio, logging
from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
import database as db
from handlers.user import router as user_router
from handlers.admin import router as admin_router

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(admin_router)      # admin birinchi (23-dars)
dp.include_router(user_router)


async def main():
    await db.jadvallar_yarat()
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

`bot.py` **qisqа va toza** — faqat yig'иш va ishga tushириш. Barcha mantиq boshqа fayllarда. Keyингi darsда `handlers/` va `keyboards/` ni to'лдiramiz.

@pytask config.py
`config.py` yozing: `.env` dan `BOT_TOKEN`, `ADMIN_ID` (son) ni o'qing; `DB_URL` bo'lmasa SQLite ishlatilsin.
--- kod
import os
from dotenv import load_dotenv

load_dotenv()

# TODO: BOT_TOKEN, ADMIN_ID (int), DB_URL (default sqlite)
--- yechim
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
DB_URL = os.getenv("DB_URL", "sqlite+aiosqlite:///shop.db")
--- tekshir
ok(bool(ns.get("BOT_TOKEN")), "BOT_TOKEN ni o'qing")
ok(ns.get("ADMIN_ID") == 42 and isinstance(ns.get("ADMIN_ID"), int), "ADMIN_ID = int(os.getenv('ADMIN_ID')) bo'lsin")
ok("sqlite" in str(ns.get("DB_URL", "")), "DB_URL bo'lmasa SQLite default ishlatilsin (os.getenv(..., default))")
@end

@test
? ShopBot nimalar qila oladi?
+ Katalog ko'rish, savatcha, buyurtma; admin mahsulot qo'shish/buyurtma ko'rish
- Faqat salom berish
- Faqat rasm yuborish
- Statistika
> Oddiy, lekin real onlayn-do'kon botining asosi.

? Nega katta loyiha bitta bot.py da yozilmaydi?
+ Fayl juda uzun va chalkash bo'lib ketadi
- Sekin ishlaydi
- Ishlamaydi
- Token kerak emas
> Professional loyiha papkalarга bo'linadi — har qism o'z faylida.

? `config.py` nima uchun kerak?
+ Barcha sozlamalar (token, admin id, db) bir joyda bo'lishi uchun
- Baza uchun
- Klaviatura uchun
- Handler uchun
> Sozlama o'zgarса bitta joyни tahrirlaysiz; `from config import ...`.

? `DB_URL = os.getenv("DB_URL", "sqlite+aiosqlite:///shop.db")` dagi ikkinchi argument nima?
+ Standart qiymat — .env da DB_URL bo'lmasa shu ishlatiladi
- Parol
- Jadval nomi
- Xato
> Postgres o'rnatmay, SQLite bilan ham ishlash uchun qulay.

? ShopBot'да qaysi ikki model kerak?
+ Product (mahsulot) va Order (buyurtma)
- Faqat User
- Faqat Product
- Hech qanday
> Product — nom/narx; Order — kim/nima/telefon.

? `handlers/` papkasida nima bo'ladi?
+ Handlerlar — user.py va admin.py alohida
- Klaviaturalar
- Baza
- Token
> Keyboards alohida `keyboards/` da, baza `database.py` da.

? `bot.py` qanday bo'lishi kerak?
+ Qisqa va toza — faqat yig'ish va ishga tushirish
- Barcha mantiq shu yerда
- Faqat baza
- Bo'sh
> Mantiq boshqа fayllarда; bot.py routerларни ulaб ishga tushiradi.

? Routerlar qaysi tartibda ulanadi va nega?
+ Admin birinchi — admin buyruqlari avval tekshirilsin (23-dars)
- User birinchi
- Tartib muhim emas
- Alifbo bo'yicha
> Umumiy handler oldinда bo'lsa admin buyruqlarni yutib yuborishi mumkin.
@end
