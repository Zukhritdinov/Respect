---
title: Muhitni tayyorlash
module: Kirish va tayyorgarlik
goal: Python'ni tekshirish, loyiha papkasi va virtual muhit (venv) yaratish, aiogram o'rnatish va .env sozlash.
---
Bot yozishdan oldin ishchi **muhitни** tayyorlaymiz: Python, loyiha papkasi, virtual muhit va aiogram kutubxonasi. Bu bir marta qilinadi, keyin faqat kod yozasiz.

## Python'ni tekshirish

Avval Python o'rnatilganini tekshiring. Terminal (Windows'да — buyruqlar oynasi yoki PowerShell) ni ochиб:

```bash
python --version
```

Agar `Python 3.10` yoki undan yuqori versiya chiqsa — yaxshi. Agar chiqмаsа yoki versiya eski bo'lsa, [python.org](https://python.org) dan eng yangisини o'rnating.

::: info Nega 3.10+?
aiogram 3 zamonaviy Python imkoniyatlarини ishlatadi. Shuning uchun Python 3.10 yoki undan yuqori bo'lгани ma'qul. Windows'да o'rnatганда "Add Python to PATH" qutisini belgilashни unutмang.
:::

## Loyiha papkasini yaratish

Botимиз uchun alohida papka ochamiz va o'sha papkага kiramiz:

```bash
mkdir mening-botim
cd mening-botim
```

Butun ishni shu papка ichida qilamiz.

## Virtual muhit (venv)

**Virtual muhit** (venv) — bu loyihангиз uchun alohida, mustaqil Python "qutisi". Unга o'rnatган kutubxonalар (aiogram kabi) faqat shu loyihага tegishli bo'ladi, boshqa loyihаларга aralaшмайди. Bu — professional Python ishининг standarti.

Virtual muhit yaratish:

```bash
python -m venv venv
```

Bu `venv` degan papка yaratadi. Endi uni **faollaштириш** (activate) kerak:

```bash
# Windows:
venv\Scripts\activate

# Mac / Linux:
source venv/bin/activate
```

Faollaшгач, terminal satri boshida `(venv)` paydo bo'ladi — demak virtual muhit ichidasiz.

::: warn Har safar faollashtiring
Terminalни yopib, keyin qaytа ochsangiz, virtual muhit o'chади. Ishни davom ettirishдан oldin yana `activate` qilишни unutмang (satr boshида `(venv)` turganини tekshiring). Aks holда aiogram "topилмайди" deган xato chiqади.
:::

## Aiogram'ni o'rnatish

Virtual muhit faol bo'лganда (`(venv)` ko'ринса), aiogram'ни o'rnatamiz:

```bash
pip install aiogram
```

Bu aiogram va u kerak qiladigan boshqa kutubxonalarни yuklaб oladi. Bir necha soniyа kutasiz.

Yana bitta foydали kutubxona — `python-dotenv` (maxfiy sozlamalarни saqlash uchun, keyin tushuntiramiz):

```bash
pip install python-dotenv
```

## .env fayli — token uchun

Botnинг **tokeni** (keyingi darsда olamiz) — bu maxfiy kalit. Uni kod ichиға to'g'ridan-to'g'ri yozиш **xavfli** (ayniqsa GitHub'ga qo'ysangiz). Shuning uchun uni alohida **`.env`** faylда saqlaymiz.

Loyiha papkасида `.env` degan fayl yaratиб, ichiга yozamiz:

```text
BOT_TOKEN=bu_yerga_tokenni_qo'yasiz
```

Hozircha token o'рнига biror narsa yoziб turing — haqiqiy tokenни keyingi darsда olamiz.

::: tip .gitignore'ga qo'shing
Agar loyihани Git bilan saqlasangiz (Git kursini eslang!), `.env` ni **`.gitignore`** ga qo'shиб qo'ying — токен hech qachon GitHub'ga tushмаsин. Bu xavfsizlikнинг asosий qoidаси.
:::

## Tayyormiz

Endi muhit tayyor:

- ✅ Python o'rnatilgan;
- ✅ loyiha papkаси bor;
- ✅ virtual muhit (venv) yaratilган va faol;
- ✅ aiogram va python-dotenv o'rnatilган;
- ✅ `.env` fayli tayyor.

Keyingi darsда BotFather orqали haqiqiy bot yaratiб, token olamiz.

@test
? Python o'rnatilganini qaysi buyruq tekshiradi?
+ `python --version`
- `pip install python`
- `python start`
- `check python`
> `python --version` o'rnatilgan Python versiyasini chiqaradi (3.10+ kerak).

? Virtual muhit (venv) nima uchun kerak?
+ Loyiha uchun alohida, mustaqil Python "qutisi" — kutubxonalar faqat shu loyihaga tegishli bo'ladi
- Internetni tezlashtirish uchun
- Python'ni o'rnatish uchun
- Botni ishga tushirish uchun
> venv kutubxonalarni loyihalar orasida aralashtirmaydi — professional standart.

? Virtual muhit qaysi buyruq bilan yaratiladi?
+ `python -m venv venv`
- `pip venv`
- `python venv new`
- `install venv`
> `python -m venv venv` loyihada `venv` papkasini yaratadi.

? Virtual muhit faol ekanini qanday bilasiz?
+ Terminal satri boshida `(venv)` paydo bo'ladi
- Kompyuter o'chadi
- Internet uziladi
- Hech qanday belgi yo'q
> Faollashtirgach `(venv)` ko'rinadi; terminalni qayta ochsangiz, yana activate qilish kerak.

? Aiogram qaysi buyruq bilan o'rnatiladi (venv faol bo'lganda)?
+ `pip install aiogram`
- `python aiogram`
- `venv install aiogram`
- `aiogram setup`
> `pip install aiogram` kutubxonani virtual muhitga o'rnatadi.

? Bot tokeni nega kod ichiga to'g'ridan-to'g'ri yozilmaydi?
+ Token maxfiy; kodga yozilsa (ayniqsa GitHub'da) xavfli — shuning uchun `.env` da saqlanadi
- Token kodda ishlamaydi
- Token juda uzun
- Token tez-tez o'zgaradi
> Maxfiy token `.env` faylida saqlanadi va `.gitignore` ga qo'shiladi.

? `.env` faylida token qanday yoziladi?
+ `BOT_TOKEN=...` ko'rinishida
- `token: ...` (kod ichida)
- `print(token)`
- Faylga yozilmaydi
> `.env` da `BOT_TOKEN=qiymat` satri turadi; dastur uni o'qib oladi.
@end
