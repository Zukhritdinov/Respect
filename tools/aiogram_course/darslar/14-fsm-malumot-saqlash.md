---
title: FSM — ma'lumotni saqlash
module: FSM — holatlar mashinasi
goal: update_data va get_data bilan jarayon davomida kiritilgan ma'lumotlarni saqlab, oxirida birga ishlatishni bilish.
---
O'tган darsда foydalanuvchини bosqичма-bosqич olib o'tдik, lekin kiritилган ism va yoshни **saqlамадик** — faqat javob qaytардik. Endi ularни **yig'иб**, oxirида birga ishlатiшni o'rganamiz.

## state — bu faqat holat emas, "xotira" ham

`FSMContext` ikки ish qiladi:

1. **holatни** eslaб turади (`set_state`, `clear`) — o'tган dars;
2. jarayон davomида **ma'лумотни** saqlаб turади (`update_data`, `get_data`) — shu dars.

Ya'ni har foydalanuvchи uchun bot kичkina "qutиcha" (lug'at) saqlайди: bir bosqичда ismini, keyинgiда yoshини qo'шаверasiz, oxirида hammаsини olasiz.

## update_data — ma'lumot qo'shish

Har bosqичда kiritilган ma'лумотни `update_data` bilan qutichaga **qo'шamiz**:

```python
@dp.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)   # "name" kaliti bilan saqlaymiz
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(Registration.age)
```

`await state.update_data(name=message.text)` — qutichaga `name` nomли qiymat qo'шади. Keyинги bosqичда yana `update_data(age=...)` qo'шsangiz — eskиси o'chмайди, yangиси **qo'шилади**.

## get_data — saqlanganni o'qish

Oxirги bosqичда **hamма** saqlanган ma'лумотни `get_data` bilan olamiz — u **lug'at** (dict) qaytаради:

```python
@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)

    data = await state.get_data()        # {"name": "Ali", "age": "25"}
    ism = data["name"]
    yosh = data["age"]

    await message.answer(f"Ism: {ism}\nYosh: {yosh}")
    await state.clear()
```

`data` — oddiy lug'at: `data["name"]` bilan ismni, `data["age"]` bilan yoshni olasiz.

::: warn clear() saqlangan ma'lumotni ham o'chiradi
`await state.clear()` faqat holatни emas, **qutichадаги ma'лумотни ham** tozалайди. Shuning uchun `get_data()` ни **`clear()` dan oldin** chaqirinг. Agar avval `clear()` qilib, keyин `get_data()` qilsangiz — qutи bo'sh bo'ladi.

To'g'rи tartib: `update_data` → `get_data` → ishlатiш → `clear`.
:::

## message.text va xavfsizlik

Foydalanuvchи **matn** o'rнига rasm yoki stiker yuborса, `message.text` **`None`** bo'ladi. Oddий formaда buni e'tiborга olмаса ham bo'ladi, lekin yoshни son sifatида ishlатмоqchi bo'лsangiz, **tekshiриш** kerak:

```python
@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Iltimos, yoshingizni raqamda kiriting:")
        return                              # holat o'zgarmaydi — qayta so'raydi

    await state.update_data(age=message.text)
    data = await state.get_data()
    await message.answer(f"Ism: {data['name']}, Yosh: {data['age']}")
    await state.clear()
```

Bu yerда `.isdigit()` — matn faqat raqамлардан iboratми, tekshирadi. Noto'g'rи bo'lса — `return` bilan to'xтаймiz, holat o'zgармайди, shuning uchun foydalanuvchи **qayta** yosh kiritади.

## To'liq misol

```python
import asyncio, os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


class Registration(StatesGroup):
    name = State()
    age = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingizni kiriting:")
    await state.set_state(Registration.name)


@dp.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(Registration.age)


@dp.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Iltimos, yoshingizni raqamda kiriting:")
        return

    await state.update_data(age=message.text)
    data = await state.get_data()
    await message.answer(
        f"✅ Ro'yxatdan o'tdingiz!\nIsm: {data['name']}\nYosh: {data['age']}"
    )
    await state.clear()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
```

