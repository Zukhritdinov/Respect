---
title: Grid 2: hududlar va moslashuvchan to'r
module: Maket (layout)
goal: grid-template-areas bilan maketni "chizish", minmax() va auto-fit/auto-fill bilan media query siz moslashuvchan to'r qurish, subgrid bilan tanishish.
mdn: Web/CSS/CSS_grid_layout/Grid_template_areas, Web/CSS/minmax, Web/CSS/repeat, Web/CSS/grid-auto-flow, Web/CSS/CSS_grid_layout/Subgrid
---
## grid-template-areas — maketni so'z bilan chizish

Chiziq raqamlari o'rniga kataklarga **nom** berish mumkin. Bu grid ning eng chiroyli imkoniyati — maket kodda xuddi rasmdagidek ko'rinadi:

```css
.page {
  display: grid;
  grid-template-columns: 200px 1fr;
  grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";
}

.header  { grid-area: header; }
.sidebar { grid-area: sidebar; }
.main    { grid-area: main; }
.footer  { grid-area: footer; }
```

Har bir qo'shtirnoq — bitta qator, ichidagi har bir so'z — bitta ustun. Bir nom bir nechta katakda takrorlansa, element ularni birlashtirib egallaydi. Bo'sh katak — nuqta `.` bilan.

@demo 260
<div class="page">
  <header class="header">header</header>
  <aside class="sidebar">sidebar</aside>
  <main class="main">main</main>
  <footer class="footer">footer</footer>
</div>
--- css
.page {
  display: grid;
  grid-template-columns: 140px 1fr;
  grid-template-rows: auto 1fr auto;
  grid-template-areas:
    "header  header"
    "sidebar main"
    "footer  footer";
  gap: 8px;
  height: 230px;
}

.page > * {
  padding: 10px;
  color: white;
  font-weight: bold;
  border-radius: 6px;
}

