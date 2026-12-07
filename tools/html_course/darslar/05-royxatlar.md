---
title: Ro'yxatlar: ul, ol va dl
module: Matn
goal: Tartibsiz, tartibli va ta'riflar ro'yxatini yaratish, ol atributlari (start, reversed, type) va ichma-ich ro'yxatlardan foydalanish.
mdn: Learn_web_development/Core/Structuring_content/Lists, Web/HTML/Element/ul, Web/HTML/Element/ol, Web/HTML/Element/dl
---
Ro'yxatlar hamma joyda: menyu, xarid ro'yxati, ko'rsatma qadamlari, lug'at. HTML da uch xil ro'yxat bor.

## ul — tartibsiz ro'yxat

Tartib muhim bo'lmaganda (xaridlar, xususiyatlar). Har band — `<li>` (list item). Brauzer boshiga nuqta qo'yadi.

@demo 150
<ul>
  <li>Non</li>
  <li>Sut</li>
  <li>Olma</li>
</ul>
@end

## ol — tartibli ro'yxat

Tartib muhim bo'lganda (qadamlar, reyting). Brauzer raqamlarni o'zi qo'yadi — bandni o'chirsangiz yoki qo'shsangiz, raqamlar avtomatik yangilanadi.

@demo 150
<ol>
  <li>Suvni qaynating</li>
  <li>Choyni soling</li>
  <li>5 daqiqa damlang</li>
</ol>
@end

`ol` atributlari:

| Atribut | Vazifasi | Misol |
|---|---|---|
| `start` | qaysi raqamdan boshlash | `start="5"` |
| `reversed` | teskari sanash | 3, 2, 1 |
| `type` | belgi turi | `1`, `a`, `A`, `i`, `I` |

@demo 170
<ol start="3">
  <li>uchinchi</li>
  <li>to'rtinchi</li>
</ol>
<ol type="A" reversed>
  <li>C dan boshlanadi</li>
  <li>keyin B</li>
  <li>oxiri A</li>
</ol>
@end

::: warn li dan boshqa narsa yo'q
`<ul>` va `<ol>` ning bevosita ichida faqat `<li>` bo'ladi. Matn, sarlavha yoki rasm `<li>` **ichiga** yoziladi.
:::

## Ichma-ich ro'yxat

Ro'yxat ichida ro'yxat — ichki ro'yxat **`<li>` ichiga** yoziladi:

@demo 200
<ul>
  <li>Frontend
    <ul>
      <li>HTML</li>
      <li>CSS</li>
    </ul>
  </li>
  <li>Backend
    <ul>
      <li>Python</li>
    </ul>
  </li>
</ul>
@end

## dl — ta'riflar ro'yxati

Atama va uning izohi juftligi uchun (lug'at, savol-javob): `<dl>` ichida `<dt>` — atama, `<dd>` — izoh.

@demo 170
<dl>
  <dt>HTML</dt>
  <dd>Sahifa tuzilmasini belgilash tili.</dd>
  <dt>CSS</dt>
  <dd>Sahifa ko'rinishini belgilash tili.</dd>
</dl>
@end

@task Xarid ro'yxati
Matnni tartibsiz ro'yxatga aylantiring: `<ul>` ichida 4 ta `<li>`.
--- html
Guruch
Sabzi
Piyoz
Go'sht
--- yechim-html
<ul>
  <li>Guruch</li>
  <li>Sabzi</li>
  <li>Piyoz</li>
  <li>Go'sht</li>
</ul>
--- tekshir
ul > li | @soni | 4
@end

@task Reyting
Tartibli ro'yxat 10 dan boshlansin (`start`) va teskari sanalsin (`reversed`).
--- html
<ol>
  <li>O'ninchi o'rin</li>
  <li>To'qqizinchi o'rin</li>
  <li>Sakkizinchi o'rin</li>
</ol>
--- yechim-html
<ol start="10" reversed>
  <li>O'ninchi o'rin</li>
  <li>To'qqizinchi o'rin</li>
  <li>Sakkizinchi o'rin</li>
</ol>
--- tekshir
ol | @attr:start | =10
ol | @attr:reversed | !yo'q
@end

@amaliyot Kurs dasturi
Kurs dasturini ichma-ich ro'yxat bilan yozamiz.
--- html
<h2>Kurs dasturi</h2>
--- qadam
Tartibli ro'yxat (`<ol>`) yarating, unda 3 ta modul: **HTML**, **CSS**, **JavaScript**.
--- tekshir
ol > li | @soni | 3
--- qadam
"HTML" bandi ichiga tartibsiz ro'yxat (`<ul>`) qo'shing: **Teglar**, **Formalar**.
--- tekshir
ol > li ul > li | @soni | 2
--- qadam
Ro'yxat ostiga ta'riflar ro'yxati (`<dl>`) yozing: bitta `<dt>` va bitta `<dd>`.
--- tekshir
dl dt | @bor | ha
dl dd | @bor | ha
--- yechim-html
<h2>Kurs dasturi</h2>
<ol>
  <li>HTML
    <ul>
      <li>Teglar</li>
      <li>Formalar</li>
    </ul>
  </li>
  <li>CSS</li>
  <li>JavaScript</li>
</ol>
<dl>
  <dt>Modul</dt>
  <dd>Kursning katta bo'limi.</dd>
</dl>
@end

@test
? Tartib muhim bo'lgan ro'yxat uchun qaysi element?
+ `<ol>`
- `<ul>`
- `<dl>`
- `<li>` yolg'iz
> ordered list — tartibli ro'yxat.

? Ro'yxat bandi qaysi element bilan yoziladi?
+ `<li>`
- `<item>`
- `<dt>`
- `<p>`
> list item.

? Ichki ro'yxat qayerga yoziladi?
+ Ota `<li>` ning ichiga
- Ikki `<li>` orasiga, `<li>` dan tashqarida
- `<ul>` dan keyin
- `<head>` ga
> `ul`/`ol` ichida faqat `li` bo'ladi.

? `<ol start="5">` birinchi band raqami?
+ 5
- 1
- 0
- 6
> start — boshlang'ich raqam.

? `<dt>` va `<dd>` qaysi ro'yxatda ishlatiladi?
+ `<dl>`
- `<ul>`
- `<ol>`
- `<table>`
> Atama (dt) va izoh (dd).
@end
