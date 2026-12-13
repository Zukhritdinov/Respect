---
title: Buyruqlar (Command) va matnga javob
module: Handlerlar va filtrlar
goal: Command filtri bilan turli buyruqlarga, oddiy matnga javob berish va bot menyusini sozlashni bilish.
---
2-modulда `/start` ga javob berдik. Endi boshqa **buyruqlar** (`/help`, `/menu`...) va shunchaki yozilган **matnга** javob berишni o'rganamiz. Yana botга chiroyли **menyu** qo'шamiz.

## Command filtri — boshqa buyruqlar

`/start` uchun `CommandStart()` ishlatган edik. Boshqa buyruqlar uchun **`Command`** filtri bor:

```python
from aiogram.filters import Command

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Bu yordam matni. /start — boshlash.")
```

Bu `/help` yozилганда ishlaydi. Diqqat: `Command("help")` da `/` ni yozмайсiz — aiogram o'зи qo'шади (3-darsни eslang).

Bir nechта buyruqни bitta handlerга bog'lаш ham mumkин:

```python
@dp.message(Command("menu", "boshqa"))
async def menu_cmd(message: Message):
    await message.answer("Bu menyu.")
```

Bu `/menu` ham, `/boshqa` ham ishlатганда bir xil javob beradi.

## Oddiy matnga javob

Buyruqсиз, shunchaki yozилган matnга javob berиш uchun — filtersiz handler:

```python
@dp.message()
async def echo(message: Message):
    await message.answer(f"Siz yozdingiz: {message.text}")
```

Bu **har qanday** xabarга javob beradi (buyruq bo'lmagan).

::: warn Handlerlar tartibi MUHIM!
aiogram handlerlarни **yuqoридан pastga** tekshiradi va **birinchi mosини** ishlатади. Shuning uchun filtersiz (`@dp.message()`) handlerни **eng pastga** qo'yинг. Agar uni `/start` dan yuqoрига qo'ysangiz, u hamма xabarни "ushlаб qoladi" va `/start` handleri **hech qachon ishlамайди**.

To'g'ri tartib: avval aniq buyruqlar (`CommandStart`, `Command`), eng oxirida umumiy (`@dp.message()`).
:::

## Bot menyusini sozlash

Telegram'да botга chap pastда **menyu** (buyruqlar ro'yxati) ko'rсatiш mumkин — foydalanuvchi qaysi buyruqlar borлигини ko'ради. Buni kodда `set_my_commands` bilan qilamiz:

```python
from aiogram.types import BotCommand

async def main():
    await bot.delete_webhook(drop_pending_updates=True)

    # Menyuni o'rnatamiz
    await bot.set_my_commands([
        BotCommand(command="start", description="Boshlash"),
        BotCommand(command="help", description="Yordam"),
        BotCommand(command="menu", description="Menyu"),
    ])

    await dp.start_polling(bot)
```

Har bir `BotCommand` da `command` — buyruq nomi (`/` siz), `description` — foydalanuvchiga ko'ринадиган izoh. Endi foydalanuvchi "Menu" tugмасини bosса, shu ro'yxatни ko'ради.

::: info Menyu — qulaylik uchun
Menyu majburий emas, lekin foydalanuvchиga botни qanday ishlatишни ko'rsатади — professional botlar doim menyu qo'yади. U faqat buyruqlarни **ko'рsatади**; ularни **ishlатадиган** handlerlarни baribir o'зингиз yozaсiz.
:::

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, BotCommand

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Salom! /help — yordam.")


@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Bu yordam. /start, /help, /menu buyruqlari bor.")


@dp.message(Command("menu"))
async def menu_cmd(message: Message):
    await message.answer("Bu menyu.")


# Eng pastda — umumiy handler
@dp.message()
async def echo(message: Message):
    await message.answer(f"Siz yozdingiz: {message.text}")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands([
        BotCommand(command="start", description="Boshlash"),
        BotCommand(command="help", description="Yordam"),
        BotCommand(command="menu", description="Menyu"),
    ])
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

## Qanday ko'rinadi

Foydalanuvchи buyruq (o'ngда, ko'k) yuborади, bot javob berади (chapда, oq). Tahrирlaб ko'rинг:

@demo 200
<div class="tg">
  <div class="msg out">/help</div>
  <div class="msg bot">Bu yordam. /start, /help, /menu buyruqlari bor.</div>
