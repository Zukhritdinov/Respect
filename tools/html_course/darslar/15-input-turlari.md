---
title: Input turlari
module: Formalar
goal: input ning asosiy turlarini (text, email, password, number, range, date, color, checkbox, radio, file, tel, url, search) va ularning atributlarini qo'llash.
mdn: Learn_web_development/Extensions/Forms/Basic_native_form_controls, Learn_web_development/Extensions/Forms/HTML5_input_types, Web/HTML/Element/input
---
`<input>` ning `type` atributi maydon turini belgilaydi. To'g'ri tur tanlash muhim: telefonda mos klaviatura chiqadi (raqamlar, @ belgisi), brauzer qiymatni o'zi tekshiradi, kerakli tanlagich (kalendar, rang) ochiladi.

## Matnli turlar

| `type` | Vazifasi |
|---|---|
| `text` | oddiy matn (standart) |
| `email` | email — `@` borligini tekshiradi |
| `password` | parol — belgilar yashiriladi |
| `tel` | telefon — telefonda raqamli klaviatura |
| `url` | sayt manzili |
| `search` | qidiruv maydoni |

@demo 230
<p><label>Email: <input type="email" name="email" placeholder="ali@mail.uz"></label></p>
<p><label>Parol: <input type="password" name="parol" value="maxfiy123"></label></p>
<p><label>Telefon: <input type="tel" name="tel"></label></p>
<p><label>Sayt: <input type="url" name="sayt" placeholder="https://"></label></p>
@end

## Sonlar va sanalar

| `type` | Vazifasi | Foydali atributlar |
|---|---|---|
| `number` | son | `min`, `max`, `step` |
| `range` | surgich | `min`, `max`, `step`, `value` |
| `date` | sana (kalendar) | `min`, `max` |
| `time` | vaqt | |
| `color` | rang tanlagich | `value="#ff0000"` |

@demo 230
<p><label>Yosh: <input type="number" name="yosh" min="7" max="99" value="18"></label></p>
<p><label>Ovoz balandligi: <input type="range" name="ovoz" min="0" max="100" step="10" value="50"></label></p>
<p><label>Tug'ilgan sana: <input type="date" name="sana"></label></p>
<p><label>Sevimli rang: <input type="color" name="rang" value="#22c55e"></label></p>
@end

## checkbox va radio

- `checkbox` — **bir nechta** variantni belgilash mumkin (yoki bitta "roziman" katagi);
- `radio` — guruhdan **faqat bittasini** tanlash. Bir guruhdagi radio'larning `name` i **bir xil** bo'lishi shart.

`value` — tanlanganda serverga boradigan qiymat; `checked` — oldindan belgilangan.

@demo 230
<p>Qaysi kurslar qiziq?</p>
<label><input type="checkbox" name="kurs" value="html" checked> HTML</label>
<label><input type="checkbox" name="kurs" value="css"> CSS</label>
<p>Dars vaqti:</p>
<label><input type="radio" name="vaqt" value="ertalab"> Ertalab</label>
<label><input type="radio" name="vaqt" value="kechqurun" checked> Kechqurun</label>
@end

Radio'lardan birini tanlang — ikkinchisi avtomatik bekor bo'ladi, chunki `name` bir xil.

## file

`<input type="file">` — fayl tanlash. `accept` bilan tur cheklanadi (`accept="image/*"` — faqat rasmlar), `multiple` — bir nechta fayl. Fayl yuboradigan forma `method="post"` va `enctype="multipart/form-data"` bo'lishi kerak.

## hidden

`<input type="hidden" name="kurs_id" value="7">` — ko'rinmaydigan, lekin yuboriladigan qiymat.

@task To'g'ri turlar
Har maydonga mos `type` bering: email uchun `email`, parol uchun `password`, yosh uchun `number`.
--- html
<p><label>Email <input name="email"></label></p>
<p><label>Parol <input name="parol"></label></p>
<p><label>Yosh <input name="yosh"></label></p>
--- yechim-html
<p><label>Email <input type="email" name="email"></label></p>
<p><label>Parol <input type="password" name="parol"></label></p>
<p><label>Yosh <input type="number" name="yosh"></label></p>
--- tekshir
input[name="email"] | @attr:type | =email
input[name="parol"] | @attr:type | =password
input[name="yosh"] | @attr:type | =number
@end

@task Radio guruh
Uchta radio bitta guruh bo'lsin: hammasiga `name="daraja"` bering, "Boshlang'ich" oldindan belgilangan (`checked`) bo'lsin.
--- html
<label><input type="radio" value="boshlangich"> Boshlang'ich</label>
<label><input type="radio" value="orta"> O'rta</label>
<label><input type="radio" value="yuqori"> Yuqori</label>
--- yechim-html
<label><input type="radio" name="daraja" value="boshlangich" checked> Boshlang'ich</label>
<label><input type="radio" name="daraja" value="orta"> O'rta</label>
<label><input type="radio" name="daraja" value="yuqori"> Yuqori</label>
--- tekshir
input[type="radio"][name="daraja"] | @soni | 3
input[value="boshlangich"] | @attr:checked | !yo'q
@end

@amaliyot Profil sozlamalari
Foydalanuvchi profili formasini yasaymiz.
--- html
<form>
  <h3>Profil</h3>
</form>
--- qadam
Tug'ilgan sana maydoni (`type="date"`, `name="sana"`) va sevimli rang (`type="color"`, `name="rang"`).
--- tekshir
input[name="sana"] | @attr:type | =date
input[name="rang"] | @attr:type | =color
--- qadam
Bildirishnomalar uchun ikkita checkbox: `value="email"` va `value="sms"`, ikkalasida `name="xabar"`.
--- tekshir
input[type="checkbox"][name="xabar"] | @soni | 2
--- qadam
Avatar yuklash: `type="file"`, faqat rasmlar (`accept="image/*"`).
--- tekshir
input[type="file"] | @attr:accept | =image/*
--- yechim-html
<form>
  <h3>Profil</h3>
  <p><label>Tug'ilgan sana <input type="date" name="sana"></label></p>
  <p><label>Sevimli rang <input type="color" name="rang"></label></p>
  <p>Xabarlar:
    <label><input type="checkbox" name="xabar" value="email"> Email</label>
    <label><input type="checkbox" name="xabar" value="sms"> SMS</label>
  </p>
  <p><label>Avatar <input type="file" name="avatar" accept="image/*"></label></p>
</form>
@end

@test
? Guruhdan faqat bitta variant tanlash uchun qaysi tur?
+ `radio`
- `checkbox`
- `select`
- `range`
> Bir guruhdagi radio'lar bitta `name` ga ega.

? Radio tugmalar bitta guruh bo'lishi uchun nima kerak?
+ Bir xil `name`
- Bir xil `id`
- Bir xil `value`
- `group` atributi
> id doim yagona bo'ladi.

? Kiritilgan belgilarni yashiradigan tur?
+ `password`
- `hidden`
- `secret`
- `text`
> hidden — umuman ko'rinmaydigan maydon.

? Surgich (slayder) qaysi tur?
+ `range`
- `number`
- `slider`
- `scroll`
> min, max, step bilan.

? `<input type="file" accept="image/*">` nimani bildiradi?
+ Faqat rasm fayllarini tanlash mumkin
- Rasmni avtomatik yuklaydi
- Hamma fayllar
- Rasmni ko'rsatadi
> accept — ruxsat etilgan turlar.
@end
