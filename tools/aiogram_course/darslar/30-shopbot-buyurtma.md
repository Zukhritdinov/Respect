---
title: ShopBot — buyurtma rasmiylashtirish
module: Yakuniy loyiha: ShopBot
goal: FSM bilan buyurtma qabul qilish, bazaga yozish va adminга xabar yuborib, loyihani yakunlashni bilish.
---
Katalog tayyor (29-dars): foydalanuvchи mahsulotni ko'рди. Endi eng muhimi — **buyurtma beriш**. Foydalanuvchи "Sotib olish" ni bosса, telefonини so'раймiz, bazага yozамiz va **admin'ga xabar** yuboramiz. Bu — ShopBot'ning yakuni.

## "Sotib olish" tugmasi

29-darsда mahsulot tafsiloтида `sotib_olish_kb(m.id)` ni ishlатдik. Uni `keyboards/kb.py` da yasaymiz:

```python
# keyboards/kb.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def sotib_olish_kb(product_id):
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🛒 Sotib olish", callback_data=f"olish_{product_id}")
    ]])
```

Tugма `olish_5` kabi callback yuborади — qaйsi mahsulotни sotиb olмоqchи.

## Buyurtma FSM'ini boshlash

Foydalanuvchи "Sotib olish" ni bosса, FSM boshlanади (5-modul): mahsulot id'сини eslaб qolиб, telefon so'раймiz.

```python
# handlers/user.py
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class Buyurtma(StatesGroup):
    telefon = State()


@router.callback_query(F.data.startswith("olish_"))
async def olish_start(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.split("_")[1])
    await state.update_data(product_id=product_id)      # mahsulotni eslab qolamiz
    await callback.message.answer("📞 Telefon raqamingizni yuboring:")
    await state.set_state(Buyurtma.telefon)
    await callback.answer()
```

Diqqat: `update_data` bilan `product_id` ni FSM "qutichasiga" saqladик (14-dars) — keyин buyurtма yozганда kerak bo'ladi.

## Telefonni qabul qilib, buyurtmani yozish

`telefon` holatида raqам keladi. Buyurtмани bazага yozамiz va admin'ga yuboramiz:

```python
from config import ADMIN_ID

@router.message(Buyurtma.telefon)
async def olish_telefon(message: Message, state: FSMContext):
    data = await state.get_data()
    m = await db.mahsulot_ol(data["product_id"])

    # Bazaga yozamiz
    await db.buyurtma_qosh(
        user_id=message.from_user.id,
        mahsulot=m.nom,
        telefon=message.text,
    )

    # Foydalanuvchiga tasdiq
    await message.answer(
        f"✅ Buyurtma qabul qilindi!\n"
        f"Mahsulot: {m.nom}\nTelefon: {message.text}"
    )

    # Admin'ga xabar (8-modul)
    await message.bot.send_message(
        ADMIN_ID,
        f"🔔 Yangi buyurtma!\n"
        f"Mahsulot: {m.nom} ({m.narx} so'm)\n"
        f"Telefon: {message.text}\n"
        f"Foydalanuvchi: {message.from_user.id}"
    )

    await state.clear()
```

Bu bitta handlerда **to'rt** ish: FSM'dan ma'lumot oliш, bazaдан mahsulot oliш, buyurtмani yozиш, admin'ga xabar. Admin'ga yuborиш `bot.send_message(ADMIN_ID, ...)` bilan (8-modul — broadcast'dagi usul).

## Buyurtma baza funksiyasi

`database.py` ga qo'шamiz (27-dars):

```python
# database.py
async def buyurtma_qosh(user_id: int, mahsulot: str, telefon: str):
    async with async_session() as session:
        session.add(Order(user_id=user_id, mahsulot=mahsulot, telefon=telefon))
        await session.commit()
```

## Admin: buyurtmalarni ko'rish

`handlers/admin.py` ga admin uchun buyurtmalar ro'yxати:

```python
async def barcha_buyurtmalar():            # database.py da
    async with async_session() as session:
        natija = await session.execute(select(Order))
        return natija.scalars().all()


@router.message(Command("buyurtmalar"))    # admin.py da (IsAdmin filtri bor)
async def buyurtmalar(message: Message):
    royxat = await db.barcha_buyurtmalar()
    if not royxat:
        await message.answer("Buyurtmalar yo'q.")
        return
    matn = "📋 Buyurtmalar:\n\n"
    for b in royxat:
        matn += f"• {b.mahsulot} — {b.telefon}\n"
    await message.answer(matn)
```

## Tabriklaymiz — loyiha tayyor!

