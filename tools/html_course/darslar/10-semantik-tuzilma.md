---
title: Semantik tuzilma: header, nav, main, article, section, aside, footer
module: Sahifa tuzilmasi
goal: Sahifani ma'noli bloklarga ajratish: header, nav, main, article, section, aside, footer; ular qachon va nima uchun ishlatilishini tushunish.
mdn: Learn_web_development/Core/Structuring_content/Structuring_documents, Glossary/Semantics, Web/HTML/Element/main, Web/HTML/Element/article, Web/HTML/Element/section
---
**Semantika** — ma'no. Semantik element o'z nomi bilan nima ekanini aytadi: `<nav>` — navigatsiya, `<footer>` — sahifa pasti. `<div>` esa hech narsa demaydi — u shunchaki quti.

Nega muhim:

- **Ekran o'quvchilar** "asosiy mazmunga o'tish", "navigatsiyaga o'tish" kabi tez o'tishlarni aynan shu elementlar orqali qiladi;
- **Qidiruv tizimlari** sahifaning asosiy qismini ajratadi;
- **Dasturchilar** kodni oson o'qiydi: `</div></div></div>` o'rniga `</article></main>`.

## Tipik sahifa tuzilmasi

```html
<body>
  <header>
    <a href="/">Respect</a>
    <nav>
      <a href="/kurslar">Kurslar</a>
      <a href="/aloqa">Aloqa</a>
    </nav>
  </header>

  <main>
    <article>
      <h1>HTML o'rganishni qayerdan boshlash kerak?</h1>
      <section>
        <h2>1. Muharrir tanlang</h2>
        <p>...</p>
      </section>
    </article>
    <aside>
      <h2>O'xshash maqolalar</h2>
    </aside>
  </main>

  <footer>
    <p>© 2026 Respect</p>
  </footer>
</body>
```

| Element | Ma'nosi |
|---|---|
| `<header>` | kirish qismi: logo, sarlavha, navigatsiya (sahifa yoki maqola boshi) |
| `<nav>` | asosiy navigatsiya havolalari |
| `<main>` | sahifaning **asosiy**, takrorlanmaydigan mazmuni — bittagina |
| `<article>` | o'zi alohida ma'noga ega, mustaqil tarqatsa bo'ladigan qism: maqola, post, sharh, mahsulot kartochkasi |
| `<section>` | mavzu bo'yicha bo'lim, odatda sarlavhasi bilan |
| `<aside>` | asosiy mazmunga yondosh qism: yon panel, reklama, "bilasizmi?" bloki |
| `<footer>` | yakun: mualliflik, aloqa, qo'shimcha havolalar |

@demo 300
<header style="background:#e0e7ff;padding:6px 10px">
  <strong>Respect</strong>
  <nav style="display:inline;margin-left:12px"><a href="#">Kurslar</a> · <a href="#">Aloqa</a></nav>
</header>
<main style="display:flex;gap:10px;margin:10px 0">
  <article style="flex:2;background:#f1f5f9;padding:6px 10px">
    <h2>Maqola sarlavhasi</h2>
    <section><h3>Bo'lim</h3><p>Asosiy matn...</p></section>
  </article>
  <aside style="flex:1;background:#fef3c7;padding:6px 10px"><h3>Yon panel</h3><p>Qo'shimcha</p></aside>
</main>
<footer style="background:#e2e8f0;padding:6px 10px">© 2026 Respect</footer>
@end

Ranglar CSS (`style`) bilan berilgan — semantik elementlar o'zi hech qanday ko'rinish bermaydi.

::: tip article yoki section?
O'zingizga savol bering: "Bu qismni boshqa saytga alohida ko'chirsam, ma'nosi saqlanadimi?" Ha — `<article>`. Yo'q, u faqat kattaroq narsaning bo'limi — `<section>`. Faqat bezak yoki joylashuv uchun quti kerak bo'lsa — `<div>`.
:::

## Boshqa foydali elementlar

