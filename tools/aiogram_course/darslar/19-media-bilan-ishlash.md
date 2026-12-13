---
title: Media bilan ishlash — rasm, fayl, ovoz
module: Middleware, media va xatoliklar
goal: Botdan rasm/fayl yuborish, foydalanuvchidan media qabul qilish va file_id tushunchasini bilish.
---
Hozirча bot faqat **matn** bilan ishladi. Lekin Telegram'да rasm, fayl, video, ovoz ham bor. Bu darsда botдан media **yuborish** va foydalanuvchидан media **qabul qilish**ни o'rganamiz.

## Yuborish metodlari

Matn uchun `message.answer(...)` ni ishlатдik. Media uchun alohida metodlar bor:

| Metod | Nima yuboradi |
|-------|---------------|
| `answer_photo` | rasm |
| `answer_document` | fayl (PDF, zip...) |
| `answer_video` | video |
| `answer_voice` | ovozli xabar |
| `answer_audio` | musiqa/audio |

## FSInputFile — kompyuterdagi faylni yuborish

Diskдаги faylni yuborish uchun `FSInputFile` (File System Input File) ishlатamiz:

```python
from aiogram.types import FSInputFile

@dp.message(Command("rasm"))
async def send_photo(message: Message):
    rasm = FSInputFile("images/logo.png")
    await message.answer_photo(rasm, caption="Bizning logo")
```

- `FSInputFile("images/logo.png")` — diskdagi faylni ko'rsатади (yo'л — loyihангизга nisbatан);
- `answer_photo(rasm, caption="...")` — rasmni **izoh** (caption) bilan yuborади.

Fayl yuborish ham xuddi shunday:

```python
fayl = FSInputFile("docs/qollanma.pdf")
await message.answer_document(fayl, caption="Qo'llanma")
```

## file_id — Telegram'da saqlangan fayl

Har safар diskдан yuborish — sekин. Telegram bir marta yuborилган har faylга **`file_id`** (noyob belgi) berади. Keyинги safар faylни emas, shu `file_id` ni yuborса — **tezroq** ishlaydi (fayl allaqachon Telegram serverида):

```python
# Birinchi marta — diskdan
await message.answer_photo(FSInputFile("logo.png"))

# Keyin — file_id bilan (tezroq)
await message.answer_photo("AgACAgIAAxkBAAID...")   # saqlangan file_id
```

::: info file_id ni qanday olinadi?
Foydalanuvchи rasm yuborганда, yoki siz rasm yuborганда, Telegram javobида `file_id` keladi. Uni bazага saqlаб, keyинчалик qayta ishlатасiz. Masalan mahsulot rasmини bir marta yuborиб, `file_id` ni bazага yozsangiz — keyин har safар tez ko'rсатасiz. **Diqqat:** `file_id` faqat **o'sha bot** uchun amal qiladi, boshqа botда ishlамайди.
:::

## Media qabul qilish

Foydalanuvchи rasm yuborса, uni `F.photo` bilan ushлаймiz (8-dars):

```python
@dp.message(F.photo)
async def got_photo(message: Message):
    # Eng katta o'lchamdagi rasmning file_id si
    file_id = message.photo[-1].file_id
    await message.answer(f"Rasm qabul qilindi!\nfile_id: {file_id}")
```

Muhim nuqtа: `message.photo` — bu **ro'yxат** (Telegram har rasmni bir nechта o'lchamда saqlайди). `message.photo[-1]` — **eng oxirги**, ya'ni **eng katta** (eng sifatли) o'lchам. Uning `.file_id` sini olamiz.

Hujjat (fayl) uchun `F.document`:

```python
@dp.message(F.document)
async def got_doc(message: Message):
    file_name = message.document.file_name
    file_id = message.document.file_id
    await message.answer(f"Fayl: {file_name}")
```

## Rasmli javob (caption bilan)

`caption` — media ostiga yoziladigan matn. Unда ham HTML/Markdown ishlатiш mumkин (keyинги modullarда). Oddий holда:

```python
await message.answer_photo(
    FSInputFile("images/mahsulot.jpg"),
    caption="Mahsulot narxi: 50 000 so'm"
)
```

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(Command("rasm"))
async def send_photo(message: Message):
    rasm = FSInputFile("images/logo.png")
    await message.answer_photo(rasm, caption="Bizning logo")


@dp.message(F.photo)
async def got_photo(message: Message):
    file_id = message.photo[-1].file_id
    await message.answer(f"Rasm qabul qilindi!\nfile_id:\n{file_id}")


