---
title: Botni ishga tushirish (polling)
module: Birinchi bot
goal: Botni terminalda ishga tushirish, polling, drop_pending_updates va to'xtatishni bilish.
---
Birinchi botимиз tayyor — endi uни **ishга tushiramiz** va Telegram'да haqiqatan ishlаётганини ko'ramiz. Bu — eng zavqli lahza!

## Botni ishga tushirish

Terminalда (virtual muhit faol — `(venv)` ko'ринса, 2-darsни eslang) loyiha papkасида:

```bash
python bot.py
```

Agar hamма to'g'ri bo'lsa, terminalда xato chiqмайди va bot **ishлаб turadi** (terminal "band" bo'либ qoladi). Endi Telegram'ни ochиб, o'z botingizни toping (BotFather bergан `@username` orqали) va `/start` yozинг. Bot javob berши kerak!

::: tip Birinchi marta ishlaganda
Bot `/start` ga javob berса — tabriklaймiz, siz birinchi Telegram botingizни yozдingiz! Agar javob berмаsa, quyidаги "Tez-tez uchraydigan xatolar" bo'limини ko'ring.
:::

## Botni to'xtatish

Bot ishlаб turганда terminal band bo'ladi. Uni **to'xtatiш** uchun terminalда **`Ctrl + C`** bosинг. Bot to'xtaydi va terminal yana bo'шaydi.

::: info Bot faqat ishlаб turганда javob beradi
Muhim: bot faqat `python bot.py` ishлаб turganда javob beradi. Terminalни yopсangiz yoki `Ctrl+C` bossangiz — bot "uxlаб qoladi", javob berмайди. Botни **doim** ishlатиб turiш uchun uни serverга joylaштириш kerak (deploy — oxirги modulда ko'ramiz). Hozircha o'rganиш uchun kompyuteringizда ishlатасiz.
:::

## Eski xabarlarни o'tkazib yuborish

Bot o'chиб turган paytда kimdir unга xabar yozса, bot qaytа ishga tushganда o'sha xabarlarнинг **hammаsига** birdan javob berишга urinади — bu noqulай. Buни oldини oliш uchun ishga tushишдан oldin eski xabarlarни **tashlaб yuboramiz**:

```python
async def main():
    # Eski (bot o'chiq turgan paytdagi) xabarlarni tashlaymiz
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
```

`drop_pending_updates=True` — "bot yo'q paytдаги xabarlarга javob berма, faqat yangilarини ol" degani. Buни odатда har doim qo'шib qo'yиш tavsiya etiladi.

## To'liq birinchi bot

Mana 2-modul natijаси — to'liq ishlаydиган birinchi bot:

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


@dp.message(CommandStart())
async def start_cmd(message: Message):
    name = message.from_user.first_name
    await message.answer(f"Salom, {name}! Botга xush kelibsiz.")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

## Tez-tez uchraydigan xatolar

Agar bot ishlамаsа, odатда sabab shulardan biri:

::: warn Eng ko'p uchraydigan muammolar
- **`TokenValidationError` yoki token xatosi** — `.env` dаги token noto'g'ri yoki bo'sh. BotFather bergان tokenни to'g'ri (bo'шluqsiz) ko'chiргanингizни tekshiring.
- **`ModuleNotFoundError: aiogram`** — virtual muhit faol emas yoki aiogram o'rnatilмаган. `(venv)` ko'ринаётганини va `pip install aiogram` qilганingizни tekshiring.
- **Bot javob berмайди, lekin xato ham yo'q** — `/start` ga javob beradigan handler bormи? Dekorator (`@dp.message(CommandStart())`) to'g'ri yozilганmи?
- **`.env` topилмади** — `bot.py` va `.env` bir xil papkада ekanини tekshiring.
:::

## Modul yakuni

Tabriklaймiz — 2-modulни tugatdingiz! Endi sizда haqiqatan ishlаydиган Telegram bot bor. Siz:

