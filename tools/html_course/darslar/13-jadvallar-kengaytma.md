---
title: Jadvallar: thead, tbody, tfoot, colspan, rowspan, scope
module: Jadvallar
goal: Jadvalni thead, tbody, tfoot qismlariga ajratish, kataklarni colspan va rowspan bilan birlashtirish, scope bilan sarlavha yo'nalishini belgilash.
mdn: Learn_web_development/Core/Structuring_content/Table_accessibility, Web/HTML/Element/thead, Web/HTML/Element/td, Web/HTML/Element/th
---
## Jadval qismlari: thead, tbody, tfoot

Katta jadvalni uch qismga ajratish mumkin:

- `<thead>` — sarlavha qatorlari;
- `<tbody>` — asosiy ma'lumot;
- `<tfoot>` — yakuniy qator (jami, o'rtacha).

Bu qismlar jadvalning tuzilishini aniq qiladi, CSS bilan har qismni alohida bezash oson bo'ladi, chop etishda uzun jadval sahifalarga bo'linsa, `<thead>` har sahifada takrorlanishi mumkin.

@demo 230
<table border="1">
  <caption>Choraklik savdo</caption>
  <thead>
    <tr><th>Oy</th><th>Savdo</th></tr>
  </thead>
  <tbody>
    <tr><td>Yanvar</td><td>120</td></tr>
    <tr><td>Fevral</td><td>140</td></tr>
    <tr><td>Mart</td><td>160</td></tr>
  </tbody>
  <tfoot>
    <tr><th>Jami</th><td>420</td></tr>
  </tfoot>
</table>
@end

## Kataklarni birlashtirish

- `colspan="2"` — katak **ikki ustunni** egallaydi (gorizontal);
- `rowspan="2"` — katak **ikki qatorni** egallaydi (vertikal).

Birlashtirilgan katak egallagan joyga boshqa katak yozilmaydi — keyingi qatorda kataklar bittaga kam bo'ladi.

@demo 220
<table border="1">
  <tr><th colspan="3">Dushanba</th></tr>
  <tr><th>Vaqt</th><th>Fan</th><th>Xona</th></tr>
  <tr><td rowspan="2">09:00–11:00</td><td>HTML</td><td>101</td></tr>
  <tr><td>CSS</td><td>102</td></tr>
</table>
@end

Uchinchi qatordagi `rowspan="2"` katagi to'rtinchi qatorga ham cho'zilgan, shuning uchun to'rtinchi qatorda faqat 2 ta katak bor.

## scope — sarlavha qaysi kataklarga tegishli

```html
<th scope="col">Narx</th>   <!-- butun ustun sarlavhasi -->
<th scope="row">Olma</th>   <!-- butun qator sarlavhasi -->
```

Oddiy jadvalda brauzer buni o'zi taxmin qiladi, murakkab jadvalda esa `scope` ekran o'quvchiga aniq yo'l ko'rsatadi.

::: tip Jadvalni sodda saqlang
Juda murakkab birlashtirilgan jadvallar telefon ekranida ham, ekran o'quvchida ham qiyin o'qiladi. Imkon bo'lsa, katta jadvalni bir nechta oddiyroq jadvalga bo'ling.
:::

@task Jadval qismlari
Birinchi qatorni `<thead>` ga, qolgan ikkitasini `<tbody>` ga o'rang.
--- html
<table border="1">
  <tr><th>Ism</th><th>Yosh</th></tr>
  <tr><td>Ali</td><td>20</td></tr>
  <tr><td>Vali</td><td>22</td></tr>
</table>
--- yechim-html
<table border="1">
  <thead>
    <tr><th>Ism</th><th>Yosh</th></tr>
  </thead>
  <tbody>
    <tr><td>Ali</td><td>20</td></tr>
    <tr><td>Vali</td><td>22</td></tr>
  </tbody>
</table>
--- tekshir
thead th | @soni | 2
tbody tr | @soni | 2
@end

@task Birlashgan sarlavha
Birinchi qatordagi "Natijalar" katagi ikkala ustunni egallasin (`colspan="2"`), ortiqcha bo'sh katakni o'chiring.
--- html
<table border="1">
  <tr><th>Natijalar</th><th></th></tr>
  <tr><td>Matematika</td><td>85</td></tr>
</table>
--- yechim-html
<table border="1">
  <tr><th colspan="2">Natijalar</th></tr>
  <tr><td>Matematika</td><td>85</td></tr>
</table>
--- tekshir
tr:first-child th | @attr:colspan | =2
tr:first-child th | @soni | 1
@end

@amaliyot Do'kon hisoboti
Oylik hisobot jadvalini to'liq tuzilma bilan yasaymiz.
--- html
<table border="1">
  <caption>Dekabr hisoboti</caption>
  <tr><th>Mahsulot</th><th>Soni</th><th>Summa</th></tr>
  <tr><td>Daftar</td><td>50</td><td>250 000</td></tr>
  <tr><td>Ruchka</td><td>100</td><td>200 000</td></tr>
  <tr><td>Jami</td><td>450 000</td></tr>
</table>
--- qadam
Sarlavha qatorini `<thead>`, mahsulot qatorlarini `<tbody>`, "Jami" qatorini `<tfoot>` ga o'rang.
--- tekshir
thead tr | @soni | 1
tbody tr | @soni | 2
tfoot tr | @soni | 1
--- qadam
"Jami" katagi ikki ustunni egallasin (`colspan="2"`).
--- tekshir
tfoot td[colspan="2"] | @matn | =Jami
--- qadam
Sarlavha kataklariga `scope="col"` bering.
--- tekshir
thead th[scope="col"] | @soni | 3
--- yechim-html
<table border="1">
  <caption>Dekabr hisoboti</caption>
  <thead>
    <tr><th scope="col">Mahsulot</th><th scope="col">Soni</th><th scope="col">Summa</th></tr>
  </thead>
  <tbody>
    <tr><td>Daftar</td><td>50</td><td>250 000</td></tr>
    <tr><td>Ruchka</td><td>100</td><td>200 000</td></tr>
  </tbody>
  <tfoot>
    <tr><td colspan="2">Jami</td><td>450 000</td></tr>
  </tfoot>
</table>
@end

@test
? Jadvalning yakuniy (jami) qatori qaysi qismga yoziladi?
+ `<tfoot>`
- `<thead>`
- `<tbody>`
- `<caption>`
> table footer.

? `colspan="3"` nima qiladi?
+ Katak uchta ustunni egallaydi
- Katak uchta qatorni egallaydi
- Uchta katak yaratadi
- Ustun enini 3 baravar qiladi
> Gorizontal birlashtirish.

? Katakni vertikal (pastga) cho'zish uchun qaysi atribut?
+ `rowspan`
- `colspan`
- `height`
- `scope`
> Qatorlar bo'ylab birlashtirish.

? `<th scope="row">` nimani bildiradi?
+ Bu katak butun qatorning sarlavhasi
- Bu katak butun ustunning sarlavhasi
- Bu qator yashirin
- Bu katak birlashtirilgan
> Ekran o'quvchilar uchun yo'nalish.

? `rowspan="2"` bo'lgan katakdan keyingi qatorda nima o'zgaradi?
+ O'sha ustun uchun katak yozilmaydi
- Qo'shimcha bo'sh katak qo'shish kerak
- Hech narsa
- Qator yashirinadi
> Birlashgan katak u joyni egallab turibdi.
@end
