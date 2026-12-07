---
title: Psevdo-klasslar
module: Selektorlar
goal: Elementni holati (hover, focus, checked) va o'rni (birinchi, oxirgi, n-chi) bo'yicha tanlash; :not, :is, :where, :has bilan ishlash.
mdn: Learn_web_development/Core/Styling_basics/Pseudo_classes_and_elements, Web/CSS/Pseudo-classes, Web/CSS/:hover, Web/CSS/:nth-child, Web/CSS/:has, Web/CSS/:is, Web/CSS/:not
---
**Psevdo-klass** — elementning ma'lum **holatini** yoki **o'rnini** bildiradigan selektor. U ikki nuqta `:` bilan yoziladi: `a:hover`, `li:first-child`. HTML ga hech narsa qo'shmasdan, "sichqoncha ustida turgan tugma" yoki "ro'yxatdagi oxirgi element" kabi narsalarni tanlash imkonini beradi.

## Foydalanuvchi harakati holatlari

| Psevdo-klass | Qachon |
|---|---|
| `:hover` | sichqoncha ko'rsatkichi element ustida |
| `:active` | element bosilib turgan payt |
| `:focus` | element fokusda (Tab bilan yoki bosib tanlangan maydon) |
| `:focus-visible` | fokus klaviatura bilan kelganda (bosganda emas) |
| `:visited` | havola avval ochilgan |

Sichqonchani tugma ustiga olib boring, bosing, maydonga yozing:

@demo 170
<button class="btn">Bosing</button>
<p><input placeholder="Fokus bering"></p>
<p><a href="#">Havola</a></p>
--- css
.btn {
  background: royalblue;
  color: white;
  border: none;
  padding: 10px 18px;
  border-radius: 8px;
}

.btn:hover {
  background: navy;
}

.btn:active {
  background: crimson;
}

input:focus {
  outline: 3px solid gold;
}

a:hover {
  color: orange;
}
@end

::: tip Havolalar uchun tartib: LVHA
Havola holatlari bir vaqtda bir nechtasi bo'lishi mumkin, shuning uchun ularni shu tartibda yozing: `:link` → `:visited` → `:hover` → `:active`. Aks holda keyingisi oldingisini bosib ketadi (kaskad, 7-dars).
:::

## Forma holatlari

| Psevdo-klass | Qachon |
|---|---|
| `:checked` | belgilangan checkbox/radio |
| `:disabled` / `:enabled` | o'chirilgan / faol maydon |
| `:required` / `:optional` | majburiy / ixtiyoriy maydon |
| `:valid` / `:invalid` | qiymat tekshiruvdan o'tdi / o'tmadi |
| `:placeholder-shown` | maydon bo'sh, placeholder ko'rinyapti |

@demo 150
<p><label><input type="checkbox"> Rozi bo'ldim</label></p>
<p><input type="email" placeholder="email kiriting" required></p>
--- css
input:checked {
  accent-color: green;
  width: 20px;
  height: 20px;
}

input[type="email"]:invalid {
  border: 2px solid crimson;
}

input[type="email"]:valid {
  border: 2px solid green;
}
@end

## Tuzilmaviy psevdo-klasslar (o'rni bo'yicha)

| Psevdo-klass | Tanlaydi |
|---|---|
| `:first-child` | ota-onasining birinchi farzandi |
| `:last-child` | oxirgi farzandi |
| `:only-child` | yagona farzand |
| `:nth-child(3)` | 3-farzand |
| `:nth-child(odd)` / `(even)` | toq / juft o'rindagilar |
| `:nth-child(3n)` | har uchinchisi: 3, 6, 9… |
| `:nth-child(n+4)` | 4-dan boshlab hammasi |
| `:nth-last-child(2)` | oxiridan 2-chi |
| `:first-of-type`, `:nth-of-type(2)` | faqat **shu teg** orasida sanaydi |
| `:empty` | ichi butunlay bo'sh element |

`an+b` formulasida `n` 0, 1, 2… qiymatlarni oladi: `2n+1` → 1, 3, 5… (toq).

@demo 230
<ul class="list">
  <li>Birinchi</li>
  <li>Ikkinchi</li>
  <li>Uchinchi</li>
  <li>To'rtinchi</li>
  <li>Beshinchi</li>
  <li>Oltinchi</li>
</ul>
--- css
.list li:nth-child(even) {
  background: #e0e7ff;
}

.list li:first-child {
  font-weight: bold;
}

.list li:last-child {
  color: crimson;
}