@pytask Anketani yakunlash
Anketani yakunlang: ismni saqlang (`update_data`), shahar kelganda ikkalasini birga ko'rsating (`get_data`).
--- kod
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


class Anketa(StatesGroup):
    ism = State()
    shahar = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingiz?")
    await state.set_state(Anketa.ism)


# TODO: get_ism (ismni saqlash) va get_shahar (ikkalasini ko'rsatish)
--- yechim
from aiogram import Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

dp = Dispatcher()


class Anketa(StatesGroup):
    ism = State()
    shahar = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Ismingiz?")
    await state.set_state(Anketa.ism)


@dp.message(Anketa.ism)
async def get_ism(message: Message, state: FSMContext):
    await state.update_data(ism=message.text)
    await message.answer("Shahringiz?")
    await state.set_state(Anketa.shahar)


@dp.message(Anketa.shahar)
async def get_shahar(message: Message, state: FSMContext):
    await state.update_data(shahar=message.text)
    data = await state.get_data()
    await message.answer(f"Ism: {data['ism']}, Shahar: {data['shahar']}")
    await state.clear()
--- tekshir
await feed(text="/start")
await feed(text="Ali")
r = await feed(text="Toshkent")
ok(r.fired, "shahar handleri ishlasin")
ok("Ali" in r.all_text() and "Toshkent" in r.all_text(), "oxirida ism va shaharni birga ko'rsating")
@end

@test
? FSMContext holatdan tashqari yana nima qiladi?
+ Jarayon davomida ma'lumotni saqlab turadi (update_data / get_data)
- Rasm yuboradi
- Tokenni tekshiradi
- Klaviatura yaratadi
> `state` ham holatni, ham kichik "quticha" (ma'lumot)ni boshqaradi.

? Bosqichda kiritilgan ma'lumotni saqlash uchun nima chaqiriladi?
+ `await state.update_data(name=message.text)`
- `state.save(...)`
- `state.add(...)`
- `state.set(...)`
> `update_data` qutichaga kalit–qiymat qo'shadi.

? Ikkinchi bosqichda `update_data(age=...)` qilinsa, birinchi `name` nima bo'ladi?
+ Saqlanib qoladi — yangisi qo'shiladi, eskisi o'chmaydi
- O'chib ketadi
- Xatoga olib keladi
- name ham age bo'ladi
> `update_data` mavjud ma'lumotni o'chirmay, ustiga qo'shadi.

? Saqlangan barcha ma'lumotni o'qish uchun nima ishlatiladi va u nima qaytaradi?
+ `await state.get_data()` — lug'at (dict) qaytaradi
- `state.read()` — matn
- `state.all()` — ro'yxat
- `state.load()` — son
> `get_data()` barcha saqlangan kalit–qiymatlarni lug'at sifatida beradi.

? `get_data()` va `clear()` ni qanday tartibda chaqirish kerak?
+ Avval `get_data()`, keyin `clear()`
- Avval `clear()`, keyin `get_data()`
- Tartibi muhim emas
- Ikkalasi bir vaqtda
> `clear()` ma'lumotni ham o'chiradi; shuning uchun oldin o'qib olinadi.

? Foydalanuvchi matn o'rniga rasm yuborsa, `message.text` nima bo'ladi?
+ `None`
- Bo'sh matn ""
- Rasm fayli
- Xato
> `message.text` faqat matnli xabarda bo'ladi; aks holda `None`.

? `message.text.isdigit()` nima tekshiradi?
+ Matn faqat raqamlardan iboratmi
- Matn uzunligini
- Matn bormi
- Harf katta-kichikligini
> `.isdigit()` matn to'liq raqam ekanini tekshiradi (yosh kabi).

? Noto'g'ri kiritishda `return` qilinса (holatni o'zgartirmay) nima bo'ladi?
+ Holat o'zgarmaydi, shuning uchun foydalanuvchidan qayta so'raladi
- Bot to'xtaydi
- Jarayon bekor bo'ladi
- Keyingi bosqichga o'tadi
> Holat o'sha bosqichда qolgani uchun bir xil savol qayta beriladi.
@end