</div>
--- css
.tg { background:#dfe6ee; padding:16px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif;
      display:flex; flex-direction:column; gap:8px; }
.msg { max-width:270px; padding:9px 13px; border-radius:14px; font-size:15px;
       line-height:1.35; box-shadow:0 1px 1px rgba(0,0,0,.08); }
.bot { background:#fff; color:#17212b; align-self:flex-start; border-bottom-left-radius:4px; }
.out { background:#3390ec; color:#fff; align-self:flex-end; border-bottom-right-radius:4px; }
@end

@pytask /help va echo handlerlari
`/help` buyrug'iga javob beradigan handler va har qanday matnga javob qaytaradigan echo handler yozing — ularni to'g'ri tartibda joylashtiring.
--- kod
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

dp = Dispatcher()

# TODO: /help handleri va echo handleri (to'g'ri tartibda)
--- yechim
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

dp = Dispatcher()


@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Bu yordam matni.")


@dp.message()
async def echo(message: Message):
    await message.answer(f"Siz yozdingiz: {message.text}")
--- tekshir
r1 = await feed(text="/help")
ok(r1.fired, "/help handleri ishlasin")
ok("yordam" in r1.all_text().lower(), "/help yordam matnini qaytarsin (echo'ga tushib ketmasin — tartik!)")
r2 = await feed(text="salom")
ok(r2.fired and "salom" in r2.all_text().lower(), "oddiy matnga echo handler javob bersin")
@end

@test
? `/help` buyrug'iga javob beradigan handler uchun qaysi filtr ishlatiladi?
+ `Command("help")`
- `CommandStart()`
- `Help()`
- `Command("/help")`
> `Command("help")` `/help` ni ushlaydi; `/` ni yozmaysiz, aiogram o'zi qo'shadi.

? Bir nechta buyruqni bitta handlerga bog'lash uchun nima qilinadi?
+ `Command("menu", "boshqa")` — vergul bilan bir nechta nom yoziladi
- Har biriga alohida fayl ochiladi
- Mumkin emas
- `Command("menu/boshqa")`
> Vergul bilan sanalgan buyruqlarning har biri bir xil handlerni ishlatadi.

? Buyruqsiz, har qanday oddiy matnga javob beradigan handler qanday yoziladi?
+ `@dp.message()` (filtrsiz)
- `@dp.message(Command())`
- `@dp.text()`
- `@dp.message(CommandStart())`
> Filtrsiz `@dp.message()` har qanday (buyruq bo'lmagan) xabarga javob beradi.

? Filtrsiz `@dp.message()` handlerini qayerga qo'yish kerak?
+ Eng pastga — boshqa aniq handlerlardan keyin
- Eng yuqoriga
- Boshqa fay'lga
- Farqi yo'q
> aiogram birinchi mos handlerni ishlatadi; umumiy handler yuqorida bo'lsa, qolganlari ishlamaydi.

? Agar `@dp.message()` ni `/start` handleridan yuqoriga qo'ysangiz nima bo'ladi?
+ U hamma xabarni ushlab qoladi, `/start` handleri hech qachon ishlamaydi
- Hech narsa o'zgarmaydi
- Bot tezlashadi
- `/start` ikki marta ishlaydi
> Tartib muhim: umumiy handler barcha xabarni "yutib" yuboradi.

? Botning menyusini (buyruqlar ro'yxatini) qaysi funksiya o'rnatadi?
+ `bot.set_my_commands([...])`
- `bot.menu()`
- `dp.set_commands()`
- `BotCommand.show()`
> `set_my_commands` ga `BotCommand` ro'yxati beriladi; Telegram menyuda ko'rsatadi.

? `BotCommand(command="help", description="Yordam")` dagi `description` nima?
+ Foydalanuvchiga menyuда ko'rinadigan izoh
- Buyruqning kodi
- Token
- Handler nomi
> `command` — buyruq nomi (/ siz), `description` — menyuда ko'rinadigan tushuntirish.

? Menyu buyruqlarni ko'rsatadi. Ularga javob berishni kim ta'minlaydi?
+ Baribir siz yozgan handlerlar
- Menyuning o'zi avtomatik
- BotFather
- Telegram serveri
> `set_my_commands` faqat ro'yxatni ko'rsatadi; javobni handlerlar beradi.
@end
