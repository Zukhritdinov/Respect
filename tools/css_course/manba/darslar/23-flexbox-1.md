---
title: Flexbox 1: konteyner
module: Maket (layout)
goal: Flex konteyner yaratish, asosiy va kesishuvchi o'qni tushunish; flex-direction, flex-wrap, justify-content, align-items va gap bilan elementlarni joylashtirish.
mdn: Learn_web_development/Core/CSS_layout/Flexbox, Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox, Web/CSS/justify-content, Web/CSS/align-items, Web/CSS/gap
---
**Flexbox** (Flexible Box Layout) — elementlarni **bir o'q bo'ylab** (qator yoki ustun) joylashtirish, ular orasidagi bo'sh joyni taqsimlash va tekislash uchun yaratilgan maket usuli. Menyular, tugmalar guruhi, kartochkalar qatori, vertikal markazlash — bularning barchasi flex bilan bir necha qatorda hal bo'ladi.

## Flex konteyner

Ota-onaga `display: flex` beriladi — u **flex konteyner** bo'ladi, uning bevosita farzandlari esa **flex elementlar** (flex items):

@demo 130
<div class="row">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
</div>
--- css
.row {
  display: flex;
  background: #e0e7ff;
  padding: 8px;
}

.item {
  background: #6366f1;
  color: white;
  padding: 16px 24px;
  margin: 4px;
  font-weight: bold;
}
@end

`display: flex` ni o'chirib ko'ring — elementlar yana ustma-ust (blok kabi) joylashadi.

## Ikki o'q

Flexbox ni tushunishning kaliti — **ikki o'q**:

- **Asosiy o'q** (main axis) — elementlar shu o'q bo'ylab tiziladi. `flex-direction: row` da — gorizontal (chapdan o'ngga).
- **Kesishuvchi o'q** (cross axis) — asosiy o'qqa perpendikulyar. `row` da — vertikal.

Barcha tekislash xossalari shu o'qlarga bog'liq: `justify-content` — **asosiy** o'q bo'ylab, `align-items` — **kesishuvchi** o'q bo'ylab.

## flex-direction — yo'nalish

| Qiymat | Asosiy o'q |
|---|---|
| `row` (standart) | chapdan o'ngga → |
| `row-reverse` | o'ngdan chapga ← |
| `column` | yuqoridan pastga ↓ |
| `column-reverse` | pastdan yuqoriga ↑ |

`column` bo'lganda o'qlar **almashadi**: endi `justify-content` vertikal, `align-items` gorizontal ishlaydi.

## justify-content — asosiy o'q bo'ylab

Bo'sh joy qanday taqsimlanishini belgilaydi:

@demo 290
<p>flex-start</p>
<div class="row" style="justify-content: flex-start"><i>1</i><i>2</i><i>3</i></div>
<p>center</p>
<div class="row" style="justify-content: center"><i>1</i><i>2</i><i>3</i></div>
<p>space-between</p>
<div class="row" style="justify-content: space-between"><i>1</i><i>2</i><i>3</i></div>
<p>space-around / space-evenly</p>
<div class="row" style="justify-content: space-evenly"><i>1</i><i>2</i><i>3</i></div>
--- css
.row {
  display: flex;
  background: #f1f5f9;
  border: 1px dashed #94a3b8;
  margin-bottom: 4px;
}

.row i {
  font-style: normal;
  background: #0ea5e9;
  color: white;
  padding: 6px 16px;
  margin: 3px;
}

p { margin: 0; font-size: 12px; font-family: monospace; }
@end

| Qiymat | Natija |
|---|---|
| `flex-start` | boshida to'planadi |
| `flex-end` | oxirida |
| `center` | markazda |
| `space-between` | birinchi va oxirgisi chetlarda, qolgan joy orasida teng |
| `space-around` | har element atrofida teng joy (chetlarda yarmi) |
| `space-evenly` | barcha oraliqlar (chetlar ham) teng |

## align-items — kesishuvchi o'q bo'ylab

| Qiymat | Natija |
|---|---|
| `stretch` (standart) | elementlar konteyner balandligiga **cho'ziladi** |
| `flex-start` | yuqoriga |
| `center` | vertikal markazga |
| `flex-end` | pastga |
| `baseline` | matnlarning tayanch chizig'i bo'yicha |

@demo 190
<div class="box">
  <div class="it">Qisqa</div>
  <div class="it tall">Baland<br>element<br>uch qator</div>
  <div class="it">O'rta<br>element</div>
