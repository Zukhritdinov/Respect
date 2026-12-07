---
title: Formalar va jadvallarni bezash
module: Zamonaviy CSS
goal: Forma maydonlari, tugmalar, checkbox va select ni bir xil uslubda bezash; accent-color va appearance dan foydalanish; jadvallarni o'qishga qulay qilish.
mdn: Learn_web_development/Extensions/Forms/Styling_web_forms, Learn_web_development/Core/Styling_basics/Tables, Web/CSS/accent-color, Web/CSS/appearance, Web/CSS/border-collapse
---
## Formalar

Forma elementlari (`input`, `button`, `select`, `textarea`) brauzer va operatsion tizimga qarab turlicha ko'rinadi. Ularni bir xil va chiroyli qilish uchun bir nechta qadam bor.

### 1. Shriftni meros qilish

```css
input, button, select, textarea {
  font: inherit;     /* sahifa shriftini olsin (8-dars) */
}
```

### 2. Yagona maydon uslubi

@demo 320
<form class="form">
  <label>Ism
    <input type="text" placeholder="Ismingiz">
  </label>
  <label>Email
    <input type="email" placeholder="siz@misol.uz" required>
  </label>
  <label>Kurs
    <select>
      <option>CSS asoslari</option>
      <option>JavaScript</option>
    </select>
  </label>
  <label>Izoh
    <textarea rows="2" placeholder="Xabaringiz"></textarea>
  </label>
  <button type="submit">Yuborish</button>
</form>
--- css
.form {
  display: grid;
  gap: 12px;
  max-width: 340px;
}

.form label {
  display: grid;
  gap: 4px;
  font-size: 14px;
  font-weight: 600;
  color: #334155;
}

.form input,
.form select,
.form textarea {
  font: inherit;
  font-weight: normal;
  padding: 9px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: white;
  transition: border-color .2s, box-shadow .2s;
}

.form input:focus,
.form select:focus,
.form textarea:focus {
  outline: none;
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgb(99 102 241 / .25);
}

.form input:user-invalid {
  border-color: #dc2626;
}

.form button {
  font: inherit;
  font-weight: 600;
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: #6366f1;
  color: white;
  cursor: pointer;
}

