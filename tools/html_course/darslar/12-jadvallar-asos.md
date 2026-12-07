---
title: Jadvallar asoslari
module: Jadvallar
goal: table, tr, td, th va caption bilan jadval yaratish, jadvalni qachon ishlatish va qachon ishlatmaslikni bilish.
mdn: Learn_web_development/Core/Structuring_content/HTML_table_basics, Web/HTML/Element/table, Web/HTML/Element/tr, Web/HTML/Element/th
---
Jadval — qator va ustunlardagi **ma'lumot** uchun: dars jadvali, narxlar, natijalar, statistika.

::: warn Jadval maket uchun emas
Ilgari sahifani ustunlarga bo'lish uchun jadval ishlatilardi. Bugun bu xato: maket uchun CSS (flexbox, grid) bor. Jadval — faqat jadval ko'rinishidagi ma'lumot uchun.
:::

## Jadval elementlari

| Element | Vazifasi |
|---|---|
| `<table>` | butun jadval |
| `<tr>` | qator (table row) |
| `<td>` | oddiy katak (table data) |
| `<th>` | sarlavha katagi (table header) — odatda qalin va markazda |
| `<caption>` | jadval nomi — `<table>` dan keyin birinchi bo'lib yoziladi |

Jadval **qatorlab** yoziladi: avval `<tr>`, uning ichida kataklar.

@demo 220
<table border="1">
  <caption>Dars jadvali</caption>
  <tr>
    <th>Kun</th>
    <th>Fan</th>
    <th>Vaqt</th>
  </tr>
  <tr>
    <td>Dushanba</td>
    <td>HTML</td>
    <td>14:00</td>
  </tr>
  <tr>
    <td>Chorshanba</td>
    <td>CSS</td>
    <td>14:00</td>
  </tr>
</table>
@end

`border="1"` — eski atribut, faqat misolda chiziqlarni ko'rsatish uchun. Haqiqiy loyihada chegaralarni CSS bilan bering.

## Qator sarlavhalari

`<th>` faqat birinchi qatorda emas, qator boshida ham bo'lishi mumkin — u holda u qatorning nomi:

@demo 180
<table border="1">
  <tr><th></th><th>Yanvar</th><th>Fevral</th></tr>
  <tr><th>Daromad</th><td>10 mln</td><td>12 mln</td></tr>
  <tr><th>Xarajat</th><td>7 mln</td><td>8 mln</td></tr>
</table>
@end

## Nega th muhim

Ekran o'quvchi har katakni o'qiganda unga tegishli sarlavhani ham aytadi ("Fevral, Daromad: 12 mln"). Shuning uchun sarlavha kataklarini doim `<th>` bilan yozing, shunchaki qalin `<td>` bilan emas.

@task Narxlar jadvali
Jadvalni to'ldiring: birinchi qator sarlavhalar (`<th>`): **Kurs** va **Narx**; keyin ikkita qator: HTML — 300 000, CSS — 350 000.
--- html
<table border="1">
</table>
--- yechim-html
<table border="1">
  <tr><th>Kurs</th><th>Narx</th></tr>
  <tr><td>HTML</td><td>300 000</td></tr>
  <tr><td>CSS</td><td>350 000</td></tr>
</table>
--- tekshir
table tr | @soni | 3
table th | @soni | 2
table td | @soni | 4
@end

@task Jadval nomi
Jadvalga `<caption>` qo'shing: **Imtihon natijalari**.
--- html
<table border="1">
  <tr><th>O'quvchi</th><th>Ball</th></tr>
  <tr><td>Ali</td><td>92</td></tr>
</table>
--- yechim-html
<table border="1">
  <caption>Imtihon natijalari</caption>
  <tr><th>O'quvchi</th><th>Ball</th></tr>
  <tr><td>Ali</td><td>92</td></tr>
</table>
--- tekshir
table caption | @matn | =Imtihon natijalari
@end

@amaliyot Haftalik jadval
O'quv markazining haftalik jadvalini tuzamiz.
--- html
<!-- jadval -->
--- qadam
`<table>` yarating va unga `<caption>` bering: **Haftalik dars jadvali**.
--- tekshir
table > caption | @matn | =Haftalik dars jadvali
--- qadam
Sarlavha qatori: **Kun**, **Guruh**, **Xona** (`<th>`).
--- tekshir
table th | @soni | >=3
--- qadam
Kamida 3 ta ma'lumot qatori qo'shing (har birida 3 tadan `<td>`).
--- tekshir
table td | @soni | >=9
--- yechim-html
<table border="1">
  <caption>Haftalik dars jadvali</caption>
  <tr><th>Kun</th><th>Guruh</th><th>Xona</th></tr>
  <tr><td>Dushanba</td><td>HTML-1</td><td>101</td></tr>
  <tr><td>Seshanba</td><td>CSS-2</td><td>102</td></tr>
  <tr><td>Juma</td><td>JS-1</td><td>101</td></tr>
</table>
@end

@test
? Jadval qatori qaysi element?
+ `<tr>`
- `<td>`
- `<th>`
- `<row>`
> table row.

? Sarlavha katagi qaysi element?
+ `<th>`
- `<td>`
- `<caption>`
- `<thead>` yolg'iz
> table header cell.

? `<caption>` qayerga yoziladi?
+ `<table>` ichida, birinchi bo'lib
- `<table>` dan oldin
- Oxirgi qatordan keyin
- `<td>` ichiga
> Jadval nomi.

? Sahifani ustunlarga bo'lish (maket) uchun jadval ishlatish to'g'rimi?
+ Yo'q, buning uchun CSS bor
- Ha, eng yaxshi usul
- Faqat telefonda
- Faqat `border` bilan bo'lsa
> Jadval — faqat ma'lumot uchun.

? Sarlavha kataklarini `<th>` bilan yozish nimaga muhim?
+ Ekran o'quvchilar katak bilan sarlavhani bog'lab o'qiydi
- Jadval tezroq yuklanadi
- `<td>` sarlavha bo'la olmaydi deb xato beradi
- Faqat chiroyli bo'lishi uchun
> Accessibility.
@end
