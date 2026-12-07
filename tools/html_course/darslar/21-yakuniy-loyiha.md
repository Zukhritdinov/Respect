---
title: Yakuniy loyiha: shaxsiy sahifa
module: Yakun
goal: Kursda o'rganilgan hamma narsani birlashtirib, to'liq shaxsiy (portfolio) sahifa yaratish: tuzilma, matn, ro'yxat, rasm, jadval, havola va forma.
mdn: Learn_web_development/Core/Structuring_content/Structuring_a_page_of_content, Learn_web_development/Getting_started/Your_first_website
---
Tabriklaymiz — kursning oxirgi darsiga yetdingiz! Endi o'rganganlaringizdan **shaxsiy sahifa** (portfolio) yig'amiz. Bunday sahifa ish qidirishda, o'quv markaziga topshiriqda yoki o'zingizni tanishtirishda foydali.

## Reja

Sahifa quyidagi qismlardan iborat bo'ladi:

1. **Sarlavha** (`<header>`): ism, qisqa tavsif, navigatsiya (`<nav>`) — sahifa ichidagi bo'limlarga havolalar.
2. **Asosiy qism** (`<main>`):
   - "Men haqimda" — rasm (`<figure>`), bir-ikki paragraf;
   - "Ko'nikmalar" — ro'yxat;
   - "Loyihalar" — har biri `<article>`;
   - "O'qish jadvali" — jadval;
   - "Aloqa" — forma.
3. **Yakun** (`<footer>`): mualliflik va havolalar.

## Namuna tuzilma

```html
<header>
  <h1>Aziz Karimov</h1>
  <p>Boshlovchi veb-dasturchi</p>
  <nav>
    <a href="#haqimda">Men haqimda</a>
    <a href="#loyihalar">Loyihalar</a>
    <a href="#aloqa">Aloqa</a>
  </nav>
</header>
<main>
  <section id="haqimda">...</section>
  <section id="loyihalar">...</section>
  <section id="aloqa">...</section>
</main>
<footer>...</footer>
```

@demo 300
<header>
  <h1>Aziz Karimov</h1>
  <p>Boshlovchi veb-dasturchi · Toshkent</p>
  <nav><a href="#loyihalar">Loyihalar</a> · <a href="#aloqa">Aloqa</a></nav>
</header>
<main>
  <section id="loyihalar">
    <h2>Loyihalar</h2>
    <article>
      <h3>Retseptlar sayti</h3>
      <p>HTML va CSS bilan yasalgan 5 sahifalik sayt.</p>
    </article>
  </section>
  <section id="aloqa">
    <h2>Aloqa</h2>
    <p><a href="mailto:aziz@example.com">aziz@example.com</a></p>
  </section>
</main>
<footer><small>&copy; 2026 Aziz Karimov</small></footer>
@end

## Tekshirish ro'yxati

Sahifani topshirishdan oldin o'zingizni tekshiring:

- ✅ bitta `<h1>`, sarlavhalar tartibi buzilmagan;
- ✅ hamma rasmlarda ma'noli `alt`;
- ✅ hamma forma maydonlarida `<label>` va `name`;
- ✅ havolalar matni tushunarli, tashqi havolalar `rel="noopener"` bilan;
- ✅ semantik elementlar: `header`, `nav`, `main`, `section`/`article`, `footer`;
- ✅ kod validator'dan xatosiz o'tadi.

::: tip Keyingi qadam
HTML — tuzilma. Sahifani chiroyli qilish uchun **CSS kursiga** o'ting: o'sha sahifaga ranglar, shriftlar va maket (flexbox, grid) beriladi.
:::

@task Loyiha kartochkasi
"Loyihalar" bo'limiga bitta `<article>` qo'shing: ichida `<h3>` (loyiha nomi), `<p>` (tavsif) va loyihaga `<a>` havola.
--- html
<section id="loyihalar">
  <h2>Loyihalar</h2>
</section>
--- yechim-html
<section id="loyihalar">
  <h2>Loyihalar</h2>
  <article>
    <h3>Ob-havo sahifasi</h3>
    <p>Bir haftalik ob-havo jadvali.</p>
    <a href="https://example.com/ob-havo">Loyihani ko'rish</a>
  </article>
</section>
--- tekshir
#loyihalar article h3 | @bor | ha
#loyihalar article p | @bor | ha
#loyihalar article a[href] | @bor | ha
@end

