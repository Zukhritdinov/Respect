---
title: Reply klaviatura — tugmalar
module: Klaviaturalar
goal: Chat pastida chiqadigan tugmalar (ReplyKeyboardMarkup) yaratish, joylash va yashirishni bilish.
---
Foydalanuvchини har safar qo'лда yozишга majburlaш — noqulай. Telegram'да **tugмалар** bor: foydalanuvchи bosса bo'лди. Bu darsда pastда, yoziш oynаси ustида chiqадиган **Reply klaviatura** ни o'rganamiz.

## Reply klaviatura nima

**Reply klaviatura** — yoziш maydoни o'rнида chiqадиган tugмалар. Tugмани bossangiz — uning **matni** botга oddiy xabar sifatида yuborилади. Ya'ni "Menyu" tugмаси aslида `Menyu` degan matn yuborади.

Shuning uchun uni **8-darsдаги `F.text == "..."`** bilan birga ishlатамiz: tugма matnни yuborади, handler esа o'sha matnни ushlайди.

## Oddiy klaviatura yaratish

Uchta klassни import qilamiz:

```python
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
```

- `KeyboardButton` — bitta tugма;
- `ReplyKeyboardMarkup` — tugмалар **to'plами** (klaviatura).

```python
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Menyu"), KeyboardButton(text="Yordam")],
        [KeyboardButton(text="Biz haqimizda")],
    ],
    resize_keyboard=True,
)
```

`keyboard` — bu **ro'yxatlar ro'yxati**. Har ichки ro'yxat — bitta **qator**. Yuqoридаги misolда:

- 1-qator: `Menyu`, `Yordam` (yonма-yon);
- 2-qator: `Biz haqimizda` (o'зи).

`resize_keyboard=True` — tugмаларни ekrанга moslaб kичkinaроq qiladi (busiz ular juда katta bo'ладi). **Doim** `True` qo'yинг.

## Klaviaturani yuborish

Klaviaturани xabar bilan birga `reply_markup` orqали yuboramiz:

```python
@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Tanlang:", reply_markup=keyboard)
```

Endi foydalanuvchида pastда 3 ta tugма chiqади. Biror tugмани bossа — uning matni botга yuborилади, va biz uni ushlаймiz:

```python
@dp.message(F.text == "Yordam")
async def help_btn(message: Message):
    await message.answer("Bu yordam bo'limi.")
```

## one_time_keyboard

`one_time_keyboard=True` qo'ysangiz, foydalanuvchи bitta tugма bosganдан keyин klaviatura **yiqilади** (yashiriнади, lekin yo'qolмайди):

```python
keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Tayyor")]],
    resize_keyboard=True,
    one_time_keyboard=True,
)
```

## Klaviaturani olib tashlash

Klaviaturани butunlай **yo'qотиш** uchun `ReplyKeyboardRemove` yuborilади:

```python
from aiogram.types import ReplyKeyboardRemove

@dp.message(F.text == "Yopish")
async def close_kb(message: Message):
    await message.answer("Klaviatura yopildi.", reply_markup=ReplyKeyboardRemove())
```

::: warn Tugma matni va handler bir xil bo'lsin
Reply tugма faqat o'з **matnини** yuborади — hech qanday "sehrли bog'liqлik" yo'q. Agar tugма `text="Menyu"` bo'lса, uni ushlайдиган handler ham aynan `F.text == "Menyu"` bo'лиши kerak. Harf, bo'шлиq yoki emoji farq qilса — handler ishlамайди. Tugма va handlerда **bir xil** matn yozинг.
:::

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove,
)

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Menyu"), KeyboardButton(text="Yordam")],
        [KeyboardButton(text="Yopish")],
    ],
    resize_keyboard=True,
)


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Tanlang:", reply_markup=main_kb)


@dp.message(F.text == "Menyu")
async def menu_btn(message: Message):
    await message.answer("Bu menyu.")


@dp.message(F.text == "Yordam")
async def help_btn(message: Message):
    await message.answer("Bu yordam.")


@dp.message(F.text == "Yopish")
async def close_btn(message: Message):
    await message.answer("Yopildi.", reply_markup=ReplyKeyboardRemove())


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

## Qanday ko'rinadi

Reply klaviatura yoziш maydoни ustida, katta bo'z tugмалar bo'lib chiqади. Tugмалarни tahrирlaб ko'rинг:

@demo 230
<div class="tg">
  <div class="msg bot">Tanlang:</div>
  <div class="rkb">
    <button>Menyu</button>
    <button>Yordam</button>
  </div>
  <div class="rkb">
    <button>Yopish</button>
  </div>
