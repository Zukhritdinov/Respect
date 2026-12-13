---
title: Admin router va buyruqlar
module: Admin panel
goal: Admin handlerlarni alohida routerга ajratib, router darajasida filtr qo'yish va admin panelini tuzishni bilish.
---
O'tган darsда har admin handlerига `IsAdmin(...)` filtrини qo'шдик. Admin buyruqlar **ko'п** bo'lса — har biriга takror yozиш zerikarли. Bu darsда adminни **alohida router** ga ajratamiz va filtrни **bir marta** qo'yamiz (9-dars — Router).

## G'oya: admin uchun alohida router

9-darsда routerни o'rganган edik: bog'liq handlerlarни bitta `Router` ga yig'иб, keyин `dp` ga ulaymiz. Admin handlerlarини ham alohida `admin.py` ga olamiz:

```python
# handlers/admin.py
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("panel"))
async def panel(message: Message):
    await message.answer("Admin panel")
```

## Router darajasida filtr

Eng kuchли qism: filtrни **har handlerга** emas, **butun routerга** qo'yamiz (4-modul, 9-dars oxirida eslatган edik):

```python
router.message.filter(IsAdmin(ADMIN_ID))
```

Bu — "**bu routerдаги hamма** message handler faqat admin uchun ishlаsин" degani. Endi har handlerга alohida `IsAdmin(...)` yozиш kerak emas — bittа qatор butun routerни himоyа qiladi.

```python
# handlers/admin.py
from aiogram import Router
from aiogram.filters import Command, BaseFilter
from aiogram.types import Message

router = Router()


class IsAdmin(BaseFilter):
    def __init__(self, admin_id: int):
        self.admin_id = admin_id

    async def __call__(self, message: Message) -> bool:
        return message.from_user.id == self.admin_id


# Butun routerни himoya qilamiz:
router.message.filter(IsAdmin(ADMIN_ID))


@router.message(Command("panel"))
async def panel(message: Message):
    await message.answer("🛡 Admin panel\n/stat — statistika\n/elon — e'lon")


@router.message(Command("stat"))
async def stat(message: Message):
    await message.answer("Statistika: ...")
```

`panel` ham, `stat` ham — faqat admin uchun. Oddий foydalanuvchи `/panel` yozса — bu routerда ushланмайди (keyingi routerларга o'tади).

::: info ADMIN_ID ni routerга qanday beramiz?
Yuqoридаги misolда `ADMIN_ID` ni to'g'ridан import qilиб ishlатса bo'ladi (masalan `config.py` dan). Ya'ni `admin.py` yuqoриsida `from config import ADMIN_ID`. Keyинги darsда va yakuniy loyihада `config.py` da barcha sozlамаlarни bir joyда saqlаймiz — bu toza usul.
:::

## Routerни botга ulash

`bot.py` da admin routerини boshqа routerlар bilan ulaymiz:

```python
# bot.py
from handlers.admin import router as admin_router
from handlers.user import router as user_router

dp.include_router(admin_router)     # admin birinchi
dp.include_router(user_router)      # keyin oddiy foydalanuvchi
```

::: warn Router tartibi: admin birinchi
Admin routerини **oldinroq** ulang. Sabab (9-dars): aiogram routerlarни **tartiб bilan** tekshirади. Agar oddий `user_router` da `@router.message()` (filtrsiz, hamма matnни ushlaydigan) handler bo'lса va u oldinда ulanган bo'lса, u admin buyruqlarини ham "yutib" yuborади. Admin birinchi bo'lса — avval admin buyruqlar tekshirилади, keyин qolgani.
:::

## Admin panel: tugmalar bilan

Panelни chiroyли qiliш uchun inline tugмалар (11-dars) qo'yamiz:

```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

panel_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="📊 Statistika", callback_data="admin_stat")],
    [InlineKeyboardButton(text="📢 E'lon yuborish", callback_data="admin_elon")],
])


@router.message(Command("panel"))
async def panel(message: Message):
    await message.answer("🛡 Admin panel:", reply_markup=panel_kb)
```

::: warn callback_query ham alohida himoya kerak
`router.message.filter(...)` faqat **message** handlerlarни himоya qiladi. Agar admin panelда inline tugмалar (callback) bo'lса, ularни ham himоya qilиш kerak:
```python
router.callback_query.filter(IsAdmin(ADMIN_ID))
```
Busiz oddий foydalanuvchи callback'ni (masalan maxsus yo'l bilan) yuboriб, admin tugмасини bosса ishlаб ketиши mumkin. Message **va** callback_query — ikkаласини ham filtrlang.
:::

