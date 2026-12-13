---
title: Admin kim va uni aniqlash
module: Admin panel
goal: ADMIN_ID ni .env'da saqlash, foydalanuvchi admin ekanini tekshirish va maxsus filtr yozishni bilish.
---
Ko'п botда **admin** (egasi/boshqaruvчи) uchun maxsus imkoniyатlar bo'ladi: statistика ko'riш, e'лон yuboriш, mahsulot qo'шиш. Oddий foydalanuvchи bularга kirмаsligi kerak. Bu modulда **admin panel** quramiz. Avval — adminни **aniqlаш**.

## Admin kim?

Telegram'да har foydalanuvchиnинг **noyob ID** si bor (`message.from_user.id`, 6-dars). Admin — bu shunchакi **ID si bizга ma'лум** bo'lган foydalanuvchи. Ya'ni: "agar xabar yuborган odамnинг ID si biznинг admin ID'ga teng bo'lса — u admin".

## O'z ID'ingizni bilish

Admin ID — bu **siznинг** Telegram ID'ingiz. Uni bilиш uchun kичик handler:

```python
@dp.message(Command("id"))
async def my_id(message: Message):
    await message.answer(f"Sizning ID: {message.from_user.id}")
```

Botга `/id` yozsangiz, u siznинг raqamli ID'ingizни ko'rсatади (masalan `123456789`). Shuни yozиб oling — admin ID.

::: info @userinfobot orqali ham
Agar botni hali yozмаган bo'lsangiz, Telegram'да **@userinfobot** ga biror narsа yozsangiz, u sizнинг ID'ingizни ko'rсatади. Ikки usul ham bir xil raqам berади — ID o'zgarmас.
:::

## ADMIN_ID ni .env'da saqlash

Admin ID'ни kodга **to'g'ridan-to'g'ri** yozмаймiz — tokenны kabi (3-dars) `.env` da saqлаймiz:

```
BOT_TOKEN=123456:ABC...
ADMIN_ID=123456789
```

Kodда o'qiymiz:

```python
import os
from dotenv import load_dotenv

load_dotenv()
ADMIN_ID = int(os.getenv("ADMIN_ID"))
```

Diqqat: `os.getenv(...)` **matn** qaytаради, ID esа **son** bo'лиши kerак — shuning uchun `int(...)` bilan o'raб olamiz.

## Oddiy tekshiruv: if

Eng sodда usul — handler ichида `if` bilan tekshириш:

```python
@dp.message(Command("stat"))
async def stat(message: Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("Bu buyruq faqat admin uchun.")
        return

    await message.answer("Statistika: ...")   # faqat admin ko'radi
```

`if message.from_user.id != ADMIN_ID:` — "agar admin **emas** bo'lса" — xabar berиб `return` qilamiz. Admin bo'lса — kod davom etади.

Bu ishlaydi, lekin har admin handlerига shu `if` ni yozиш — takror. Keyинги darsда buni **filtr** bilan chiroyли hal qilamiz.

## Maxsus filtr: IsAdmin

aiogram'да o'з **filtr**ingizni yozиш mumkin. Filtr — bu `BaseFilter` dan meros olган klass; `__call__` metodи `True`/`False` qaytаради:

```python
from aiogram.filters import BaseFilter
from aiogram.types import Message

class IsAdmin(BaseFilter):
    def __init__(self, admin_id: int):
        self.admin_id = admin_id

    async def __call__(self, message: Message) -> bool:
        return message.from_user.id == self.admin_id
```

- `__init__` — filtr yaratilганда admin ID'ни qabul qiladi;
- `__call__` — har xabarда chaqirилади, `True` (admin) yoki `False` (admin emas) qaytаради;
- `True` bo'lса handler ishlaydi, `False` bo'lса — **o'tkazиб yuborилади**.

Ishlатiш — oddий filtr kabi:

```python
@dp.message(Command("stat"), IsAdmin(ADMIN_ID))
async def stat(message: Message):
    await message.answer("Statistika: ...")
```

Endi `/stat` **faqat** admin uchun ishlaydi — oddий foydalanuvchиga bu handler umuman "ko'ринмайди". `if` kerак emas.

::: info Filtr va if — farqi
`if` bilan: handler **ishlaydi**, ichidа tekshириб, admin bo'лмаsа javob qaytаради. Filtr bilan: admin bo'лмаsа handler **umuman chaqirilмайди**. Filtr tozaроq va xavfsizroq — oddий foydalanuvchи admin buyrug'ining borлигини ham sezмайди. Katta botда doim filtr ishlатилади.
:::

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command, BaseFilter
from aiogram.types import Message

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()
ADMIN_ID = int(os.getenv("ADMIN_ID"))