.list li:nth-child(3n) {
  text-decoration: underline;
}
@end

::: warn :first-child va :first-of-type farqi
`p:first-child` — "birinchi farzand bo'lgan **va** `<p>` bo'lgan element". Agar birinchi farzand `<h2>` bo'lsa, `p:first-child` **hech narsani** tanlamaydi. "Birinchi `<p>`" kerak bo'lsa — `p:first-of-type`.
:::

## Mantiqiy psevdo-klasslar: :not, :is, :where

- `:not(X)` — X ga mos **kelmaydigan** elementlar: `li:not(:last-child)` — oxirgisidan boshqa hammasi.
- `:is(A, B)` — ro'yxatdagi istalganiga mos: `:is(h1, h2, h3) a` = `h1 a, h2 a, h3 a`.
- `:where(A, B)` — `:is` bilan bir xil, lekin spetsifikligi **nol** (7-dars), ya'ni keyin oson bekor qilinadi.

```css
/* Oxirgisidan boshqa barcha elementlar ostiga chiziq */
.menu li:not(:last-child) { border-bottom: 1px solid #ddd; }

/* Maqoladagi sarlavhalar ichidagi havolalar */
article :is(h1, h2, h3) a { color: inherit; }
```

## :has() — "ota-ona selektori"

`:has()` — elementni **ichidagi** narsaga qarab tanlaydi. Uzoq yillar CSS da bu imkonsiz edi.

```css
.card:has(img) { padding: 0; }                /* ichida rasm bor kartochka */
label:has(input:checked) { font-weight: bold; } /* belgilangan checkbox li label */
```

@demo 170
<label class="opt"><input type="checkbox"> Choy</label>
<label class="opt"><input type="checkbox" checked> Qahva</label>
<label class="opt"><input type="checkbox"> Sharbat</label>
--- css
.opt {
  display: block;
  padding: 8px 12px;
  margin-bottom: 6px;
  border: 2px solid #cbd5e1;
  border-radius: 8px;
}

.opt:has(input:checked) {
  border-color: green;
  background: #dcfce7;
  font-weight: bold;
}
@end

Belgilarni bosib ko'ring — JavaScript siz, faqat CSS bilan butun label o'zgaradi.

@task Jadval chiziqlari (zebra)
Jadvalning **juft** qatorlari (`tr`) fon rangi `#f1f5f9` bo'lsin, **birinchi** qator esa qalin (`font-weight: bold`) bo'lsin.
--- html
<table>
  <tr><td>Ism</td><td>Ball</td></tr>
  <tr><td>Ali</td><td>87</td></tr>
  <tr><td>Vali</td><td>92</td></tr>
  <tr><td>Gulnora</td><td>95</td></tr>
</table>
--- css
--- yechim
tr:nth-child(even) {
  background-color: #f1f5f9;
}

tr:first-child {
  font-weight: bold;
}
--- tekshir
tr:nth-child(2) | background-color | #f1f5f9
tr:nth-child(4) | background-color | #f1f5f9
tr:nth-child(3) | background-color | =rgba(0, 0, 0, 0)
tr:first-child | font-weight | bold
@end

@task Oxirgisidan tashqari
Menyudagi har bir `li` ning pastki chizig'i bo'lsin — **oxirgisidan tashqari**. Buning uchun `:not()` bilan `border-bottom: 1px solid gray` yozing.
--- html
<ul class="menu">
  <li>Bosh sahifa</li>
  <li>Kurslar</li>
  <li>Aloqa</li>
</ul>
--- css
.menu {
  list-style: none;
  padding: 0;
}
--- yechim
.menu {
  list-style: none;
  padding: 0;
}

.menu li:not(:last-child) {
  border-bottom: 1px solid gray;
}
--- tekshir
.menu li:first-child | border-bottom-style | solid
.menu li:nth-child(2) | border-bottom-style | solid
.menu li:last-child | border-bottom-style | none
@end

@task Rasmli kartochka
`:has()` yordamida ichida `img` bor `.card` ning fon rangini `lavender` qiling. Rasmsiz kartochka o'zgarmasin.
--- html
<div class="card">Faqat matn</div>
<div class="card"><img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='40'%3E%3Crect width='60' height='40' fill='%2394a3b8'/%3E%3C/svg%3E" alt=""> Rasmli</div>
--- css
.card {
  padding: 10px;
  margin-bottom: 8px;
  border: 1px solid #ccc;
}
--- yechim
.card {
  padding: 10px;
  margin-bottom: 8px;
  border: 1px solid #ccc;
}

