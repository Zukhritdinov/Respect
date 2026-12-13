---
title: /start — birinchi handler
module: Birinchi bot
goal: Handler nima ekanini tushunish va /start buyrug'iga javob beradigan birinchi funksiyani yozish.
---
Skelet tayyor, lekin bot hali javob berмайди. Endi unга **handler** qo'shamiz — bu botга jon kiritadi.

## Handler nima

**Handler** (ishlovchi) — bu biror voqeаga **javob beradigan funksiya**. Masalan, "foydalanuvchi `/start` yozsа, shu funksiya ishлаsin". Dispatcher kelган xabarни qaraб, mos handlerни topади va ishга tushiradi.

Handler ikki qismдан iborat:

1. **dekorator** — qanday voqeага javob berишни aytади (`@dp.message(...)`);
2. **async funksiya** — nima qilишни aytади.

## Birinchi handler: /start

4-darsдаги `bot.py` ga handler qo'шamiz:

```python
import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


# /start buyrug'iga javob beradigan handler
@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Salom! Men sizning birinchi botingizman.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Yangi qo'shilgan qatorlarни tushuntiramiz.

## Dekorator: @dp.message(CommandStart())

```python
@dp.message(CommandStart())
```

- `@dp.message(...)` — "bu funksiya **xabarга** javob beradi" degani;
- `CommandStart()` — bu **filtr**: "faqat `/start` buyrug'ида ishlа" degani.

Ya'ni bu qator: "foydalanuvchi `/start` yozsa, pastdаги funksiyани ishga tushir". `CommandStart` ni ishlatish uchun uni yuqorида import qildik:

```python
from aiogram.filters import CommandStart
```

::: info Slash (/) o'zi qo'shiladi
`CommandStart()` aynan `/start` ni ushlайди. Boshqa buyruqlar uchun `Command("menu")` ishlatiladi (keyingi darslarда) — unда ham `/` ni yozмайсiz, aiogram o'zи qo'шади.
:::

## Funksiya va message

```python
async def start_cmd(message: Message):
    await message.answer("Salom! Men sizning birinchi botingizman.")
```

- `async def start_cmd(...)` — handler **async funksiya** bo'lиши shart;
- `message: Message` — aiogram bu funksiyага kelган **xabar obyektini** avtomatik uzatади. Unда xabar haqидаги hamма narsa bor: matni, kim yuborgani va h.k.;
- `message.answer("...")` — foydalanuvchiга javob **yuboradi**;
- `await` — javob yuboriш Telegram serveriga murojaat qilgani uchun `await` qo'yiladi.

::: tip answer va reply farqi
- `message.answer("matn")` — shunchaki chatга javob yuboradi;
- `message.reply("matn")` — xabarни **iqtibos qilиб** (ustига biriktiriб) javob beradi.

Ko'pincha `answer` ishlatiladi. `reply` esа aynan qaysi xabarга javob beraётганини ko'rsатиш kerak bo'lганда (masalan, guruhда) qulай.
:::

## message obyektidagi foydali narsalar

`message` ichida ko'p ma'lumot bor. Bir nechtаsи:

```python
message.text               # xabar matni
message.from_user.id       # yuborgan odamning ID raqami
message.from_user.first_name  # ismi
message.chat.id            # chat ID raqami
```

Masalan, foydalanuvchiни ismи bilan chaqiraylik:

```python
@dp.message(CommandStart())
async def start_cmd(message: Message):
    name = message.from_user.first_name
    await message.answer(f"Salom, {name}! Botга xush kelibsiz.")
