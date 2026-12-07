---
title: Forma asoslari: form, label, input, button
module: Formalar
goal: Forma qanday ishlashini tushunish: form (action, method), input va uning name atributi, label bilan bog'lash, button turlari.
mdn: Learn_web_development/Extensions/Forms/Your_first_form, Web/HTML/Element/form, Web/HTML/Element/input, Web/HTML/Element/label, Web/HTML/Element/button
---
Forma — foydalanuvchidan ma'lumot olish usuli: ro'yxatdan o'tish, qidiruv, ariza, izoh. HTML formani **chizadi** va ma'lumotni **yuboradi**; uni qabul qilib, saqlash esa server (masalan, FastAPI) ishi.

## form elementi

```html
<form action="/ariza" method="post">
  ...maydonlar...
</form>
```

- `action` — ma'lumot qaysi manzilga yuboriladi;
- `method` — qanday: `get` (ma'lumot manzil satriga qo'shiladi: `?q=html` — qidiruv uchun) yoki `post` (so'rov tanasida — parol, shaxsiy ma'lumot uchun).

## input va name

`<input>` — eng ko'p ishlatiladigan maydon (bo'sh element). Eng muhim atributi — `name`: serverga ma'lumot `name=qiymat` juftligi bo'lib boradi. `name` siz maydon qiymati umuman **yuborilmaydi**.

```html
<input type="text" name="ism">
```

Foydalanuvchi "Ali" yozsa, server `ism=Ali` ni oladi.

## label — maydon nomi

Har maydonning ko'rinadigan nomi `<label>` bo'lishi kerak. Ikki usulda bog'lanadi:

```html
<!-- 1) for va id orqali -->
<label for="tel">Telefon</label>
<input type="tel" id="tel" name="telefon">

<!-- 2) maydonni label ichiga olish -->
<label>Ism <input type="text" name="ism"></label>
```

Bog'langan label'ni bossangiz, maydonga fokus o'tadi (checkbox'da — belgilanadi). Ekran o'quvchi maydon nomini label'dan o'qiydi. `placeholder` label o'rnini bosa olmaydi — yozishni boshlaganda u yo'qoladi.

@demo 240
<form>
  <p>
    <label for="ism">Ismingiz</label><br>
    <input type="text" id="ism" name="ism" placeholder="masalan, Ali">
  </p>
  <p>
    <label>Telefon <input type="tel" name="telefon"></label>
  </p>
  <button type="submit">Yuborish</button>
  <button type="reset">Tozalash</button>
</form>
@end

"Ismingiz" so'zini bosing — kursor maydonga o'tadi.

## button turlari

| `type` | Vazifasi |
|---|---|
| `submit` | formani yuboradi (forma ichida standart tur shu) |
| `reset` | maydonlarni boshlang'ich holatga qaytaradi |
| `button` | hech narsa qilmaydi — JavaScript uchun |

::: warn type ni unutmang
Forma ichidagi `<button>` ga `type` yozilmasa, u **submit** bo'ladi. JavaScript uchun mo'ljallangan tugmaga `type="button"` yozing, aks holda u formani yuborib yuboradi.
:::

## value — boshlang'ich qiymat

`value="..."` — maydonda oldindan turadigan qiymat. `placeholder` dan farqi: `value` haqiqiy qiymat, u yuboriladi.

@task Qidiruv formasi
Formaga `action="/qidiruv"` va `method="get"` bering; maydonga `name="q"` qo'shing.
--- html
<form>
  <input type="search">
  <button type="submit">Qidirish</button>
</form>
--- yechim-html
<form action="/qidiruv" method="get">
  <input type="search" name="q">
  <button type="submit">Qidirish</button>
</form>
--- tekshir
form | @attr:action | =/qidiruv
form | @attr:method | =get
input | @attr:name | =q
@end

@task Label bog'lash
Label'ni maydonga `for`/`id` orqali bog'lang: label'ga `for="email"`, maydonga `id="email"`.
--- html
<label>Email</label>
<input type="email" name="email">
--- yechim-html
<label for="email">Email</label>
<input type="email" id="email" name="email">
--- tekshir
label | @attr:for | =email
input#email | @attr:name | =email
@end

@amaliyot Ariza formasi
O'quv markaziga ariza formasini yasaymiz.
--- html
<h2>Kursga yozilish</h2>
--- qadam
`<form action="/ariza" method="post">` yarating.
--- tekshir
form | @attr:action | =/ariza
form | @attr:method | =post
--- qadam
Formaga ikkita maydon qo'shing: `name="ism"` (text) va `name="telefon"` (tel). Har biriga `<label>` bog'lang (`for`/`id`).
--- tekshir
form input[name="ism"] | @attr:id | !yo'q
form input[name="telefon"] | @attr:type | =tel
form label[for] | @soni | 2
--- qadam
Yuborish tugmasi qo'shing: `<button type="submit">`.
--- tekshir
form button[type="submit"] | @bor | ha
--- yechim-html
<h2>Kursga yozilish</h2>
<form action="/ariza" method="post">
  <p><label for="ism">Ism</label><br><input type="text" id="ism" name="ism"></p>
  <p><label for="tel">Telefon</label><br><input type="tel" id="tel" name="telefon"></p>
  <button type="submit">Yuborish</button>
</form>
@end

@test
? Forma ma'lumoti qayerga yuborilishini qaysi atribut belgilaydi?
+ `action`
- `method`
- `href`
- `target`
> action — manzil.

? Parol kabi maxfiy ma'lumot uchun qaysi method mos?
+ `post`
- `get`
- `put`
- `send`
> get da ma'lumot manzil satrida ko'rinadi.

? `name` atributi bo'lmagan maydon qiymati yuboriladimi?
+ Yo'q
- Ha
- Faqat matn maydonlarida
- Faqat post da
> Server ma'lumotni `name=qiymat` juftligi sifatida oladi.

? `<label for="x">` qaysi maydonga bog'lanadi?
+ `id="x"` bo'lgan maydonga
- `name="x"` bo'lgan maydonga
- Keyingi maydonga avtomatik
- `class="x"` bo'lgan maydonga
> for ↔ id.

? Forma ichidagi `type` siz `<button>` qanday ishlaydi?
+ Formani yuboradi (submit)
- Hech narsa qilmaydi
- Formani tozalaydi
- Xato beradi
> Standart tur — submit.
@end
