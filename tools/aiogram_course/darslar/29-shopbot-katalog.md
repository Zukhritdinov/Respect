---
title: ShopBot — katalog va mahsulotlar
module: Yakuniy loyiha: ShopBot
goal: Bazadan mahsulotlarni ko'rsatish, inline tugmalar bilan katalogni tuzish va admin orqali mahsulot qo'shishni bilish.
---
Arxitekturани tuzдik (28-dars). Endi botning **yuragи** — katalog: foydalanuvchи mahsulotlarни ko'ради, admin esa yangisини qo'шади. Bu darsда `database.py` funksiyalari, `keyboards/` va handlerlar birlaшади.

## Baza funksiyalari

9-modul uslubida `database.py` ga mahsulot funksiyаларини qo'шamiz:

```python
# database.py (funksiyalar qismi)
from sqlalchemy import select

async def mahsulot_qosh(nom: str, narx: int):
    async with async_session() as session:
        session.add(Product(nom=nom, narx=narx))
        await session.commit()


async def barcha_mahsulotlar():
    async with async_session() as session:
        natija = await session.execute(select(Product))
        return natija.scalars().all()


async def mahsulot_ol(product_id: int):
    async with async_session() as session:
        natija = await session.execute(
            select(Product).where(Product.id == product_id)
        )
        return natija.scalar_one_or_none()
```

Uchта funksiyа: qo'шиш, barchаsини oliш, bittаsини oliш (27-dars bilan bir xil naqsh).

## Katalog klaviaturasi (dinamik)

`keyboards/kb.py` da katalog tugмаларини **dinamik** yasaymiz (12-dars — Builder). Har mahsulot — bitta tugма, `callback_data` ichида uning **id** si:

```python
# keyboards/kb.py
from aiogram.utils.keyboard import InlineKeyboardBuilder

def katalog_kb(mahsulotlar):
    builder = InlineKeyboardBuilder()
    for m in mahsulotlar:
        builder.button(text=f"{m.nom} — {m.narx} so'm", callback_data=f"mahsulot_{m.id}")
    builder.adjust(1)                       # har qatorda 1 ta
    return builder.as_markup()
```

Har tugма `mahsulot_5` kabi callback yuborади — "5" — mahsulot id'sи (12-dars).

## Katalogni ko'rsatish

`handlers/user.py` da `/katalog` buyrug'и:

```python
# handlers/user.py
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

import database as db
from keyboards.kb import katalog_kb

router = Router()


@router.message(Command("katalog"))
async def katalog(message: Message):
    mahsulotlar = await db.barcha_mahsulotlar()
    if not mahsulotlar:
        await message.answer("Hozircha mahsulot yo'q.")
        return
    await message.answer("🛒 Katalog:", reply_markup=katalog_kb(mahsulotlar))
```

Avval bazаdan mahsulotlarни olamiz. Bo'sh bo'lса — xabar beramiz. Bor bo'lса — dinamik klaviatura bilan ko'rсatamiz.

## Mahsulotни bosganда — tafsilot

Foydalanuvchи tugмani bosса, `mahsulot_` callback keladi (11, 12-dars):

```python
@router.callback_query(F.data.startswith("mahsulot_"))
async def mahsulot_korish(callback: CallbackQuery):
    product_id = int(callback.data.split("_")[1])     # "mahsulot_5" -> 5
    m = await db.mahsulot_ol(product_id)

    if m is None:
        await callback.answer("Mahsulot topilmadi", show_alert=True)
        return

    await callback.message.answer(
        f"📦 {m.nom}\n💰 Narx: {m.narx} so'm",
        reply_markup=sotib_olish_kb(m.id)          # keyingi dars: savatcha
    )
    await callback.answer()
```

`callback.data.split("_")[1]` bilan id'ни ajratиб, bazаdan mahsulotни olamiz va tafsilotini ko'rсatamiz.

## Admin: mahsulot qo'shish (FSM)

`handlers/admin.py` da admin yangи mahsulot qo'шади — FSM bilan (5-modul): avval nom, keyин narx so'раймiz.

```python
# handlers/admin.py (asosiy qismlar)
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class YangiMahsulot(StatesGroup):
    nom = State()
    narx = State()


@router.message(Command("qosh"))
async def qosh_start(message: Message, state: FSMContext):
    await message.answer("Mahsulot nomini kiriting:")
    await state.set_state(YangiMahsulot.nom)


@router.message(YangiMahsulot.nom)
async def qosh_nom(message: Message, state: FSMContext):
    await state.update_data(nom=message.text)
    await message.answer("Narxini kiriting (faqat raqam):")
    await state.set_state(YangiMahsulot.narx)


@router.message(YangiMahsulot.narx)
async def qosh_narx(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Narx faqat raqam bo'lsin:")
        return
    data = await state.get_data()
    await db.mahsulot_qosh(data["nom"], int(message.text))
    await message.answer(f"✅ '{data['nom']}' qo'shildi!")
    await state.clear()
```

