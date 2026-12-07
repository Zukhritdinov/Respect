---
title: CSS o'zgaruvchilari (custom properties)
module: Qiymatlar va birliklar
goal: --nom bilan o'zgaruvchi e'lon qilish, var() bilan ishlatish, zaxira qiymat berish va mavzu (theme) yaratish.
mdn: Web/CSS/Using_CSS_custom_properties, Web/CSS/var, Web/CSS/--*, Web/CSS/@property
---
Saytda asosiy rang 30 joyda ishlatilgan bo'lsa-yu, uni o'zgartirish kerak bo'lsa-chi? 30 joyni qidirib almashtirish noqulay va xatoga olib keladi. **CSS o'zgaruvchilari** (rasmiy nomi — *custom properties*) bu muammoni hal qiladi.

## E'lon qilish va ishlatish

- O'zgaruvchi nomi **ikki chiziqcha** bilan boshlanadi: `--main-color`.
- Qiymati `var()` funksiyasi bilan olinadi.

```css
:root {
  --main-color: #4f46e5;
  --radius: 8px;
}

.btn {
  background: var(--main-color);
  border-radius: var(--radius);
}
```

`:root` — hujjatning ildiz elementi (`html`). U yerda e'lon qilingan o'zgaruvchi meros orqali **butun sahifaga** tarqaladi.

@demo 170
<button class="btn">Asosiy tugma</button>
<a class="link" href="#">Havola</a>
<div class="badge">Yangi</div>
--- css
:root {
  --main: #4f46e5;
  --radius: 8px;
}

.btn {
  background: var(--main);
  color: white;
  border: none;
  padding: 10px 16px;
  border-radius: var(--radius);
}

.link {
  color: var(--main);
  margin: 0 12px;
}

.badge {
  display: inline-block;
  border: 2px solid var(--main);
  color: var(--main);
  padding: 2px 10px;
  border-radius: var(--radius);
}
@end

`--main` qiymatini `crimson` ga, `--radius` ni `99px` ga o'zgartiring — uchala element birdaniga o'zgaradi.

## Meros va qayta aniqlash

O'zgaruvchilar oddiy xossalar kabi **meros olinadi** va kaskadga bo'ysunadi. Demak, uni sahifaning bir qismida qayta aniqlash mumkin:

@demo 170
<div class="card">Oddiy kartochka</div>
<div class="card danger">Xavfli kartochka</div>
<div class="card success">Muvaffaqiyatli kartochka</div>
--- css
.card {
  --accent: royalblue;
  border-left: 6px solid var(--accent);
  background: color-mix(in srgb, var(--accent) 12%, white);
  padding: 10px 14px;
  margin-bottom: 8px;
}

.danger  { --accent: crimson; }
.success { --accent: seagreen; }
@end

`.danger` faqat o'zgaruvchini o'zgartirdi — chegara ham, fon ham avtomatik moslashdi. Bu "variant" yasashning eng toza usuli.

## Zaxira qiymat

`var(--nom, zaxira)` — agar o'zgaruvchi aniqlanmagan bo'lsa, zaxira ishlatiladi:

```css
color: var(--text-color, black);
padding: var(--gap, 1rem);
```

## Mavzu (theme) almashtirish

O'zgaruvchilar bilan qorong'i mavzu yasash juda oson: ranglar o'zgaruvchilarda turadi, qorong'i rejimda faqat o'zgaruvchilar qayta aniqlanadi. Bu kurs sayti ham shunday ishlaydi (chap yuqoridagi ◐ tugma).

@demo 200
<div class="app">
  <h3>Mavzu</h3>
  <p>Fon, matn va urg'u rangi o'zgaruvchilarda.</p>
  <button>Tugma</button>
</div>
<div class="app dark">
  <h3>Qorong'i mavzu</h3>
  <p>Faqat o'zgaruvchilar qayta aniqlangan.</p>
  <button>Tugma</button>
