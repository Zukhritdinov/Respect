---
title: Yakuniy loyiha: landing sahifa
module: Yakun
goal: Kurs davomida o'rganilganlarning barchasini birlashtirib, moslashuvchan landing sahifa yasash va keyingi qadamlarni belgilash.
mdn: Learn_web_development/Core/CSS_layout, Learn_web_development/Core/Styling_basics/Organizing, Learn_web_development/Core/Styling_basics/Debugging_CSS
---
Tabriklaymiz — siz CSS ning barcha asosiy mavzularidan o'tdingiz! Endi ularni bitta haqiqiy sahifada birlashtiramiz: "Onlayn kurs" uchun landing sahifa. Har bir qadamda qaysi darsdagi bilim ishlatilganini ko'rsatamiz.

## Loyiha tuzilishi

Uyda alohida papka oching:

```text
landing/
├── index.html
└── style.css
```

## 1-qadam: asos — o'zgaruvchilar va reset

Avval ranglar, oraliqlar va shriftlarni o'zgaruvchilarga chiqaramiz (12-dars), `box-sizing` ni to'g'rilaymiz (13-dars) va rasmlarni moslashuvchan qilamiz (17-dars):

```css
@layer reset, base, layout, components;

@layer reset {
  *, *::before, *::after { box-sizing: border-box; }
  body, h1, h2, h3, p { margin: 0; }
  img { max-width: 100%; display: block; }
  button, input { font: inherit; }
}

@layer base {
  :root {
    --brand: #4f46e5;
    --brand-dark: #3730a3;
    --text: #1e293b;
    --muted: #64748b;
    --bg-soft: #f1f5f9;
    --radius: 14px;
    --shadow: 0 10px 30px rgb(15 23 42 / .1);
  }

  body {
    font-family: system-ui, sans-serif;
    color: var(--text);
    line-height: 1.6;
  }
}
```

## 2-qadam: konteyner va bo'limlar

```css
@layer layout {
  .container {
    width: min(1100px, 100% - 2rem);   /* 11-dars */
    margin-inline: auto;
  }

  section { padding-block: clamp(3rem, 8vw, 6rem); }
}
```

## 3-qadam: tayyor sahifa

Quyida butun sahifa — jonli. Har bir qismni o'zgartirib, tajriba qiling. Natija oynasi kengligini o'zgartirsangiz, maket moslashadi (27-dars).

@demo 720
<header class="nav">
  <div class="container nav-in">
    <a class="logo" href="#">CSS<span>.uz</span></a>
    <nav class="links">
      <a href="#kurs">Kurs</a>
      <a href="#narx">Narx</a>
      <a class="btn btn-sm" href="#">Kirish</a>
    </nav>
  </div>
</header>

<section class="hero">
  <div class="container hero-in">
    <p class="eyebrow">Yangi oqim · 2027</p>
    <h1>CSS ni <span class="grad">noldan</span> professional darajagacha</h1>
    <p class="lead">34 ta dars, jonli misollar va avtomatik tekshiriladigan mashqlar.</p>
    <div class="actions">
      <a class="btn" href="#">Bepul boshlash</a>
      <a class="btn btn-ghost" href="#">Dasturni ko'rish</a>
    </div>
  </div>
</section>

<section id="kurs" class="features">
  <div class="container">
    <h2 class="title">Nimani o'rganasiz</h2>
    <div class="grid">
      <article class="card"><div class="icon">🎯</div><h3>Selektorlar</h3><p>Har qanday elementni aniq tanlash.</p></article>
      <article class="card"><div class="icon">📦</div><h3>Quti modeli</h3><p>Padding, border, margin sirlari.</p></article>
      <article class="card"><div class="icon">🧩</div><h3>Flex va Grid</h3><p>Har qanday maketni qurish.</p></article>
      <article class="card"><div class="icon">📱</div><h3>Moslashuvchan</h3><p>Telefondan monitorgacha.</p></article>
      <article class="card"><div class="icon">✨</div><h3>Animatsiya</h3><p>Jonli va silliq interfeys.</p></article>
      <article class="card"><div class="icon">🚀</div><h3>Zamonaviy CSS</h3><p>Nesting, @layer, :has().</p></article>
    </div>
  </div>