Diqqat: `handlers/admin.py` yuqoриsida `router.message.filter(IsAdmin(ADMIN_ID))` bor (23-dars) — shuning uchun `/qosh` faqat admin uchun. Narxни `isdigit()` bilan tekshирамiz (14-dars). Tayyor ma'лумотни bazага yozамiz (27-dars).

Ko'рдingizmi — bu dars **5, 9, 11, 12, 14, 23-darslar**ni birga ishlatди. Bilimlar birlaшмоqda!

@pytask Dinamik katalog klaviaturasi
Mahsulotlar ro'yxatidan dinamik `katalog_kb(mahsulotlar)` yasang: har mahsulot — bitta tugma, `callback_data` da uning id'si (`mahsulot_<id>`).
--- kod
from aiogram.utils.keyboard import InlineKeyboardBuilder

# TODO: katalog_kb(mahsulotlar) funksiyasini yozing
--- yechim
from aiogram.utils.keyboard import InlineKeyboardBuilder


def katalog_kb(mahsulotlar):
    builder = InlineKeyboardBuilder()
    for m in mahsulotlar:
        builder.button(text=f"{m.nom} — {m.narx}", callback_data=f"mahsulot_{m.id}")
    builder.adjust(1)
    return builder.as_markup()
--- tekshir
ok("katalog_kb" in ns, "katalog_kb(mahsulotlar) funksiyasini yozing")
if "katalog_kb" in ns:
    class P:
        def __init__(self, i, n, p):
            self.id = i; self.nom = n; self.narx = p
    mk = ns["katalog_kb"]([P(1, "Olma", 5000), P(2, "Non", 3000)])
    btns = [b for row in mk.inline_keyboard for b in row]
    ok(len(btns) == 2, "har mahsulot uchun bitta tugma bo'lsin")
    ok(any(b.callback_data == "mahsulot_1" for b in btns), "callback_data = mahsulot_<id> (masalan mahsulot_1)")
@end

@test
? Katalog klaviaturasi nega dinamik (Builder bilan) yasaladi?
+ Mahsulotlar soni bazaga qarab o'zgaradi — qo'lда yozib bo'lmaydi
- Chiroyliroq
- Majburiy
- Tezroq
> 12-dars: Builder tsikl bilan tugmalar yasaydi.

? Har mahsulot tugmasining callback_data'siga nima joylanadi?
+ Mahsulotning id'si — masalan `mahsulot_5`
- Mahsulot nomi
- Narx
- Hech narsa
> Keyin `.split("_")[1]` bilan id ajratiladi (12-dars).

? Katalog bo'sh bo'lganda (mahsulot yo'q) nima qilinadi?
+ "Hozircha mahsulot yo'q" deb xabar berib, return qilinadi
- Xato chiqadi
- Bot o'chadi
- Bo'sh klaviatura
> `if not mahsulotlar:` bilan tekshiriladi.

? `int(callback.data.split("_")[1])` nega `int(...)` ga o'raladi?
+ split matn beradi; bazada id son, shuning uchun songa aylantiriladi
- Tezlik uchun
- Kerak emas
- Xavfsizlik uchun
> `"mahsulot_5"` -> `"5"` (matn) -> `5` (son).

? Admin mahsulot qo'shishда qaysi texnika ishlatiladi?
+ FSM (nom -> narx bosqichlari)
- Oddiy Command
- Middleware
- Faqat callback
> Ketma-ket ma'lumot so'rash — FSM (5-modul).

? Narx kiritishда nima tekshiriladi?
+ `message.text.isdigit()` — faqat raqam ekanligi
- Uzunligi
- Katta harf
- Hech narsa
> 14-dars: noto'g'ri bo'lsa `return` bilan qayta so'raladi.

? `/qosh` buyrug'i nega faqat admin uchun ishlaydi?
+ `handlers/admin.py` yuqorida `router.message.filter(IsAdmin(...))` bor
- Avtomatik
- Kodда `if` bor
- Hamma uchun ishlaydi
> 23-dars: router darajasidagi filtr butun faylni himoyalaydi.

? Bu dars qaysi oldingi modullarni birlashtiradi?
+ FSM, baza, klaviaturalar, admin filtr (5, 9, 11, 12, 14, 23)
- Faqat FSM
- Faqat baza
- Hech qanday
> Yakuniy loyiha avvalги bilimlarni birga ishlatadi.
@end
