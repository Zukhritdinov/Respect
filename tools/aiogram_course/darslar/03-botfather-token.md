---
title: BotFather orqali bot yaratish va token
module: Kirish va tayyorgarlik
goal: BotFather orqali yangi bot yaratish, token olish va uni .env orqali xavfsiz ishlatishni bilish.
---
Kod yozishдан oldin bizга haqiqiy bot va uning **tokeni** kerak. Telegram'да yangi bot yaratish uchun maxsus bot bor — **BotFather**. U "botlar yaratadigan bot".

## BotFather'ni topish

Telegram'ни oching va qidiruvга **@BotFather** deб yozing. Yonида ko'k "tasdiqlangan" belgisi (✓) bo'lган rasmiy BotFather'ни tanlang. Uni ochиб, **Start** tugмасини bosing.

::: warn To'g'ri BotFather'ni tanlang
BotFather'га o'xшаб nom qo'ygан soxta botlар ham bor. Faqat ko'k tasdiq belgisи (✓) bo'lган, `@BotFather` nomli rasmiysini ishlating. Token — maxfiy, uni hech qachon boshqa botга yoki odamга berмang.
:::

## Yangi bot yaratish

BotFather bilan suhbatда:

1. `/newbot` deб yozing.
2. BotFather botга **nom** (name) so'raydi — bu foydalanuvchilarга ko'ринадиган ism (masalan, `Mening Dokonim`). Istаgaнингизни yozing.
3. Keyin **foydalanuvchi nomi** (username) so'raydi — bu `@` bilan boshlanадиган, **`bot` bilan tugаши shart** bo'lган noyob nom (masalan, `mening_dokonim_bot`).

Agar username bo'sh bo'lsa, BotFather botни yaratади va sizга **token** beradi.

## Token nima

**Token** — bu botnинг maxfiy "kaliti", shunday ko'ринади:

```text
7123456789:AAHdqTcvCH1vGWJxfSe1k_zyx-abcDEFghij
```

Bu token orqали siznинг kodingiz Telegram'га "men falon botman" deб isbotlайди. 

::: warn Tokenni hech kimga bermang
Token — botingizнинг paroli kabi. Uni bilган har kim siznинг botingizни to'liq boshqара oladi. Shuning uchun:
- tokenни hech kimга yubormang;
- kod ichига to'g'ridan-to'g'ri yozмang;
- GitHub'ga tushiрмanг (`.env` + `.gitignore`).

Agar token sizdan "chiqиб ketса", BotFather'да `/revoke` bilan uни bekor qiliб, yangisини olinг.
:::

## Tokenni .env ga qo'yish

Endi 2-darsда yaratган `.env` faylини oching va token o'рнига **haqiqiy tokenни** qo'ying:

```text
BOT_TOKEN=7123456789:AAHdqTcvCH1vGWJxfSe1k_zyx-abcDEFghij
```

(O'z tokeningizни, qo'шtirnoqsiz, bo'шluqsiz yozinг.)

## Tokenni koddan o'qish

Keyingi darsда kod yozамiz, lekin tokenни `.env` dan qanday o'qiшni hozirоq ko'rib qo'yaylik. `python-dotenv` (2-darsда o'rnatган) buни oson qiladi:

```python
import os
from dotenv import load_dotenv

# .env faylini o'qib, qiymatlarni yuklaydi
load_dotenv()

# token endi o'zgaruvchida
TOKEN = os.getenv("BOT_TOKEN")
```

Shunday qilиб, token kodда **ko'ринмайди** — u `.env` dan o'qiladi. Kodни boshqалаrга ko'rsatса yoki GitHub'ga qo'ysа ham, token xavfsiz qoladi.

::: info BotFather'ning boshqa foydali buyruqlari
- `/mybots` — o'z botlaringizни ko'rish va sozlash;
- `/setname` — bot nomини o'zгартириш;
- `/setdescription` — bot haqидa tavsif (foydalanuvchi "Start" bosишдан oldin ko'radi);
- `/setuserpic` — botга rasm (avatar) qo'yиш;
- `/token` — tokenни qaytа ko'рiш;
- `/revoke` — eski tokenни bekor qilиб, yangisини olиш.
:::

## Tayyor

Endi sizда:

- ✅ haqiqiy bot (BotFather orqали yaratilган);
- ✅ token (`.env` faylда xavfsiz saqlangan).

1-modul tugadi! Keyingi modulда — birinchi haqiqiy botимизни yozамiz va ishga tushiramiz.

@test
? Telegram'da yangi bot yaratadigan maxsus bot qaysi?
+ @BotFather
- @NewBot
- @TelegramBot
- @Admin
> BotFather — "botlar yaratadigan bot"; undan yangi bot va token olasiz.

? BotFather'da yangi bot yaratish uchun qaysi buyruq yoziladi?
+ `/newbot`
- `/create`
- `/start bot`
- `/addbot`
> `/newbot` dan keyin BotFather nom va username so'raydi.

? Bot username'i haqida qaysi qoida to'g'ri?
+ Noyob bo'lishi va `bot` bilan tugashi kerak (masalan, mening_dokonim_bot)
- Albatta katta harflardan iborat bo'lishi kerak
- Faqat raqamlardan iborat bo'lishi kerak
- Istalgancha bo'laveradi
> Telegram username noyob va `bot` bilan tugashini talab qiladi.

? Token nima?
+ Botning maxfiy "kaliti" — kod uning yordamida Telegramga botni tasdiqlaydi
- Botning nomi
- Foydalanuvchi ismi
- Bot avatari
> Token orqali kodingiz "men falon botman" deb isbotlaydi; u maxfiy.

? Token "chiqib ketsa" (begonalar bilsa) nima qilinadi?
+ BotFather'da `/revoke` bilan bekor qilib, yangi token olinadi
- Hech narsa, token o'zgarmaydi
- Botni o'chirib tashlanadi
- Telegramni qayta o'rnatiladi
> `/revoke` eski tokenni bekor qiladi; eskisi bilan endi botni boshqarib bo'lmaydi.

? Token qayerda saqlanadi va koddan qanday o'qiladi?
+ `.env` faylida; koddan `load_dotenv()` va `os.getenv("BOT_TOKEN")` bilan
- Kod ichida ochiq matn sifatida
- Telegram serverida
- Hech qayerda saqlanmaydi
> `python-dotenv` `.env` ni o'qiydi; token kodda ko'rinmaydi.

? Token haqida qaysi amal XATO?
+ Uni kod ichiga yozib, GitHub'ga qo'yish
- `.env` da saqlash
- `.gitignore` ga `.env` ni qo'shish
- Hech kimga bermaslik
> Tokenni koddа ochiq qoldirib GitHub'ga qo'yish — eng keng tarqalgan xavfli xato.
@end