.header  { grid-area: header;  background: #1e293b; }
.sidebar { grid-area: sidebar; background: #64748b; }
.main    { grid-area: main;    background: #0ea5e9; }
.footer  { grid-area: footer;  background: #334155; }
@end

Sinab ko'ring: hududlardagi `"sidebar main"` ni `"main sidebar"` ga almashtiring — yon panel o'ngga o'tadi, HTML ga tegmasdan!

::: warn Hududlar to'rtburchak bo'lishi kerak
Bitta nomdagi kataklar to'rtburchak hosil qilishi shart. "L" shakli (`"a a" "a b"`) noto'g'ri — butun `grid-template-areas` e'tiborsiz qoladi.
:::

## minmax() — oraliqli o'lcham

`minmax(MIN, MAX)` — ustun yoki qator o'lchami shu oraliqda bo'ladi:

```css
grid-template-columns: minmax(200px, 300px) 1fr;
grid-auto-rows: minmax(100px, auto);   /* kamida 100px, mazmunga qarab o'sadi */
```

## auto-fit va auto-fill — media query siz moslashuvchanlik

Grid dagi eng mashhur qator:

```css
grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
```

O'qilishi: "har biri **kamida 200px**, qolgan joyni **teng** bo'lishib oladigan, **sig'ganicha** ustun yarat". Ekran kengaysa — ustunlar ko'payadi, torayganda — kamayadi. Bitta qator CSS bilan to'liq moslashuvchan galereya!

@demo 280
<div class="cards">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div><div>7</div>
</div>
--- css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 10px;
}

.cards div {
  background: linear-gradient(135deg, #f472b6, #8b5cf6);
  color: white;
  font-size: 22px;
  font-weight: bold;
  padding: 24px;
  text-align: center;
  border-radius: 10px;
}
@end

Natija oynasi kengligini o'zgartirib ko'ring.

### auto-fit va auto-fill farqi

Ikkalasi bir xil ishlaydi, faqat elementlar **kam** bo'lib, ortiqcha joy qolganda farq qiladi:

- `auto-fill` — bo'sh ustunlarni **saqlab qoladi** (elementlar `minmax` dagi minimal kenglikda qoladi).
- `auto-fit` — bo'sh ustunlarni **yig'ib**, mavjud elementlarni cho'zadi.

@demo 170
<p>auto-fill</p>
<div class="g fill"><div>A</div><div>B</div></div>
<p>auto-fit</p>
<div class="g fit"><div>A</div><div>B</div></div>
--- css
.g {
  display: grid;
  gap: 6px;
  margin-bottom: 6px;
  background: #f1f5f9;
}

.fill { grid-template-columns: repeat(auto-fill, minmax(90px, 1fr)); }
.fit  { grid-template-columns: repeat(auto-fit, minmax(90px, 1fr)); }

.g div { background: #10b981; color: white; padding: 10px; text-align: center; }
p { margin: 0; font: 12px monospace; }
@end

## grid-auto-flow: dense — bo'shliqlarni to'ldirish

Turli o'lchamli elementlarda to'rda "teshiklar" qolishi mumkin. `grid-auto-flow: dense` keyingi kichik elementlarni bo'sh joylarga **siljitib** to'ldiradi (tartibni o'zgartirish evaziga):

@demo 230
<div class="mosaic">
  <div class="big">1</div><div>2</div><div class="wide">3</div><div>4</div>
  <div>5</div><div class="wide">6</div><div>7</div><div>8</div>
</div>
--- css
.mosaic {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: 50px;
  grid-auto-flow: dense;   /* o'chirib ko'ring */
  gap: 6px;
}

.mosaic div { background: #f59e0b; color: white; font-weight: bold; padding: 6px; border-radius: 6px; }
.big  { grid-column: span 2; grid-row: span 2; background: #dc2626 !important; }
.wide { grid-column: span 3; background: #2563eb !important; }
@end

## subgrid

Ichki element ham grid bo'lsa, odatda u **o'z** to'rini quradi. `grid-template-rows: subgrid` (yoki `columns`) esa ota-onaning chiziqlaridan foydalanadi. Klassik misol — kartochkalar qatorida sarlavha, matn va tugmalar **bir chiziqda** tursin (matn uzunligi har xil bo'lsa ham):

@demo 230
<div class="row">
  <article class="card"><h4>Qisqa</h4><p>Matn.</p><button>Ochish</button></article>
  <article class="card"><h4>Ancha uzunroq sarlavha</h4><p>Bu kartochkada matn ko'proq, lekin tugmalar baribir bir chiziqda.</p><button>Ochish</button></article>
  <article class="card"><h4>O'rta</h4><p>Ikki qatorli matn shu yerda.</p><button>Ochish</button></article>
</div>
--- css
.row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}

.card {
  display: grid;
  grid-row: span 3;
  grid-template-rows: subgrid;   /* ota-onaning 3 qatoridan foydalan */
  gap: 6px;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  padding: 10px;
}

.card h4, .card p { margin: 0; }
.card p { font-size: 14px; color: #475569; }
@end

::: tip Flex yoki Grid?
- **Flex** — mazmundan tashqariga: elementlar o'z o'lchamiga qarab joylashadi (menyu, tugmalar, teglar).
- **Grid** — maketdan ichkariga: avval to'r chiziladi, elementlar unga joylanadi (sahifa maketi, galereya, kartochkalar to'ri).

Ko'pincha ikkalasi birga ishlatiladi: sahifa — grid, uning ichidagi sarlavha paneli — flex.
:::

@task Sahifa hududlari
`.layout` ga `grid-template-areas` yozing: 1-qator `"top top"`, 2-qator `"nav content"`. Elementlarga mos `grid-area` bering: `.top` → `top`, `.nav` → `nav`, `.content` → `content`.
--- html
<div class="layout">
  <div class="top">Top</div>
  <div class="nav">Nav</div>
  <div class="content">Content</div>
</div>
--- css
.layout {
  display: grid;
  grid-template-columns: 120px 1fr;
  gap: 8px;
}

.layout > div {
  padding: 14px;
  background: #334155;
  color: white;
}
--- yechim
.layout {
  display: grid;
  grid-template-columns: 120px 1fr;
  gap: 8px;
  grid-template-areas:
    "top top"
    "nav content";
}

.layout > div {
  padding: 14px;
  background: #334155;
  color: white;
}

.top { grid-area: top; }
.nav { grid-area: nav; }
.content { grid-area: content; }
--- tekshir
.layout | grid-template-areas | "top top" "nav content"
.top | grid-area | top
.content | grid-area | content
@end

@task Moslashuvchan galereya
`.gallery` ni grid qiling: `repeat(auto-fit, minmax(150px, 1fr))` ustunlar va `10px` oraliq.
--- html
<div class="gallery">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div>
</div>
--- css
.gallery div {
  background: #0ea5e9;
  color: white;
  padding: 30px 10px;
  text-align: center;
}
--- yechim
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 10px;
}

.gallery div {
  background: #0ea5e9;
  color: white;
  padding: 30px 10px;
  text-align: center;
}
--- tekshir
.gallery | display | grid
.gallery | grid-template-columns | repeat(auto-fit, minmax(150px, 1fr))
.gallery | row-gap | 10px
@end

@amaliyot Bento dashboard
Zamonaviy "bento" uslubidagi boshqaruv paneli: turli o'lchamdagi kartochkalar setkada mozaika kabi joylashadi. Joylashuvni `grid-template-areas` bilan "rasm chizgandek" yozamiz.
--- html
<div class="bento">
  <div class="hero">📈 Daromad<br><b>12.4 mln</b></div>
  <div class="side">👥 Foydalanuvchilar</div>
  <div class="a">⭐ 4.9</div>
  <div class="b">🛒 312</div>
  <div class="wide">📅 Yaqin tadbirlar</div>
</div>
--- css
.bento > div {
  padding: 14px;
  border-radius: 14px;
  background: #eef2ff;
  font-family: sans-serif;
}

.hero {
  background: #4f46e5 !important;
  color: white;
  font-size: 20px;
}
--- qadam
`.bento` ni setka qiling: `display: grid`, uchta teng ustun (`repeat(3, 1fr)`), qatorlar balandligi `90px` (`grid-auto-rows`), oralig'i `10px`.
--- tekshir
.bento | display | grid
.bento | grid-template-columns | repeat(3, 1fr)
.bento | grid-auto-rows | 90px
.bento | column-gap | 10px
--- qadam
Maketni hududlar bilan chizing:
```css
grid-template-areas:
  "hero hero side"
  "hero hero side"
  "a    b    side"
  "wide wide wide";
```
--- tekshir
.bento | grid-template-areas | "hero hero side" "hero hero side" "a b side" "wide wide wide"
--- qadam
Har bir kartochkani o'z hududiga joylang: `.hero { grid-area: hero; }`, xuddi shunday `side`, `a`, `b`, `wide`.
--- tekshir
.hero | grid-row-start | hero
.side | grid-row-start | side
.a | grid-row-start | a
.b | grid-row-start | b
.wide | grid-row-start | wide
--- yechim
.bento {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-auto-rows: 90px;
  gap: 10px;
  grid-template-areas:
    "hero hero side"
    "hero hero side"
    "a    b    side"
    "wide wide wide";
}

.bento > div {
  padding: 14px;
  border-radius: 14px;
  background: #eef2ff;
  font-family: sans-serif;
}

.hero {
  grid-area: hero;
  background: #4f46e5 !important;
  color: white;
  font-size: 20px;
}

.side { grid-area: side; }
.a { grid-area: a; }
.b { grid-area: b; }
.wide { grid-area: wide; }
@end

@test
? `grid-template-areas` da nuqta (`.`) nimani bildiradi?
- xato belgi
+ bo'sh katak (hech qaysi hududga tegishli emas)
- birinchi hudud
- hamma hudud
> Masalan `"logo . menu"` — o'rtadagi katak bo'sh qoladi.

? Hudud nomi elementga qanday biriktiriladi?
- `grid-name: hero`
+ `grid-area: hero`
- `area: hero`
- `grid-template: hero`
> Nom qo'shtirnoqsiz yoziladi.

? `grid-template-areas` dagi hudud qanday shaklda bo'lishi shart?
- istalgan shaklda (masalan "L" harfi)
+ to'g'ri to'rtburchak
- faqat kvadrat
- faqat bitta qator
> "L" shaklidagi hudud yozilsa, butun deklaratsiya bekor bo'ladi.

? `repeat(auto-fill, minmax(200px, 1fr))` nima qiladi?
+ kamida 200px li ustunlardan sig'ganicha yaratadi va qolgan joyni teng bo'ladi
- har doim 200px li uchta ustun
- bitta 200px li ustun
- ustunlarni yashiradi
> Media query larsiz moslashuvchan setka — eng mashhur grid "retsepti".

? `place-items: center` nimaning qisqartmasi?
- `justify-content` va `align-content`
+ `align-items` va `justify-items`
- `margin: auto`
- `text-align` va `vertical-align`
> Setka kataklari ichida elementlarni ikkala o'qda markazlaydi.
@end
