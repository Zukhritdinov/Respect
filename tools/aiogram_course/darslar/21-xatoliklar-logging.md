---
title: Xatoliklar va logging
module: Middleware, media va xatoliklar
goal: try/except bilan xatolarni ushlash, logging bilan jarayonni kuzatish va botni barqaror qilishni bilish.
---
Haqiqий botда xatолар muqarрар: foydalanuvchи kutilмаган narsa yuborади, internet uzilади, baza javob berмайди. Agar xato **ushланмаsa**, bot o'sha handlerда "yiqilадi". Bu darsда xatоларни **boshqariш** va jarayonни **kuzatиш**ни o'rganamiz.

## print() yetarli emas

Hozирча tekshириш uchun `print()` ishlatган bo'lishingiz mumkин. Lekin haqiqий botда bu yetarли emas: `print` da vaqt yo'q, muhimlик darajаsи yo'q, faylга saqlаб bo'lмайди. Buning o'rнига **logging** bor.

## logging — jarayonni kuzatish

`logging` — Python'ning rasmий "jurnal" tizими. Botning har qadamини vaqt bilan yozиб boradi:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logging.info("Bot ishga tushdi")
logging.warning("Diqqat: token eski")
logging.error("Xatolik yuz berdi")
```

- `basicConfig(...)` — logging'ни sozlайди (bir marta, boshида);
- `level=logging.INFO` — **qaйси** darajадан boshlaб ko'rсатишni belgилайди;
- darajalar (muhimlик bo'yicha): `DEBUG` < `INFO` < `WARNING` < `ERROR` < `CRITICAL`;
- `format` — har qatор qanday ko'ринishини (vaqt, daraja, xabar).

aiogram o'зи ham logging ishlатади — `level=logging.INFO` qo'ysangiz, botning ichки xabarlarини ham ko'rasiz (qaйsi update keldi va h.k.).

## try / except — xatoni ushlash

Xato bo'лиши mumkин bo'lган kodni `try` ichига olamiz, xatoни `except` da ushлаймiz:

```python
@dp.message(Command("bol"))
async def bol_cmd(message: Message):
    try:
        son = int(message.text.split()[1])
        natija = 100 / son
        await message.answer(f"Natija: {natija}")
    except ZeroDivisionError:
        await message.answer("Nolga bo'lib bo'lmaydi!")
    except (ValueError, IndexError):
        await message.answer("Iltimos, to'g'ri son kiriting: /bol 5")
```

- `try:` — "shu kodни sinаb ko'r";
- `except ZeroDivisionError:` — nolга bo'лishga urинса;
- `except (ValueError, IndexError):` — son emас, yoki argument yo'q bo'lса;
- xato bo'lса — bot **yiqилмайди**, o'rнига chiroyли xabar berади.

::: info Aniq xato turlarini ushlang
`except Exception:` (hamма xatoни) ishlатiш mumkин, lekin **aniq** xato turини (`ValueError`, `ZeroDivisionError`...) ushlаш yaxshiроq — muammо qaердалигини bilasiz. Hammаni bitta `except` ga yig'иб qo'yса, haqiqий xatolarни ko'rмай qolаsiz. Avval aniqларини, oxirида (kerак bo'lса) umumий `except Exception` ni qo'yинг.
:::

## Umumiy xatolarni logga yozish

Aniq ushlаб bo'лмаган xatolarни ham loyqaси uchun yozamiz:

```python
@dp.message(Command("ish"))
async def ish_cmd(message: Message):
    try:
        # ... biror murakkab ish ...
        natija = murakkab_amal()
        await message.answer(str(natija))
    except Exception as e:
        logging.error(f"Xatolik: {e}")               # loyqaga yozamiz
        await message.answer("Xatolik yuz berdi. Keyinroq urinib ko'ring.")
```

`except Exception as e` — har qanday xatoни `e` o'zgaruvчига oladi; `logging.error(f"...{e}")` uni jurnalга yozади. Foydalanuvchига esа tushunarли, xotirjam xabar beramiz (texnик tafsilotни emas).

## aiogram'ning xato handleri

aiogram'да **barcha** ushланмаган xatolarни bitta joyда tutиш mumkin — `@dp.error`:

```python
from aiogram.types import ErrorEvent

@dp.error()
async def error_handler(event: ErrorEvent):
    logging.error(f"Handlerда xato: {event.exception}")
    return True