</div>
--- css
.box {
  display: flex;
  align-items: center;   /* stretch, flex-start, flex-end, baseline ni sinang */
  gap: 8px;
  height: 150px;
  background: #fef3c7;
  padding: 8px;
}

.it {
  background: #f59e0b;
  color: white;
  padding: 8px 14px;
  font-weight: bold;
}
@end

## Mukammal markazlash

Yillar davomida CSS dagi eng mashhur savol — "elementni vertikal markazga qanday qo'yaman?". Flex bilan javob uch qator:

@demo 180
<div class="screen">
  <div class="modal">Men to'liq markazdaman</div>
</div>
--- css
.screen {
  display: flex;
  justify-content: center;  /* gorizontal */
  align-items: center;      /* vertikal */
  height: 160px;
  background: #1e293b;
}

.modal {
  background: white;
  padding: 16px 24px;
  border-radius: 10px;
}
@end

## flex-wrap — qatorga ko'chirish

Odatda flex elementlar **bitta qatorga** sig'dirilishga harakat qiladi (kerak bo'lsa siqiladi). `flex-wrap: wrap` — sig'maganlar keyingi qatorga o'tadi:

@demo 200
<div class="tags">
  <span>HTML</span><span>CSS</span><span>JavaScript</span><span>React</span>
  <span>Node.js</span><span>Python</span><span>SQL</span><span>Git</span><span>Figma</span>
</div>
--- css
.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  max-width: 340px;
  border: 1px dashed #94a3b8;
  padding: 8px;
}

.tags span {
  background: #ede9fe;
  color: #5b21b6;
  padding: 4px 12px;
  border-radius: 99px;
  font-size: 14px;
}
@end

`flex-flow: row wrap` — `flex-direction` va `flex-wrap` ning qisqa yozuvi.

### align-content

Bir nechta qator bo'lganda (`wrap`), qatorlarning **o'zini** kesishuvchi o'q bo'ylab taqsimlaydi: `flex-start`, `center`, `space-between`… (bitta qatorda ta'siri yo'q).

## gap — oraliq

`gap` elementlar orasidagi masofani beradi — faqat **orasida**, chetlarda emas. Margin bilan ovora bo'lishdan ancha qulay:

```css
gap: 16px;          /* qatorlar va ustunlar orasi */
gap: 20px 10px;     /* row-gap column-gap */
column-gap: 12px;
```

::: tip Flex qachon ishlatiladi
Flex — **bir o'lchovli** maket uchun: elementlar bitta qator yoki ustun bo'ylab. Ikki o'lchovli (qatorlar **va** ustunlar bir vaqtda tekislangan) jadvalsimon maket uchun Grid (25-dars) qulayroq.
:::

@task Navigatsiya paneli
`.navbar` ni flex konteyner qiling: logotip chapda, menyu o'ngda bo'lishi uchun `justify-content: space-between`, vertikal markazlash uchun `align-items: center`.
--- html
<header class="navbar">
  <div class="logo">Logo</div>
  <nav class="links"><a href="#">Bosh</a> <a href="#">Kurslar</a> <a href="#">Aloqa</a></nav>
</header>
--- css
.navbar {
  background: #0f172a;
  color: white;
  padding: 10px 16px;
  height: 60px;
}

