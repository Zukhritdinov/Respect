---
title: Moslashuvchan rasmlar: srcset, sizes, picture
module: Havolalar va media
goal: Ekran va qurilmaga qarab mos rasmni yuklash: srcset (x va w), sizes, picture va source bilan format va kompozitsiyani tanlash.
mdn: Web/HTML/Guides/Responsive_images, Web/HTML/Element/picture, Web/HTML/Element/source
---
Telefon ekrani 400 piksel, katta monitor 2500 piksel. Bitta katta rasmni hammaga yuborish — telefon trafigini isrof qilish; bitta kichik rasm esa katta ekranda xira chiqadi. HTML brauzerga **bir nechta variant** taklif qilish imkonini beradi — qaysi birini yuklashni brauzer o'zi tanlaydi.

## srcset va x-deskriptor (piksel zichligi)

Rasm har doim bir xil o'lchamda ko'rinsa (masalan, 200px logo), lekin "Retina" ekranlarda tiniqroq bo'lishi kerak bo'lsa:

```html
<img src="logo-200.png"
     srcset="logo-200.png 1x, logo-400.png 2x"
     alt="Respect logotipi" width="200" height="80">
```

Oddiy ekran `1x` ni, piksel zichligi ikki baravar ekran `2x` ni yuklaydi. `src` — srcset ni bilmaydigan eski brauzerlar uchun.

## srcset va w-deskriptor + sizes

Rasm eni ekranga qarab o'zgarsa (masalan, maqoladagi to'liq enli rasm), variantlarning **haqiqiy enini** `w` bilan yozamiz va `sizes` da rasm sahifada qancha joy egallashini aytamiz:

```html
<img src="manzara-800.jpg"
     srcset="manzara-400.jpg 400w, manzara-800.jpg 800w, manzara-1600.jpg 1600w"
     sizes="(max-width: 600px) 100vw, 50vw"
     alt="Chorvoq suv ombori">
```

`sizes` o'qilishi: "ekran 600px gacha bo'lsa, rasm ekranning to'liq enini (100vw) egallaydi, aks holda yarmini (50vw)". Brauzer shu hisob va ekran zichligiga qarab eng mos faylni tanlaydi.

## picture — format va kompozitsiya tanlash

`<picture>` ichida bir nechta `<source>` va oxirida majburiy `<img>` bo'ladi. Brauzer **birinchi mos keladigan** `source` ni oladi; hech biri mos kelmasa — `<img>`.

**1. Zamonaviy format, eski brauzerga zaxira:**

```html
<picture>
  <source srcset="rasm.avif" type="image/avif">
  <source srcset="rasm.webp" type="image/webp">
  <img src="rasm.jpg" alt="Toshkent shahri manzarasi">
</picture>
```

**2. Ekranga qarab boshqa kompozitsiya** ("art direction"): telefonda yaqinroq kesilgan rasm:

@demo 190
<picture>
  <source media="(max-width: 500px)" srcset="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><rect width='160' height='160' fill='%23f97316'/><text x='20' y='90' font-size='20' fill='white' font-family='sans-serif'>Tor ekran</text></svg>">
  <img src="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' width='420' height='140'><rect width='420' height='140' fill='%236366f1'/><text x='130' y='80' font-size='24' fill='white' font-family='sans-serif'>Keng ekran</text></svg>" alt="Ekran eniga qarab o'zgaradigan rasm">
</picture>
<p>Natija oynasi eni 500px dan kichik bo'lsa, boshqa rasm chiqadi.</p>
@end

::: warn alt faqat img da
`alt` `<source>` ga emas, `<picture>` ichidagi `<img>` ga yoziladi. `<img>` siz `<picture>` hech narsa ko'rsatmaydi.
:::

## Qaysi birini qachon

| Vazifa | Yechim |
|---|---|
| Bir xil o'lcham, tiniq ekranlar | `srcset` + `1x`, `2x` |
| Eni o'zgaruvchan rasm | `srcset` + `w` + `sizes` |
| Yangi format (AVIF/WebP) zaxira bilan | `<picture>` + `type` |
| Telefonda boshqa kesim | `<picture>` + `media` |

@task Retina logotip
Rasmga `srcset` qo'shing: `logo.png 1x, logo@2x.png 2x`.
--- html
<img src="logo.png" alt="Kompaniya logotipi" width="150" height="50">
--- yechim-html
<img src="logo.png" srcset="logo.png 1x, logo@2x.png 2x" alt="Kompaniya logotipi" width="150" height="50">
--- tekshir
img | @attr:srcset | ~logo@2x.png 2x
@end

@task WebP zaxira bilan
Rasmni `<picture>` ga o'rang va undan oldin `<source srcset="foto.webp" type="image/webp">` qo'shing.
--- html
<img src="foto.jpg" alt="Tog'dagi ko'l">
--- yechim-html
<picture>
  <source srcset="foto.webp" type="image/webp">
  <img src="foto.jpg" alt="Tog'dagi ko'l">
</picture>
--- tekshir
picture > source | @attr:type | =image/webp
picture > img | @attr:src | =foto.jpg
@end

@amaliyot Maqola rasmi
Maqola uchun to'liq moslashuvchan rasm tayyorlaymiz.
--- html
<img src="shahar-800.jpg" alt="Kechki Toshkent">
--- qadam
`srcset` ga uchta variant yozing: `shahar-400.jpg 400w`, `shahar-800.jpg 800w`, `shahar-1600.jpg 1600w`.
--- tekshir
img | @attr:srcset | ~shahar-1600.jpg 1600w
img | @attr:srcset | ~shahar-400.jpg 400w
--- qadam
`sizes` ni yozing: telefonda (`max-width: 600px`) `100vw`, qolganida `70vw`.
--- tekshir
img | @attr:sizes | ~100vw
img | @attr:sizes | ~70vw
--- qadam
Rasm sahifa pastida — `loading="lazy"` qo'shing.
--- tekshir
img | @attr:loading | =lazy
--- yechim-html
<img src="shahar-800.jpg"
     srcset="shahar-400.jpg 400w, shahar-800.jpg 800w, shahar-1600.jpg 1600w"
     sizes="(max-width: 600px) 100vw, 70vw"
     alt="Kechki Toshkent" loading="lazy">
@end

@test
? `srcset="a.png 1x, b.png 2x"` da `2x` nimani bildiradi?
+ Piksel zichligi ikki baravar ekran uchun
- Rasm ikki marta kattalashadi
- Ikkinchi rasm
- Rasm ikki marta yuklanadi
> Retina kabi zich ekranlar.

? `400w` deskriptori nimani bildiradi?
+ Rasm faylining haqiqiy eni 400 piksel
- Rasm sahifada 400px ko'rinadi
- Ekran eni 400px
- 400 ta rasm
> Faylning o'z eni.

? `sizes` nima uchun kerak?
+ Rasm sahifada qancha joy egallashini brauzerga aytish uchun
- Fayl hajmini cheklash uchun
- Rasmni kesish uchun
- Rasm formatini tanlash uchun
> Shunga qarab brauzer mos variantni tanlaydi.

? `<picture>` ichida qaysi element majburiy?
+ `<img>`
- `<source>`
- `<figcaption>`
- `<svg>`
> `<img>` siz hech narsa ko'rinmaydi.

? Brauzer `<picture>` dagi qaysi `source` ni oladi?
+ Birinchi mos keladiganini
- Oxirgisini
- Eng kattasini
- Hammasini
> Mos kelmasa — `<img>`.
@end
