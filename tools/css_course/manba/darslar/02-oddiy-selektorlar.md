---
title: Oddiy selektorlar: teg, klass, id
module: Selektorlar
goal: Elementlarni teg nomi, klass, id va universal selektor bilan tanlash, selektorlarni guruhlash.
mdn: Learn_web_development/Core/Styling_basics/Basic_selectors, Web/CSS/Type_selectors, Web/CSS/Class_selectors, Web/CSS/ID_selectors, Web/CSS/Universal_selectors, Web/CSS/Selector_list
---
**Selektor** — CSS qoidasi *qaysi* elementlarga qo'llanishini aytadigan qism. Selektorni to'g'ri yozishni bilish — CSS ning yarmi. Bu darsda eng ko'p ishlatiladigan to'rt turini va ularni guruhlashni o'rganamiz.

## Teg (tip) selektori

Teg nomi yoziladi — sahifadagi **shu turdagi barcha** elementlar tanlanadi:

```css
p { color: gray; }        /* barcha <p> lar */
li { margin-bottom: 4px; } /* barcha <li> lar */
```

Teg selektori umumiy ko'rinishni berish uchun yaxshi, lekin bitta aniq elementni tanlab bo'lmaydi — hamma `<p>` bir xil bo'lib qoladi.

## Klass selektori `.nom`

HTML da elementga `class` atributi beriladi, CSS da esa nuqta bilan yoziladi:

```html
<p class="warning">Diqqat!</p>
```

```css
.warning { color: darkred; }
```

Klasslarning kuchi:

- Bitta klassni **istalgancha** elementga berish mumkin — `<p>`, `<div>`, `<span>` ga ham.
- Bitta elementga **bir nechta** klass berish mumkin, ular bo'sh joy bilan ajratiladi: `class="card big"`.
- Klasslar zamonaviy CSS ning asosiy vositasi. Ko'pchilik uslublar klasslar orqali yoziladi.

@demo 190
<p>Oddiy paragraf.</p>
<p class="note">Eslatma klassi bor paragraf.</p>
<p class="note big">Ikki klass: note va big.</p>
<span class="note">Span ham shu klassni olishi mumkin.</span>
--- css
.note {
  background-color: lightyellow;
  border-left: 4px solid orange;
  padding: 6px 10px;
}

.big {
  font-size: 22px;
  font-weight: bold;
}
@end

### Teg + klass birga

Selektorlarni **bo'sh joysiz** yozsak, element *ikkalasiga ham* mos kelishi kerak:

```css
p.note { ... }        /* faqat note klassli <p> lar (span emas) */
.note.big { ... }     /* note HAM, big HAM klassi bor elementlar */
```

## Id selektori `#nom`

`id` atributi sahifada **faqat bitta** elementda bo'lishi kerak. CSS da panjara `#` bilan yoziladi:

```html
<header id="top">...</header>
```

```css
#top { background: navy; }
```

::: warn Id ni uslub uchun kam ishlating
Id juda "kuchli" selektor (7-darsda — spetsifiklik). U bilan yozilgan uslubni keyin klass bilan o'zgartirish qiyin bo'ladi va qayta ishlatib bo'lmaydi. Amalda id lar havola (`href="#top"`), forma (`<label for>`) va JavaScript uchun qoldiriladi, uslub esa klasslar bilan yoziladi.
:::

## Universal selektor `*`

Yulduzcha **barcha** elementlarni tanlaydi:

```css
* { margin: 0; }
```

Ko'pincha "reset" (brauzer standartlarini tozalash) uchun ishlatiladi. Keyinroq mashhur qatorni ko'p uchratasiz: `* { box-sizing: border-box; }` (13-dars).

## Selektorlarni guruhlash (selektorlar ro'yxati)

Bir xil uslub bir nechta selektorga kerak bo'lsa, ularni **vergul** bilan yozamiz:

```css
h1, h2, h3 {
  font-family: Georgia, serif;
  color: #333;
}
```

Bu uchta alohida qoida yozish bilan bir xil, faqat qisqaroq.

::: error Guruhdagi bitta xato butun qoidani o'chiradi
`h1, h2, ..h3 { }` — ro'yxatdagi bitta noto'g'ri selektor (`..h3`) sababli **butun qoida** e'tiborsiz qoldiriladi, `h1` va `h2` ga ham ishlamaydi.
:::

@demo 230
<h1>Asosiy sarlavha</h1>
<h2>Bo'lim sarlavhasi</h2>
<p>Oddiy matn.</p>
<p class="lead" id="intro">Kirish paragrafi — ham klass, ham id bor.</p>
--- css
h1, h2 {
  font-family: Georgia, serif;
  color: teal;
}

* {
  margin-top: 0;
}

.lead {
  font-size: 19px;
}

#intro {
  font-style: italic;
}
@end

## Nomlash bo'yicha maslahatlar

- Klass nomi **nima ekanini** aytsin, qanday ko'rinishini emas: `.error-message` yaxshi, `.red-text` yomon (ertaga rang ko'k bo'lsa-chi?).
- Kichik harflar va chiziqcha: `.main-menu`, `.card-title`.
- Nom raqam bilan boshlanmaydi: `.1col` noto'g'ri.
- Katta-kichik harf farq qiladi: `.Card` va `.card` — boshqa-boshqa klasslar.

