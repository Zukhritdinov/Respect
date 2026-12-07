---
title: Moslashuvchan dizayn va media so'rovlar
module: Moslashuvchan dizayn
goal: Viewport meta tegi, @media so'rovlar, mobile-first yondashuv, foydalanuvchi sozlamalari (qorong'i mavzu, kamroq animatsiya) va moslashuvchan rasmlar bilan ishlash.
mdn: Learn_web_development/Core/CSS_layout/Responsive_Design, Learn_web_development/Core/CSS_layout/Media_queries, Web/CSS/@media, Web/CSS/@media/prefers-color-scheme, Web/CSS/@media/prefers-reduced-motion
---
Saytingizni telefonda (360px), planshetda (768px), noutbukda (1366px) va katta monitorda (1920px+) ochishadi. **Moslashuvchan dizayn** (responsive design) — bitta sahifa barcha ekranlarda qulay ko'rinishi.

Uning uch asosi:

1. **Moslashuvchan to'r** — `%`, `fr`, flex, grid; qat'iy `px` kengliklardan qochish.
2. **Moslashuvchan rasmlar** — `max-width: 100%`.
3. **Media so'rovlar** — ekran o'lchamiga qarab uslubni o'zgartirish.

## Viewport meta tegi — majburiy!

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Bu teg bo'lmasa, telefon brauzeri sahifani 980px kenglikdagi "kompyuter" sahifasi deb hisoblab, uni mayda qilib kichraytiradi — barcha media so'rovlaringiz behuda bo'ladi. Har bir HTML sahifaning `<head>` ida bo'lishi kerak.

## @media sintaksisi

```css
@media (max-width: 600px) {
  /* faqat ekran kengligi 600px va undan KICHIK bo'lganda */
  .sidebar { display: none; }
}

@media (min-width: 768px) {
  /* 768px va undan KATTA ekranlarda */
  .grid { grid-template-columns: repeat(3, 1fr); }
}
```

Zamonaviy oraliq yozuvi (range syntax) yanada tushunarli:

```css
@media (width <= 600px) { ... }
@media (600px < width < 1000px) { ... }
```

Shartlarni birlashtirish: `and` (va), `,` (yoki), `not` (emas):

```css
@media screen and (min-width: 768px) and (orientation: landscape) { ... }
@media print { .no-print { display: none; } }   /* chop etishda */
```

@demo 200
<div class="box">Natija oynasi kengligini o'zgartiring</div>
<p class="info"></p>
--- css
.box {
  padding: 30px;
  color: white;
  font-weight: bold;
  text-align: center;
  border-radius: 12px;
  background: #dc2626;  /* tor ekran */
}

.info::after { content: "Hozir: 500px dan tor — qizil"; }

