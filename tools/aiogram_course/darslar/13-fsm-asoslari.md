---
title: FSM nima va holatlar
module: FSM — holatlar mashinasi
goal: FSM g'oyasini tushunish, State/StatesGroup yaratish va foydalanuvchini holatdan holatga o'tkazishni bilish.
---
Hozircha botimiz har xabarга **alohida** javob berди — "savol–javob" eslab qolмасдан. Lekin ko'п hollarда bot foydalanuvchидан **ketма-ket** ma'лумот so'раши kerak: ism → yosh → telefon. Buning uchun **FSM** bor.

## Muammo: bot "eslab qolmaydi"

Tasavvur qiling, ro'yxатдан o'tкazиш kerak: avval ism, keyин yosh so'раймiz. Oddiy handler bilan muammо:

> Bot: Ismingiz?
> User: Ali
> Bot: ??? — bot "Ali" ni ism deб qayerдан bilади?

Bot har xabarни **mustaqил** ko'ради — "hozир ism kutaётган edим" deган xotirа yo'q. Kerак: botда "hozир qaйси bosqичдамiz" degan **holat** bo'лsin.

## FSM — holatlar mashinasi

**FSM** (Finite State Machine — chekли holatlar mashinasi) — foydalanuvchини **bosqичма-bosqич** olib boradigan tizим. Har foydalanuvchи uchun bot "hozир qaйси holatда" ekanини eslaб turади:

```
[bosh] --> [ism kutilmoqda] --> [yosh kutilmoqda] --> [tugadi]
```

Har holatда bot boshqача munosabатда bo'ladi: "ism kutilmoqda" holatида kelган xabarни **ism** deб qabul qiladi, "yosh kutilmoqda" da esа **yosh** deб.

## State va StatesGroup

Holatlarni e'лон qilamiz. Import:

```python
from aiogram.fsm.state import State, StatesGroup
```

- `State()` — bitta holat;
- `StatesGroup` — bog'liq holatlar **guruhи** (klass).

```python
class Registration(StatesGroup):
    name = State()   # ism kutilayotgan holat
    age = State()    # yosh kutilayotgan holat
```

Bu — "ro'yxатдан o'tкazиш" jarayonида ikки bosqич borлигини bildiradi: `Registration.name` va `Registration.age`.

## FSMContext — holat bilan ishlash

Har handlerга aiogram **`state`** nomли maxsus parametr bera oladi — u orqали holatни o'qиймiz va o'zgaртiramiz. Import:

```python
from aiogram.fsm.context import FSMContext
```

Handlerга uni **qo'шиб qo'ямiz** (aiogram o'зи to'лдiradi):

```python
@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingizni kiriting:")
    await state.set_state(Registration.name)   # holatni o'rnatamiz
```

`await state.set_state(Registration.name)` — "endi bu foydalanuvchи **ism kutilmoqда** holatида" degani.

## Holat bo'yicha xabar ushlash

Endi eng muhim qism: handlerга filtr sifatида **holatни** beramiz. Ya'ni "faqat `Registration.name` holatида kelган xabarни ushlа":

```python
@dp.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await message.answer(f"Salom, {message.text}! Yoshingizni kiriting:")
    await state.set_state(Registration.age)    # keyingi bosqichga o'tamiz
```

Bu handler **faqat** foydalanuvchи `name` holatида bo'lгандагina ishlaydi. Ichида biz keyинги holat `age` ga o'тamiz.

Keyин `age` holatини ushlаймiz:

```python
@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    await message.answer(f"Yoshingiz: {message.text}. Rahmat!")
    await state.clear()                        # jarayon tugadi
```

`await state.clear()` — jarayон tugaдi, holat tozalanди (foydalanuvchи "bosh" holatга qaйtди).

::: info Har foydalanuvchi — o'z holatida
Holat **har foydalanuvchи uchun alohida** saqlanади. Ya'ni Ali `age` holatида, Vali esа `name` holatида bo'лиши — muammosiz. aiogram buni o'зи boshqarади; siz faqat `set_state` / `clear` ni chaqirasiz.

Holat qaерда saqlanади? `Dispatcher()` ni oddий yaratganда u xotirада (**MemoryStorage**) saqlanади. Bu demak: bot **o'chиб-yoniса** holatlar yo'qolади. Katta loyihада uni Redis'га ko'чиришади — hozирча xotirа yetarли.
:::

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