::: check O'zingizni tekshiring
1. `.btn.primary` va `.btn .primary` farqi nimada? (Ikkinchisini 6-darsda o'rganamiz.)
2. Bitta elementda nechta klass bo'lishi mumkin? Nechta id-chi?
3. `h1, h2 { }` va `h1 h2 { }` bir xilmi?
:::

@task Klasslar bilan bezash
`price` klassli elementlar rangi `green`, qalinligi (`font-weight`) `bold` bo'lsin. `old` klassli narx esa `gray` rangda bo'lsin.
--- html
<p>Kitob: <span class="price">45 000 so'm</span></p>
<p>Avvalgi narx: <span class="price old">60 000 so'm</span></p>
--- css
--- yechim
.price {
  color: green;
  font-weight: bold;
}

.old {
  color: gray;
}
--- tekshir
.price | color | green
.price | font-weight | bold
.old | color | gray
@end

@task Guruhlash va id
1) `h2` va `h3` sarlavhalarni **bitta qoida** bilan `purple` rangga bo'yang. 2) `logo` id li elementning shrift o'lchamini (`font-size`) `28px` qiling.
--- html
<div id="logo">MySite</div>
<h2>Yangiliklar</h2>
<h3>Bugun</h3>
--- css
--- yechim
h2, h3 {
  color: purple;
}

#logo {
  font-size: 28px;
}
--- tekshir
h2 | color | purple
h3 | color | purple
#logo | font-size | 28px
@end

@task Ikki klassli element
Faqat **ham** `btn`, **ham** `danger` klassi bor tugmaning fon rangini (`background-color`) `tomato` qiling. Oddiy `btn` lar o'zgarmasin.
--- html
<button class="btn">Saqlash</button>
<button class="btn danger">O'chirish</button>
<button class="danger-text">Matn</button>
--- css
.btn {
  background-color: lightgray;
}
--- yechim
.btn {
  background-color: lightgray;
}

.btn.danger {
  background-color: tomato;
}
--- tekshir
.btn.danger | background-color | tomato
.btn | background-color | lightgray
@end

@amaliyot Restoran menyusi
Restoranning bugungi menyusini bezaymiz. Taomlar klasslar bilan belgilangan: `vegan` (o'simlik taomi), `spicy` (achchiq), oshpaz tavsiyasi esa `id="chef"`. HTML ni o'zgartirmang — faqat selektorlar bilan ishlang.
--- html
<h2 class="title">Bugungi menyu</h2>
<ul class="menu">
  <li class="dish">Osh</li>
  <li class="dish vegan">Sabzavotli sho'rva</li>
  <li class="dish spicy">Achchiq lag'mon</li>
  <li class="dish vegan spicy">Achchiq salat</li>
  <li class="dish" id="chef">Somsa — oshpaz tavsiyasi</li>
</ul>
--- css
.dish {
  padding: 4px 0;
}
--- qadam
O'simlik taomlari (`.vegan`) rangi `green`, achchiq taomlar (`.spicy`) rangi `crimson` bo'lsin.
--- tekshir
.vegan | color | green
.spicy | color | crimson
--- qadam
**Ham** vegan, **ham** achchiq taom fon rangi `#fef3c7` bo'lsin. Faqat vegan taomga fon tushmasin. (Maslahat: ikki klassni bo'sh joysiz yozing.)
--- tekshir
.vegan.spicy | background-color | #fef3c7
.vegan | background-color | =rgba(0, 0, 0, 0)
--- qadam
Oshpaz tavsiyasi (`#chef`) qalin (`bold`) va `20px` bo'lsin. Sarlavha va menyu (`.title` va `.menu`) **bitta guruhli qoida** bilan `Georgia, serif` shriftida bo'lsin.
--- tekshir
#chef | font-weight | bold
#chef | font-size | 20px
.title | font-family | Georgia, serif
.menu | font-family | Georgia, serif
--- yechim
.dish {
  padding: 4px 0;
}

.title, .menu {
  font-family: Georgia, serif;
}

.vegan {
  color: green;
}

.spicy {
  color: crimson;
}

.vegan.spicy {
  background-color: #fef3c7;
}

#chef {
  font-weight: bold;
  font-size: 20px;
}
@end

@test
? `.note` selektori nimani tanlaydi?
+ `class="note"` bo'lgan barcha elementlarni
- `id="note"` bo'lgan elementni
- barcha `<note>` teglarini
- faqat birinchi `.note` elementni
> Nuqta — klass selektori. U shu klassli hamma elementni tanlaydi.

? Bitta sahifada bir xil `id` nechta elementda bo'lishi mumkin?
- istalgancha
+ faqat bittasida
- ikkitasida
- faqat `<div>` larda
> `id` noyob bo'lishi kerak. Ko'p elementga bir xil uslub uchun klass ishlatiladi.

? `p.intro` nimani tanlaydi?
- `<p>` ichidagi `.intro` elementlarni
+ `intro` klassli `<p>` elementlarni
- barcha `<p>` va barcha `.intro` larni
- `id="intro"` bo'lgan `<p>` ni
> Bo'sh joysiz yozilgan selektorlar "ikkalasiga ham mos" degani.

? `h1`, `h2` va `h3` ga bir xil uslub berishning to'g'ri usuli qaysi?
- `h1 h2 h3 { }`
+ `h1, h2, h3 { }`
- `h1 + h2 + h3 { }`
- `h1.h2.h3 { }`
> Vergul — selektorlar ro'yxati (guruhlash). Bo'sh joy esa butunlay boshqa ma'noni beradi (avlod).

? `class="btn primary"` atributida nechta klass bor?
- bitta: `btn primary`
+ ikkita: `btn` va `primary`
- bitta: faqat `btn`
- bu xato yozuv
> Bo'sh joy bilan ajratilgan har bir so'z — alohida klass.
@end
