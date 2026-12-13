---
title: Dinamik klaviatura — Builder
module: Klaviaturalar
goal: Keyboard Builder bilan tugmalarni sikl orqali avtomatik yaratish va callback_data'dan qiymat o'qishni bilish.
---
O'tган darsда klaviaturани **qo'лда** (ro'yxatlar ro'yxати) yozдik. Ammо tugмалар **ko'п** bo'lса (masalan katalog — 20 ta mahsulot), yoki ular **ma'лумотга qarab** o'zgarса, qo'лда yozиш qiyин. Shu yerда **Builder** yordam beradi.

## Muammo: qo'lда yoziш cheklangan

Faraz qiling, 1 dan 9 gacha raqamли tugмалар kerak. Qo'лда:

```python
InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1", callback_data="num_1"),
     InlineKeyboardButton(text="2", callback_data="num_2"),
     ... # va hokazo 9 tagacha — zerikarli!
])
```

Agar tugмалар sonи bazаdan kelsа (har kuни o'zgарса), bu umuman ishlамайди. Yechим — **tsikl** bilan avtomatик yaratиш.

## InlineKeyboardBuilder

Builder — tugмаларни **birmа-bir qo'шиб** boradigan yordamчи. Import:

```python
from aiogram.utils.keyboard import InlineKeyboardBuilder
```

Ishlатiш:

```python
builder = InlineKeyboardBuilder()

for i in range(1, 10):            # 1..9
    builder.button(text=str(i), callback_data=f"num_{i}")

builder.adjust(3)                 # har qatorda 3 tadan
keyboard = builder.as_markup()
```

Bosqичма-bosqич:

1. `InlineKeyboardBuilder()` — bo'sh builder;
2. `builder.button(...)` — bitta tugма qo'шади (tsikl ichида istаgancha);
3. `builder.adjust(3)` — tugмаларни **har qatorда 3 tadan** joylашади;
4. `builder.as_markup()` — tayyор klaviaturага aylanтиради.

Natijада 3×3 to'rга joylaшган 9 ta tugма. Agar `adjust(2)` qilsangiz — 2 tadan, va hokazо.

## callback_data'dan qiymat o'qish

Yuqoридаги tugмалар `num_1`, `num_2`... kabi callback yuborади. Har bitta uchun alohida handler yozиш — yana zerikarli. Yaxshи usul: **boshlanишiга qarab** ushlаш va qiymatни ajratiб oliш.

`F.data.startswith("num_")` — "num_" bilan boshlanадиган **barcha** callbacklarни bitta handlerда ushлаймiz:

```python
@dp.callback_query(F.data.startswith("num_"))
async def num_click(callback: CallbackQuery):
    # "num_7" -> "7" ni ajratib olamiz
    raqam = callback.data.split("_")[1]
    await callback.message.answer(f"Siz {raqam} ni tanladingiz!")
    await callback.answer()
```

`callback.data` — bosилган tugмаning aynан callback'и ("num_7"). `.split("_")` uni `["num", "7"]` ga bo'ladi, `[1]` — ikkинchи qism, ya'ni `"7"`.

::: info callback_data — ichiga ma'lumot "yashirish"
Bu — kuchли g'oya: `callback_data` ga faqat "num_7" emas, kerakли **har qanday** belgini joylаш mumkин — `tovar_15`, `sahifa_2`, `ochirish_8`... Keyин handlerда `.split("_")` bilan ajraтиб, o'sha mahsulot/sahifа/ID bilan ishlaйsiz. Faqat **chegara**: callback_data uzunligi 64 belgiдан oshмаsin.
:::

## Reply uchun ham Builder bor

Xuddi shunday **Reply** klaviatura uchun `ReplyKeyboardBuilder`:

```python
from aiogram.utils.keyboard import ReplyKeyboardBuilder

builder = ReplyKeyboardBuilder()
for nom in ["Menyu", "Savatcha", "Buyurtmalar", "Yordam"]:
    builder.button(text=nom)
builder.adjust(2)                       # 2 tadan
keyboard = builder.as_markup(resize_keyboard=True)
```

Diqqat: Reply builder'да `resize_keyboard` ни **`as_markup()`** ichига beramiz.

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


def raqamlar_kb():
    builder = InlineKeyboardBuilder()
    for i in range(1, 10):
        builder.button(text=str(i), callback_data=f"num_{i}")
    builder.adjust(3)
    return builder.as_markup()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Raqam tanlang:", reply_markup=raqamlar_kb())


@dp.callback_query(F.data.startswith("num_"))
async def num_click(callback: CallbackQuery):
    raqam = callback.data.split("_")[1]
    await callback.message.answer(f"Tanlangan raqam: {raqam}")
    await callback.answer()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

Klaviaturани alohida **funksiyага** (`raqamlar_kb()`) olдik — bu toza usul: klaviatura kerak bo'lган joyда chaqirasiz.

## Qanday ko'rinadi

`adjust(3)` tufaйли tugмалар har qatorда 3 tadan, 3×3 to'r bo'lib chiqади:

@demo 240
<div class="tg">
  <div class="msg bot">
    Raqam tanlang:
    <div class="grid">
      <button>1</button><button>2</button><button>3</button>
      <button>4</button><button>5</button><button>6</button>
      <button>7</button><button>8</button><button>9</button>
    </div>
  </div>
</div>
--- css
.tg { background:#dfe6ee; padding:16px; border-radius:12px;
      font-family:-apple-system,"Segoe UI",Roboto,sans-serif; }
.msg { max-width:280px; padding:10px 12px; border-radius:14px; font-size:15px;
       background:#fff; color:#17212b; border-bottom-left-radius:4px;
       box-shadow:0 1px 1px rgba(0,0,0,.08); }
.grid { display:grid; grid-template-columns:repeat(3,1fr); gap:4px; margin-top:8px; }
.grid button { border:none; background:#f0f3f6; color:#3390ec; padding:12px;
       border-radius:8px; font-size:16px; cursor:pointer; }
.grid button:hover { background:#e3e9ef; }
@end

@pytask Builder bilan raqamlar
Builder bilan 1 dan 5 gacha inline tugmali `raqamlar_kb()` yasang, va bosilgan raqamni ko'rsatadigan callback handler yozing (`F.data.startswith("son_")`).
--- kod
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

dp = Dispatcher()

# TODO: raqamlar_kb() va son_ callback handleri
--- yechim
from aiogram import Dispatcher, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

dp = Dispatcher()


def raqamlar_kb():
    builder = InlineKeyboardBuilder()
    for i in range(1, 6):
        builder.button(text=str(i), callback_data=f"son_{i}")
    builder.adjust(5)
    return builder.as_markup()


@dp.callback_query(F.data.startswith("son_"))
async def son_bosildi(callback: CallbackQuery):
    raqam = callback.data.split("_")[1]
    await callback.message.answer(f"Tanladingiz: {raqam}")
    await callback.answer()
--- tekshir
ok("raqamlar_kb" in ns, "raqamlar_kb() funksiyasini yozing")
if "raqamlar_kb" in ns:
    btns = [b for row in ns["raqamlar_kb"]().inline_keyboard for b in row]
    ok(len(btns) == 5, "klaviaturada 5 ta tugma bo'lsin")
r = await feed_callback(data="son_3")
ok(r.fired, "son_ callback handleri ishlasin")
ok("3" in r.all_text(), "bosilgan raqam (3) javobda ko'rinsin")
@end

@test
? Ko'p yoki ma'lumotga qarab o'zgaradigan tugmalarni yaratishning qulay usuli qaysi?
+ Keyboard Builder bilan sikl orqali avtomatik qo'shish
- Har birini qo'lда yozish
- Mumkin emas
- Faqat 3 ta tugма qilish
> Builder tugmalarni birma-bir (tsiklda) qo'shishga imkon beradi.

? `InlineKeyboardBuilder` qayerdan import qilinadi?
+ `from aiogram.utils.keyboard import InlineKeyboardBuilder`
- `from aiogram.types import InlineKeyboardBuilder`
- `from aiogram import Builder`
- `from aiogram.filters import ...`
> Builder'lar `aiogram.utils.keyboard` modulida.

? Builder'da bitta tugma qanday qo'shiladi?
+ `builder.button(text=..., callback_data=...)`
- `builder.add_button(...)`
- `builder.append(...)`
- `builder += ...`
> `button(...)` metodi tugma qo'shadi; uni tsikl ichida istagancha chaqirasiz.

? `builder.adjust(3)` nima qiladi?
+ Tugmalarni har qatorда 3 tadan joylaydi
- 3 ta tugма qo'shadi
- 3 marta takrorlaydi
- Tugmalarni o'chiradi
> `adjust` qatordagi tugmalar sonini belgilaydi.

? Builder'ni tayyor klaviaturaga aylantirish uchun nima chaqiriladi?
+ `builder.as_markup()`
- `builder.build()`
- `builder.make()`
- `builder.finish()`
> `as_markup()` builder'ni `reply_markup` ga beriladigan obyektga aylantiradi.

? "num_" bilan boshlanadigan barcha callbacklarni bitta handlerda ushlash uchun qaysi filtr?
+ `F.data.startswith("num_")`
- `F.data == "num_"`
- `F.text.startswith(...)`
- `Command("num")`
> `startswith` berilgan boshlanishli barcha callbacklarni ushlaydi.

? `callback.data` "num_7" bo'lsa, `callback.data.split("_")[1]` nima beradi?
+ `"7"`
- `"num"`
- `"num_7"`
- `7` (son)
> `.split("_")` -> `["num", "7"]`, `[1]` -> ikkinchi qism `"7"` (matn ko'rinishida).

? callback_data'ga ma'lumot (masalan `tovar_15`) joylashning chegarasi nima?
+ Uzunligi 64 belgidan oshmasligi kerak
- 10 ta tugmadan ko'p bo'lmasin
- Faqat raqam bo'lsin
- Hech qanday chegara yo'q
> callback_data'ga istalgan belgini qo'yish mumkin, ammo 64 belgi chegarasi bor.
@end