</div>
--- css
.app {
  --bg: #ffffff;
  --text: #1e293b;
  --accent: #4f46e5;
  background: var(--bg);
  color: var(--text);
  border: 1px solid #cbd5e1;
  padding: 10px 14px;
  margin-bottom: 8px;
  border-radius: 10px;
}

.app.dark {
  --bg: #0f172a;
  --text: #e2e8f0;
  --accent: #a5b4fc;
}

.app h3 { margin: 0 0 4px; color: var(--accent); }
.app p  { margin: 0 0 8px; }
.app button {
  background: var(--accent);
  color: var(--bg);
  border: none;
  padding: 6px 12px;
  border-radius: 6px;
}
@end

Haqiqiy saytlarda qorong'i mavzu ko'pincha foydalanuvchi tizim sozlamasiga qarab yoqiladi:

```css
@media (prefers-color-scheme: dark) {
  :root { --bg: #0f172a; --text: #e2e8f0; }
}
```

## calc() bilan birga

```css
:root { --space: 8px; }
.card { padding: calc(var(--space) * 2); }      /* 16px */
.section { margin-bottom: calc(var(--space) * 5); } /* 40px */
```

::: warn O'zgaruvchi — bu matn
`--size: 20` va `width: var(--size)px` **ishlamaydi** — `20 px` bo'lib qoladi. To'g'risi: `width: calc(var(--size) * 1px)` yoki o'zgaruvchiga birligi bilan yozish: `--size: 20px`.
:::