@pytask Admin router (router filtri)
Router yarating va uni **butunlay** faqat admin uchun qiling (router darajasida filtr), unga `/panel` handlerini qo'shing, dp'ga ulang.
--- kod
from aiogram import Dispatcher, Router
from aiogram.filters import BaseFilter, Command
from aiogram.types import Message

dp = Dispatcher()
ADMIN_ID = 42


class IsAdmin(BaseFilter):
    def __init__(self, admin_id):
        self.admin_id = admin_id

    async def __call__(self, event):
        return event.from_user.id == self.admin_id


# TODO: router yarating, router.message.filter(IsAdmin(ADMIN_ID)), /panel handleri, dp'ga ulang
--- yechim
from aiogram import Dispatcher, Router
from aiogram.filters import BaseFilter, Command
from aiogram.types import Message

dp = Dispatcher()
ADMIN_ID = 42


class IsAdmin(BaseFilter):
    def __init__(self, admin_id):
        self.admin_id = admin_id

    async def __call__(self, event):
        return event.from_user.id == self.admin_id


router = Router()
router.message.filter(IsAdmin(ADMIN_ID))


@router.message(Command("panel"))
async def panel(message: Message):
    await message.answer("Admin panel")


dp.include_router(router)
--- tekshir
r1 = await feed(text="/panel", user_id=42)
ok(r1.fired, "admin uchun /panel ishlasin")
r2 = await feed(text="/panel", user_id=5)
ok(not r2.fired, "admin bo'lmaganga /panel ISHLAMASIN (router darajasida filtr)")
@end

@test
? Admin handlerlarini qayerga joylash to'g'ri?
+ Alohida routerга (masalan handlers/admin.py)
- Hammasini bot.py ga
- Bazaga
- .env ga
> Router bog'liq handlerlarni ajratadi (9-dars).

? Butun routerни faqat admin uchun qilish qanday bajariladi?
+ `router.message.filter(IsAdmin(ADMIN_ID))`
- Har handlerга `IsAdmin` yozib
- `if` bilan
- `dp.filter(...)`
> Router darajasidagi filtr hamma handlerига birdan ta'sir qiladi.

? Router darajasida filtr qo'yilsa, har handlerга filtr yozish kerakmi?
+ Yo'q — bitta qator butun routerні himoya qiladi
- Ha, baribir kerak
- Faqat birinchisiga
- Faqat callbackка
> Takror yo'qoladi; hamma handler avtomatik himoyalanadi.

? Admin router boshqa routerларга nisbatan qayerda ulanishi kerak?
+ Oldinroq (birinchi) — admin buyruqlar avval tekshirilsin
- Oxirida
- Tartib muhim emas
- Alohida
> Umumiy (filtrsiz) handler oldinда bo'lsa admin buyruqlarni yutib yuborishi mumkin.

? Agar oddiy routerda filtrsiz `@router.message()` oldinда ulansa nima bo'ladi?
+ U admin buyruqlarни ham ushlab, admin routerга yetkazmasligi mumkin
- Tezroq ishlaydi
- Hech narsa
- Bot o'chadi
> Shuning uchun admin router oldinroq ulanadi.

? Admin panelда inline tugмалar (callback) bo'lsa, ularni qanday himoya qilinadi?
+ `router.callback_query.filter(IsAdmin(ADMIN_ID))`
- Avtomatik himoyalanadi
- `router.message.filter` yetarli
- Himoya kerak emas
> message va callback_query filtrlari alohida; ikkalasini ham qo'ying.

? `router.message.filter(...)` faqat nimani himoya qiladi?
+ Faqat message handlerlarni
- Hamma hodisalarni
- Faqat callbacklarni
- Butun botni
> callback_query uchun alohida filter kerak.

? Admin panelни chiroyли qilish uchun nima ishlatiladi?
+ Inline tugмалар (InlineKeyboardMarkup)
- Faqat matn
- Rasm
- Logging
> Inline tugмалar (11-dars) bilan qulay panel tuziladi.
@end
