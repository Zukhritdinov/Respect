---
title: Middleware — oraliq qatlam
module: Middleware, media va xatoliklar
goal: Middleware g'oyasini tushunish, har xabar oldidan ishlaydigan oraliq qatlam yozishni bilish.
---
Tasavvur qiling: **har** xabarда foydalanuvchини bazага yozиб qo'yиsh kerak, yoki har xabarни log qilиш, yoki har handlerга vaqtни uzatиш kerak. Buni har handlerга alohida yozиш — takror va chalkaш. Yechим — **Middleware**.

## Middleware nima

**Middleware** (o'qилishi: "midl-veer") — xabar handlerга **yetib borишидан oldin** (yoki keyин) ishlaydigan **oraliq qatlam**. Uni "nazoratчи" deб tasavvur qiling: har xabar avval undан o'tади, keyин handlerга boradi.

```
Xabar --> [MIDDLEWARE] --> Handler --> Javob
```

Middleware'да **har xabarга** tegishли umumий ishni bajarasiz: log yoziш, foydalanuvchини bazага qo'шиш, ruxsатни tekshириш, vaqtni o'lchaш va h.k. Handlerни **o'zgaртирмай** turиб.

## Oddiy middleware

Middleware — bu maxsus klass. Eng muhim qism — `__call__` metodи:

```python
from aiogram import BaseMiddleware
from aiogram.types import Message

class LogMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        # Handler'dan OLDIN:
        print(f"Yangi xabar: {event.text}")

        # Handlerni chaqiramiz:
        result = await handler(event, data)

        # Handler'dan KEYIN:
        print("Xabar qayta ishlandi")

        return result
```

Uchта argument `__call__` da doim keladi:

- `handler` — chaqirилаётган **haqiqий handler** (sizning funksiyangiz);
- `event` — **hodisа** (bu yerда — `Message`);
- `data` — handlerга uzatилaётган qo'шимча ma'лумотlар (lug'at).

Eng muhim qatор — `result = await handler(event, data)`: aynан shu yerда **handler chaqirилади**. Undan **oldinги** kod — handlergача, **keyинги** kod — handlerдан so'ng ishlaydi.

::: warn await handler(...) ni UNUTMANG
Agar `await handler(event, data)` ni yozмаsangiz, handler **umuman chaqirилмайди** — ya'ni botingiz hech narsага javob berмайди! Middleware'ning vazifasi — handlerни **o'rab olиш**, uni **to'xтатiш** emas (maxsus holatlarдан tashqари, masalan bloklanган foydalanuvчини to'xtatiш).
:::

## Middleware'ni ulash

Yozган middleware'ni dispatcherга **ulaймiz**. Xabarlар uchun `message.middleware`:

```python
dp.message.middleware(LogMiddleware())
```

Endi **har** matnли xabar avval `LogMiddleware` dan o'тади, keyин handlerга boradi.

- `dp.message.middleware(...)` — xabarlар uchun;
- `dp.callback_query.middleware(...)` — inline tugмалар uchun.

## Amaliy misol: har foydalanuvchini bazaga yozish

Middleware'ning eng ko'p ishlatiladigan holати — har aktiv foydalanuvchини avtomatik bazага qo'шиш (6-modul):

```python
import database as db

class UserMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        # Har xabarда foydalanuvchини bazага qo'shamiz
        db.user_qosh(event.from_user.id, event.from_user.first_name)
        return await handler(event, data)
```

Endi hech bir handlerда `db.user_qosh(...)` yozиш kerak emas — middleware **har** xabarда buni avtomatik qiladi. Kod toza, takror yo'q.

## data orqali handlerга ma'lumot uzatish

Middleware `data` lug'atига biror narsа qo'ysа, handler uni **parametr** sifatida olа oladi:

```python
class DbMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        data["baza"] = db          # handlerга "baza" ni uzatamiz
        return await handler(event, data)
```

Handlerда:

```python
@dp.message(Command("stat"))
async def stat(message: Message, baza):   # "baza" avtomatik keladi
    son = baza.userlar_soni()
    await message.answer(f"{son} ta foydalanuvchi")
```

Bu — FSM'даги `state: FSMContext` bilan **bir xil** mexanизм (13-dars): aiogram `data` dagi narsаni nomи bo'yicha handlerга beradi.

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, BaseMiddleware
from aiogram.filters import CommandStart
from aiogram.types import Message

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


class LogMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        print(f"[LOG] {event.from_user.id}: {event.text}")
        return await handler(event, data)


dp.message.middleware(LogMiddleware())


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Salom!")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Endi har xabarда terminalда log chiqади, keyин handler ishlaydi.

@pytask Log middleware
Har xabar oldidan foydalanuvchi ID'sini va matnini chop etadigan middleware yozing va `dp.message.middleware(...)` bilan ulang.
--- kod
from aiogram import Dispatcher, BaseMiddleware
from aiogram.types import Message

dp = Dispatcher()


@dp.message()
async def echo(message: Message):
    await message.answer("ok")


# TODO: LogMiddleware yozing va dp.message.middleware(...) bilan ulang
--- yechim
from aiogram import Dispatcher, BaseMiddleware
from aiogram.types import Message

dp = Dispatcher()


@dp.message()
async def echo(message: Message):
    await message.answer("ok")


class LogMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        print(f"[LOG] {event.from_user.id}: {event.text}")
        return await handler(event, data)


dp.message.middleware(LogMiddleware())
--- tekshir
dp = ns.get("dp")
ok(dp is not None and len(dp.message._mws) >= 1, "middleware'ni dp.message.middleware(...) bilan ulang")
import io as _io, sys as _sys
_buf = _io.StringIO(); _old = _sys.stdout; _sys.stdout = _buf
r = await feed(text="salom", user_id=55)
_sys.stdout = _old
ok(r.fired, "handler ishlasin")
ok("55" in _buf.getvalue() and "salom" in _buf.getvalue(), "middleware har xabar oldidan ID va matnni chop etsin")
ok("return await handler" in src, "return await handler(event, data) ni unutmang")
@end

@test
? Middleware nima?
+ Xabar handlerga yetib borishidan oldin/keyin ishlaydigan oraliq qatlam
- Klaviatura turi
- Baza funksiyasi
- Media fayl
> Har xabar avval middleware'dan o'tadi, keyin handlerga boradi.

? Middleware qanday vazifalar uchun ishlatiladi?
+ Har xabarга tegishli umumiy ish: log, foydalanuvchini saqlash, ruxsat tekshirish
- Faqat rasm yuborish
- Faqat token olish
- Faqat bazani yaratish
> Takrorlanadigan umumiy ishni bir joyda bajaradi.

? Middleware klassida eng muhim metod qaysi?
+ `__call__(self, handler, event, data)`
- `__init__`
- `run`
- `process`
> `__call__` har xabarда chaqiriladi; uchta argument keladi.

? Middleware ichida handler qaysi qator bilan chaqiriladi?
+ `await handler(event, data)`
- `handler.run()`
- `return handler`
- `self.handler()`
> Aynan shu qator haqiqiy handlerni ishga tushiradi.

? `await handler(event, data)` ni yozmasangiz nima bo'ladi?
+ Handler umuman chaqirilmaydi — bot javob bermaydi
- Bot tezlashadi
- Xato chiqadi
- Hech qanday farqi yo'q
> Middleware handlerni o'rab oladi; uni chaqirmasangiz zanjir uziladi.

? Xabarlar uchun middleware qanday ulanadi?
+ `dp.message.middleware(LogMiddleware())`
- `dp.add(LogMiddleware)`
- `dp.middleware = ...`
- `LogMiddleware.start()`
> `dp.message.middleware(...)` xabarlar uchun, `dp.callback_query.middleware(...)` callbacklar uchun.

? Middleware `data["baza"] = db` qilsa, handler buni qanday oladi?
+ Handlerда `baza` nomli parametr sifatida avtomatik keladi
- Global o'zgaruvchi orqали
- Olib bo'lmaydi
- `data.baza` bilan
> `data` lug'atидагi narsa nomi bo'yicha handlerга uzatiladi (state kabi).

? Har foydalanuvchini bazaga yozishда middleware'ning afzalligi nima?
+ Hech bir handlerда takror yozmay, bitta joyda avtomatik bajariladi
- Tezroq ishlaydi
- Token kerak emas
- Baza kerak emas
> Takrorni yo'qotadi — kod toza bo'ladi.
@end