- `<time datetime="2026-12-07">7-dekabr</time>` — sana/vaqt, kompyuter tushunadigan formatda;
- `<address>` — aloqa ma'lumotlari (muallif yoki tashkilotniki);
- `<hgroup>` — sarlavha va uning ostidagi qo'shimcha sarlavha guruhi.

@task Sahifa skeleti
`div` larni semantik elementlarga almashtiring: birinchisi — `header`, ikkinchisi — `main`, uchinchisi — `footer`.
--- html
<div><h1>Mening blogim</h1></div>
<div><p>Bugungi yozuv...</p></div>
<div><p>© 2026</p></div>
--- yechim-html
<header><h1>Mening blogim</h1></header>
<main><p>Bugungi yozuv...</p></main>
<footer><p>© 2026</p></footer>
--- tekshir
header h1 | @bor | ha
main p | @bor | ha
footer | @matn | ~© 2026
@end

@task Navigatsiya
Sarlavha ichidagi havolalarni `<nav>` ga o'rang.
--- html
<header>
  <strong>Respect</strong>
  <a href="/kurslar">Kurslar</a>
  <a href="/narxlar">Narxlar</a>
  <a href="/aloqa">Aloqa</a>
</header>
--- yechim-html
<header>
  <strong>Respect</strong>
  <nav>
    <a href="/kurslar">Kurslar</a>
    <a href="/narxlar">Narxlar</a>
    <a href="/aloqa">Aloqa</a>
  </nav>
</header>
--- tekshir
header nav a | @soni | 3
@end

@amaliyot Yangiliklar sahifasi
Yangiliklar sahifasining tuzilmasini yig'amiz.
--- html
<h1>Respect yangiliklari</h1>
--- qadam
Sarlavhani `<header>` ga o'rang, undan keyin `<main>` yarating.
--- tekshir
header h1 | @bor | ha
main | @bor | ha
--- qadam
`<main>` ichiga ikkita `<article>` qo'shing, har birida `<h2>` sarlavha va `<p>` matn bo'lsin.
--- tekshir
main article | @soni | 2
main article h2 | @soni | 2
--- qadam
`<main>` ichiga `<aside>` (yon panel) qo'shing, sahifa oxiriga `<footer>`.
--- tekshir
main aside | @bor | ha
footer | @bor | ha
--- yechim-html
<header><h1>Respect yangiliklari</h1></header>
<main>
  <article>
    <h2>Yangi CSS kursi</h2>
    <p>Saytimizda CSS kursi ochildi.</p>
  </article>
  <article>
    <h2>Qishki guruhlar</h2>
    <p>Yangi guruhlarga qabul boshlandi.</p>
  </article>
  <aside><p>Bizni Telegramda kuzating.</p></aside>
</main>
<footer><p>© 2026 Respect</p></footer>
@end

@test
? Sahifada nechta `<main>` bo'lishi kerak?
+ Bitta
- Har bo'limda bitta
- Istalgancha
- Umuman kerak emas
> Asosiy, takrorlanmaydigan mazmun bitta.

? Mustaqil ma'noga ega blog posti uchun qaysi element?
+ `<article>`
- `<aside>`
- `<nav>`
- `<footer>`
> Uni alohida ko'chirsa ham ma'nosi saqlanadi.

? Yon panel uchun qaysi element?
+ `<aside>`
- `<section>`
- `<header>`
- `<main>`
> Asosiy mazmunga yondosh qism.

? Semantik elementlar o'zi sahifa ko'rinishini o'zgartiradimi?
+ Deyarli yo'q — ular ma'no beradi, ko'rinishni CSS beradi
- Ha, har biri o'z rangiga ega
- Ha, ular avtomatik ustunlarga bo'linadi
- Faqat `<nav>` o'zgartiradi
> Ular asosan blok elementlar, boshqa uslubi deyarli yo'q.

? Asosiy navigatsiya havolalari qaysi elementga o'raladi?
+ `<nav>`
- `<menu>` majburiy
- `<links>`
- `<header>` yetarli, boshqa kerak emas
> navigation.
@end
