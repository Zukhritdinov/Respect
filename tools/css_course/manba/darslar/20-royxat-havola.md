---
title: Ro'yxatlar, havolalar va hisoblagichlar
module: Matn
goal: Ro'yxat markerlarini sozlash, havolalarni holatlari bilan bezash, menyu yasash va CSS hisoblagichlaridan foydalanish.
mdn: Learn_web_development/Core/Text_styling/Styling_lists, Learn_web_development/Core/Text_styling/Styling_links, Web/CSS/list-style, Web/CSS/CSS_counter_styles/Using_CSS_counters
---
## Ro'yxat xossalari

| Xossa | Vazifasi | Misol |
|---|---|---|
| `list-style-type` | marker turi | `disc`, `circle`, `square`, `decimal`, `upper-roman`, `lower-alpha`, `none`, `"→ "` |
| `list-style-position` | marker qutining ichidami-tashqarisida | `outside` (standart), `inside` |
| `list-style-image` | marker o'rniga rasm | `url("star.svg")` |
| `list-style` | qisqa yozuv | `square inside` |

@demo 220
<ul class="sq"><li>Kvadrat</li><li>marker</li></ul>
<ol class="roman"><li>Rim</li><li>raqamlari</li></ol>
<ul class="custom"><li>O'z belgingiz</li><li>matn ko'rinishida</li></ul>
<ul class="none"><li>Markersiz ro'yxat</li><li>menyular uchun</li></ul>
--- css
ul, ol { margin: 0 0 10px; }

.sq     { list-style-type: square; }
.roman  { list-style-type: upper-roman; }
.custom { list-style-type: "👉 "; }
.none   { list-style: none; padding-left: 0; }
.sq li::marker { color: crimson; }
@end

::: tip Brauzer chekinishi
`ul` va `ol` ga brauzer chap tomondan `padding-left: 40px` beradi (markerlar shu joyda turadi). Markerni olib tashlaganda bu joy ham kerak bo'lmasa, `padding-left: 0` (yoki `padding: 0`) yozing.
:::

## Havolalarni bezash

Havolaning holatlari (4-dars): `:link`, `:visited`, `:hover`, `:focus-visible`, `:active`. Yaxshi havola:

- atrofdagi matndan **ajralib turadi** (rang + ko'pincha chiziq);
- `hover` va **fokus** holatida o'zgaradi;
- bosilganda biroz "javob beradi".

@demo 120
<p>Ko'proq ma'lumot uchun <a href="#" class="nice">hujjatlarni o'qing</a> yoki <a href="#" class="nice">bizga yozing</a>.</p>
--- css
.nice {
  color: #4f46e5;
  text-decoration: underline;
  text-decoration-color: #c7d2fe;
  text-decoration-thickness: 2px;
  text-underline-offset: 4px;
}

.nice:hover {
  text-decoration-color: currentColor;
}

.nice:focus-visible {
  outline: 2px solid #4f46e5;
  outline-offset: 2px;
  border-radius: 2px;
}

.nice:active {
  color: #312e81;
}
@end

### Havoladan tugma

@demo 110
<a href="#" class="btn">Ro'yxatdan o'tish</a>
<a href="#" class="btn ghost">Batafsil</a>
--- css
.btn {
  display: inline-block;
  padding: 10px 20px;
  background: #4f46e5;
  color: white;
  text-decoration: none;
  border-radius: 8px;
  font-weight: 600;
  border: 2px solid #4f46e5;
}

.btn:hover { background: #4338ca; }

.ghost {
  background: transparent;
  color: #4f46e5;
}

.ghost:hover { background: #eef2ff; }
@end

## Navigatsiya menyusi

Menyu — semantik jihatdan havolalar **ro'yxati**. Uni gorizontal qilish uchun ro'yxat markerlarini olib tashlab, elementlarni yonma-yon qo'yamiz (bu yerda `display: flex` — 23-darsda batafsil):

@demo 110
<nav>
  <ul class="menu">
    <li><a href="#" class="active">Bosh sahifa</a></li>
    <li><a href="#">Kurslar</a></li>
    <li><a href="#">Blog</a></li>
    <li><a href="#">Aloqa</a></li>
  </ul>
</nav>
--- css
.menu {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  gap: 4px;
  background: #1e293b;
  border-radius: 10px;
  padding: 6px;
}

.menu a {
  display: block;
  padding: 8px 14px;
  color: #cbd5e1;
  text-decoration: none;
  border-radius: 6px;
}

.menu a:hover { background: #334155; color: white; }
.menu a.active { background: #6366f1; color: white; }
@end

## CSS hisoblagichlari (counters)

CSS o'zi sanay oladi! Uchta qism:

1. `counter-reset: nom;` — hisoblagichni yaratish (nolga qo'yish);
2. `counter-increment: nom;` — har elementda bittaga oshirish;
3. `content: counter(nom);` — `::before` / `::after` da ko'rsatish.

@demo 220
<div class="steps">
  <h3>Kodni yozing</h3>
  <h3>Brauzerda oching</h3>
  <h3>Natijani tekshiring</h3>
</div>
--- css
.steps {
  counter-reset: qadam;
}

.steps h3 {
  counter-increment: qadam;
  font-size: 18px;
  margin: 8px 0;
}

.steps h3::before {
  content: counter(qadam);
  display: inline-grid;
  place-items: center;
  width: 30px;
  height: 30px;
  margin-right: 10px;
  border-radius: 50%;
  background: #10b981;
  color: white;
}
@end

Ichma-ich raqamlash (1.1, 1.2…) uchun `counters(nom, ".")` funksiyasi bor.

@task Markersiz menyu
`.nav` ro'yxatidagi markerlarni olib tashlang (`list-style: none`), chap chekinishni nolga tushiring (`padding-left: 0`). Ichidagi havolalarning tagidagi chizig'ini olib tashlang va rangini `darkslateblue` qiling.
--- html
<ul class="nav">
  <li><a href="#">Asosiy</a></li>
  <li><a href="#">Mahsulotlar</a></li>
  <li><a href="#">Aloqa</a></li>
</ul>
--- css
--- yechim
.nav {
  list-style: none;
  padding-left: 0;
}

.nav a {
  text-decoration: none;
  color: darkslateblue;
}
--- tekshir
.nav | list-style-type | none
.nav | padding-left | 0px
.nav a | text-decoration-line | none
.nav a | color | darkslateblue
@end

@task Rim raqamli ro'yxat
`.chapters` ro'yxati katta rim raqamlari (`upper-roman`) bilan raqamlansin va markerlari `crimson` rangda bo'lsin (`li::marker`).
--- html
<ol class="chapters">
  <li>Kirish</li>
  <li>Selektorlar</li>
  <li>Quti modeli</li>
</ol>
--- css
--- yechim
.chapters {
  list-style-type: upper-roman;
}

.chapters li::marker {
  color: crimson;
}
--- tekshir
.chapters | list-style-type | upper-roman
.chapters li::marker | color | crimson
@end

@amaliyot Palov retsepti
Retsept sahifasi: masalliqlar ro'yxati rangli belgilar bilan, tayyorlash bosqichlari CSS hisoblagichi bilan raqamlanadi, yuqoridagi menyu esa belgisiz.
--- html
<ul class="nav">
  <li><a href="#">Retseptlar</a></li>
  <li><a href="#">Maslahatlar</a></li>
  <li><a href="#">Aloqa</a></li>
</ul>
<h2>Toshkent palovi</h2>
<ul class="ingredients">
  <li>1 kg guruch</li>
  <li>1 kg sabzi</li>
  <li>700 g go'sht</li>
  <li>200 ml yog'</li>
</ul>
<ol class="steps">
  <li>Yog'ni qozonda qizdiring.</li>
  <li>Go'sht va piyozni qovuring.</li>
  <li>Sabzini qo'shib, zirvak tayyorlang.</li>
  <li>Guruchni solib, damlang.</li>
</ol>
--- css
body {
  font-family: sans-serif;
}
--- qadam
Masalliqlar (`.ingredients`) belgisi kvadrat bo'lsin (`list-style-type: square`), belgilar rangi esa yashil: `.ingredients li::marker { color: #16a34a; }`.
--- tekshir
.ingredients | list-style-type | square
.ingredients li::marker | color | #16a34a
--- qadam
Bosqichlar uchun o'z hisoblagichimiz: `.steps` da `list-style: none` va `counter-reset: qadam`; har `li` da `counter-increment: qadam`; `.steps li::before` da `content: counter(qadam) "-qadam: "`, rangi `#ea580c`, qalin.
--- tekshir
.steps | list-style-type | none
.steps | counter-reset | ~qadam
.steps li | counter-increment | ~qadam
.steps li::before | content | ~counter(qadam)
.steps li::before | color | #ea580c
--- qadam
Menyu (`.nav`): belgisiz (`list-style: none`), chap chekinishsiz (`padding: 0`); havolalar (`.nav a`) tagi chizilmasin va rangi `#0f172a` bo'lsin.
--- tekshir
.nav | list-style-type | none
.nav | padding-left | =0px
.nav a | text-decoration-line | none
.nav a | color | #0f172a
--- yechim
body {
  font-family: sans-serif;
}

.nav {
  list-style: none;
  padding: 0;
}

.nav a {
  text-decoration: none;
  color: #0f172a;
}

.ingredients {
  list-style-type: square;
}

.ingredients li::marker {
  color: #16a34a;
}

.steps {
  list-style: none;
  counter-reset: qadam;
}

.steps li {
  counter-increment: qadam;
}

.steps li::before {
  content: counter(qadam) "-qadam: ";
  color: #ea580c;
  font-weight: bold;
}
@end

@test
? Ro'yxat belgilarini butunlay olib tashlash uchun?
- `list-style: hidden`
+ `list-style: none`
- `marker: none`
- `display: none`
> `display: none` butun ro'yxatni yo'qotadi — ehtiyot bo'ling.

? Havola holatlarini yozishning tavsiya etilgan tartibi qaysi?
+ `:link`, `:visited`, `:hover`, `:active`
- `:hover`, `:link`, `:active`, `:visited`
- `:active`, `:hover`, `:visited`, `:link`
- tartib ahamiyatsiz
> Eslab qolish uchun: **L**o**V**e **HA**te. Teng spetsifiklikda keyingisi g'olib bo'ladi.

? `counter-increment` nima qiladi?
- hisoblagichni nolga qaytaradi
+ hisoblagich qiymatini oshiradi
- hisoblagichni sahifada ko'rsatadi
- yangi ro'yxat yaratadi
> `counter-reset` — boshlash, `counter-increment` — oshirish, `counter()` — ko'rsatish.

? Hisoblagich qiymatini sahifada qayerda ko'rsatish mumkin?
- `color` xossasida
+ `::before` / `::after` dagi `content` ichida
- HTML atributida
- `font-family` da
> `content: counter(nom);`

? `list-style-position: inside` nima qiladi?
- belgini yashiradi
+ belgini matn qutisining ichiga joylashtiradi
- belgini o'ngga o'tkazadi
- ro'yxatni gorizontal qiladi
> Standart `outside` — belgi matn chegarasidan tashqarida.
@end
