---
title: Router — kodni modullarga bo'lish
module: Handlerlar va filtrlar
goal: Router yordamida handlerlarni alohida fayllarga ajratib, loyihani toza va boshqariladigan qilishni bilish.
---
Hozircha hamма handlerни bitta `bot.py` fayliга yozдik. Kичkina bot uchun bu yetarли. Lekin bot o'сganда — o'nlab handler bo'lганда — bitta fayl juда uzun va chalkash bo'либ ketади. Yechим: **Router** bilan handlerlarни alohida fayllarга bo'lиш.

## Muammo: bitta ulkan fayl

Tasavvur qiling, botingizда 30 ta handler bor: foydalanuvchи buyruqlari, admin buyruqlari, to'lov, katalog... Hammаси bitta `bot.py` da bo'лsa, kerakли joyни topиш qiyinlaшади, kod chalkашади.

Dasturlashда qoida: **bog'liq narsaларни birga, alohida fayllarга** joylaш. Botда buni **Router** qiladi.

## Router nima

**Router** — bu handlerlarни **guruhlaб** saqlaydigan obyekt. Siz handlerlarни bitta `dp` ga emas, alohida router'larга yozаsiz, keyin ularни `dp` ga **ulaysiz**. Dispatcher — asosий boshqaruvchи, router'lар esа unга ulanган "bo'limlar".

## Handlerlarni alohida faylga olish

Masalan, foydalanuvchи handlerlarини `handlers/user.py` degan faylга olaylik:

```python
# handlers/user.py
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

# Router yaratamiz
router = Router()


@router.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Salom! Men botman.")


@router.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Bu yordam matni.")
```

Diqqat: handlerlarда endi `@dp.message(...)` emas, **`@router.message(...)`** yozilади. Qolgani bir xil.

## Router'ni dispatcher'ga ulash

Asosий `bot.py` da esа shu router'ni **ulaymiz**:

```python
# bot.py
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

# handlers/user.py dan router'ni import qilamiz
from handlers.user import router as user_router

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

# Router'ni dispatcher'ga ulaymiz
dp.include_router(user_router)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

`dp.include_router(user_router)` — bu "shu router'даги hamма handlerни botга qo'sh" degani.

## Bir nechta router

Katta botда odатда bir nechта router bo'ladi — har biri o'z vazifаси uchun:

```python
# bot.py
from handlers.user import router as user_router
from handlers.admin import router as admin_router
from handlers.catalog import router as catalog_router

dp.include_router(user_router)
dp.include_router(admin_router)
dp.include_router(catalog_router)
```

Yoki bir qatorда:

```python
dp.include_routers(user_router, admin_router, catalog_router)
```

::: info Router tartibi ham muhim
Dispatcher router'larни **ulanган tartibда** tekshiradi, va har router ichида handlerlар **yuqoridан pastга** tekshiriladi (7-darsни eslang). Shuning uchun umumiy (filtrsiz) handlerlarни oxirги router'га yoki har router'нинг oxiriга qo'yинг.
:::

## Router'ga umumiy filtr

Router darajаsида **filtr** qo'yиш mumkин — shunда o'sha router'нинг **hamма** handleri faqat o'sha shartда ishlaydi. Masalan, admin router'ini faqat shaxsий chatда ishlаtиш:

```python
router = Router()

# Bu router faqat shaxsiy (private) chatda ishlaydi
router.message.filter(F.chat.type == "private")
```

Bu — kodни toza saqlаshнинг kuchli usuli (8-modul, admin panelда ishlatamiz).

## Nega bu muhim

Router loyihангизни **tartibli** qiladi:

- har vazифа o'z faylида (`user.py`, `admin.py`, `payment.py`...);
- `bot.py` qisqa va toza qoladi — faqat ulashlар;
- jamoада ishlаш oson — har kim o'z fayliда ishlайди;
- katta botни boshqаriш mumkин bo'lади.

Professional aiogram loyihalari **doim** router'larга bo'linади. 9-moduldаги yakuniy loyihамiz ham shunday qurilади.

@pytask Router va include_router
Bitta `router` yarating, unga `/start` handlerini qo'shing, so'ng `dp.include_router(router)` bilan dispatcher'ga ulang.
--- kod
from aiogram import Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()

# TODO: router yarating, /start handlerini qo'shing, dp'ga ulang
--- yechim
from aiogram import Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()
router = Router()


@router.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Salom!")


dp.include_router(router)
--- tekshir
ok("router" in ns, "router = Router() yarating")
r = await feed(text="/start")
ok(r.fired, "/start ishlamadi — dp.include_router(router) qildingizmi?")
ok(bool(r.answers()), "router handleri javob bersin")
@end

@test
? Router nima?
+ Handlerlarni guruhlab saqlaydigan obyekt (keyin dispatcher'ga ulanadi)
- Botning tokeni
- Ma'lumotlar bazasi
- Telegram serveri
> Router handlerlarni bo'limlarga ajratadi; `dp` ularni biriktiradi.

? Handlerlarni alohida faylga olganda dekorator qanday o'zgaradi?
+ `@dp.message(...)` o'rniga `@router.message(...)` yoziladi
- Dekorator umuman olib tashlanadi
- `@bot.message(...)` bo'ladi
- O'zgarmaydi
> Alohida faylда handlerlar o'z `router` iga yoziladi.

? Router'ni botga ulash uchun qaysi metod ishlatiladi?
+ `dp.include_router(router)`
- `dp.add(router)`
- `router.start()`
- `bot.router(router)`
> `include_router` router ichidagi hamma handlerni dispatcher'ga qo'shadi.

? Bir nechta router'ni bir qatorda ulash uchun nima ishlatiladi?
+ `dp.include_routers(r1, r2, r3)`
- `dp.include_router(r1, r2, r3)`
- `dp.add_all(...)`
- Mumkin emas
> `include_routers` (ko'plik) bir nechta router'ni birdan ulaydi.

? Kodni router'larga bo'lishning asosiy foydasi nima?
+ Loyiha tartibli bo'ladi — har vazifa o'z faylida, bot.py toza qoladi
- Bot tezlashadi
- Token kerak bo'lmaydi
- Internet tejaladi
> Router katta loyihani boshqariladigan va toza qiladi; professional standart.

? `router.message.filter(F.chat.type == "private")` nima qiladi?
+ O'sha router'ning hamma handleri faqat shaxsiy chatda ishlaydi
- Bitta handlerни o'chiradi
- Router'ni o'chiradi
- Hamma botni to'xtatadi
> Router darajasidagi filtr barcha handlerlariga birdan ta'sir qiladi.

? Router'lar va ular ichidagi handlerlar qanday tartibda tekshiriladi?
+ Router'lar ulangan tartibda, handlerlar yuqoridan pastga
- Tasodifiy tartibda
- Pastdan yuqoriga
- Faqat alifbo bo'yicha
> Tartib muhim; umumiy handlerlar oxirga qo'yiladi.

? `bot.py` dan handlerларни alohida faylga olishning sababi nima?
+ Bot o'sganda bitta fayl juda uzun va chalkash bo'lib ketadi
- Alohida fayl majburiy
- Bitta faylда handler ishlamaydi
- Router tezroq
> Bog'liq narsalarni alohida fayllarга joylash — kodni toza saqlaydi.
@end