</section>

<section id="narx" class="pricing">
  <div class="container">
    <h2 class="title">Tariflar</h2>
    <div class="plans">
      <div class="plan"><h3>Boshlang'ich</h3><p class="price">0 <small>so'm</small></p><ul><li>10 ta dars</li><li>Jonli misollar</li></ul><a class="btn btn-ghost" href="#">Tanlash</a></div>
      <div class="plan popular"><span class="badge">Mashhur</span><h3>To'liq</h3><p class="price">149 000 <small>so'm</small></p><ul><li>Barcha 34 dars</li><li>Mashqlar va tekshiruv</li><li>Sertifikat</li></ul><a class="btn" href="#">Tanlash</a></div>
      <div class="plan"><h3>Jamoa</h3><p class="price">499 000 <small>so'm</small></p><ul><li>5 kishigacha</li><li>Mentor yordami</li></ul><a class="btn btn-ghost" href="#">Tanlash</a></div>
    </div>
  </div>
</section>

<footer class="footer"><div class="container">© 2027 CSS.uz — MDN asosidagi kurs</div></footer>
--- css
/* ===== 1. Asos (12, 13, 17-darslar) ===== */
*, *::before, *::after { box-sizing: border-box; }
body, h1, h2, h3, p, ul { margin: 0; }

:root {
  --brand: #4f46e5;
  --brand-dark: #3730a3;
  --text: #1e293b;
  --muted: #64748b;
  --soft: #f1f5f9;
  --radius: 14px;
  --shadow: 0 10px 30px rgb(15 23 42 / .1);
}

body {
  margin: 0;
  font-family: system-ui, sans-serif;
  color: var(--text);
  line-height: 1.6;
}

.container {
  width: min(1000px, 100% - 2rem);
  margin-inline: auto;
}

section { padding-block: clamp(2.5rem, 7vw, 5rem); }

/* ===== 2. Tugmalar (20, 30-darslar) ===== */
.btn {
  display: inline-block;
  padding: .7em 1.4em;
  border-radius: 10px;
  border: 2px solid var(--brand);
  background: var(--brand);
  color: white;
  font-weight: 600;
  text-decoration: none;
  transition: transform .2s, background-color .2s;

  &:hover { background: var(--brand-dark); transform: translateY(-2px); }
}

.btn-ghost {
  background: transparent;
  color: var(--brand);

  &:hover { background: color-mix(in srgb, var(--brand) 10%, white); }
}

.btn-sm { padding: .4em 1em; }

/* ===== 3. Navigatsiya: sticky + flex (21, 23-darslar) ===== */
.nav {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgb(255 255 255 / .85);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid #e2e8f0;
}

.nav-in {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-block: 12px;
}

.logo {
  font-size: 1.4rem;
  font-weight: 800;
  color: var(--text);
  text-decoration: none;

  span { color: var(--brand); }
}

.links {
  display: flex;
  align-items: center;
  gap: 18px;

  a:not(.btn) { color: var(--muted); text-decoration: none; }
  a:not(.btn):hover { color: var(--text); }
}

