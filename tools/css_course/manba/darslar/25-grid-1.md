---
title: Grid 1: asoslar
module: Maket (layout)
goal: Grid konteyner yaratish, grid-template-columns/rows, fr birligi, repeat() va gap bilan to'r qurish; elementlarni chiziq raqamlari bo'yicha joylashtirish.
mdn: Learn_web_development/Core/CSS_layout/Grids, Web/CSS/CSS_grid_layout/Basic_concepts_of_grid_layout, Web/CSS/grid-template-columns, Web/CSS/flex_value, Web/CSS/grid-column
---
**CSS Grid** — ikki o'lchovli maket tizimi: elementlarni bir vaqtda **qatorlar va ustunlar** bo'ylab joylashtiradi. Flex bitta o'q bo'ylab "oqim" bo'lsa, grid — oldindan chizilgan **to'r** (jadval), elementlar uning kataklariga qo'yiladi.

## Grid konteyner va ustunlar

```css
.grid {
  display: grid;
  grid-template-columns: 200px 200px 200px;  /* 3 ta ustun */
}
```

Farzandlar avtomatik ravishda kataklarga chapdan o'ngga, keyin keyingi qatorga joylashadi:

@demo 200
<div class="grid">
  <div>1</div><div>2</div><div>3</div>
  <div>4</div><div>5</div><div>6</div>
  <div>7</div>
</div>
--- css
.grid {
  display: grid;
  grid-template-columns: 100px 160px 100px;
  gap: 8px;
}

.grid div {
  background: #14b8a6;
  color: white;
  padding: 14px;
  font-weight: bold;
  border-radius: 6px;
}
@end

## fr birligi

`fr` (fraction — ulush) — **bo'sh joyning** ulushi. Grid uchun maxsus birlik:

```css
grid-template-columns: 1fr 1fr 1fr;    /* 3 ta teng ustun */
grid-template-columns: 2fr 1fr;        /* birinchisi ikki baravar keng */
grid-template-columns: 250px 1fr;      /* qat'iy yon panel + qolgan joy */
```

@demo 170
<div class="g a"><div>1fr</div><div>1fr</div><div>1fr</div></div>
<div class="g b"><div>2fr</div><div>1fr</div></div>
<div class="g c"><div>120px</div><div>1fr</div><div>120px</div></div>
--- css
.g {
  display: grid;
  gap: 6px;
  margin-bottom: 8px;
}

.a { grid-template-columns: 1fr 1fr 1fr; }
.b { grid-template-columns: 2fr 1fr; }
.c { grid-template-columns: 120px 1fr 120px; }

.g div {
  background: #8b5cf6;
  color: white;
  padding: 10px;
  text-align: center;
  border-radius: 6px;
}
@end

## repeat()

Takrorlanuvchi ustunlarni qisqa yozish uchun:

```css
grid-template-columns: repeat(4, 1fr);          /* 1fr 1fr 1fr 1fr */
grid-template-columns: repeat(2, 100px 1fr);    /* 100px 1fr 100px 1fr */
```

## Qatorlar: grid-template-rows

```css
grid-template-rows: 80px auto 60px;   /* sarlavha, kontent, futer */
grid-auto-rows: 120px;                /* avtomatik yaratilgan qatorlar balandligi */
grid-auto-rows: minmax(100px, auto);  /* kamida 100px, mazmun ko'p bo'lsa o'sadi */
```

**Aniq to'r** (explicit grid) — siz `grid-template-*` bilan belgilagan qatorlar/ustunlar. Elementlar ko'p bo'lsa, grid avtomatik yangi qatorlar yaratadi — bu **yashirin to'r** (implicit grid), uning o'lchamini `grid-auto-rows` beradi.

## gap

Flex dagidek: `gap`, `row-gap`, `column-gap`. Kataklar orasidagi masofa — chetlarda emas.

## Chiziqlar bo'yicha joylashtirish

