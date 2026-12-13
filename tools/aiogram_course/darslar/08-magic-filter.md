---
title: Magic filter (F) — matn va shartlar
module: Handlerlar va filtrlar
goal: Magic filter F bilan matn mazmuniga, xabar turiga va shartlarga qarab handler yozishni bilish.
---
Buyruqlar (`/start`, `/help`) — faqat bir usul. Ko'pincha botга oddiy so'z yoki tugма matni yuboriladi ("Menyu", "Biz haqimizda"). Bunday **mazmunга qarab** javob berиш uchun aiogram'да **magic filter** — `F` bor.

## F nima

**F** — bu xabarнинг biror xususiyатини **tekshiradigan** maxsus obyekt. Uni yuqorида import qilamiz:

```python
from aiogram import F
```

`F` ni "xabar" deб tasavvur qiling: `F.text` — "xabar matni", `F.photo` — "xabardagi rasm" va h.k. `F` orqали turli shartlar yozamiz.

## Xabar turiga qarab

Foydalanuvchi rasm yuborса javob berамiz:

```python
@dp.message(F.photo)
async def got_photo(message: Message):
    await message.answer("Chiroyli rasm!")
```

`F.photo` — "agar xabarда rasm bo'lsa". Xuddi shunday `F.text` (matn), `F.video`, `F.document`, `F.voice`, `F.sticker` va h.k.

## Matnni aniq tekshirish

Matn **aynan** biror so'zга teng bo'lса:

```python
@dp.message(F.text == "Menyu")
async def menu_btn(message: Message):
    await message.answer("Bu menyu.")
```

Bu foydalanuvchi aynan `Menyu` deб yozса (yoki shu matnли tugмани bossа — 4-modulда) ishlaydi.

Katta-kичик harf farqини yo'qотиш uchun `.lower()` qo'шamiz:

```python
@dp.message(F.text.lower() == "menyu")
async def menu_btn(message: Message):
    await message.answer("Bu menyu.")
```

Endi `Menyu`, `MENYU`, `menyu` — hammasига ishlaydi.

## Matn ichida qidirish: contains

Matn ichида biror so'z **bo'lса** (to'liq teng bo'лмаsа ham):

```python
@dp.message(F.text.lower().contains("salom"))
async def hello(message: Message):
    await message.answer("Va sizga ham salom!")
```

Bu "Salom", "salom bot", "assalom" — tarkibида `salom` bor har qanday matnга ishlaydi.

## Shartlarni birlashtirish

**VA (and)** — vergul bilan. Hamма shart bajariлsа ishlaydi:

```python
# matn bo'lsin VA "spam" so'zi BO'LMASIN
@dp.message(F.text, ~F.text.lower().contains("spam"))
async def clean(message: Message):
    await message.answer("Toza xabar.")
```

Bu yerда `~` (tilda) — **inkor** (not): "bu shart bajariлмаsин" degani.

**YOKI (or)** — `|` belgisi bilan. Bittаси bajariлsа yetarли:

```python
@dp.message((F.text.lower() == "menyu") | (F.text.lower() == "bosh menyu"))
async def menu_btn(message: Message):
    await message.answer("Bu menyu.")
```

::: info F — bu "magic" (sehrli) filtr
`F` ni "sehrли" deyишгa sabab — u oddiy Python ifodаsига o'xшайди (`==`, `.contains()`, `~`, `|`), lekin aslида ichkariда xabarни tekshириш shartига aylanади. Buni yodlаш shart emas — kerakли shartни yozаверинг, ishлайди. Eng ko'p ishlatiladiganlar: `F.text == "..."`, `F.text.lower() == "..."`, `F.photo`, `F.text`.
:::

## Buyruq yoki F — qachon qaysi?

- **Buyruqlar** (`/start`, `/help`) uchun → `Command(...)` yoki `CommandStart()`;
- **tugма matni yoki oddiy so'zlar** uchun → `F.text == "..."`;
- **xabar turи** (rasm, video...) uchun → `F.photo`, `F.video` va h.k.

Amalда ikkаласини ham ko'p ishlatasiz — buyruqlар "rasmий" komandalar uchun, `F` esа tugмалар va erkин matn uchun.

@pytask Matnda 'salom' bo'lsa
Faqat matn ichida **salom** so'zi bo'lsa (katta-kichik harfga qaramay) javob beradigan handler yozing.
--- kod
from aiogram import Dispatcher, F
from aiogram.types import Message

dp = Dispatcher()

# TODO: F.text.lower().contains(...) bilan handler
--- yechim
from aiogram import Dispatcher, F
from aiogram.types import Message

dp = Dispatcher()


@dp.message(F.text.lower().contains("salom"))
async def salom(message: Message):
    await message.answer("Va sizga ham salom!")
--- tekshir
r1 = await feed(text="Assalomu alaykum")
ok(r1.fired, "ichida 'salom' bo'lgan matn javob olsin (katta-kichik harf farq qilmasin)")
r2 = await feed(text="Salom!")
ok(r2.fired, "'Salom!' ham javob olsin")
r3 = await feed(text="xayr")
ok(not r3.fired, "'salom' bo'lmagan matn javob OLMASIN")
@end

@test
? Magic filter `F` qayerdan import qilinadi?
+ `from aiogram import F`
- `from aiogram.filters import F`
- `from aiogram.types import F`
- Import kerak emas
> `F` to'g'ridan-to'g'ri `aiogram` dan import qilinadi.

? `@dp.message(F.photo)` qachon ishlaydi?
+ Foydalanuvchi rasm yuborganda
- Faqat /photo buyrug'ida
- Har qanday matnda
- Hech qachon
> `F.photo` xabarda rasm bor-yo'qligini tekshiradi.

? Foydalanuvchi aynan "Menyu" deb yozganda ishlashi uchun qaysi filtr?
+ `F.text == "Menyu"`
- `Command("Menyu")`
- `F.photo`
- `F.text.contains`
> `F.text == "..."` matnning aniq tengligini tekshiradi (tugma matni uchun ham).

? Katta-kichik harf farqini yo'qotish uchun nima qo'shiladi?
+ `.lower()` — masalan `F.text.lower() == "menyu"`
- `.upper()` majburiy
- `.strip()`
- Hech narsa, aiogram o'zi qiladi
> `.lower()` matnni kichik harfga o'tkazadi, shunda MENYU/menyu farq qilmaydi.

? Matn ichida biror so'z bor-yo'qligini (to'liq tenglik emas) qanday tekshirasiz?
+ `F.text.contains("...")` (odatda `.lower()` bilan)
- `F.text == "..."`
- `F.photo`
- `Command("...")`
> `.contains(...)` matn tarkibida so'z borligini tekshiradi.

? Magic filter'da `~` (tilda) belgisi nima qiladi?
+ Inkor (not) — "bu shart bajarilMAsin"
- VA
- YOKI
- Takrorlash
> `~F.text.contains("spam")` — "spam" so'zi bo'lmagan xabarlarga ishlaydi.

? Ikki shartni "YOKI" (bittasi bajarilsa) sifatida birlashtirish uchun qaysi belgi?
+ `|`
- `,` (vergul)
- `&&`
- `~`
> `|` — YOKI; vergul esa VA (hamma shart) ma'nosini beradi.

? Vergul bilan ajratilgan shartlar (`F.text, ~F.text.contains("spam")`) qanday ishlaydi?
+ VA — hamma shart bajarilsa handler ishlaydi
- YOKI
- Faqat birinchisi
- Inkor
> Vergul bilan sanalgan shartlar "VA" (hammasi bajarilsin) ma'nosida.
@end