@task Ko'nikmalar
"Ko'nikmalar" bo'limiga kamida 4 bandli `<ul>` qo'shing.
--- html
<section id="konikmalar">
  <h2>Ko'nikmalar</h2>
</section>
--- yechim-html
<section id="konikmalar">
  <h2>Ko'nikmalar</h2>
  <ul>
    <li>HTML</li>
    <li>CSS asoslari</li>
    <li>Git</li>
    <li>Ingliz tili (B1)</li>
  </ul>
</section>
--- tekshir
#konikmalar ul > li | @soni | >=4
@end

@amaliyot Shaxsiy sahifa
To'liq shaxsiy sahifani bosqichma-bosqich yig'amiz. Har qadamdan keyin "Tekshirish" ni bosing.
--- html
<!-- Shaxsiy sahifangiz -->
--- balandlik
340
--- qadam
`<header>` yarating: ichida `<h1>` (ismingiz) va `<nav>`, navigatsiyada kamida 2 ta sahifa ichidagi havola (`href="#..."`).
--- tekshir
header h1 | @bor | ha
header nav a[href^="#"] | @soni | >=2
--- qadam
`<main>` yarating, ichida `id` li kamida 3 ta `<section>`, har birida `<h2>`.
--- tekshir
main section[id] | @soni | >=3
main section h2 | @soni | >=3
--- qadam
Bo'limlardan biriga `alt` li rasm (`<figure>` va `<figcaption>` bilan) qo'shing.
--- tekshir
main figure img[alt]:not([alt=""]) | @bor | ha
main figure figcaption | @bor | ha
--- qadam
"Aloqa" bo'limiga forma qo'shing: email maydoni (`type="email"`, `name`, `required`, bog'langan label) va yuborish tugmasi.
--- tekshir
main form input[type="email"][name][required] | @bor | ha
main form label | @bor | ha
main form button | @bor | ha
--- qadam
Sahifa oxiriga `<footer>` qo'shing, unda `&copy;` belgisi bo'lsin.
--- tekshir
footer | @matn | ~©
--- yechim-html
<header>
  <h1>Aziz Karimov</h1>
  <nav>
    <a href="#haqimda">Men haqimda</a>
    <a href="#loyihalar">Loyihalar</a>
    <a href="#aloqa">Aloqa</a>
  </nav>
</header>
<main>
  <section id="haqimda">
    <h2>Men haqimda</h2>
    <figure>
      <img src="men.jpg" alt="Aziz Karimov portreti" width="120" height="120">
      <figcaption>Aziz, 2026</figcaption>
    </figure>
    <p>Men veb-dasturlashni o'rganyapman.</p>
  </section>
  <section id="loyihalar">
    <h2>Loyihalar</h2>
    <article>
      <h3>Retseptlar sayti</h3>
      <p>HTML bilan yasalgan sayt.</p>
    </article>
  </section>
  <section id="aloqa">
    <h2>Aloqa</h2>
    <form action="/aloqa" method="post">
      <label for="email">Email</label>
      <input type="email" id="email" name="email" required>
      <button type="submit">Yuborish</button>
    </form>
  </section>
</main>
<footer><small>&copy; 2026 Aziz Karimov</small></footer>
@end

@test
? Shaxsiy sahifada asosiy mazmun qaysi elementga o'raladi?
+ `<main>`
- `<header>`
- `<aside>`
- `<footer>`
> Bitta, asosiy mazmun.

? Sahifa ichidagi bo'limga havola uchun bo'limda nima bo'lishi kerak?
+ `id` atributi
- `name` atributi
- `class` atributi
- `href` atributi
> Havola: `href="#id"`.

? Loyiha kartochkasi uchun eng mos element?
+ `<article>`
- `<nav>`
- `<span>`
- `<br>`
> Mustaqil ma'noga ega qism.

? Forma maydoni qiymati serverga borishi uchun qaysi atribut shart?
+ `name`
- `id`
- `placeholder`
- `class`
> `name=qiymat` juftligi yuboriladi.

? HTML tuzilmasi tayyor bo'lgach, sahifani chiroyli qilish uchun nima o'rganiladi?
+ CSS
- SQL
- Python
- Excel
> HTML — tuzilma, CSS — ko'rinish.
@end
