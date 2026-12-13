---
title: FSM — bekor qilish va to'liq forma
module: FSM — holatlar mashinasi
goal: Jarayonni istalgan paytda bekor qilish, holatni tekshirish va tugmalar bilan to'liq so'rovnoma yasashni bilish.
---
Formani yozдik, lekin bitta muhim narsa yetишмайди: foydalanuvchи **o'rtада fikrидан qaйтsa**? Hozир u "qamаб" qolади — ism yoki yosh kutilаверади. Bu darsда **bekor qilиш**ни qo'шamiz va to'liqроq forma yasaymiz.

## /bekor — jarayonni to'xtatish

Istаlган holatда ishlайдиган bekor qilиш buyrug'и yozamiz. Buning uchun handlerга `StateFilter("*")` beramiz — "**har qanday** holatда ishlа":

```python
from aiogram.filters import Command, StateFilter

@dp.message(Command("bekor"), StateFilter("*"))
async def cancel(message: Message, state: FSMContext):
    current = await state.get_state()
    if current is None:
        await message.answer("Hozir bekor qiladigan jarayon yo'q.")
        return

    await state.clear()
    await message.answer("Bekor qilindi.")
```

Bu yerда:

- `StateFilter("*")` — "`*`" degani **barcha** holat (va holatsiz paytни ham);
- `await state.get_state()` — hozирги holatни qaytаради (holat yo'q bo'лsa — `None`);
- agar jarayон ketayотган bo'lса — `clear()` bilan to'xtатamiz.

::: info get_state() — "hozir qaysi holatdamiz?"
`await state.get_state()` holatни **o'qиб ko'ради** (o'zgaртирмайди). U yo `"Registration:age"` kabi qiymat, yo `None` qaytаради. `None` — foydalanuvchи hech qanday jarayонда emas (bo'sh). Buni bekor qiliш, yoki "hozир nима qilaётган edik?" ni bilиш uchun ishlатamiz.
:::

## Tugmalar bilan tanlov so'rash

Ba'zан foydalanuvchи **o'зи yozишi** emas, **tanlаши** kerак (jins, viloyat...). Bunда holatда matn emas, **inline tugмани** kutamiz. Masalan jinsни so'раймiz:

```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram import F

jins_kb = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="Erkak", callback_data="jins_erkak"),
    InlineKeyboardButton(text="Ayol", callback_data="jins_ayol"),
]])
```

So'рашда tugмани yuboramiz va `gender` holatига o'тamiz:

```python
@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Jinsingizni tanlang:", reply_markup=jins_kb)
    await state.set_state(Registration.gender)
```

Endi `gender` holatида **matn** emas, **callback** kutamiz — shuning uchun `callback_query` handlerига holatни filtr qilamiz:

```python
@dp.callback_query(Registration.gender, F.data.startswith("jins_"))
async def get_gender(callback: CallbackQuery, state: FSMContext):
    jins = callback.data.split("_")[1]        # "erkak" yoki "ayol"
    await state.update_data(gender=jins)

    data = await state.get_data()
    await callback.message.edit_text(
        f"✅ Tayyor!\nIsm: {data['name']}\nYosh: {data['age']}\nJins: {data['gender']}"
    )
    await state.clear()
    await callback.answer()
```

Diqqat: handlerга `Registration.gender` **ham** filtr — ya'ni "`gender` holatида **va** callback `jins_` bilan boshlanса". Ikки filtr vergul bilan birlaшган (8-dars — "VA").

## To'liq misol (ism → yosh → jins)

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton,
)
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


class Registration(StatesGroup):
    name = State()
    age = State()
    gender = State()


