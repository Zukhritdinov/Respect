---
title: Inline klaviatura va callback_query
module: Klaviaturalar
goal: Xabar ostiga tugmalar (InlineKeyboardMarkup) qo'yish va ularni callback_query bilan ushlashni bilish.
---
Reply klaviatura — pastда, umumий. Lekin ko'пинча tugмани **aynan xabar ostiga** qo'yиш kerak: "Ha / Yo'q", "Keyinги", "Sotиб olиш". Buning uchun **Inline klaviatura** bor.

## Inline klaviatura nima

**Inline klaviatura** — xabarнинг **o'з ichига** (ostига) joylaшган tugмалар. Reply'дан farqи:

| Reply | Inline |
|-------|--------|
| Chat pastида | Xabar ostида |
| Matn yuborади | **callback** (maxfий belgi) yuborади |
| `F.text` bilan ushланади | `callback_query` bilan ushланади |

Inline tugма bosилганда foydalanuvchиnгиз chatга hech narsa yozмайди — buning o'rнига botга **callback_data** (sizning belgилаб qo'yган kodingiz) yuborилади.

## Inline klaviatura yaratish

```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Ha", callback_data="javob_ha"),
        InlineKeyboardButton(text="Yo'q", callback_data="javob_yoq"),
    ],
])
```

Har `InlineKeyboardButton` da ikки muhim narsa:

- `text` — foydalanuvchи ko'радиган yozуv ("Ha");
- `callback_data` — bosилганда botга yuborиладиган **belgi** ("javob_ha"). Buni **siz** o'ylaб topаsiz.

Reply'даги kabi `inline_keyboard` — ro'yxatlar ro'yxати (qatorлар).

Yuborиш — xuddi avvalгидек:

```python
@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Tasdiqlaysizmi?", reply_markup=keyboard)
```

## callback_query — tugma bosilишини ushlash

Inline tugма `F.text` emas, **`callback_query`** hodisасини yuborади. Uni alohida handler bilan ushлаймiz:

```python
from aiogram.types import CallbackQuery

@dp.callback_query(F.data == "javob_ha")
async def javob_ha(callback: CallbackQuery):
    await callback.message.answer("Siz 'Ha' ni tanladingiz!")
    await callback.answer()
```

Diqqat qiling:

- `@dp.callback_query(...)` — message emas, **callback_query**;
- filtr `F.data == "..."` — tugмаning `callback_data` siga mos;
- parametr turы `CallbackQuery` (Message emas);
- javobни `callback.message.answer(...)` orqали yuboramiz (callback ichидаги xabarга).

## callback.answer() — nega muhim?

Inline tugма bosилганда Telegram'да tugма ustида kичкина **"soat" (yuklanиш)** belgiси paydo bo'ladi. `await callback.answer()` — Telegram'га "qabul qilдим" deб xabar beradi va o'sha belgiни yo'qотади.

::: warn callback.answer() ni UNUTMANG!
Agar `await callback.answer()` ni yozмаsangiz, foydalanuvchида tugма "yuklanаётган" kabi osилиб qoladi (bir necha soniya). Kod ishlайди, lekin ko'ринishи yomon. **Har** callback handlerда oxirида `await callback.answer()` yozинг.

Istаsangiz ichига matn ham berиш mumkин — u ekranда **qalqиб chiqади**:
```python
await callback.answer("Qabul qilindi!", show_alert=False)
```
`show_alert=True` bo'lса — alohida oynада ko'rсатади.
:::

## Matnni o'zgartirish: edit_text

Ko'пинча yangи xabar yuborиш o'rнига, **eski xabarни o'zgartириш** chiroyliроq (masalan, "Yuklanмоqда..." ni natija bilan almaштириш):

```python
@dp.callback_query(F.data == "javob_ha")
async def javob_ha(callback: CallbackQuery):
    await callback.message.edit_text("Siz 'Ha' deb javob berdingiz. Rahmat!")
    await callback.answer()
```

`edit_text` — o'sha tugмали xabarни **o'rнида** yangi matnга almaшtiradi (tugмалар ham yo'qolади).

## Havola tugmasi

`callback_data` o'rнига `url` bersangiz — tugма **saytни ochадиган** havolага aylanади (callback handler kerak emas):

```python
InlineKeyboardButton(text="Saytga o'tish", url="https://example.com")
```

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton,
)

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

kb = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Ha", callback_data="javob_ha"),
        InlineKeyboardButton(text="Yo'q", callback_data="javob_yoq"),
    ],
    [InlineKeyboardButton(text="Saytimiz", url="https://example.com")],
])


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Davom etamizmi?", reply_markup=kb)


@dp.callback_query(F.data == "javob_ha")
async def javob_ha(callback: CallbackQuery):
    await callback.message.edit_text("Ajoyib, davom etamiz!")
    await callback.answer()