.form button:hover { background: #4f46e5; }
@end

Emailga noto'g'ri qiymat yozib, boshqa maydonga o'ting — `:user-invalid` faqat foydalanuvchi maydon bilan ishlagandan keyin qizil qiladi (`:invalid` esa sahifa ochilishi bilanoq qizartirib yuborardi).

::: warn Fokusni yo'qotmang
Yuqoridagi misolda `outline: none` yozilgan, lekin uning **o'rniga** aniq ko'rinadigan `box-shadow` halqasi berilgan. Fokus belgisini hech qachon o'rnini to'ldirmasdan o'chirmang.
:::

### accent-color — eng oson usul

Checkbox, radio, range va progress elementlarining rangini bitta xossa bilan o'zgartirish:

@demo 150
<p><label><input type="checkbox" checked> Checkbox</label></p>
<p><label><input type="radio" name="r" checked> Radio</label></p>
<p><input type="range"> <progress value="60" max="100"></progress></p>
--- css
:root {
  accent-color: #db2777;
}

input[type="checkbox"], input[type="radio"] {
  width: 18px;
  height: 18px;
}
@end

### appearance: none — to'liq o'zingiz chizish

`appearance: none` elementning brauzer ko'rinishini butunlay olib tashlaydi, keyin uni noldan bezaysiz. Masalan, kalit (switch):

@demo 130
<label class="switch"><input type="checkbox" checked> Bildirishnomalar</label>
--- css
.switch {
  display: flex;
  align-items: center;
  gap: 10px;
}

.switch input {
  appearance: none;
  width: 46px;
  height: 26px;
  border-radius: 99px;
  background: #cbd5e1;
  position: relative;
  cursor: pointer;
  transition: background .2s;
}

.switch input::before {
  content: "";
  position: absolute;
  top: 3px;
  left: 3px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: white;
  box-shadow: 0 1px 3px rgb(0 0 0 / .3);
  transition: translate .2s;
}

.switch input:checked { background: #10b981; }
.switch input:checked::before { translate: 20px 0; }
@end

## Jadvallar

Brauzer jadvallarini juda oddiy chizadi. Yaxshi jadval uchun asosiy usullar:

| Xossa | Vazifasi |
|---|---|
| `border-collapse: collapse` | qo'shni kataklar chegaralarini bitta chiziqqa birlashtirish |
| `border-spacing` | kataklar orasidagi masofa (`separate` rejimida) |
| `table-layout: fixed` | ustunlar kengligi mazmunga emas, birinchi qatorga qarab — tez va oldindan aytib bo'ladi |
| `caption-side` | jadval sarlavhasi (`<caption>`) qayerda |
| `text-align`, `vertical-align` | kataklar ichida tekislash |

@demo 270
<table class="tbl">
  <caption>Talabalar reytingi</caption>
  <thead>
    <tr><th>#</th><th>Ism</th><th>Kurs</th><th class="num">Ball</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>Gulnora</td><td>CSS</td><td class="num">98</td></tr>
    <tr><td>2</td><td>Jasur</td><td>JavaScript</td><td class="num">93</td></tr>
    <tr><td>3</td><td>Malika</td><td>HTML</td><td class="num">90</td></tr>
    <tr><td>4</td><td>Bekzod</td><td>CSS</td><td class="num">86</td></tr>
  </tbody>
</table>
--- css
.tbl {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.tbl caption {
  text-align: left;
  font-weight: 700;
  padding-bottom: 8px;
}

.tbl th,
.tbl td {
  padding: 9px 12px;
  border-bottom: 1px solid #e2e8f0;
  text-align: left;
}

.tbl thead th {
  background: #1e293b;
  color: white;
  font-weight: 600;
}

.tbl tbody tr:nth-child(even) { background: #f8fafc; }
.tbl tbody tr:hover { background: #eef2ff; }

.tbl .num {
  text-align: right;
  font-variant-numeric: tabular-nums;  /* raqamlar bir xil kenglikda */
}
@end

::: tip Kichik ekranda jadval
Keng jadval telefonga sig'maydi. Eng oddiy yechim — uni o'rab, gorizontal aylantirish: `.table-wrap { overflow-x: auto; }`. Bu kurs saytidagi jadvallar ham shunday qilingan.
:::

@task Chiroyli maydon
`.field` uchun: ichki chekinish `10px`, chegara `1px solid #94a3b8`, burchaklar `6px`. Fokus holatida (`:focus`) chegara rangi `#6366f1` bo'lsin. Shriftni ham meros qilsin (`font: inherit`).
--- html
<input class="field" placeholder="Ismingizni kiriting">
--- css
body { font-family: Georgia, serif; font-size: 18px; }
--- yechim
body { font-family: Georgia, serif; font-size: 18px; }

.field {
  font: inherit;
  padding: 10px;
  border: 1px solid #94a3b8;
  border-radius: 6px;
}

.field:focus {
  border-color: #6366f1;
}
--- tekshir
.field | font-family | Georgia, serif
.field | padding-left | 10px
.field | border-top-style | solid
.field | border-top-color | #94a3b8
.field | border-top-left-radius | 6px
@end

@task Jadval chegaralari
`.data` jadvalida chegaralarni birlashtiring (`border-collapse: collapse`). Har bir `td` va `th` ga `1px solid #cbd5e1` chegara va `8px` ichki chekinish bering.
--- html
<table class="data">
  <tr><th>Mahsulot</th><th>Narx</th></tr>
  <tr><td>Daftar</td><td>5 000</td></tr>
  <tr><td>Ruchka</td><td>2 000</td></tr>
</table>
--- css
--- yechim
.data {
  border-collapse: collapse;
}

.data th,
.data td {
  border: 1px solid #cbd5e1;
  padding: 8px;
}
--- tekshir
.data | border-collapse | collapse
.data td | border-top-style | solid
.data td | padding-top | 8px
.data th | padding-left | 8px
@end

@amaliyot Ro'yxatdan o'tish formasi
Chiroyli va "aqlli" forma: to'g'ri to'ldirilgan maydon yashil, noto'g'ri maydon qizil bo'ladi, rozilik belgisi esa telefondagidek almashtirgich (switch) ko'rinishida. JavaScript ishlatmaymiz.
--- html
<form class="form">
  <label>Ism <input id="name" required value="Aziza"></label>
  <label>Email <input id="email" type="email" required value="aziza-at-mail"></label>
  <label>Parol <input id="pass" type="password" required minlength="6"></label>
  <label class="agree"><input class="switch" type="checkbox" checked> Shartlarga roziman</label>
  <button class="btn" type="button">Ro'yxatdan o'tish</button>
</form>
--- css
.form {
  font-family: sans-serif;
}

label {
  display: grid;
  gap: 4px;
  font-size: 14px;
}

.agree {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn {
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: #4f46e5;
  color: white;
}
--- qadam
Forma (`.form`) — `display: grid`, oralig'i `12px`, eng ko'p `320px` kenglikda. Maydonlar (`input`) — `padding: 8px 10px`, `border: 2px solid #cbd5e1`, `border-radius: 8px`.
--- tekshir
.form | display | grid
.form | row-gap | 12px
.form | max-width | 320px
#name | padding-left | 10px
#name | border-top-style | solid
#name | border-top-left-radius | 8px
--- qadam
Holatga qarab rang: `input:valid` — chegara rangi `#16a34a`, `input:invalid` — `#dc2626`. Ism to'g'ri (yashil), email esa noto'g'ri (qizil) chiqishi kerak. Real loyihada `:invalid` o'rniga `:user-invalid` ishlatiladi — u foydalanuvchi maydonga tegib chiqqandan keyingina ishlaydi.
--- tekshir
#name | border-top-color | #16a34a
#email | border-top-color | #dc2626
--- qadam
Switch: `.switch` — `appearance: none`, `width: 44px`, `height: 24px`, `border-radius: 999px`, `background: #cbd5e1`, `position: relative`. Belgilanganda (`.switch:checked`) — `background: #22c55e`. Tutqich: `.switch::before` — `content: ""`, `position: absolute`, `width: 18px`, `height: 18px`, `top: 3px`, `left: 3px`, oq doira; `.switch:checked::before` — `left: 23px`.
--- tekshir
.switch | appearance | none
.switch | width | 44px
.switch:checked | background-color | #22c55e
.switch::before | width | 18px
.switch:checked::before | left | 23px
--- yechim
.form {
  display: grid;
  gap: 12px;
  max-width: 320px;
  font-family: sans-serif;
}

label {
  display: grid;
  gap: 4px;
  font-size: 14px;
}

input {
  padding: 8px 10px;
  border: 2px solid #cbd5e1;
  border-radius: 8px;
}

input:valid {
  border-color: #16a34a;
}

input:invalid {
  border-color: #dc2626;
}

.agree {
  display: flex;
  align-items: center;
  gap: 8px;
}

.switch {
  appearance: none;
  position: relative;
  width: 44px;
  height: 24px;
  margin: 0;
  padding: 0;
  border: none;
  border-radius: 999px;
  background: #cbd5e1;
  cursor: pointer;
  transition: background 0.2s;
}

.switch::before {
  content: "";
  position: absolute;
  top: 3px;
  left: 3px;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: white;
  transition: left 0.2s;
}

.switch:checked {
  background: #22c55e;
}

.switch:checked::before {
  left: 23px;
}

.btn {
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: #4f46e5;
  color: white;
}
@end

@test
? `input:focus` qachon ishlaydi?
+ maydon tanlangan (kursor ichida) bo'lganda
- maydon to'ldirilganda
- sahifa yuklanganda
- forma yuborilganda
> Fokus ramkasini olib tashlasangiz, albatta o'rniga boshqa ko'rinadigan uslub bering.

? `:invalid` va `:user-invalid` farqi nima?
- farqi yo'q
+ `:user-invalid` faqat foydalanuvchi maydon bilan ishlagandan keyin ishlaydi
- `:invalid` faqat email uchun
- `:user-invalid` eski brauzerlar uchun
> `:invalid` bo'sh `required` maydonni sahifa ochilishi bilanoq qizil qiladi — bu foydalanuvchini qo'rqitadi.

? `appearance: none` nima qiladi?
- elementni yashiradi
+ brauzerning standart ko'rinishini olib tashlaydi, o'zimiz bezashimiz uchun
- elementni o'chirib qo'yadi
- elementni shaffof qiladi
> Katakcha, radio, select kabi elementlarni noldan bezash uchun.

? Jadval kataklari orasidagi qo'sh chegarani bitta qilish uchun?
- `border-spacing: 0`
+ `border-collapse: collapse`
- `border: single`
- `table-layout: fixed`
> Standart `separate` — har katakning o'z chegarasi bo'ladi.

? Jadvalning har ikkinchi qatorini bo'yash uchun?
- `tr:even`
+ `tr:nth-child(even)`
- `tr:second`
- `tr + tr`
> Zebra jadval katta ma'lumotni o'qishni osonlashtiradi.
@end