jins_kb = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="Erkak", callback_data="jins_erkak"),
    InlineKeyboardButton(text="Ayol", callback_data="jins_ayol"),
]])


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingizni kiriting (/bekor — to'xtatish):")
    await state.set_state(Registration.name)


@dp.message(Command("bekor"), StateFilter("*"))
async def cancel(message: Message, state: FSMContext):
    if await state.get_state() is None:
        await message.answer("Hozir jarayon yo'q.")
        return
    await state.clear()
    await message.answer("Bekor qilindi.")


@dp.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(Registration.age)


@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Yoshingizni raqamda kiriting:")
        return
    await state.update_data(age=message.text)
    await message.answer("Jinsingizni tanlang:", reply_markup=jins_kb)
    await state.set_state(Registration.gender)


@dp.callback_query(Registration.gender, F.data.startswith("jins_"))
async def get_gender(callback: CallbackQuery, state: FSMContext):
    await state.update_data(gender=callback.data.split("_")[1])
    data = await state.get_data()
    await callback.message.edit_text(
        f"✅ Tayyor!\nIsm: {data['name']}\nYosh: {data['age']}\nJins: {data['gender']}"
    )
    await state.clear()
    await callback.answer()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Bu — to'liq, **professional** ro'yxатдан o'tкazиш formаси: matn, raqам tekshiриши, tugма tanlови va bekor qiliш. 9-moduldагi ShopBot'да buyurtma qabul qilишда aynан shu usul ishlатилади.

@pytask /bekor buyrug'i
Istalgan holatda ishlaydigan `/bekor` buyrug'ini yozing: jarayon bo'lsa — tozalab xabar bersin, bo'lmasa — "jarayon yo'q" desin.
--- kod
from aiogram import Dispatcher
from aiogram.filters import Command, StateFilter
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

dp = Dispatcher()

# TODO: /bekor handleri (StateFilter("*"))
--- yechim
from aiogram import Dispatcher
from aiogram.filters import Command, StateFilter
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


@dp.message(Command("bekor"), StateFilter("*"))
async def bekor(message: Message, state: FSMContext):
    if await state.get_state() is None:
        await message.answer("Hozir bekor qiladigan jarayon yo'q.")
        return
    await state.clear()
    await message.answer("Bekor qilindi.")
--- tekshir
r1 = await feed(text="/bekor")
ok(r1.fired, "/bekor handleri ishlasin (StateFilter('*'))")
ok("yo'q" in r1.all_text().lower() or "yoq" in r1.all_text().lower(), "jarayon yo'q bo'lsa shuni ayting")
at.storage[1] = "Test:bosqich"
r2 = await feed(text="/bekor")
ok("bekor" in r2.all_text().lower(), "jarayon bor bo'lsa bekor qilindi deng")
ok(at.storage.get(1) is None, "bekor qilganda holatni tozalang (state.clear)")
@end

@test
? Istalgan holatда ishlaydigan handler uchun qaysi filtr beriladi?
+ `StateFilter("*")`
- `Command("*")`
- `F.text`
- `AnyState()`
> `"*"` barcha holatni (va holatsiz paytni) bildiradi.

? `await state.get_state()` nima qaytaradi, agar foydalanuvchi hech qanday jarayonda bo'lmasa?
+ `None`
- `"bosh"`
- `False`
- Bo'sh lug'at
> Holat yo'q bo'lsa `None`; shuning uchun bekor qilishdan oldin shuni tekshiramiz.

? `get_state()` holatni o'zgartiradimi?
+ Yo'q — faqat o'qib ko'radi
- Ha, tozalaydi
- Ha, keyingiga o'tkazadi
- Ha, qayta boshlaydi
> `get_state()` joriy holatni o'qiydi, o'zgartirmaydi.

? Jins holatida matn emas, inline tugma kutilsa, handler qanday yoziladi?
+ `@dp.callback_query(Registration.gender, F.data.startswith("jins_"))`
- `@dp.message(Registration.gender)`
- `@dp.callback_query(F.text)`
- `@dp.message(F.data)`
> Holat callback_query handlerига filtr sifatida qo'yiladi.

? `@dp.callback_query(Registration.gender, F.data.startswith("jins_"))` dagi ikki filtr qanday bog'langan?
+ VA — gender holatida VA callback "jins_" bilan boshlansa
- YOKI
- Inkor
- Hech qanday
> Vergul bilan sanalgan filtrlar "VA" ma'nosida (8-dars).

? Bekor qilishда jarayon ketayotgan bo'lsa nima qilinadi?
+ `await state.clear()` bilan holat tozalanadi
- Bot o'chiriladi
- Xabar o'chiriladi
- Hech narsa
> `clear()` jarayonni to'xtatadi va holatни tozalaydi.

? Nega yosh handlerida noto'g'ri kiritishда `return` ishlatiladi?
+ Holatni o'zgartirmay, foydalanuvchidan qayta so'rash uchun
- Botni to'xtatish uchun
- Keyingi bosqichga o'tish uchun
- Xatoni yashirish uchun
> `return` holatni o'zgartirmaydi, shuning uchun bir xil bosqich takrorlanadi.

? callback handler oxirida `callback.answer()` nega kerak?
+ Tugmadagi "yuklanmoqda" belgisini yo'qotish uchun
- Holatni saqlash uchun
- Yangi tugma qo'shish uchun
- Botni tezlashtirish uchun
> Har callback handlerда `callback.answer()` yozish kerak (11-dars).
@end