```

Bu yerда `f"...{name}..."` — Python'нинг f-string'и: o'zgaruvchi qiymatини matn ichига qo'yади.

## Hali ham ishga tushmadi?

Botни ishга tushiriшни keyingi darsда batafsil ko'ramiz. Hozircha asosий g'oyани eslang: **handler = dekorator (qaysi voqea) + async funksiya (nima qilиш)**. `/start` ga javob beradigan birinchi handlerни yozдik — bu botnинг birinchi "jonli" qismi.

## Qanday ko'rinadi

Foydalanuvchи `/start` bosganда, bot shunday xabar yuborади. Quyidаги Telegram ko'rinishини tahrирlaб ko'rинг — matnни o'zgaртириб, natijани kuzаting:

@demo 150
<div class="tg">
  <div class="msg bot">Salom, Ali! 👋 Men birinchi botman.</div>
</div>
--- css
.tg { background:#dfe6ee; padding:16px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif; }
.msg { max-width:270px; padding:9px 13px; border-radius:14px; font-size:15px;
       line-height:1.35; box-shadow:0 1px 1px rgba(0,0,0,.08); }
.bot { background:#fff; color:#17212b; border-bottom-left-radius:4px; }
@end

@pytask /start handleri
`/start` buyrug'iga javob beradigan handler yozing — u foydalanuvchini **ismi bilan** salomlasin (masalan: "Salom, Ali!"). Ism `message.from_user.first_name` dan olinadi. Pastdagi `...` o'rniga javobni yozing va **Tekshirish** ni bosing.
--- kod
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    ...  # foydalanuvchini ismi bilan salomlang
--- yechim
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer(f"Salom, {message.from_user.first_name}!")
--- tekshir
r = await feed(text="/start", first_name="Ali")
ok(r.fired, "/start uchun handler ishlamadi — @dp.message(CommandStart()) qo'ydingizmi?")
ok(bool(r.answers()), "Handler javob (message.answer) yubormadi")
ok("Ali" in r.all_text(), "Javobda foydalanuvchining ismi (Ali) bo'lishi kerak — f-string bilan first_name ni qo'shing")
@end

@test
? Handler nima?
+ Biror voqeaga javob beradigan funksiya
- Botning tokeni
- Telegram serveri
- Klaviatura turi
> Handler kelgan xabar/voqeaga javob beradi; Dispatcher mos handlerni topadi.

? Handler qaysi ikki qismdan iborat?
+ Dekorator (qaysi voqea) va async funksiya (nima qilish)
- Token va parol
- Bot va Dispatcher
- HTML va CSS
> `@dp.message(...)` dekoratori + `async def` funksiyasi birga handlerni tashkil qiladi.

? `@dp.message(CommandStart())` nimani bildiradi?
+ Foydalanuvchi /start yozganda pastdagi funksiya ishlasin
- Har qanday xabarga javob ber
- Botni o'chir
- Rasm yubor
> `CommandStart()` filtri handlerни faqat `/start` buyrug'iga bog'laydi.

? `CommandStart()` ni ishlatish uchun qayerdan import qilinadi?
+ `from aiogram.filters import CommandStart`
- `from aiogram import CommandStart`
- `from dotenv import CommandStart`
- Import kerak emas
> Filtrlar `aiogram.filters` modulida joylashgan.

? Handler funksiyasidagi `message: Message` nima?
+ aiogram avtomatik uzatadigan xabar obyekti — unda xabar haqidagi hamma ma'lumot bor
- Botning tokeni
- Javob matni
- Yangi o'zgaruvchi nomi
> `message` da matn, yuboruvchi, chat va boshqalar bor; aiogram uni o'zi beradi.

? Foydalanuvchiga javob yuborish uchun qaysi ishlatiladi?
+ `await message.answer("matn")`
- `message.print("matn")`
- `return "matn"`
- `message.token("matn")`
> `message.answer(...)` chatga javob yuboradi; serverga murojaat bo'lgani uchun `await` bilan.

? `message.answer` va `message.reply` farqi nima?
+ `answer` shunchaki javob yuboradi; `reply` xabarni iqtibos qilib (ustiga biriktirib) javob beradi
- Ular bir xil
- `reply` botni o'chiradi
- `answer` faqat guruhda ishlaydi
> Odatda `answer`; `reply` aynan qaysi xabarga javob ekanini ko'rsatganda qulay.

? Foydalanuvchining ismini qaysi orqali olasiz?
+ `message.from_user.first_name`
- `message.name`
- `message.text.name`
- `bot.first_name`
> `message.from_user` yuboruvchi haqidagi ma'lumot: `id`, `first_name` va h.k.
@end