/* ===== 4. Hero: gradient, clamp, animatsiya (11, 15, 31-darslar) ===== */
.hero {
  text-align: center;
  background:
    radial-gradient(circle at 20% 20%, #e0e7ff, transparent 40%),
    radial-gradient(circle at 80% 30%, #fce7f3, transparent 40%);
}

.hero-in > * {
  animation: fade-up .6s ease-out both;
}
.hero-in > :nth-child(2) { animation-delay: .1s; }
.hero-in > :nth-child(3) { animation-delay: .2s; }
.hero-in > :nth-child(4) { animation-delay: .3s; }

@keyframes fade-up {
  from { opacity: 0; transform: translateY(16px); }
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: .12em;
  font-size: .8rem;
  font-weight: 700;
  color: var(--brand);
}

.hero h1 {
  font-size: clamp(2rem, 6vw, 3.5rem);
  line-height: 1.15;
  margin-block: .4em;
  text-wrap: balance;
}

.grad {
  background: linear-gradient(90deg, #4f46e5, #db2777);
  background-clip: text;
  color: transparent;
}

.lead {
  font-size: 1.15rem;
  color: var(--muted);
  max-width: 45ch;
  margin-inline: auto;
}

.actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
  margin-top: 1.6rem;
}

/* ===== 5. Kartochkalar: auto-fit grid (26, 16-darslar) ===== */
.title {
  text-align: center;
  font-size: clamp(1.6rem, 4vw, 2.2rem);
  margin-bottom: 1.5em;
}

.features { background: var(--soft); }

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 18px;
}

.card {
  background: white;
  padding: 22px;
  border-radius: var(--radius);
  box-shadow: 0 1px 3px rgb(0 0 0 / .06);
  transition: transform .25s, box-shadow .25s;

  &:hover { transform: translateY(-4px); box-shadow: var(--shadow); }

  h3 { margin-block: 10px 4px; }
  p  { color: var(--muted); font-size: .95rem; }
}

.icon {
  display: grid;
  place-items: center;
  width: 46px;
  height: 46px;
  font-size: 24px;
  border-radius: 12px;
  background: #eef2ff;
}

/* ===== 6. Tariflar: flex-wrap, position, :has (4, 21, 24-darslar) ===== */
.plans {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  align-items: stretch;
}

.plan {
  flex: 1 1 240px;
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 26px;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);

  ul { padding-left: 1.2em; color: var(--muted); flex: 1; }
  li::marker { color: var(--brand); }
  .btn { text-align: center; }
}

.plan.popular {
  border: 2px solid var(--brand);
  box-shadow: var(--shadow);
}

.price {
  font-size: 2rem;
  font-weight: 800;

  small { font-size: .9rem; color: var(--muted); font-weight: 400; }
}

.badge {
  position: absolute;
  top: -12px;
  right: 20px;
  background: var(--brand);
  color: white;
  font-size: .75rem;
  font-weight: 700;
  padding: 3px 12px;
  border-radius: 99px;
}

/* ===== 7. Futer ===== */
.footer {
  background: #0f172a;
  color: #94a3b8;
  text-align: center;
  padding: 24px 0;
  font-size: .9rem;
}

/* ===== 8. Moslashuvchanlik (27-dars) ===== */
@media (max-width: 520px) {
  .links a:not(.btn) { display: none; }
}

@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}
@end

## Nimalar ishlatildi

| Qism | Texnika | Dars |
|---|---|---|
| Ranglar va o'lchamlar | CSS o'zgaruvchilari, `color-mix()` | 10, 12 |
| Konteyner | `min()`, `margin-inline: auto` | 11, 13 |
| Navigatsiya | `position: sticky`, flex, `backdrop-filter` | 16, 21, 23 |
| Sarlavha | `clamp()`, gradientli matn, `text-wrap: balance` | 11, 15, 19 |
| Paydo bo'lish | `@keyframes`, `animation-delay` | 31 |
| Kartochkalar | `repeat(auto-fit, minmax())`, soya, transition | 16, 26, 30 |
| Tariflar | `flex: 1 1 240px`, absolute belgi, `::marker` | 5, 21, 24 |
| Kod tuzilishi | nesting | 32 |
| Moslashuvchanlik | `@media`, `prefers-reduced-motion` | 27 |

## Mustaqil topshiriqlar

Sahifani yanada boyiting — har birini yuqoridagi jonli misolda yoki o'z faylingizda sinab ko'ring:

1. **Qorong'i mavzu**: `@media (prefers-color-scheme: dark)` ichida o'zgaruvchilarni qayta aniqlang.
2. **Fikrlar bo'limi**: o'quvchilar fikri kartochkalari — avatar (doira, `object-fit`), ism, matn.
3. **FAQ**: `<details>` va `<summary>` teglari bilan ochiladigan savol-javoblar; `summary::marker` ni o'z belgingizga almashtiring.
4. **Obuna formasi**: email maydoni va tugma bir qatorda (flex), telefonda ustma-ust; `:user-invalid` holati.
5. **Konteyner so'rovi**: tarif kartochkasi tor bo'lganda narxni kichikroq qiling (`@container`).

@task Mustaqil: qorong'i mavzu
Quyidagi kichik sahifaga qorong'i mavzu qo'shing: `.page.dark` klassida `--bg` ni `#0f172a`, `--text` ni `#e2e8f0` ga qayta aniqlang. Faqat o'zgaruvchilarni o'zgartiring.
--- html
<div class="page">Yorug' mavzu</div>
<div class="page dark">Qorong'i mavzu</div>
--- css
.page {
  --bg: white;
  --text: #1e293b;
  background-color: var(--bg);
  color: var(--text);
  padding: 20px;
  border: 1px solid #cbd5e1;
  margin-bottom: 8px;
}
--- yechim
.page {
  --bg: white;
  --text: #1e293b;
  background-color: var(--bg);
  color: var(--text);
  padding: 20px;
  border: 1px solid #cbd5e1;
  margin-bottom: 8px;
}

.page.dark {
  --bg: #0f172a;
  --text: #e2e8f0;
}
--- tekshir
.page.dark | background-color | #0f172a
.page.dark | color | #e2e8f0
@end

## Keyingi qadamlar

- **Ko'p mashq qiling.** Sevimli saytlaringizdan birining sahifasini o'zingiz qaytadan yasab ko'ring (faqat o'rganish uchun).
- **DevTools bilan do'st bo'ling.** Boshqa saytlar CSS ini ko'rib, qanday yasalganini o'rganing.
- **MDN ni ma'lumotnoma sifatida ishlating.** Har bir xossaning sahifasida misollar, barcha qiymatlar va brauzer qo'llab-quvvatlashi bor.
- **Keyingi mavzular:** Sass, Tailwind CSS, CSS Modules, dizayn tizimlari, veb-qulaylik (accessibility), JavaScript bilan DOM boshqarish.

::: check Kursni yakunladingiz!
Chap paneldagi progress chizig'iga qarang: tugatilgan darslarni belgilab boring. Mashqlarda yozgan kodingiz brauzeringizda saqlanadi — istalgan vaqt qaytib, takrorlashingiz mumkin.
:::

@amaliyot Shaxsiy landing sahifa
Yakuniy amaliyot — kurs davomida o'rganganlarni bitta sahifada birlashtiramiz: o'zgaruvchilar bilan qorong'i mavzu, flexbox bilan hero bo'lim, `<details>` bilan FAQ va obuna formasi. Matnlarni o'zingizga moslab o'zgartiring!
--- html
<section class="hero">
  <h1>Salom, men Sardor 👋</h1>
  <p>Frontend dasturchi. Chiroyli va tez saytlar yarataman.</p>
  <a class="cta" href="#">Bog'lanish</a>
</section>
<section class="faq">
  <h2>Ko'p so'raladigan savollar</h2>
  <details open>
    <summary>Qaysi texnologiyalarni bilasiz?</summary>
    <p>HTML, CSS, JavaScript va React.</p>
  </details>
  <details>
    <summary>Buyurtma qancha vaqt oladi?</summary>
    <p>Oddiy sayt — 1–2 hafta.</p>
  </details>
</section>
<form class="subscribe">
  <input type="email" placeholder="Email manzilingiz">
  <button type="button">Obuna</button>
