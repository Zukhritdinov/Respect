---
title: Interaktiv elementlar: details, dialog, progress, meter
module: Qo'shimcha imkoniyatlar
goal: JavaScript siz ochilib-yopiladigan bloklar (details/summary), dialog oynasi, jarayon (progress) va o'lchov (meter) ko'rsatkichlaridan foydalanish.
mdn: Web/HTML/Element/details, Web/HTML/Element/summary, Web/HTML/Element/dialog, Web/HTML/Element/progress, Web/HTML/Element/meter
---
Ba'zi interaktiv narsalarni HTML ning o'zi qila oladi — bitta qator JavaScript siz.

## details va summary — ochiluvchi blok

`<summary>` — doim ko'rinadigan sarlavha, uni bosganda `<details>` ichidagi qolgan mazmun ochiladi. Ko'p beriladigan savollar (FAQ), "batafsil" bloklari uchun ideal.

@demo 200
<details>
  <summary>Kurs qancha davom etadi?</summary>
  <p>HTML kursi taxminan 1 oy, haftasiga 3 marta.</p>
</details>
<details open>
  <summary>Sertifikat beriladimi?</summary>
  <p>Ha, yakuniy loyihani topshirganlarga.</p>
</details>
@end

- `open` atributi — blok boshidan ochiq turadi;
- bir nechta `<details>` ga bir xil `name` bersangiz, bir vaqtda faqat bittasi ochiq bo'ladi (akkordeon). Yangi imkoniyat — eski brauzerlarda shunchaki alohida ochiladi.

## dialog — modal oyna

`<dialog>` — tasdiqlash, ogohlantirish, kichik forma uchun oyna. `open` atributi bilan ko'rinadi. Odatda u JavaScript bilan ochiladi (`dialog.showModal()`), lekin yopishni HTML qila oladi: dialog ichidagi `<form method="dialog">` yuborilganda oyna yopiladi.

@demo 210
<dialog open>
  <p>Darsni tugatdingizmi?</p>
  <form method="dialog">
    <button value="ha">Ha</button>
    <button value="yoq">Hali yo'q</button>
  </form>
</dialog>
<p>Tugmalardan birini bosing — oyna yopiladi.</p>
@end

## progress — jarayon

Yuklanish, kursni o'tish kabi jarayon qanchalik bajarilganini ko'rsatadi:

```html
<progress value="70" max="100">70%</progress>
```

`value` siz — "noaniq" jarayon (harakatlanuvchi chiziq): qancha qolgani noma'lum.

## meter — o'lchov

Ma'lum oraliqdagi **qiymat**: disk to'lganligi, parol kuchi, baho. `low`, `high`, `optimum` bilan brauzer rangni o'zi tanlaydi (yashil/sariq/qizil).

@demo 200
<p>Kurs: <progress value="7" max="21"></progress> 7 / 21 dars</p>
<p>Yuklanmoqda: <progress></progress></p>
<p>Disk: <meter value="0.9" low="0.5" high="0.8" optimum="0.2">90%</meter> 90% to'lgan</p>
<p>Baho: <meter value="4" min="1" max="5" low="2" high="4" optimum="5">4</meter> 4 / 5</p>
@end

::: info progress yoki meter?
`progress` — vaqt o'tishi bilan to'ladigan **jarayon**. `meter` — hozirgi **holat** o'lchovi. Disk hajmi jarayon emas — u meter.
:::

@task FAQ bloki
Savolni `<details>` ga, savol matnini esa `<summary>` ga o'rang.
--- html
<p>To'lovni qanday qilaman?</p>
<p>Click, Payme yoki naqd pul orqali.</p>
--- yechim-html
<details>
  <summary>To'lovni qanday qilaman?</summary>
  <p>Click, Payme yoki naqd pul orqali.</p>
</details>
--- tekshir
details > summary | @matn | =To'lovni qanday qilaman?
details p | @matn | ~Click
@end

@task Kurs jarayoni
`<progress>` qo'shing: 21 darsdan 14 tasi o'tilgan (`value="14"`, `max="21"`).
--- html
<p>Sizning natijangiz:</p>
--- yechim-html
<p>Sizning natijangiz: <progress value="14" max="21">14 / 21</progress></p>
--- tekshir
progress | @attr:value | =14
progress | @attr:max | =21
@end

@amaliyot Yordam markazi
Sayt uchun "Yordam" sahifasini yasaymiz.
--- html
<h2>Yordam</h2>
--- qadam
Kamida uchta `<details>` savol-javob qo'shing, har birida `<summary>` bo'lsin.
--- tekshir
details > summary | @soni | >=3
--- qadam
Birinchi savol boshidan ochiq tursin (`open`).
--- tekshir
details:first-of-type | @attr:open | !yo'q
--- qadam
Sahifa oxiriga parol kuchini ko'rsatuvchi `<meter>` qo'shing: `min="0"`, `max="4"`, `value="3"`.
--- tekshir
meter | @attr:value | =3
meter | @attr:max | =4
--- yechim-html
<h2>Yordam</h2>
<details open>
  <summary>Parolni unutdim</summary>
  <p>Kirish sahifasida "Parolni tiklash" ni bosing.</p>
</details>
<details>
  <summary>Darslar qachon?</summary>
  <p>Dars jadvali kabinetingizda.</p>
</details>
<details>
  <summary>Guruhni almashtirsam bo'ladimi?</summary>
  <p>Ha, menejerga murojaat qiling.</p>
</details>
<p>Parol kuchi: <meter min="0" max="4" value="3">3 / 4</meter></p>
@end

@test
? `<details>` ning doim ko'rinadigan sarlavhasi qaysi element?
+ `<summary>`
- `<legend>`
- `<caption>`
- `<title>`
> Uni bosganda qolgan mazmun ochiladi.

? `<details>` boshidan ochiq turishi uchun?
+ `open` atributi
- `expanded` atributi
- `show` atributi
- Iloji yo'q
> `<details open>`.

? Dialog ichidagi qaysi forma yuborilganda oyna yopiladi?
+ `<form method="dialog">`
- `<form method="post">`
- `<form close>`
- `<form action="close">`
> JavaScript siz yopish usuli.

? Disk to'lganligini ko'rsatish uchun qaysi element mos?
+ `<meter>`
- `<progress>`
- `<range>`
- `<output>`
> meter — holat o'lchovi, progress — jarayon.

? `value` siz `<progress>` nimani ko'rsatadi?
+ Noaniq jarayon (qancha qolgani noma'lum)
- 0% jarayon
- 100% jarayon
- Xato
> Harakatlanuvchi chiziq.
@end