@dp.message(F.document)
async def got_doc(message: Message):
    await message.answer(f"Fayl qabul qilindi: {message.document.file_name}")


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

## Qanday ko'rinadi

Rasm `caption` (izoh) bilan birga shunday chiqади — rasm tepада, izoh ostida:

@demo 230
<div class="tg">
  <div class="msg bot">
    <div class="pic">🖼️</div>
    <div class="cap">Mahsulot narxi: 50 000 so'm</div>
  </div>
</div>
--- css
.tg { background:#dfe6ee; padding:16px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif; }
.msg { max-width:240px; padding:4px; border-radius:14px;
       background:#fff; color:#17212b; border-bottom-left-radius:4px;
       box-shadow:0 1px 1px rgba(0,0,0,.08); overflow:hidden; }
.pic { height:120px; background:linear-gradient(135deg,#8ec5fc,#e0c3fc);
       border-radius:11px; display:flex; align-items:center; justify-content:center;
       font-size:42px; }
.cap { padding:8px 9px 6px; font-size:15px; }
@end

@pytask Rasm yuborish va qabul qilish
`/rasm` da diskdagi `logo.png` ni caption bilan yuboring. Alohida, foydalanuvchi rasm yuborsa — uning `file_id` sini qaytaring.
--- kod
from aiogram import Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile

dp = Dispatcher()

# TODO: /rasm handleri (answer_photo) va F.photo handleri
--- yechim
from aiogram import Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile

dp = Dispatcher()


@dp.message(Command("rasm"))
async def rasm(message: Message):
    await message.answer_photo(FSInputFile("logo.png"), caption="Bizning logo")


@dp.message(F.photo)
async def photo_qabul(message: Message):
    await message.answer(f"file_id: {message.photo[-1].file_id}")
--- tekshir
r1 = await feed(text="/rasm")
ok(r1.fired and r1.photos(), "/rasm rasm yuborsin (answer_photo)")
r2 = await feed(photo="ABC123")
ok(r2.fired, "rasmli xabarga javob bersin (F.photo)")
ok("ABC123" in r2.all_text(), "yuborilgan rasmning file_id sini qaytaring")
@end

@test
? Botdan rasm yuborish uchun qaysi metod ishlatiladi?
+ `message.answer_photo(...)`
- `message.answer(...)`
- `message.send_image(...)`
- `message.photo(...)`
> Har media turining o'z metodi bor: answer_photo, answer_document, answer_video...

? Diskdagi faylni yuborish uchun nima ishlatiladi?
+ `FSInputFile("yo'l/fayl.png")`
- `open("fayl.png")`
- `file_id`
- `FSInputFile` kerak emas
> `FSInputFile` diskdagi faylni yuborishga tayyorlaydi.

? `file_id` nima?
+ Telegram'da saqlangan faylning noyob belgisi — qayta yuborishni tezlashtiradi
- Fayl nomi
- Fayl hajmi
- Bot tokeni
> Bir marta yuborilgan faylni keyin file_id bilan tez qayta yuborasiz.

? `file_id` haqida qaysi gap to'g'ri?
+ Faqat o'sha bot uchun amal qiladi, boshqa botда ishlamaydi
- Hamma botда bir xil
- Doim o'zgaradi
- Faqat videoга tegishli
> file_id botга bog'langan; boshqa botда qayta ishlatib bo'lmaydi.

? Foydalanuvchi yuborgan rasm qaysi filtr bilan ushlanadi?
+ `F.photo`
- `F.text`
- `F.image`
- `Command("rasm")`
> `F.photo` xabarda rasm borligini tekshiradi (8-dars).

? `message.photo[-1]` nega ishlatiladi?
+ `message.photo` ro'yxat; `[-1]` eng katta (eng sifatli) o'lchamni beradi
- Birinchi rasmni olish uchun
- Rasmni o'chirish uchun
- Xato
> Telegram rasmni bir nechta o'lchamда saqlaydi; oxirgisi eng kattasi.

? Media ostiga yoziladigan matn qanday beriladi?
+ `caption="..."` parametri bilan
- `text="..."`
- `message="..."`
- `title="..."`
> `answer_photo(..., caption="...")` rasm ostiga izoh qo'yadi.

? Foydalanuvchi yuborgan faylning nomini qanday olasiz?
+ `message.document.file_name`
- `message.file.name`
- `message.photo.name`
- `message.text`
> Hujjat uchun `message.document` ichida file_name va file_id bor.
@end