</form>
--- css
body {
  margin: 0;
  font-family: system-ui, sans-serif;
}
--- qadam
Qorong'i mavzu: `:root` da `--bg: #0f172a`, `--text: #e2e8f0`, `--accent: #22d3ee` e'lon qiling. `body` foni `var(--bg)`, matni `var(--text)`.
--- tekshir
body | background-color | #0f172a
body | color | #e2e8f0
--- qadam
Hero (`.hero`): `display: flex`, `flex-direction: column`, `align-items: center`, `text-align: center`, `padding: 60px 20px`. Tugma (`.cta`) foni `var(--accent)`, matni `#0f172a`, `padding: 12px 24px`, `border-radius: 999px`, tagi chizilmagan.
--- tekshir
.hero | display | flex
.hero | flex-direction | column
.hero | align-items | center
.hero | padding-top | 60px
.cta | background-color | #22d3ee
.cta | border-top-left-radius | 999px
.cta | text-decoration-line | none
--- qadam
FAQ: har bir `details` — `border: 1px solid #334155`, `border-radius: 10px`, `padding: 12px`, `margin-bottom: 8px`. `summary` — qalin va `cursor: pointer`. Ochiq savol sarlavhasi (`details[open] summary`) `var(--accent)` rangda bo'lsin. `.faq` ga `padding: 0 20px` bering.
--- tekshir
details | border-top-style | solid
details | border-top-left-radius | 10px
summary | font-weight | 700
details[open] summary | color | #22d3ee
.faq | padding-left | 20px
--- qadam
Obuna formasi (`.subscribe`): `display: flex`, `gap: 8px`, `padding: 20px`; maydon (`.subscribe input`) qolgan joyni egallasin (`flex: 1`).
--- tekshir
.subscribe | display | flex
.subscribe | column-gap | 8px
.subscribe input | flex-grow | 1
--- yechim
:root {
  --bg: #0f172a;
  --text: #e2e8f0;
  --accent: #22d3ee;
}

body {
  margin: 0;
  font-family: system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
}

.hero {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 60px 20px;
}

.cta {
  padding: 12px 24px;
  border-radius: 999px;
  background: var(--accent);
  color: #0f172a;
  font-weight: bold;
  text-decoration: none;
}

.faq {
  padding: 0 20px;
}

details {
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 12px;
  margin-bottom: 8px;
}

summary {
  font-weight: bold;
  cursor: pointer;
}

details[open] summary {
  color: var(--accent);
}

.subscribe {
  display: flex;
  gap: 8px;
  padding: 20px;
}

.subscribe input {
  flex: 1;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #334155;
}

.subscribe button {
  padding: 10px 18px;
  border: none;
  border-radius: 8px;
  background: var(--accent);
  font-weight: bold;
}
@end

@test
? Sahifaning asosiy ranglarini bir joyda saqlash uchun eng qulay usul?
- har bir qoidaga rangni qo'lda yozish
+ `:root` dagi CSS o'zgaruvchilari
- inline `style` atributlari
- `!important`
> Mavzuni o'zgartirish uchun bir nechta qatorni tahrirlash kifoya.

? Elementlarni bir qatorda va vertikal markazda joylash uchun eng oddiy usul?
+ `display: flex; align-items: center;`
- `float: left;`
- `position: absolute;`
- `vertical-align: middle;` (blok elementlarda)
> Flexbox — bir o'lchamli joylashuv uchun eng qulay vosita.

? Sahifa bo'limlarini (kartochkalar to'plami) ikki o'lchamli setkada joylash uchun?
- `display: inline`
- `float`
+ `display: grid`
- `column-count`
> Grid — qatorlar va ustunlar bilan bir vaqtda ishlaydi.

? Telefon, planshet va kompyuterga moslashish uchun ishlatiladigan vosita?
- `@import`
+ `@media` (va `@container`)
- `@font-face`
- `@keyframes`
> Moslashuvchan dizaynning asosi — media query lar.

? `<details>` elementining ochiq holatini CSS da qanday tanlaymiz?
- `details:open`
+ `details[open]`
- `details.open`
- `details:checked`
> Ochilganda brauzer `open` atributini qo'shadi.
@end