@dp.callback_query(F.data == "javob_yoq")
async def javob_yoq(callback: CallbackQuery):
    await callback.message.edit_text("Mayli, boshqa safar.")
    await callback.answer("Bekor qilindi", show_alert=True)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

## Qanday ko'rinadi

Inline tugмалар xabarнинг **o'з ostiga** joylaшади. Matnни va tugмalarни tahrирlaб ko'rинг:

@demo 210
<div class="tg">
  <div class="msg bot">
    Davom etamizmi?
    <div class="ikb">
      <button>Ha</button>
      <button>Yo'q</button>
    </div>
    <div class="ikb">
      <button>🌐 Saytimiz</button>
    </div>
  </div>
</div>
--- css
.tg { background:#dfe6ee; padding:16px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif; }
.msg { max-width:280px; padding:10px 12px; border-radius:14px; font-size:15px;
       background:#fff; color:#17212b; border-bottom-left-radius:4px;
       box-shadow:0 1px 1px rgba(0,0,0,.08); }
.ikb { display:flex; gap:4px; margin-top:8px; }
.ikb button { flex:1; border:none; background:#f0f3f6; color:#3390ec; padding:9px;
       border-radius:8px; font-size:14px; cursor:pointer; }
.ikb button:hover { background:#e3e9ef; }
@end

@pytask Inline tugma va callback
"Ha" bosilishini ushlaydigan callback handler yozing (`F.data == "ha"`): javob yuborsin va `callback.answer()` chaqirsin.
--- kod
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

dp = Dispatcher()

kb = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="Ha", callback_data="ha"),
    InlineKeyboardButton(text="Yo'q", callback_data="yoq"),
]])

# TODO: "ha" callback handlerini yozing
--- yechim
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

dp = Dispatcher()

kb = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="Ha", callback_data="ha"),
    InlineKeyboardButton(text="Yo'q", callback_data="yoq"),
]])


@dp.callback_query(F.data == "ha")
async def ha_bosildi(callback: CallbackQuery):
    await callback.message.answer("Davom etamiz!")
    await callback.answer()
--- tekshir
r = await feed_callback(data="ha")
ok(r.fired, "'ha' callback handleri ishlasin (F.data == 'ha')")
ok(bool(r.answers()), "callback.message.answer bilan javob bering")
ok(r.cb_answered(), "oxirida await callback.answer() chaqiring")
@end

@test
? Inline klaviatura qayerda chiqadi?
+ Xabarning ostida (o'z ichida)
- Chat pastida
- Alohida oynada
- Menyuda
> Inline tugmalar aynan o'sha xabar ostiga joylashadi.

? Inline tugma bosilganda botga nima yuboriladi?
+ `callback_data` (siz belgilagan maxfiy kod)
- Tugma matni oddiy xabar sifatida
- Hech narsa
- Foydalanuvchi ismi
> Reply'dan farqi: inline tugma matn emas, callback_data yuboradi.

? Inline tugmani qaysi handler ushlaydi?
+ `@dp.callback_query(F.data == "...")`
- `@dp.message(F.text == "...")`
- `@dp.inline(...)`
- `@dp.button(...)`
> Inline tugma callback_query hodisasini yuboradi, message emas.

? `InlineKeyboardButton` da `callback_data` nima?
+ Tugma bosilganda yuboriladigan belgi — handler shu bilan ushlaydi
- Tugma rangi
- Tugma matni
- Bot tokeni
> `text` — ko'rinadigan yozuv, `callback_data` — ushlaydigan belgi.

? Callback handlerda `await callback.answer()` ni yozmasang nima bo'ladi?
+ Tugmada "yuklanmoqda" belgisi bir necha soniya osilib qoladi
- Bot ishlamaydi
- Xabar o'chadi
- Hech qanday farqi yo'q
> `callback.answer()` Telegram'ga "qabul qilindi" deydi va soatni yo'qotadi; doim yozing.

? Tugmali xabarning matnini o'z o'rnida yangisiga almashtirish uchun nima ishlatiladi?
+ `callback.message.edit_text("...")`
- `callback.message.answer("...")`
- `bot.delete()`
- `callback.replace()`
> `edit_text` eski xabarni o'rnida o'zgartiradi (tugmalar ham yo'qoladi).

? `InlineKeyboardButton(text="Sayt", url="https://...")` qanday ishlaydi?
+ Bosilganda saytni ochadi, callback handler kerak emas
- callback_data yuboradi
- Matn yuboradi
- Ishlamaydi
> `url` berilgan tugma havola bo'ladi; alohida handler shart emas.

? Callback javobini alohida qalqib chiquvchi oynada ko'rsatish uchun nima qo'shiladi?
+ `await callback.answer("...", show_alert=True)`
- `callback.alert()`
- `message.popup()`
- `show_alert` ishlamaydi
> `show_alert=True` matnni alohida oyna sifatida ko'rsatadi.
@end