@media (min-width: 500px) {
  .box { background: #f59e0b; }
  .info::after { content: "500px dan keng — sariq"; }
}

@media (min-width: 700px) {
  .box { background: #16a34a; }
  .info::after { content: "700px dan keng — yashil"; }
}
@end

Bu misolda "ekran" — natija oynasi (iframe). Sahifaning o'zini toraytirsangiz yoki brauzerni telefon rejimiga o'tkazsangiz (DevTools → 📱 belgisi, Ctrl+Shift+M), rang o'zgaradi.

## Mobile-first (avval mobil)

Ikki yondashuv bor:

- **Desktop-first**: katta ekran uchun yozib, `max-width` bilan kichraytirish.
- **Mobile-first**: avval **telefon** uchun oddiy uslub yoziladi, keyin `min-width` bilan kattaroq ekranlar uchun **qo'shiladi**.

Mobile-first afzal: telefon uchun uslub sodda (odatda bitta ustun), katta ekranlar faqat qo'shimchalar oladi; CSS kamroq va toza bo'ladi.

@demo 280
<div class="grid">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div>
</div>
--- css
/* 1) Telefon: bitta ustun */
.grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 8px;
}

/* 2) Planshet: ikki ustun */
@media (min-width: 480px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
}

/* 3) Kompyuter: uch ustun */
@media (min-width: 720px) {
  .grid { grid-template-columns: repeat(3, 1fr); }
}

.grid div {
  background: #6366f1;
  color: white;
  padding: 18px;
  text-align: center;
  border-radius: 8px;
}
@end

## Breakpoint (chegara nuqtalari)

Qaysi kengliklarda o'zgartirish kerak? Mashhur qurilmalar o'lchamini emas, **dizayningiz buzila boshlagan joyni** tanlang: sahifani asta-sekin toraytiring va qayerda yomon ko'rina boshlasa, o'sha yerga breakpoint qo'ying. Taxminiy qiymatlar: `480px`, `768px`, `1024px`, `1280px`.

::: tip Media so'rovsiz moslashuvchanlik
Ko'p narsani media so'rovsiz ham qilish mumkin: `repeat(auto-fit, minmax(200px, 1fr))` (26-dars), `flex-wrap` + `flex-basis` (24-dars), `clamp()` bilan shrift (11-dars), `min(1100px, 100%)` bilan konteyner. Bular "ichki moslashuvchan dizayn" deyiladi va kamroq kod talab qiladi.
:::

## Foydalanuvchi sozlamalari

Media so'rovlar faqat ekran o'lchami uchun emas:

| So'rov | Ma'nosi |
|---|---|
| `(prefers-color-scheme: dark)` | foydalanuvchi tizimida qorong'i mavzu yoqilgan |
| `(prefers-reduced-motion: reduce)` | animatsiyalarni kamaytirishni so'ragan (bosh aylanishi va h.k.) |
| `(hover: hover)` | qurilmada sichqoncha bor (sensorli ekranda hover yo'q) |
| `(pointer: coarse)` | barmoq bilan boshqariladi — tugmalarni kattaroq qilish kerak |
| `(orientation: portrait)` | vertikal holat |

```css
@media (prefers-color-scheme: dark) {
  :root { --bg: #0f172a; --text: #e2e8f0; }
}

@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}
```

## Moslashuvchan rasmlar

```css
img { max-width: 100%; height: auto; }
```

HTML tomonida esa brauzerga turli o'lchamdagi fayllarni taklif qilish mumkin — u ekranga mosini yuklaydi:

```html
<img src="foto-800.jpg"
     srcset="foto-400.jpg 400w, foto-800.jpg 800w, foto-1600.jpg 1600w"
     sizes="(max-width: 600px) 100vw, 50vw"
     alt="Manzara">
```

@task Mobil menyuni yashirish
Ekran `600px` dan **tor** bo'lganda (`max-width: 600px`) `.sidebar` yashirilsin (`display: none`). Natija ekran kengligiga bog'liq bo'lgani uchun bu mashqni o'zingiz tekshirasiz: brauzer oynasini toraytiring (yoki DevTools da telefon rejimini yoqing) va yon panel yo'qolishini kuzating.
--- html
<div class="wrap">
  <aside class="sidebar">Yon panel</aside>
  <main>Asosiy kontent</main>
</div>
--- css
.wrap {
  display: flex;
  gap: 10px;
}

.sidebar {
  width: 150px;
  background: #e2e8f0;
  padding: 10px;
}
--- yechim
.wrap {
  display: flex;
  gap: 10px;
}

.sidebar {
  width: 150px;
  background: #e2e8f0;
  padding: 10px;
}

@media (max-width: 600px) {
  .sidebar {
    display: none;
  }
}
@end

@task Mobile-first ustunlar
`.cols` telefonda bitta ustun (`grid-template-columns: 1fr`) bo'lsin. `min-width: 500px` dan boshlab `1fr 1fr` (ikki ustun) bo'lsin. Brauzer oynasini toraytirib-kengaytirib tekshiring.
--- html
<div class="cols">
  <div>Chap</div>
  <div>O'ng</div>
</div>
--- css
.cols {
  display: grid;
  gap: 10px;
}

.cols div {
  background: #fde68a;
  padding: 20px;
}
--- yechim
.cols {
  display: grid;
  gap: 10px;
  grid-template-columns: 1fr;
}

@media (min-width: 500px) {
  .cols {
    grid-template-columns: 1fr 1fr;
  }
}

.cols div {
  background: #fde68a;
  padding: 20px;
}
@end

@amaliyot Portfolio sahifasi (mobile-first)
O'z ishlaringiz galereyasi: telefonda bitta ustun, planshetda ikkita, kompyuterda uchta. **Mobile-first** yondashuv: avval tor ekran uchun yozamiz, keyin `min-width` bilan kengaytiramiz.
--- html
<h2 class="title">Mening ishlarim</h2>
<div class="grid">
  <div class="project">🎨 Logotip</div>
  <div class="project">📱 Mobil ilova</div>
  <div class="project">🛒 Internet do'kon</div>
  <div class="project">📊 Dashboard</div>
  <div class="project">✈️ Sayohat sayti</div>
  <div class="project">🎵 Musiqa pleyeri</div>
</div>
--- css
body {
  font-family: sans-serif;
  margin: 16px;
}

.project {
  background: #eef2ff;
  height: 90px;
}
--- qadam
Mobil (asosiy) ko'rinish: `.grid` — `display: grid`, oralig'i `16px`. Kartochkalar (`.project`) — `padding: 16px`, `border-radius: 12px`. Media query siz setka bitta ustunli bo'ladi.
--- tekshir
.grid | display | grid
.grid | row-gap | 16px
.project | padding-top | 16px
.project | border-top-left-radius | 12px
--- qadam
Planshet: `@media (min-width: 500px)` ichida `.grid` ga `grid-template-columns: repeat(2, 1fr)`. Natija oynasi kengligi 500px dan oshganda ikki ustun bo'ladi — brauzer oynasini toraytirib-kengaytirib ko'ring. (Bu qadam ekran kengligiga bog'liq, shuning uchun uni o'zingiz tekshirasiz.)
--- qadam
Kompyuter: `@media (min-width: 800px)` ichida uch ustun — `repeat(3, 1fr)`, sarlavha esa `32px`. Tartibga e'tibor bering: kattaroq `min-width` pastda yozilishi kerak.
--- yechim
body {
  font-family: sans-serif;
  margin: 16px;
}

.grid {
  display: grid;
  gap: 16px;
}

.project {
  padding: 16px;
  border-radius: 12px;
  background: #eef2ff;
  height: 90px;
}

@media (min-width: 500px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 800px) {
  .grid {
    grid-template-columns: repeat(3, 1fr);
  }
  .title {
    font-size: 32px;
  }
}
@end

@test
? `@media (min-width: 768px) { ... }` qachon ishlaydi?
- ekran 768px dan tor bo'lganda
+ ekran kengligi 768px yoki undan katta bo'lganda
- faqat aynan 768px da
- faqat telefonda
> `min-width` — "kamida shuncha keng".

? "Mobile-first" yondashuvi nimani anglatadi?
+ avval tor ekran uchun asosiy uslub, keyin `min-width` bilan kengroq ekranlar
- avval kompyuter uchun, keyin `max-width` bilan telefonlar
- faqat telefon uchun sayt yasash
- mobil ilova yozish
> Mobil uslublar oddiyroq, shuning uchun ular asos bo'ladi.

? `<meta name="viewport" content="width=device-width, initial-scale=1">` nima uchun kerak?
- sahifani tezlashtirish uchun
+ telefon sahifani haqiqiy ekran kengligida ko'rsatishi uchun
- rasmlarni siqish uchun
- media query larni o'chirish uchun
> Bu tegsiz telefon sahifani ~980px kenglikda chizib, kichraytirib ko'rsatadi.

? Foydalanuvchi qorong'i mavzuni tanlaganini qanday aniqlaymiz?
- `@media (dark)`
+ `@media (prefers-color-scheme: dark)`
- `@media (theme: dark)`
- `@media (color: black)`
> Tizim sozlamalaridagi mavzuni o'qiydi.

? Ikkita mos media query da bir xil xossa yozilgan bo'lsa, qaysi biri g'olib?
- birinchisi
+ CSS da keyinroq yozilgani
- kengroq ekran uchun yozilgani
- ikkalasi bekor bo'ladi
> Media query spetsifiklikni oshirmaydi — oddiy kaskad tartibi ishlaydi.
@end