class IsAdmin(BaseFilter):
    def __init__(self, admin_id: int):
        self.admin_id = admin_id

    async def __call__(self, message: Message) -> bool:
        return message.from_user.id == self.admin_id


@dp.message(Command("id"))
async def my_id(message: Message):
    await message.answer(f"Sizning ID: {message.from_user.id}")


@dp.message(Command("stat"), IsAdmin(ADMIN_ID))
async def stat(message: Message):
    await message.answer("Bu faqat admin ko'radigan statistika.")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

@pytask IsAdmin filtri
`IsAdmin` filtrini yozing va `/stat` buyrug'ini **faqat** admin ko'ra oladigan qiling (filtr bilan, `if` siz). `ADMIN_ID` berilgan.
--- kod
from aiogram import Dispatcher
from aiogram.filters import BaseFilter, Command
from aiogram.types import Message

dp = Dispatcher()
ADMIN_ID = 42

# TODO: IsAdmin(BaseFilter) va /stat handleri (filtr bilan)
--- yechim
from aiogram import Dispatcher
from aiogram.filters import BaseFilter, Command
from aiogram.types import Message

dp = Dispatcher()
ADMIN_ID = 42


class IsAdmin(BaseFilter):
    def __init__(self, admin_id):
        self.admin_id = admin_id

    async def __call__(self, message):
        return message.from_user.id == self.admin_id


@dp.message(Command("stat"), IsAdmin(ADMIN_ID))
async def stat(message: Message):
    await message.answer("Statistika: ...")
--- tekshir
r1 = await feed(text="/stat", user_id=42)
ok(r1.fired, "admin (42) uchun /stat ishlasin")
r2 = await feed(text="/stat", user_id=999)
ok(not r2.fired, "oddiy foydalanuvchi uchun /stat ISHLAMASIN")
@end

@test
? Admin — bu kim?
+ ID'si bizga ma'lum (oldindan belgilangan) foydalanuvchi
- Birinchi yozgan odam
- Har qanday foydalanuvchi
- Bot o'zi
> Admin — Telegram ID'si ADMIN_ID ga teng bo'lgan foydalanuvchi.

? O'z Telegram ID'ingizni botда qanday bilib olasiz?
+ `message.from_user.id` ni ko'rsatuvchi handler (masalan /id)
- Token orqali
- Username orqali
- Bilib bo'lmaydi
> /id handleri yoki @userinfobot ID'ni ko'rsatadi.

? ADMIN_ID qayerda saqlanishi to'g'ri?
+ `.env` faylida (token kabi)
- Kodда to'g'ridan-to'g'ri
- Bazada
- Hech qayerda
> Maxfiy/sozlama qiymatlar .env da saqlanadi (3-dars).

? `os.getenv("ADMIN_ID")` ni nega `int(...)` ga o'raymiz?
+ getenv matn qaytaradi, ID esa son bo'lishi kerak
- Tezlik uchun
- Xavfsizlik uchun
- Kerak emas
> `message.from_user.id` son; taqqoslash uchun ADMIN_ID ham son bo'lsin.

? `if message.from_user.id != ADMIN_ID: return` nima qiladi?
+ Admin bo'lmasa, javob berib handlerdan chiqadi
- Botни o'chiradi
- Hamma uchun ishlaydi
- Adminни bloklaydi
> Admin emaslarni `return` bilan to'xtatadi.

? Maxsus filtr qanday yoziladi?
+ `BaseFilter` dan meros olib, `__call__` True/False qaytaradi
- `BaseMiddleware` dan
- Oddiy funksiya bilan
- `if` bilan
> Filtr `__call__` da True bersa handler ishlaydi, False bersa o'tkazib yuboriladi.

? `@dp.message(Command("stat"), IsAdmin(ADMIN_ID))` da admin emas odam /stat yozsa?
+ Handler umuman chaqirilmaydi
- Xato xabar keladi
- Handler ishlaydi
- Bot to'xtaydi
> Filtr False qaytaradi, handler ishga tushmaydi.

? Filtr `if` ga nisbatan nega afzal?
+ Admin bo'lmasa handler umuman chaqirilmaydi — tozaroq va xavfsizroq
- Tezroq yoziladi
- Majburiy
- Farqi yo'q
> Filtr bilan oddiy foydalanuvchi admin buyrug'i borligini ham sezmaydi.
@end