class Registration(StatesGroup):
    name = State()
    age = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingizni kiriting:")
    await state.set_state(Registration.name)


@dp.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await message.answer(f"Salom, {message.text}! Endi yoshingizni kiriting:")
    await state.set_state(Registration.age)


@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    await message.answer(f"Yoshingiz: {message.text}. Ro'yxatdan o'tdingiz!")
    await state.clear()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Keyинги darsда kiritilган ism va yoshни **saqlаб**, oxirида birga ko'rсatamiz.

@pytask Ikki bosqichli FSM
Ikki holatli guruh (`ism`, `shahar`) yarating. `/start` da ism so'rab `ism` holatiga o'ting; ism kelganda shaharni so'rab `shahar` holatiga o'ting.
--- kod
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()

# TODO: Anketa (ism, shahar) va ikki handler
--- yechim
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


class Anketa(StatesGroup):
    ism = State()
    shahar = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingiz?")
    await state.set_state(Anketa.ism)


@dp.message(Anketa.ism)
async def get_ism(message: Message, state: FSMContext):
    await message.answer("Shahringiz?")
    await state.set_state(Anketa.shahar)
--- tekshir
r1 = await feed(text="/start")
ok(r1.fired and r1.answers(), "/start ism so'rasin")
ok(at.state_of() is not None, "/start dan keyin 'ism' holatiga o'ting (set_state)")
r2 = await feed(text="Ali")
ok(r2.fired and r2.answers(), "ism kelganda shahar so'rasin")
ok(at.state_of() is not None and "shahar" in at.state_of().lower(), "ism dan keyin 'shahar' holatiga o'ting")
@end

@test
? FSM nimani hal qiladi?
+ Botning foydalanuvchidan ketma-ket (bosqichma-bosqich) ma'lumot so'rashini
- Botni tezlashtirishni
- Rasm yuborishni
- Tokenni saqlashni
> FSM "hozir qaysi bosqichdamiz" degan holatni eslab turadi.

? FSM qanday ochiladi?
+ Finite State Machine — chekli holatlar mashinasi
- Fast Simple Mode
- File Storage Manager
- Function State Method
> FSM foydalanuvchini holatdan holatga o'tkazadigan tizim.

? Bog'liq holatlar guruhi qanday e'lon qilinadi?
+ `StatesGroup` dan meros olgan klass, ichida `State()` lar
- Oddiy ro'yxat bilan
- Lug'at (dict) bilan
- Funksiya bilan
> `class Registration(StatesGroup): name = State()` — har atribut bitta holat.

? Handlerda holat bilan ishlash uchun qaysi parametr qo'shiladi?
+ `state: FSMContext`
- `fsm: dict`
- `storage: Storage`
- `ctx: Context`
> aiogram `state: FSMContext` ni o'zi to'ldiradi; u orqali holatni o'qib-o'zgartirasiz.

? Foydalanuvchini biror holatga o'tkazish uchun nima chaqiriladi?
+ `await state.set_state(Registration.name)`
- `state.name = True`
- `state.go(...)`
- `state.start()`
> `set_state` foydalanuvchining joriy holatini belgilaydi.

? `@dp.message(Registration.name)` handleri qachon ishlaydi?
+ Faqat foydalanuvchi `Registration.name` holatida bo'lganda
- Har qanday xabarda
- Faqat /start da
- Hech qachon
> Holat filtr sifatida beriladi — handler shu holatdagina ishlaydi.

? Jarayon tugaganda holatni tozalash uchun nima chaqiriladi?
+ `await state.clear()`
- `state.delete()`
- `state.reset()`
- `state.stop()`
> `clear()` holatni tozalaydi, foydalanuvchi "bosh" holatga qaytadi.

? Oddiy `Dispatcher()` da holatlar qayerda saqlanadi va bundan qanday xulosa chiqadi?
+ Xotirada (MemoryStorage) — bot o'chib-yonsa holatlar yo'qoladi
- Diskda, abadiy saqlanadi
- Telegram serverida
- Saqlanmaydi
> Standart MemoryStorage xotirada ishlaydi; qayta ishga tushganda holat yo'qoladi.
@end