```

Bu — "xavfsizlik to'ri": agar biror handlerда kutilмаган xato o'tиб ketса, bot yiqилмайди — bu yerда ushланади va logga tushади.

## To'liq misol

```python
import asyncio, os, logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, ErrorEvent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(Command("bol"))
async def bol_cmd(message: Message):
    try:
        son = int(message.text.split()[1])
        await message.answer(f"Natija: {100 / son}")
    except ZeroDivisionError:
        await message.answer("Nolga bo'lib bo'lmaydi!")
    except (ValueError, IndexError):
        await message.answer("To'g'ri son kiriting: /bol 5")


@dp.error()
async def error_handler(event: ErrorEvent):
    logging.error(f"Kutilmagan xato: {event.exception}")
    return True


async def main():
    logging.info("Bot ishga tushdi")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Endi botingiz **barqaror**: xatолар ushланади, foydalanuvchи xatoдан xabardор bo'ladi, siz esа logда muammоni ko'rasiz.

@pytask try/except bilan bo'lish
`/bol <son>` buyrug'i 100 ni berilgan songa bo'lsin. Nolga bo'lish va noto'g'ri son xatolarini alohida ushlang.
--- kod
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

dp = Dispatcher()

# TODO: /bol handleri (try/except)
--- yechim
from aiogram import Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

dp = Dispatcher()


@dp.message(Command("bol"))
async def bol(message: Message):
    try:
        son = int(message.text.split()[1])
        await message.answer(f"Natija: {100 / son}")
    except ZeroDivisionError:
        await message.answer("Nolga bo'lib bo'lmaydi!")
    except (ValueError, IndexError):
        await message.answer("To'g'ri son kiriting: /bol 5")
--- tekshir
r1 = await feed(text="/bol 5")
ok(r1.fired and "20" in r1.all_text(), "/bol 5 -> 20.0 natijani bering")
r2 = await feed(text="/bol 0")
ok("nol" in r2.all_text().lower(), "nolga bo'lishda maxsus xabar")
r3 = await feed(text="/bol abc")
ok("son" in r3.all_text().lower(), "noto'g'ri son uchun maxsus xabar")
@end

@test
? Nega `print()` o'rniga `logging` ishlatiladi?
+ logging vaqt, muhimlik darajasi beradi va faylga saqlasa bo'ladi
- print tezroq
- logging faqat xatoni ko'rsatadi
- Farqi yo'q
> logging — professional jurnal tizimi; print oddiy chiqarish.

? logging darajalari to'g'ri tartibda (pastdan yuqoriga) qaysi?
+ DEBUG < INFO < WARNING < ERROR < CRITICAL
- INFO < DEBUG < ERROR
- ERROR < WARNING < INFO
- Hammasi teng
> `level=INFO` qo'ysangiz INFO va undan yuqori darajalar ko'rinadi.

? Xato bo'lishi mumkin bo'lgan kod qayerga yoziladi?
+ `try:` blokiga
- `except:` blokiga
- `finally:` ga
- Oddiy joyga
> `try` — sinab ko'riladigan kod; `except` — xatoni ushlaydi.

? `except ZeroDivisionError:` qachon ishlaydi?
+ Nolga bo'lishga urinilganda
- Son noto'g'ri bo'lganda
- Har doim
- Hech qachon
> Har xato turining o'z `except` i bo'ladi.

? Nega umumiy `except Exception` o'rniga aniq xato turlarini ushlash yaxshiroq?
+ Muammo qayerdaligini bilasiz; haqiqiy xatolarni yashirmaysiz
- Tezroq ishlaydi
- Majburiy
- Farqi yo'q
> Avval aniq turlarni, oxirida (kerak bo'lsa) umumiy `except Exception`.

? `except Exception as e:` dagi `e` nima?
+ Yuz bergan xato obyekti — uni logga yozish mumkin
- Xato nomi doimo
- Foydalanuvchi
- Bo'sh qiymat
> `logging.error(f"...{e}")` bilan xato tafsilotini jurnalга yozasiz.

? Foydalanuvchiga xato haqida qanday xabar berish to'g'ri?
+ Tushunarli, xotirjam xabar (texnik tafsilotsiz)
- To'liq texnik xato matni
- Hech narsa
- Token
> Texnik tafsilot logga, foydalanuvchiga sodda xabar.

? `@dp.error()` handleri nima qiladi?
+ Barcha ushlanmagan xatolarni bitta joyda tutadi — "xavfsizlik to'ri"
- Botни o'chiradi
- Faqat /start xatosini
- Rasm yuboradi
> Kutilmagan xato bu yerда ushlanadi, bot yiqilmaydi.
@end
