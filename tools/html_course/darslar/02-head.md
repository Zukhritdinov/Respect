---
title: head qismi: title, meta va ulanishlar
module: Boshlash
goal: head ichidagi elementlar vazifasini bilish: title, meta charset, viewport, description, CSS va favicon ulash.
mdn: Learn_web_development/Core/Structuring_content/Webpage_metadata, Web/HTML/Element/head, Web/HTML/Element/meta, Web/HTML/Element/title
---
`<head>` — sahifa haqidagi **ma'lumotlar** (metama'lumot) joyi. Bu yerdagi narsalar sahifaning o'zida ko'rinmaydi, lekin brauzer, qidiruv tizimlari va ijtimoiy tarmoqlar ularni o'qiydi.

```html
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Respect — HTML kursi</title>
  <meta name="description" content="HTML ni noldan o'rganing: teglar, formalar, jadvallar.">
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="favicon.png">
</head>
```

## title — sahifa nomi

`<title>` brauzer **varag'ida** (tab) ko'rinadi, xatcho'pga saqlanganda nom bo'ladi va qidiruv natijalarida sarlavha sifatida chiqadi. Har sahifaga qisqa va aniq nom bering: "Bosh sahifa" emas, "Respect — HTML kursi".

::: warn h1 bilan adashtirmang
`<title>` — varaqdagi nom, `<h1>` — sahifa ichidagi katta sarlavha. Ikkalasi ham kerak, ular ko'pincha o'xshash bo'ladi.
:::

## meta charset — belgilar kodlashi

`<meta charset="utf-8">` brauzerga matn **UTF-8** da yozilganini aytadi. Busiz o'zbekcha `o'`, `g'`, rus harflari yoki emoji "krakozyabra"ga aylanib qolishi mumkin. Uni `<head>` ning eng boshiga yozing.

## meta viewport — telefon uchun

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Bu qator bo'lmasa, telefon sahifani kompyuter ekrani kabi keng chizib, kichraytirib ko'rsatadi. Bu qator bilan sahifa telefon eniga moslashadi. Har bir zamonaviy sahifada bo'lishi shart.

## meta description — qisqa tavsif

Qidiruv tizimi natijalarda sarlavha ostida ko'rsatadigan 1–2 gaplik tavsif. Sahifaning ko'rinishiga ta'sir qilmaydi, lekin odamlar sahifangizni bosish-bosmasligiga ta'sir qiladi.

## link — tashqi fayllarni ulash

- `<link rel="stylesheet" href="style.css">` — CSS faylni ulaydi;
- `<link rel="icon" href="favicon.png">` — varaqdagi kichik belgi (favicon).

`rel` — bog'lanish turi, `href` — fayl manzili.

## script va style

`<style>` ichida CSS yozish, `<script src="app.js"></script>` bilan JavaScript ulash ham mumkin. `<script>` ko'pincha `<body>` oxiriga yoki `defer` atributi bilan `<head>` ga qo'yiladi.

## lang atributi

`<html lang="uz">` — sahifa tili. Ekran o'quvchi dasturlar (ko'zi ojizlar uchun) to'g'ri talaffuz qiladi, brauzer tarjima taklif qila oladi.

@demo 130
<p>Jonli misolda <code>head</code> ni sayt o'zi yozadi. Lekin <code>meta charset</code> tufayli bu belgilar to'g'ri ko'rinadi:</p>
<p>O'zbekcha: o'qish, g'isht · Русский · Emoji: 🎉 · Belgilar: ©, €, →</p>
@end

::: check O'zingizni tekshiring
Brauzerda istalgan saytni oching, sichqonchaning o'ng tugmasi → "Sahifa kodini ko'rish" (Ctrl+U). `<head>` ichida qanday `meta` va `link` lar borligini qarang.
:::

@task Sahifa sarlavhasi va tavsifi
Quyidagi kodda sahifa haqidagi ma'lumotlar paragraf sifatida yozilgan. Ularni to'g'ri **elementlarga** aylantiring: `<title>` elementiga **Mening blogim** deb yozing va `<meta name="description">` elementini `content="Kundalik yozuvlarim"` bilan qo'shing. (Jonli misolda ular `body` ichida turadi — tekshiruv uchun bu yetarli.)
--- html
<p>Sarlavha: Mening blogim</p>
<p>Tavsif: Kundalik yozuvlarim</p>
--- yechim-html
<title>Mening blogim</title>
<meta name="description" content="Kundalik yozuvlarim">
--- tekshir
body title | @matn | =Mening blogim
body meta[name="description"] | @attr:content | =Kundalik yozuvlarim
@end

@task Telefon uchun viewport
Viewport `meta` elementini yozing: `name="viewport"`, `content="width=device-width, initial-scale=1"`.
--- html
<!-- viewport meta shu yerga -->
--- yechim-html
<meta name="viewport" content="width=device-width, initial-scale=1">
--- tekshir
body meta[name="viewport"] | @attr:content | ~width=device-width
@end

@amaliyot To'liq head
Sayt sahifasi uchun kerakli metama'lumotlarni yig'amiz.
--- html
<!-- head elementlari -->
--- qadam
Kodlashni belgilang: `<meta charset="utf-8">`.
--- tekshir
body meta[charset] | @attr:charset | =utf-8
--- qadam
Sahifa nomini yozing: `<title>` ichida **Respect — Kurslar**.
--- tekshir
body title | @matn | =Respect — Kurslar
--- qadam
CSS faylni ulang: `<link rel="stylesheet" href="style.css">`.
--- tekshir
body link[rel="stylesheet"] | @attr:href | =style.css
--- yechim-html
<meta charset="utf-8">
<title>Respect — Kurslar</title>
<link rel="stylesheet" href="style.css">
@end

@test
? `<title>` matni qayerda ko'rinadi?
+ Brauzer varag'ida va qidiruv natijalarida
- Sahifaning eng tepasida katta harflar bilan
- Sahifa pastida
- Hech qayerda
> Sahifa ichidagi sarlavha — `<h1>`.

? `<meta charset="utf-8">` nima uchun kerak?
+ Harflar va belgilar to'g'ri ko'rinishi uchun
- Sahifa tezroq yuklanishi uchun
- Rasmlarni ulash uchun
- Sahifani telefonga moslash uchun
> UTF-8 deyarli barcha tillar belgilarini va emoji'ni qamraydi.

? viewport meta nima qiladi?
+ Sahifani qurilma eniga moslashtiradi
- Sahifaga rang beradi
- Qidiruv tizimiga tavsif beradi
- Favicon qo'yadi
> Busiz telefon sahifani kichraytirib ko'rsatadi.

? CSS faylni qaysi element ulaydi?
+ `<link rel="stylesheet" href="...">`
- `<meta name="css">`
- `<style src="...">`
- `<css href="...">`
> `rel="stylesheet"` — uslublar jadvali.

? `lang="uz"` atributi qaysi elementga yoziladi?
+ `<html>`
- `<head>`
- `<title>`
- `<meta>`
> Butun hujjat tili ildiz elementda belgilanadi.
@end