</div>
--- css
.tg { background:#dfe6ee; padding:14px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif; }
.msg { max-width:260px; padding:9px 13px; border-radius:14px; font-size:15px;
       background:#fff; color:#17212b; border-bottom-left-radius:4px;
       box-shadow:0 1px 1px rgba(0,0,0,.08); margin-bottom:12px; }
.rkb { display:flex; gap:6px; margin-top:6px; }
.rkb button { flex:1; border:none; background:#fff; color:#17212b; padding:11px;
       border-radius:8px; font-size:15px; cursor:pointer; box-shadow:0 1px 1px rgba(0,0,0,.1); }
.rkb button:hover { background:#f2f5f8; }
@end

@pytask Reply klaviatura
Ikki qatorli reply klaviatura yasang: 1-qatorda "Katalog" va "Savatcha", 2-qatorda "Yordam". `/start` da uni yuboring.
--- kod
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

dp = Dispatcher()

kb = None  # TODO: klaviaturani yasang


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Tanlang:", reply_markup=kb)
--- yechim
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

dp = Dispatcher()

kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Katalog"), KeyboardButton(text="Savatcha")],
        [KeyboardButton(text="Yordam")],
    ],
    resize_keyboard=True,
)


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Tanlang:", reply_markup=kb)
--- tekshir
r = await feed(text="/start")
ok(r.fired and r.answers(), "/start javob bersin")
a = r.event.rec["answers"]
kb = a[0]["kw"].get("reply_markup") if a else None
ok(kb is not None, "javobda reply_markup=kb bo'lsin")
texts = [b.text for row in (kb.keyboard if kb else []) for b in row]
ok("Katalog" in texts and "Savatcha" in texts and "Yordam" in texts, "tugmalar: Katalog, Savatcha, Yordam")
ok(kb is not None and len(kb.keyboard) == 2, "ikki qator bo'lsin")
@end

@test
? Reply klaviaturada tugma bosilganda botga nima yuboriladi?
+ Tugmaning matni oddiy xabar sifatida
- Tugmaning raqami
- Maxsus kod
- Hech narsa
> Reply tugma o'z matnini yuboradi; shuning uchun `F.text == "..."` bilan ushlanadi.

? `ReplyKeyboardMarkup` dagi `keyboard` nima ko'rinishda bo'ladi?
+ Ro'yxatlar ro'yxati — har ichki ro'yxat bitta qator
- Oddiy bitta ro'yxat
- Lug'at (dict)
- Matn
> Har ichki ro'yxat bir qator tugmalarni bildiradi.

? `resize_keyboard=True` nima qiladi?
+ Tugmalarni ekranga moslab kichikroq qiladi
- Tugmalarni o'chiradi
- Botni qayta ishga tushiradi
- Rang beradi
> Busiz tugmalar juda katta bo'ladi; doim `True` qo'yish tavsiya etiladi.

? Klaviatura xabar bilan qaysi parametr orqali yuboriladi?
+ `reply_markup=keyboard`
- `keyboard=...`
- `markup=...`
- `buttons=...`
> `message.answer("...", reply_markup=keyboard)` klaviaturani biriktiradi.

? `one_time_keyboard=True` nima qiladi?
+ Bitta tugma bosilgandan keyin klaviaturani yig'adi (yashiradi)
- Tugmalarni ko'paytiradi
- Botni to'xtatadi
- Hech narsa
> Foydalanuvchi tanlagach klaviatura yig'iladi, lekin butunlay o'chmaydi.

? Klaviaturani butunlay olib tashlash uchun nima yuboriladi?
+ `ReplyKeyboardRemove()`
- `None`
- `keyboard=[]`
- `delete_keyboard()`
> `reply_markup=ReplyKeyboardRemove()` klaviaturani yo'qotadi.

? Tugma `text="Menyu"`, lekin handler `F.text == "menyu"` (kichik harf). Nima bo'ladi?
+ Handler ishlamaydi — matnlar aynan bir xil emas
- Baribir ishlaydi
- Bot xato beradi
- Klaviatura yopiladi
> Tugma matni va handler sharti aynan mos kelishi kerak (harf, bo'shliq, emoji ham).

? Ikki tugmani bitta qatorda yonma-yon qo'yish uchun nima qilinadi?
+ Ularni bitta ichki ro'yxatga joylash: `[KeyboardButton(...), KeyboardButton(...)]`
- Har birini alohida ichki ro'yxatga
- `resize_keyboard`
- Mumkin emas
> Bitta ichki ro'yxatdagi tugmalar bir qatorda yonma-yon chiqadi.
@end