.card:has(img) {
  background-color: lavender;
}
--- tekshir
.card:nth-child(2) | background-color | lavender
.card:first-child | background-color | =rgba(0, 0, 0, 0)
@end

@amaliyot To-do ro'yxati
Bajarilgan vazifalar avtomatik ustidan chizilsin! Belgilash katakchasini bosib ko'ring — bularning hammasi JavaScript siz, faqat psevdo-klasslar bilan ishlaydi.
--- html
<h3>Bugungi ishlar</h3>
<ul class="todo">
  <li><label><input type="checkbox" checked> Nonushta qilish</label></li>
  <li><label><input type="checkbox"> CSS darsini o'qish</label></li>
  <li><label><input type="checkbox" checked> Sport zalga borish</label></li>
  <li><label><input type="checkbox"> Kitob o'qish</label></li>
  <li><label><input type="checkbox"> Do'stga qo'ng'iroq qilish</label></li>
</ul>
--- css
.todo {
  list-style: none;
  padding: 0;
}

.todo li {
  padding: 8px 12px;
  border-radius: 6px;
}
--- qadam
Belgilangan katakchasi bor `li` (`li:has(input:checked)`) ustidan chizilgan (`text-decoration: line-through`) va `gray` rangda bo'lsin.
--- tekshir
li:has(input:checked) | text-decoration-line | line-through
li:has(input:checked) | color | gray
--- qadam
"Zebra": juft qatorlar (`:nth-child(even)`) foni `#f1f5f9` bo'lsin, toq qatorlar shaffof qolsin.
--- tekshir
.todo li:nth-child(2) | background-color | #f1f5f9
.todo li:nth-child(4) | background-color | #f1f5f9
.todo li:nth-child(3) | background-color | =rgba(0, 0, 0, 0)
--- qadam
Birinchi vazifa (`:first-child`) qalin (`bold`), oxirgisi (`:last-child`) `royalblue` rangda bo'lsin.
--- tekshir
.todo li:first-child | font-weight | bold
.todo li:last-child | color | royalblue
--- qadam
Bonus: sichqoncha ustiga kelganda (`:hover`) qator foni `#e0e7ff` bo'lsin. Buni avtomatik tekshirib bo'lmaydi — sichqonchani olib borib o'zingiz ko'ring.
--- yechim
.todo {
  list-style: none;
  padding: 0;
}

.todo li {
  padding: 8px 12px;
  border-radius: 6px;
}

.todo li:nth-child(even) {
  background-color: #f1f5f9;
}

.todo li:first-child {
  font-weight: bold;
}

.todo li:last-child {
  color: royalblue;
}

li:has(input:checked) {
  text-decoration: line-through;
  color: gray;
}

.todo li:hover {
  background-color: #e0e7ff;
}
@end

@test
? `a:hover` qachon ishlaydi?
- havola bosilganda
+ sichqoncha havola ustiga kelganda
- havola ochib ko'rilgandan keyin
- sahifa yuklanganda
> `:hover` — kursor element ustida turgan vaqt. Bosish paytida esa `:active` ishlaydi.

? `li:nth-child(odd)` qaysi elementlarni tanlaydi?
- juft o'rindagi `li` larni
+ 1, 3, 5... o'rindagi `li` larni
- faqat birinchi `li` ni
- oxirgi `li` ni
> `odd` — toq, `even` — juft. `2n+1` ham toq degani.

? Qaysi psevdo-klass klaviatura bilan fokuslanganda ko'rinadigan ramka uchun eng to'g'ri?
- `:hover`
- `:active`
+ `:focus-visible`
- `:visited`
> `:focus-visible` faqat brauzer fokusni ko'rsatish kerak deb hisoblaganda (masalan Tab tugmasida) ishlaydi.

? `.card:has(img)` nimani tanlaydi?
- `.card` ichidagi barcha rasmlarni
+ ichida `<img>` bor `.card` elementlarni
- `img` klassli kartochkalarni
- rasmdan keyin kelgan kartochkani
> `:has()` — "ota-ona selektori": ichida shunday element bor elementni tanlaydi. Uslub kartochkaga qo'llanadi.

? `input:not([type="checkbox"])` nimani tanlaydi?
- faqat katakchalarni
+ katakchadan boshqa barcha `input` larni
- hech narsani, bu xato
- barcha elementlarni
> `:not()` qavs ichidagi shartga mos kelmaganlarni tanlaydi.
@end
