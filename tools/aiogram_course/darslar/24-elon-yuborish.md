---
title: E'lon yuborish (broadcast)
module: Admin panel
goal: Admin barcha foydalanuvchilarga xabar yuborishni (rassilka), bloklangan foydalanuvchilarни hisobga olib, FSM bilan tashkil qilishni bilish.
---
Admin panelining eng muhim imkoniyати — **e'лon** (broadcast / "rassilka"): botning **barcha** foydalanuvchиlariga bitta xabar yuboriш. Bu darsда shuни yasaymiz — bazаdan foydalanuvchиlarni olиб, har biriga xabar yuboramiz.

## G'oya

Broadcast uch bosqич:

1. bazаdan **barcha** foydalanuvchи ID'larини oliш (6-modul);
2. admin'дан yuborиладиган **matnны** so'раш (FSM, 5-modul);
3. har foydalanuvchиga navbat bilan xabar yuborиш.

Ko'rдingizми — bu modul avvalги **hammа** bilimни birlаштиради: baza, FSM, admin filtr.

## Bazadan barcha ID'larni olish

6-modul uslubida `database.py` ga funksiya qo'шamiz:

```python
# database.py
def barcha_user_idlar():
    conn = db_ulan()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users")
    qatorlar = cursor.fetchall()        # [(123,), (456,), ...]
    conn.close()
    return [qator[0] for qator in qatorlar]   # [123, 456, ...]
```

`fetchall()` tuplelar ro'yxатини beradi: `[(123,), (456,)]`. `[qator[0] for ...]` — har tuple'dан birinchi qiymatни olib, oddий ID ro'yxати qiladi: `[123, 456]`.

## Admin'dan matnni so'rash (FSM)

E'лon matnини FSM bilan so'раймiz (5-modul):

```python
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class Elon(StatesGroup):
    matn = State()


@router.message(Command("elon"))
async def elon_start(message: Message, state: FSMContext):
    await message.answer("Yuboriladigan xabarni kiriting:")
    await state.set_state(Elon.matn)
```

## Xabarni hammaga yuborish

`matn` holatида kelган xabarни olib, hammага yuboramiz:

```python
import asyncio
import database as db

@router.message(Elon.matn)
async def elon_yubor(message: Message, state: FSMContext):
    idlar = db.barcha_user_idlar()
    yuborildi = 0
    xato = 0

    for user_id in idlar:
        try:
            await message.bot.send_message(user_id, message.text)
            yuborildi += 1
        except Exception:
            xato += 1          # foydalanuvchi botni bloklagan bo'lishi mumkin
        await asyncio.sleep(0.05)   # Telegram limitiga rioya

    await message.answer(f"✅ Yuborildi: {yuborildi} ta\n❌ Xato: {xato} ta")
    await state.clear()
```

Diqqat qiling:

- `message.bot.send_message(user_id, matn)` — **boshqа** foydalanuvчига xabar yuborиш (`message.answer` faqat o'sha chatга yuborади; bu yerда boshqа chat kerак);
- `try/except` (7-modul) — ba'zи foydalanuvchилар botни **bloklaган** bo'ladi; ularга yuboriб bo'лмайди, lekin bu butun jarayonни **to'xtатмаsин** — xatони ushlаб, keyingiга o'тamiz;
- `yuborildi` / `xato` — natijани sanaймiz va admin'ga hisоbot beramiz.

::: warn asyncio.sleep — Telegram limitiга rioya
Telegram **juда tez** xabar yuborишга ruxsat berмайди (soniyaга ~30 ta atrofида). Agar 1000 foydalanuvchиga **bir zumда** yuborса, Telegram botni vaqtинcha **bloklайди** (flood limit). `await asyncio.sleep(0.05)` — har xabardан keyин kичkina **to'xtаш** qo'shади, limitга tushиб qolмаslik uchun. Katta bazада bu muhim.
:::

::: info await asyncio.sleep — oddiy sleep emas
`time.sleep(...)` emas, **`await asyncio.sleep(...)`** ishlатing. Botimiz asinxron (1-modul): oddий `time.sleep` **butun botni** muzlатиб qo'yади — shu paytда hech kimга javob berмайди. `asyncio.sleep` esа faqat shu vazифani kuttiradi, bot boshqаlarga javob berаverади.
:::

## To'liq oqim

```python
# handlers/admin.py (asosiy qismlar)
import asyncio
import database as db
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

router = Router()
# router.message.filter(IsAdmin(ADMIN_ID))  # 23-darsdagi himoya


class Elon(StatesGroup):
    matn = State()


@router.message(Command("elon"))
async def elon_start(message: Message, state: FSMContext):
    await message.answer("Yuboriladigan xabarni kiriting (/bekor — to'xtatish):")
    await state.set_state(Elon.matn)


@router.message(Elon.matn)
async def elon_yubor(message: Message, state: FSMContext):
    idlar = db.barcha_user_idlar()
    yuborildi, xato = 0, 0

    for user_id in idlar:
        try:
            await message.bot.send_message(user_id, message.text)
            yuborildi += 1
        except Exception:
            xato += 1
        await asyncio.sleep(0.05)

    await message.answer(f"✅ Yuborildi: {yuborildi}\n❌ Xato: {xato}")
    await state.clear()
```

Tabriklaymiz — bu **to'liq ishlaydigan** admin broadcast tizими. Siz baza, FSM, xato boshqaruvи va admin himоyаsини bitta joyда birlaштirдingiz.

@pytask Broadcast (e'lon)
`/elon` buyrug'ini yozing: admindan matn so'rang (FSM), so'ng uni **barcha** `USERS` ga yuboring. Xatoliklarni o'tkazib yuboring.
--- kod
import asyncio
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()
USERS = [111, 222, 333]


class Elon(StatesGroup):
    matn = State()


# TODO: elon_start (/elon -> matn so'rash) va elon_yubor (barchaga yuborish)
--- yechim
import asyncio
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()
USERS = [111, 222, 333]


class Elon(StatesGroup):
    matn = State()


@dp.message(Command("elon"))
async def elon_start(message: Message, state: FSMContext):
    await message.answer("Xabar matnini kiriting:")
    await state.set_state(Elon.matn)


@dp.message(Elon.matn)
async def elon_yubor(message: Message, state: FSMContext):
    yuborildi = 0
    for user_id in USERS:
        try:
            await message.bot.send_message(user_id, message.text)
            yuborildi += 1
        except Exception:
            pass
        await asyncio.sleep(0.01)
    await message.answer(f"Yuborildi: {yuborildi}")
    await state.clear()
--- tekshir
await feed(text="/elon")
r = await feed(text="E'lon matni")
ok(r.fired, "elon matn handleri ishlasin")
ok(len(r.sent()) == 3, "xabar barcha 3 foydalanuvchiga yuborilsin (message.bot.send_message)")
@end

@test
? Broadcast (e'lon) nima?
+ Botning barcha foydalanuvchиларига bitta xabar yuborish
- Bitta odamга xabar
- Rasm yuborish
- Statistika
> "Rassilka" — hamma foydalanuvчига e'lon tarqatish.

? Bazadан barcha foydalanuvchи ID'lari qanday olinadi?
+ `SELECT user_id FROM users` + fetchall, keyin ro'yxatга aylantirish
- `SELECT *` bitta qator
- from_user.id
- getenv
> fetchall tuplelar beradi; `[qator[0] for ...]` bilan ID ro'yxati qilinadi.

? Boshqa foydalanuvchига (o'sha chat emas) xabar yuborish uchun nima ishlatiladi?
+ `message.bot.send_message(user_id, matn)`
- `message.answer(matn)`
- `message.reply(matn)`
- `message.forward()`
> `answer` faqat joriy chatга; boshqa chatга `bot.send_message(user_id, ...)`.

? Nega har foydalanuvчига yuborишда `try/except` ishlatiladi?
+ Ba'zilar botni bloklagan bo'lishi mumkin; xato butun jarayonни to'xtatмasin
- Tezlik uchun
- Majburiy emas
- Xabarni shifrlash uchun
> Bloklagan foydalanuvчига yuborib bo'lmaydi; xatoни ushlaб keyingiga o'tamiz.

? E'lon matnини admin'dан so'rash uchun qaysi texnika qo'llaniladi?
+ FSM (holat: Elon.matn)
- Oddiy Command
- Middleware
- file_id
> Admin'dan matn kiritishini FSM holati bilan kutamiz (5-modul).

? `await asyncio.sleep(0.05)` nega qo'shiladi?
+ Telegram flood limitiга tushmaslik uchun har xabardан keyin to'xtash
- Botni tezlashtirish uchun
- Xabarni kechiktirish uchun
- Kerak emas
> Juda tez yuborish Telegram tomonидан vaqtincha bloklanishga olib keladi.

? Nega `time.sleep` emas, `asyncio.sleep` ishlatiladi?
+ time.sleep butun botni muzlatadi; asyncio.sleep faqat shu vazифani kutadi
- Farqi yo'q
- time.sleep tezroq
- asyncio.sleep xato beradi
> Asinxron botда time.sleep hamma uchun javobni to'xtatadi (1-modul).

? Broadcast moduli qaysi oldingi bilimlarni birlashtiradi?
+ Baza, FSM, xato boshqaruvи va admin filtr
- Faqat baza
- Faqat FSM
- Faqat media
> Bu dars avvalги deyarli barcha modullarni bir joyda ishlatadi.
@end
