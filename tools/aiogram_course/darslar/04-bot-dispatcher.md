---
title: Bot va Dispatcher tuzilishi
module: Birinchi bot
goal: aiogram dasturining asosiy qismlarini — Bot, Dispatcher, asyncio va main() ni tushunish.
---
Muhit tayyor, token bor. Endi birinchi botимизнинг **skeletini** (asosiy tuzilishini) yozamiz. Bu darsда kod hali javob bermaydi — avval har bir qism nima ekanини tushunиб olamiz.

## Har bir aiogram botда 3 narsa bor

1. **Bot** — Telegram bilan gaplaшадиган obyekt (token orqали). "Kim gapiryapti" degani.
2. **Dispatcher** — kelган xabarlarни tegishli funksiyалаrга **yo'naltiradi**. "Boshqaruvchi" degani.
3. **main()** — hammasини ishга tushiradigan async funksiya.

Bularni birma-bir ko'raylik.

## Asosiy skelet

Loyiha papkасида `bot.py` degan fayl yaratиб, ichига yozamiz:

```python
import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

# .env dan tokenni o'qiymiz
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# 1. Bot obyekti — Telegram bilan gaplashadi
bot = Bot(token=TOKEN)

# 2. Dispatcher — xabarlarni funksiyalarga yo'naltiradi
dp = Dispatcher()


# 3. Hammasini ishga tushiradigan funksiya
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Keling, qatorlarни tushuntiramiz.

## Bot obyekti

```python
bot = Bot(token=TOKEN)
```

`Bot` — bu Telegram serveri bilan aloqадаги obyekt. Unга tokenни berамiz (3-darsда `.env` ga qo'ygан edik). Shu obyekt orqали keyin xabar yuboramiz, rasm jo'natamiz va hokazo.

## Dispatcher

```python
dp = Dispatcher()
```

**Dispatcher** — xabar kelганда "buni qaysi funksiya qayta ishlaши kerak?" deб hal qiladi. Ya'ni u kelган xabarни to'g'ri **handler**ga (keyingi darsда ko'ramiz) yo'naltiradi. Uni "dispetcher" (yo'naltiruvchi) deб tasavvur qiling.

::: info aiogram 3 da Dispatcher bo'sh yaratiladi
aiogram'ning eski (2.x) versiyasида `Dispatcher(bot)` deб botни ichига berиш kerak edi. 3.x da esа `Dispatcher()` bo'sh yaratiladi, botни esа keyin `start_polling(bot)` ga berасiz. 1-darsдаги ogohlantirishни eslang — versiyalар farq qiladi.
:::

## async, await va asyncio

aiogram **asinxron** (async) ishlaydi — shuning uchun kodда `async` va `await` so'zlarини ko'rasiz.

- `async def main():` — bu **asinxron funksiya** degani;
- `await dp.start_polling(bot)` — `await` "bu amal tugaшини kut" degani;
- `asyncio.run(main())` — async funksiyани **ishга tushiradi**.

Hozircha buни shunday eslang: aiogram'да deyarли hamма narsага `await` qo'yiladi va asosий funksiya `async def` bo'ladi. Nega kerakligини — 2-modul oxiriда tushunamiz. Hozircha namunага amal qilinг.

::: tip async — nega bot uchun muhim?
Bot bir vaqtда yuzlаб foydalanuvchиga javob berши mumkин. Agar u har birини navbat bilan, biттаlаб kutиб ishlаса — sekin bo'lади. Async esа botга "bittасини kutib turганда, boshqасига javob berишни" imkonini beradi. Shuning uchun aiogram async.
:::

## start_polling

```python
await dp.start_polling(bot)
```

Bu qator botни **ishга tushiradi**: dispatcher Telegram serveridan "yangi xabar bormi?" deб doim so'raб turadi (1-darsдаги **polling** — eslang). Yangi xabar kelsа, uни tegishli handlerга yo'naltiradi.

Bu qator botни **doim ishlаб turадиган** holатда ushlaб turadi — siz terminalни yopгунгизча yoki `Ctrl + C` bosгунгизча.

## Hali javob yo'q

Agar bu kodни hozир ishга tushirsangiz, bot "yonади" (ishlaб turadi), lekin xabarга **javob berмайди** — chunki biz hali birorта **handler** (javob beradigan funksiya) yozmadik. Aynan shuни keyingi darsда qilamiz: `/start` ga javob beradigan birinchi handlerни.

@pytask .env dan bot va dispatcher
`.env` dan tokenni o'qib, `Bot` va `Dispatcher` obyektlarini yarating (`bot` va `dp` o'zgaruvchilari).
--- kod
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

load_dotenv()
# TODO: bot va dp ni yarating
--- yechim
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()
--- tekshir
ok("bot" in ns, "bot o'zgaruvchisini yarating: bot = Bot(token=...)")
ok("dp" in ns, "dp o'zgaruvchisini yarating: dp = Dispatcher()")
ok(type(ns.get("bot")).__name__ == "Bot", "bot — Bot obyekti bo'lsin")
ok(type(ns.get("dp")).__name__ == "Dispatcher", "dp — Dispatcher obyekti bo'lsin")
@end

@test
? Har bir aiogram botida bo'ladigan uchta asosiy qism qaysi?
+ Bot, Dispatcher va main() (ishga tushiruvchi funksiya)
- HTML, CSS, JS
- Token, parol, email
- Server, mijoz, baza
> Bot — Telegram bilan gaplashadi, Dispatcher — yo'naltiradi, main() — ishga tushiradi.

? `Bot` obyekti nima qiladi?
+ Telegram serveri bilan gaplashadi (token orqali xabar yuboradi/oladi)
- Xabarlarni funksiyalarga yo'naltiradi
- Ma'lumotlarni saqlaydi
- Klaviatura chizadi
> `Bot` — Telegram bilan aloqadagi obyekt; unga token beriladi.

? `Dispatcher` ning vazifasi nima?
+ Kelgan xabarni qaysi funksiya (handler) qayta ishlashini hal qilib, yo'naltiradi
- Token saqlaydi
- Botni o'chiradi
- Rasm yuboradi
> Dispatcher — "yo'naltiruvchi"; xabarni to'g'ri handlerga uzatadi.

? aiogram 3.x da Dispatcher qanday yaratiladi?
+ `dp = Dispatcher()` (bo'sh), bot esa keyin `start_polling(bot)` ga beriladi
- `dp = Dispatcher(bot)`
- `dp = Bot(Dispatcher)`
- `dp = Dispatcher(token)`
> 2.x da `Dispatcher(bot)` edi; 3.x da bo'sh yaratiladi.

? Kodda `await` nimani bildiradi?
+ "Bu amal tugashini kut" degani (asinxron amal)
- Xatoni ushlash
- Yangi o'zgaruvchi
- Faylni o'chirish
> aiogram async bo'lgani uchun ko'p amallarga `await` qo'yiladi.

? Nega aiogram asinxron (async) ishlaydi?
+ Bir vaqtda ko'p foydalanuvchiga tez javob bera olishi uchun
- Kodni chiroyli qilish uchun
- Internetni o'chirish uchun
- Token kerak bo'lmasligi uchun
> Async bot bittasini kutayotganda boshqasiga javob bera oladi.

? `await dp.start_polling(bot)` nima qiladi?
+ Botni ishga tushiradi: serverdan yangi xabar bor-yo'qligini doim so'rab turadi
- Botni o'chiradi
- Token oladi
- Yangi bot yaratadi
> `start_polling` — polling'ni boshlaydi; bot Ctrl+C gacha ishlab turadi.

? Skeletni hozir ishga tushirsangiz, bot xabarga javob beradimi?
+ Yo'q — hali birorta handler (javob beruvchi funksiya) yozilmagan
- Ha, avtomatik javob beradi
- Faqat /start ga javob beradi
- Botni ishga tushirib bo'lmaydi
> Bot "yonadi", lekin handler bo'lmagani uchun javob bermaydi — keyingi darsda qo'shamiz.
@end