ShopBot to'liq ishlaydi. Bitta buyurtma oqimида siz **deyarли butun kurs**ни ishlatдingiz:

| Qadam | Modul |
|-------|-------|
| Inline tugма "Sotib olish" | 4-modul (klaviaturalar) |
| callback ushlash, id ajratish | 4-modul |
| telefon so'rash (FSM) | 5-modul |
| buyurtмani bazага yozish | 6/9-modul |
| admin'ga xabar | 8-modul |
| toza papka tuzilmasi | 10-modul |

Siz endi **noldan to'liq Telegram bot** yoza olasiz: handlerlar, klaviaturалар, holatlar, baza, admin panel va toza arxitektura bilan. Bu — jiddий, ishга yaroqли ko'nikmа!

::: info Keyin nima qilish mumkin?
ShopBot'ni kengaytирinг: mahsulot **rasmlari** (7-modul, `file_id`), **savatchага ko'п mahsulot** (bazага `Cart` modeli), **to'lov** (Telegram Payments), mahsulotни **tahrirlaш/o'chириш** (admin). Har qo'шимча — o'rganган bilimingizни mustahkamlaydi.
:::

@pytask Buyurtma jarayoni (FSM)
"Sotib olish" (`olish_<id>`) bosilganda buyurtma jarayonini boshlang: mahsulot id'sini saqlang (`update_data`) va telefon so'rab `telefon` holatiga o'ting.
--- kod
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


class Buyurtma(StatesGroup):
    telefon = State()


# TODO: olish_ callback handleri (id saqlash, telefon so'rash, holat)
--- yechim
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


class Buyurtma(StatesGroup):
    telefon = State()


@dp.callback_query(F.data.startswith("olish_"))
async def olish_start(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.split("_")[1])
    await state.update_data(product_id=product_id)
    await callback.message.answer("Telefon raqamingizni yuboring:")
    await state.set_state(Buyurtma.telefon)
    await callback.answer()
--- tekshir
r = await feed_callback(data="olish_5")
ok(r.fired, "olish_ callback handleri ishlasin")
ok(bool(r.answers()), "telefon so'rang (callback.message.answer)")
ok(at.data_storage.get(1, {}).get("product_id") == 5, "product_id (5) ni FSM'da saqlang (update_data)")
ok(at.state_of() is not None and "telefon" in at.state_of().lower(), "telefon holatiga o'ting")
ok(r.cb_answered(), "callback.answer() chaqiring")
@end

@test
? "Sotib olish" tugmasi qanday callback yuboradi?
+ `olish_<id>` — masalan `olish_5`
- Mahsulot nomi
- Telefon
- "sotib_olish"
> Keyin id ajratilib, buyurtма jarayoni boshlanadi.

? Mahsulot id'si buyurtма jarayonida qayerda saqlanadi?
+ FSM "qutichasida" — `state.update_data(product_id=...)`
- Global o'zgaruvchida
- Bazada darhol
- Saqlanmaydi
> 14-dars: keyin `get_data` bilan olinadi.

? Telefon handleri bitta o'zida qancha ish bajaradi?
+ FSM'dan olish, bazaдан mahsulot, buyurtма yozish, admin'ga xabar
- Faqat javob
- Faqat yozish
- Hech narsa
> Bir nechta modul bilimi bitta handlerда birlashadi.

? Admin'ga yangi buyurtма haqida qanday xabar beriladi?
+ `message.bot.send_message(ADMIN_ID, ...)`
- `message.answer(...)`
- Avtomatik
- Email bilan
> 8-modul: boshqa chatга xabar `bot.send_message`.

? ADMIN_ID qayerdan olinadi?
+ `from config import ADMIN_ID` (28-dars)
- Kodда yoziladi
- Bazadan
- Foydalanuvchidan
> Barcha sozlama config.py da (28-dars).

? Buyurtмani bazага yozish qaysi naqshда?
+ `session.add(Order(...))` + `await session.commit()`
- SQL INSERT
- fayl yozish
- print
> 27-dars: SQLAlchemy obyekt bilan qo'shish.

? Admin buyurtmalarni ko'rishда bo'sh bo'lsa nima qilinadi?
+ "Buyurtmalar yo'q" deb xabar berib return
- Xato
- Bo'sh ro'yxat
- Bot o'chadi
> `if not royxat:` bilan tekshiriladi (29-dars uslubi).

? ShopBot loyihasi nimani ko'rsatdi?
+ Avvalги barcha modul bilimlari birga ishlab, to'liq bot yasalishini
- Faqat bitta modulни
- Baza yaratishni
- Tokenни
> Klaviatura, FSM, baza, admin, arxitektura — hammasи birga.
@end