Grid ning har bir ustuni va qatori **raqamlangan chiziqlar** bilan chegaralangan. 3 ustunli to'rda vertikal chiziqlar: 1, 2, 3, 4. Elementni bir nechta katakka yoyish uchun qaysi chiziqdan qaysi chiziqqacha turishini aytamiz:

```css
.item {
  grid-column: 1 / 3;   /* 1-chiziqdan 3-chiziqqacha = 2 ustun */
  grid-row: 1 / 2;
}
.wide  { grid-column: span 2; }   /* 2 ta ustunni egalla */
.full  { grid-column: 1 / -1; }   /* birinchidan oxirgi chiziqqacha — butun qator */
```

`-1` — oxirgi chiziq. Bu butun kenglikdagi element (sarlavha, banner) uchun juda qulay.

@demo 260
<div class="grid">
  <div class="item hero">grid-column: 1 / -1</div>
  <div class="item tall">grid-row: span 2</div>
  <div class="item">3</div>
  <div class="item">4</div>
  <div class="item wide">grid-column: span 2</div>
</div>
--- css
.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-auto-rows: 60px;
  gap: 8px;
}

.item {
  background: #f97316;
  color: white;
  padding: 8px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: bold;
}

.hero { grid-column: 1 / -1; background: #1e293b; }
.tall { grid-row: span 2; background: #0ea5e9; }
.wide { grid-column: span 2; background: #16a34a; }
@end

::: tip DevTools da grid ni ko'ring
Chrome/Firefox DevTools da grid konteyner yonida **grid** belgisi chiqadi. Uni bossangiz, sahifada to'r chiziqlari raqamlari bilan chiziladi — chiziq raqamlarini o'rganishning eng oson yo'li.
:::

## Kataklar ichida tekislash

| Xossa | Kimga | Vazifasi |
|---|---|---|
| `justify-items` | konteynerga | barcha elementlarni katak ichida **gorizontal** |
| `align-items` | konteynerga | barcha elementlarni katak ichida **vertikal** |
| `place-items` | konteynerga | ikkalasi birga: `place-items: center` |
| `justify-self`, `align-self` | elementga | bitta elementni |
| `justify-content`, `align-content` | konteynerga | butun to'rni konteyner ichida (to'r kichikroq bo'lsa) |

Grid bilan markazlash — **ikki qator**:

```css
.center {
  display: grid;
  place-items: center;
}
```

@task Uch teng ustun
`.gallery` ni grid qiling: `repeat()` bilan 3 ta teng (`1fr`) ustun va `12px` oraliq.
--- html
<div class="gallery">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div>
</div>
--- css
.gallery div {
  background: #6366f1;
  color: white;
  padding: 20px;
  text-align: center;
}
--- yechim
.gallery {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.gallery div {
  background: #6366f1;
  color: white;
  padding: 20px;
  text-align: center;
}
--- tekshir
.gallery | display | grid
.gallery | column-gap | 12px
.gallery | grid-template-columns | repeat(3, 1fr)
@end

@task Yon panel va kontent
`.page` ni grid qiling: birinchi ustun aniq `200px`, ikkinchisi qolgan joy (`1fr`). `.header` esa butun qatorni egallasin (`grid-column: 1 / -1`).
--- html
<div class="page">
  <header class="header">Sarlavha</header>
  <aside class="side">Menyu</aside>
  <main class="main">Kontent</main>
</div>
--- css
.page {
  gap: 10px;
}

.page > * {
  padding: 16px;
  color: white;
}

.header { background: #0f172a; }
.side { background: #475569; }
.main { background: #0ea5e9; min-height: 100px; }
--- yechim
.page {
  gap: 10px;
  display: grid;
  grid-template-columns: 200px 1fr;
}

.page > * {
  padding: 16px;
  color: white;
}

.header { background: #0f172a; grid-column: 1 / -1; }
.side { background: #475569; }
.main { background: #0ea5e9; min-height: 100px; }
--- tekshir
.page | display | grid
.page | grid-template-columns | ~200px 
.header | grid-column-start | 1
.header | grid-column-end | -1
@end

@amaliyot Kalkulyator klaviaturasi
Haqiqiy kalkulyator klaviaturasi: 4 ustunli setka, `0` tugmasi ikki ustun kengligida, `+` va `=` tugmalari esa ikki qator balandligida.
--- html
<div class="calc">
  <div class="screen">1 234</div>
  <div class="keys">
    <button>C</button><button>÷</button><button>×</button><button>−</button>
    <button>7</button><button>8</button><button>9</button><button class="plus op">+</button>
    <button>4</button><button>5</button><button>6</button>
    <button>1</button><button>2</button><button>3</button><button class="eq op">=</button>
    <button class="zero">0</button><button>.</button>
  </div>
</div>
--- css
.calc {
  width: 260px;
  padding: 12px;
  background: #1f2937;
  border-radius: 16px;
  font-family: sans-serif;
}

.screen {
  padding: 12px;
  margin-bottom: 12px;
  text-align: right;
  font-size: 32px;
  color: white;
}

.keys button {
  border: none;
  border-radius: 10px;
  font-size: 20px;
  background: #374151;
  color: white;
}

.keys .op {
  background: #f59e0b;
}
--- qadam
Tugmalar konteynerini (`.keys`) setka qiling: `display: grid`, `grid-template-columns: repeat(4, 1fr)`, oralig'i `8px` (`gap`).
--- tekshir
.keys | display | grid
.keys | grid-template-columns | repeat(4, 1fr)
.keys | column-gap | 8px
--- qadam
Qator balandligi bir xil bo'lsin: `grid-auto-rows: 52px`.
--- tekshir
.keys | grid-auto-rows | 52px
--- qadam
`0` tugmasi (`.zero`) ikki ustunni egallasin: `grid-column: span 2`. `+` va `=` tugmalari (`.plus`, `.eq`) ikki qatorni: `grid-row: span 2`.
--- tekshir
.zero | grid-column-start | span 2
.plus | grid-row-start | span 2
.eq | grid-row-start | span 2
--- yechim
.calc {
  width: 260px;
  padding: 12px;
  background: #1f2937;
  border-radius: 16px;
  font-family: sans-serif;
}

.screen {
  padding: 12px;
  margin-bottom: 12px;
  text-align: right;
  font-size: 32px;
  color: white;
}

.keys {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: 52px;
  gap: 8px;
}

.keys button {
  border: none;
  border-radius: 10px;
  font-size: 20px;
  background: #374151;
  color: white;
}

.keys .op {
  background: #f59e0b;
}

.zero {
  grid-column: span 2;
}

.plus,
.eq {
  grid-row: span 2;
}
@end

@test
? `grid-template-columns: 1fr 2fr` qanday ustunlar yaratadi?
- 1px va 2px
+ ikkita ustun, ikkinchisi birinchisidan ikki baravar keng
- uchta teng ustun
- bitta ustun
> `fr` — bo'sh joyning ulushi (fraction).

? `repeat(3, 100px)` nimaga teng?
+ `100px 100px 100px`
- `300px`
- `100px 3`
- `3fr`
> `repeat(soni, o'lcham)` — takrorlanadigan ustunlar uchun qisqartma.

? Elementni ikki ustun kengligida qilish uchun?
- `grid-width: 2`
+ `grid-column: span 2`
- `column-span: 2`
- `width: 2fr`
> Yoki aniq chiziqlar bilan: `grid-column: 1 / 3`.

? `grid-column: 1 / -1` nima qiladi?
- elementni yashiradi
+ elementni birinchi chiziqdan oxirgi chiziqqacha — butun kenglikka cho'zadi
- elementni oxirgi ustunga qo'yadi
- xato yozuv
> `-1` — oxirgi chiziq.

? `grid-auto-rows` nima uchun?
- ustunlar sonini belgilaydi
+ avtomatik yaratilgan qatorlar balandligini belgilaydi
- elementlarni avtomatik joylashtiradi
- qatorlar orasini belgilaydi
> Shablon bilan aniq belgilanmagan qatorlar shu o'lchamni oladi.
@end