- aiogram dasturining tuzilишини (Bot, Dispatcher, main) bilasiz;
- handler yozишни (`/start`) bilasiz;
- botни ishга tushiriш va to'xtatишни bilasiz.

Keyingi modulда handlerlar va filtrlarни chuqurroq o'rganamiz: turli buyruqlar, matnga javob, magic filtr (F) va kodни modullarга bo'lиш (Router).

@pytask Botni ishga tushirish (main)
Botni ishga tushiradigan `main()` funksiyasini yozing: eski xabarlarni tashlab (`drop_pending_updates=True`), polling'ni boshlasin.
--- kod
import asyncio
from aiogram import Bot, Dispatcher

bot = Bot(token="123:ABC")
dp = Dispatcher()

# TODO: async def main() yozing

if __name__ == "__main__":
    asyncio.run(main())
--- yechim
import asyncio
from aiogram import Bot, Dispatcher

bot = Bot(token="123:ABC")
dp = Dispatcher()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
--- tekshir
import inspect as _i
ok("main" in ns and _i.iscoroutinefunction(ns["main"]), "async def main() yozing")
ok("drop_pending_updates" in src, "eski xabarlarni tashlang: drop_pending_updates=True")
ok("start_polling" in src, "dp.start_polling(bot) ni chaqiring")
if "main" in ns and _i.iscoroutinefunction(ns["main"]):
    await ns["main"]()
@end

@test
? Botni ishga tushirish uchun terminalda nima yoziladi?
+ `python bot.py`
- `run bot`
- `aiogram start`
- `python start_polling`
> Virtual muhit faol bo'lganda `python bot.py` botni ishga tushiradi.

? Bot ishlab turganda terminal nega "band" bo'ladi?
+ Chunki bot polling bilan doim yangi xabarlarni kutib, ishlab turadi
- Chunki kompyuter buzilgan
- Chunki internet yo'q
- Chunki kod noto'g'ri
> `start_polling` botni Ctrl+C gacha ishlab turadigan holatda ushlab turadi.

? Ishlab turgan botni qanday to'xtatasiz?
+ Terminalda `Ctrl + C` bosib
- Kompyuterni o'chirib
- `/stop` yozib
- Telegramni yopib
> `Ctrl + C` botni to'xtatadi va terminalni bo'shatadi.

? Bot qachon xabarga javob beradi?
+ Faqat `python bot.py` ishlab turganda
- Har doim, hatto o'chiq bo'lsa ham
- Faqat tunda
- Faqat token yangilanganda
> Terminalni yopsangiz bot "uxlaydi"; doim ishlashi uchun serverga deploy kerak.

? `drop_pending_updates=True` nima qiladi?
+ Bot o'chiq turgan paytdagi eski xabarlarni tashlaydi, faqat yangilariga javob beradi
- Botni o'chiradi
- Tokenni yangilaydi
- Hamma xabarlarni o'chiradi
> Shunda bot qayta ishga tushganda yuzlab eski xabarga birdan javob bermaydi.

? Eski xabarlarni tashlash qaysi qatorda qilinadi?
+ `await bot.delete_webhook(drop_pending_updates=True)` (start_polling'dan oldin)
- `dp.start_polling(bot)`
- `Bot(token=TOKEN)`
- `load_dotenv()`
> Bu qator polling boshlanishidan oldin eski yangilanishlarni tashlaydi.

? `ModuleNotFoundError: aiogram` xatosi odatda nimani bildiradi?
+ Virtual muhit faol emas yoki aiogram o'rnatilmagan
- Token noto'g'ri
- Internet yo'q
- Telegram ishlamayapti
> `(venv)` faol ekanini va `pip install aiogram` qilinganini tekshiring.

? Bot javob bermayapti, lekin xato ham yo'q. Birinchi nimani tekshirasiz?
+ `/start` ga javob beradigan handler va uning dekoratori to'g'ri yozilganmi
- Kompyuterni qayta yoqish kerakmi
- Internet tezligini
- Telegram versiyasini
> Handler yoki dekorator bo'lmasa, bot "yonadi" lekin javob bermaydi.
@end
