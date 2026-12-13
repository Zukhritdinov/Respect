---
title: Bazani botga ulash
module: Ma'lumotlar bazasi
goal: Bazani alohida faylga ajratib, botда foydalanuvchini saqlash va ro'yxatini ko'rsatishni bilish.
---
Baza bilan ishlаshni o'rganдик. Endi uni **haqiqий botга** ulaymiz: har yangи foydalanuvchини bazага yozамiz va admin uchun ularни sanaб beramiz. Yana kodни **toza** tashkил qiliш usulini ko'ramiz.

## Bazani alohida faylga olamiz

9-dars (Router) да kodni bo'lишni o'rganган edик. Baza funksiyаларини ham alohida `database.py` fayliga olامiz — bot kodи toza qolсин:

```python
# database.py
import sqlite3

def db_ulan():
    return sqlite3.connect("baza.db")


def jadval_yarat():
    conn = db_ulan()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,
            ism TEXT
        )
    """)
    conn.commit()
    conn.close()


def user_qosh(user_id, ism):
    conn = db_ulan()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO users (user_id, ism) VALUES (?, ?)",
        (user_id, ism)
    )
    conn.commit()
    conn.close()


def userlar_soni():
    conn = db_ulan()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    son = cursor.fetchone()[0]
    conn.close()
    return son
```

Har funksiyа o'з ishини qiladi: ulanиш, jadval yaratiш, foydalanuvchи qo'шиш, sanaш. Bot ularни **chaqirади**, ichидаги SQL bilan shug'ullaнмайди.

## Ikki yangi narsa: UNIQUE va INSERT OR IGNORE

Bitta foydalanuvchи botni **ko'п marta** ishga tushириши mumkin. Har safар yozsак — takroр yozуvlар to'plaнади. Buni oldini olamiz:

- `user_id INTEGER UNIQUE` — `user_id` **takrorlanмаsин** (noyob bo'lсин);
- `INSERT OR IGNORE` — agar bu `user_id` **allaqachon bor** bo'lса, yozишни **o'tkazиб yubоr** (xato berмай).

Shunday qilиб har foydalanuvchи bazага **faqat bir marta** tushади.

## user_id va ism ni botdan olish

Telegram har foydalanuvchидан ma'лумот yuborади. Handler ichида `message.from_user` orqали olamiz:

- `message.from_user.id` — foydalanuvchиnинг Telegram **ID** si (o'zgarmас raqам);
- `message.from_user.first_name` — ismi;
- `message.from_user.username` — `@username` (bo'лмаsligi mumkин — `None`).

## Botга ulaymiz

Endi `bot.py` da baza funksiyаларини chaqiramiz:

```python
# bot.py
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

import database as db   # bazani import qilamiz

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    # Foydalanuvchini bazaga yozamiz
    db.user_qosh(message.from_user.id, message.from_user.first_name)
    await message.answer(f"Salom, {message.from_user.first_name}! Ro'yxatga olindingiz.")


@dp.message(Command("stat"))
async def stat_cmd(message: Message):
    son = db.userlar_soni()
    await message.answer(f"Bazada {son} ta foydalanuvchi bor.")


async def main():
    db.jadval_yarat()                    # bot ishga tushganda jadval tayyor bo'lsin
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Diqqat qiling:

- `import database as db` — baza fayliни `db` nomи bilan import qilдik;
- `db.jadval_yarat()` ni `main()` boshида chaqirдik — bot har ishga tushganда jadval borлигига ishоnch hosil qiladi (`IF NOT EXISTS` tufaйли xavfsiz);
- `/start` da foydalanuvchини yozамiz, `/stat` da sanaймiz.

::: info Bu — real botlarning asosi
Aynан shu naqsh — "handler ma'лумотни oladi → baza funksiyаsига uzatади → baza saqlайди" — barcha jiddий botlarда ishlатилади. Obunachилар, buyurtмалar, ballar — hammаsи shunday saqlanади. Siz hozир **haqiqий** bot arxitekturаsини yozдingiz.
:::

::: warn sqlite3 va "bir vaqtda" muammosi
`sqlite3` har so'rovда `connect`/`close` qilиш — o'rganиш uchun yetarли. Lekin ko'п foydalanuvchи bir vaqtда yozса, SQLite ba'zан "database is locked" xatоси berиши mumkin. Kичик botда bu kam uchraйди; katta loyihада esа 9-moduldагi PostgreSQL + asinxron kutubxonалар bu muammоni hal qiladi.
:::

@pytask Takrorsiz user qo'shish
Foydalanuvchini **takrorsiz** qo'shadigan `user_qosh(user_id, ism)` funksiyasini yozing (`INSERT OR IGNORE`, `user_id UNIQUE`).
--- kod
import sqlite3

conn = sqlite3.connect("shop.db")
conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER UNIQUE, ism TEXT)")
conn.commit()
conn.close()


# TODO: user_qosh(user_id, ism) funksiyasini yozing
--- yechim
import sqlite3

conn = sqlite3.connect("shop.db")
conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER UNIQUE, ism TEXT)")
conn.commit()
conn.close()


def user_qosh(user_id, ism):
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO users (user_id, ism) VALUES (?, ?)", (user_id, ism))
    conn.commit()
    conn.close()
--- tekshir
ok("user_qosh" in ns, "user_qosh(user_id, ism) funksiyasini yozing")
if "user_qosh" in ns:
    ns["user_qosh"](100, "Ali")
    ns["user_qosh"](100, "Ali")
    import sqlite3
    conn = sqlite3.connect("shop.db")
    n = conn.execute("SELECT COUNT(*) FROM users WHERE user_id=100").fetchone()[0]
    conn.close()
    ok(n == 1, "bir xil user_id ikki marta qo'shilmasin (INSERT OR IGNORE + UNIQUE)")
@end

@test
? Baza funksiyalarini alohida `database.py` faylga olishning sababi nima?
+ Bot kodi toza qoladi; SQL alohida joyda bo'ladi
- Majburiy
- Tezroq ishlaydi
- Boshqa yo'l yo'q
> Router kabi (9-dars), bog'liq kodni alohida faylga ajratish toza usul.

? `user_id INTEGER UNIQUE` nima qiladi?
+ `user_id` takrorlanmasligini (noyob bo'lishini) ta'minlaydi
- Uni matn qiladi
- Avtomatik raqam beradi
- O'chiradi
> UNIQUE bir xil user_id ikki marta yozilishiga yo'l qo'ymaydi.

? `INSERT OR IGNORE` nima uchun ishlatiladi?
+ Yozuv allaqachon bor bo'lsa, xato bermay o'tkazib yuboradi
- Hamma yozuvni o'chiradi
- Faqat o'qiydi
- Jadval yaratadi
> Har foydalanuvchi bazaga faqat bir marta tushishini ta'minlaydi.

? Foydalanuvchining Telegram ID'si handlerда qanday olinadi?
+ `message.from_user.id`
- `message.id`
- `message.user_id`
- `message.chat.name`
> `message.from_user` — xabar egasiga oid ma'lumot (id, first_name, username).

? `message.from_user.username` ba'zan nima bo'lishi mumkin?
+ `None` — foydalanuvchida username bo'lmasligi mumkin
- Doim bor
- Raqam
- Xato
> Username ixtiyoriy; bo'lmaganda None keladi.

? `db.jadval_yarat()` ni qayerda chaqirish mantiqli?
+ `main()` boshida — bot ishga tushganda jadval tayyor bo'lsin
- Har xabarda
- Hech qachon
- /stat da
> `IF NOT EXISTS` tufayli har safar xavfsiz chaqirsa bo'ladi.

? `SELECT COUNT(*) FROM users` nima qaytaradi?
+ Jadvaldagi qatorlar (foydalanuvchilar) sonini
- Barcha ismlarni
- Birinchi qatorni
- Jadval nomini
> `COUNT(*)` qatorlar sonini sanaydi; `fetchone()[0]` bilan olinadi.

? "database is locked" xatosi qachon ehtimoli ortadi?
+ Ko'p foydalanuvchi bir vaqtда bazaga yozganda (SQLite cheklovи)
- Jadval bo'sh bo'lganda
- commit qilinganda
- Bitta foydalanuvchida
> Katta yuklamada PostgreSQL + asinxron yechimga o'tiladi (9-modul).
@end