::: info @property
`@property` qoidasi o'zgaruvchiga tur (`<color>`, `<length>`…) va boshlang'ich qiymat beradi. Shunda o'zgaruvchini animatsiya qilish ham mumkin bo'ladi (masalan gradient ranglarini silliq o'zgartirish).
:::

@task Rang o'zgaruvchisi
`:root` da `--brand` o'zgaruvchisini `darkcyan` qiymati bilan e'lon qiling. So'ng `h1` rangini va `.btn` fon rangini `var(--brand)` orqali bering.
--- html
<h1>Do'kon</h1>
<button class="btn">Sotib olish</button>
--- css
.btn {
  color: white;
  border: none;
  padding: 8px 14px;
}
--- yechim
:root {
  --brand: darkcyan;
}

h1 {
  color: var(--brand);
}

.btn {
  color: white;
  border: none;
  padding: 8px 14px;
  background-color: var(--brand);
}
--- tekshir
html | --brand | =darkcyan
h1 | color | darkcyan
.btn | background-color | darkcyan
@end

@task Variant klassi
`.alert` chegarasi `var(--c)` dan rang oladi. Faqat **o'zgaruvchini qayta aniqlab**, `.alert.warning` uchun rangni `orange` qiling (`border-color` ni to'g'ridan-to'g'ri yozmang).
--- html
<div class="alert">Oddiy xabar</div>
<div class="alert warning">Ogohlantirish</div>
--- css
.alert {
  --c: steelblue;
  border: 3px solid var(--c);
  padding: 10px;
  margin-bottom: 8px;
}
--- yechim
.alert {
  --c: steelblue;
  border: 3px solid var(--c);
  padding: 10px;
  margin-bottom: 8px;
}

.alert.warning {
  --c: orange;
}
--- tekshir
.alert.warning | --c | =orange
.alert.warning | border-top-color | orange
.alert | border-top-color | steelblue
@end

@amaliyot Uch mavzuli kartochka
Bitta kartochka — uch xil mavzu: Okean, O'rmon, Quyosh. Ranglar faqat CSS o'zgaruvchilari orqali beriladi, shuning uchun mavzuni almashtirish uchun ikkita o'zgaruvchini qayta belgilash kifoya.
--- html
<div class="ocean">
  <div class="card"><h3>Okean</h3><p>Sokin va salqin ko'k mavzu.</p><button class="btn">Tanlash</button></div>
</div>
<div class="forest">
  <div class="card"><h3>O'rmon</h3><p>Tabiiy va yashil mavzu.</p><button class="btn">Tanlash</button></div>
</div>
<div class="sun">
  <div class="card"><h3>Quyosh</h3><p>Issiq va yorqin mavzu.</p><button class="btn">Tanlash</button></div>
</div>
--- css
.card {
  margin-bottom: 10px;
  padding: 14px;
  border-radius: 10px;
  background: white;
}

.btn {
  padding: 6px 14px;
  border: none;
  border-radius: 6px;
  color: white;
  background: gray;
}
--- qadam
`:root` da o'zgaruvchilarni e'lon qiling: `--main: #0ea5e9` va `--bg: #f0f9ff` (Okean — standart mavzu). Kartochka foni `var(--bg)`, tugma foni `var(--main)` bo'lsin.
--- tekshir
.ocean .card | background-color | #f0f9ff
.ocean .btn | background-color | #0ea5e9
--- qadam
`.forest` ichida o'zgaruvchilarni qayta belgilang: `--main: #16a34a`, `--bg: #f0fdf4`. Kartochka va tugma uchun yangi qoida yozish shart emas!
--- tekshir
.forest .card | background-color | #f0fdf4
.forest .btn | background-color | #16a34a
--- qadam
`.sun` uchun `--main: #f59e0b`, `--bg: #fffbeb` bering. Endi sarlavhalar (`.card h3`) ham `var(--main)` rangda bo'lsin — barcha uch mavzuda o'z-o'zidan to'g'ri rang chiqadi.
--- tekshir
.sun .btn | background-color | #f59e0b
.sun h3 | color | #f59e0b
.ocean h3 | color | #0ea5e9
--- yechim
:root {
  --main: #0ea5e9;
  --bg: #f0f9ff;
}

.forest {
  --main: #16a34a;
  --bg: #f0fdf4;
}

.sun {
  --main: #f59e0b;
  --bg: #fffbeb;
}

.card {
  margin-bottom: 10px;
  padding: 14px;
  border-radius: 10px;
  background: var(--bg);
}

.card h3 {
  color: var(--main);
}

.btn {
  padding: 6px 14px;
  border: none;
  border-radius: 6px;
  color: white;
  background: var(--main);
}
@end

@test
? CSS o'zgaruvchisi qanday e'lon qilinadi?
- `$main: red;`
- `@main: red;`
+ `--main: red;`
- `var main = red;`
> Ikkita tire bilan boshlanadigan nom — maxsus xossa (custom property).

? O'zgaruvchi qiymatini qanday ishlatamiz?
- `color: --main;`
+ `color: var(--main);`
- `color: $main;`
- `color: get(--main);`
> Qiymat `var()` funksiyasi orqali olinadi.

? `color: var(--accent, black);` dagi `black` nima?
- ikkinchi o'zgaruvchi
+ `--accent` aniqlanmagan bo'lsa ishlatiladigan zaxira qiymat
- har doim ishlatiladigan rang
- xato yozuv
> `var()` ning ikkinchi argumenti — fallback.

? Nega o'zgaruvchilar odatda `:root` da e'lon qilinadi?
- boshqa joyda ishlamaydi
+ `:root` hammaning ajdodi, o'zgaruvchi meros orqali butun sahifaga yetadi
- tezroq ishlaydi
- `:root` faqat o'zgaruvchilar uchun
> O'zgaruvchilar meros bo'ladi: `:root` dagi qiymat hamma elementda ko'rinadi.

? `.dark { --bg: #111; }` yozilsa nima bo'ladi?
- butun sahifaning `--bg` qiymati o'zgaradi
+ faqat `.dark` va uning ichidagi elementlar uchun `--bg` o'zgaradi
- xato beradi, o'zgaruvchini qayta belgilab bo'lmaydi
- faqat `.dark` ning o'zi o'zgaradi, farzandlari emas
> Mana shu mavzular (themes) yasashning asosi.
@end