.logo { font-size: 22px; font-weight: bold; }
.links a { color: #cbd5e1; margin-left: 12px; }
--- yechim
.navbar {
  background: #0f172a;
  color: white;
  padding: 10px 16px;
  height: 60px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo { font-size: 22px; font-weight: bold; }
.links a { color: #cbd5e1; margin-left: 12px; }
--- tekshir
.navbar | display | flex
.navbar | justify-content | space-between
.navbar | align-items | center
@end

@task Vertikal tugmalar
`.actions` ichidagi tugmalarni **ustun** bo'ylab joylashtiring (`flex-direction: column`), orasini `10px` qiling (`gap`).
--- html
<div class="actions">
  <button>Saqlash</button>
  <button>Tahrirlash</button>
  <button>O'chirish</button>
</div>
--- css
.actions {
  display: flex;
  width: 200px;
}

.actions button {
  padding: 8px;
}
--- yechim
.actions {
  display: flex;
  width: 200px;
  flex-direction: column;
  gap: 10px;
}

.actions button {
  padding: 8px;
}
--- tekshir
.actions | flex-direction | column
.actions | row-gap | 10px
@end

@task Markazdagi xabar
`.hero` ichidagi `.msg` ni flexbox yordamida gorizontal **va** vertikal markazga qo'ying.
--- html
<div class="hero"><div class="msg">Xush kelibsiz!</div></div>
--- css
.hero {
  height: 150px;
  background: linear-gradient(135deg, #10b981, #3b82f6);
}

.msg {
  color: white;
  font-size: 24px;
  font-weight: bold;
}
--- yechim
.hero {
  height: 150px;
  background: linear-gradient(135deg, #10b981, #3b82f6);
  display: flex;
  justify-content: center;
  align-items: center;
}

.msg {
  color: white;
  font-size: 24px;
  font-weight: bold;
}
--- tekshir
.hero | display | flex
.hero | justify-content | center
.hero | align-items | center
@end

@amaliyot Saytning navigatsiya paneli
Deyarli har bir saytda bor narsa: chapda logo, o'rtada menyu, o'ngda tugma — hammasi bir qatorda va vertikal markazda. Flexbox bilan bu bir necha qatorda yoziladi.
--- html
<nav class="nav">
  <a class="logo" href="#">🚀 Raketa</a>
  <ul class="menu">
    <li><a href="#">Bosh sahifa</a></li>
    <li><a href="#">Kurslar</a></li>
    <li><a href="#">Narxlar</a></li>
  </ul>
  <button class="btn">Kirish</button>
</nav>
--- css
.nav {
  font-family: sans-serif;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: white;
  text-decoration: none;
}

.btn {
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  background: #f59e0b;
  font-weight: bold;
}
--- qadam
Panelni (`.nav`) flex konteyner qiling: `display: flex`, elementlar orasida bo'sh joy teng taqsimlansin (`justify-content: space-between`) va vertikal markazda bo'lsin (`align-items: center`).
--- tekshir
.nav | display | flex
.nav | justify-content | space-between
.nav | align-items | center
--- qadam
Menyu (`.menu`) ham flex bo'lsin, bandlar orasi `24px` (`gap`), belgilari yo'q (`list-style: none`), tashqi va ichki chekinishlari nol (`margin: 0; padding: 0`).
--- tekshir
.menu | display | flex
.menu | column-gap | 24px
.menu | list-style-type | none
.menu | padding-left | =0px
--- qadam
Panelga `padding: 12px 20px` va to'q fon `#0f172a` bering. Menyu havolalari (`.menu a`) `white` rangda, tagi chizilmagan.
--- tekshir
.nav | padding-left | 20px
.nav | background-color | #0f172a
.menu a | color | white
.menu a | text-decoration-line | none
--- yechim
.nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 20px;
  background: #0f172a;
  font-family: sans-serif;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: white;
  text-decoration: none;
}

.menu {
  display: flex;
  gap: 24px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.menu a {
  color: white;
  text-decoration: none;
}

.btn {
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  background: #f59e0b;
  font-weight: bold;
}
@end

@test
? `display: flex` qaysi elementga yoziladi?
+ farzandlarni joylashtirmoqchi bo'lgan ota (konteyner) elementga
- har bir farzandga
- `body` ga
- faqat `<ul>` ga
> Konteyner flex bo'ladi, uning bevosita farzandlari — flex elementlar.

? `justify-content` qaysi o'q bo'yicha tekislaydi?
+ asosiy o'q (standartda gorizontal)
- ko'ndalang o'q (standartda vertikal)
- ikkala o'q
- faqat vertikal
> `align-items` — ko'ndalang o'q bo'yicha.

? `flex-direction: column` dan keyin `justify-content: center` qaysi yo'nalishda markazlaydi?
- gorizontal
+ vertikal
- ikkalasida
- hech qaysi
> Asosiy o'q ustunga aylanadi — endi u vertikal.

? `justify-content: space-between` nima qiladi?
- hammasini markazga to'playdi
+ birinchi va oxirgi elementni chetlarga, qolgan bo'shliqni ular orasiga teng bo'ladi
- elementlar atrofida teng bo'shliq qoldiradi
- elementlarni cho'zadi
> Navigatsiya panellari uchun eng ko'p ishlatiladigan qiymat.

? Flex elementlar orasiga masofa qo'yishning eng zamonaviy usuli?
- har bir elementga `margin-right`
+ konteynerga `gap`
- `padding`
- `space: 20px`
> `gap` oxirgi element yonida ortiqcha bo'shliq qoldirmaydi.
@end
