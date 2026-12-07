---
title: Rasmlar
module: Havolalar va media
goal: img elementi bilan rasm qo'yish, alt matnini to'g'ri yozish, width/height va loading="lazy" vazifasini bilish, figure va figcaption bilan izohli rasm yaratish.
mdn: Learn_web_development/Core/Structuring_content/HTML_images, Web/HTML/Element/img, Web/HTML/Element/figure
---
Rasm `<img>` elementi bilan qo'yiladi. U **bo'sh** element (yopuvchi tegi yo'q), ikki muhim atributi bor:

```html
<img src="mushuk.jpg" alt="Deraza oldida uxlab yotgan kulrang mushuk">
```

- `src` (source) — rasm fayli manzili (nisbiy yoki mutlaq);
- `alt` (alternative) — rasmning **matnli tavsifi**.

@demo 200
<img src="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='120'><rect width='240' height='120' rx='12' fill='%230ea5e9'/><circle cx='60' cy='60' r='30' fill='%23fde047'/><text x='105' y='68' font-size='22' fill='white' font-family='sans-serif'>Quyosh</text></svg>" alt="Ko'k fonda sariq quyosh va 'Quyosh' yozuvi">
<p>Pastdagi rasm yuklanmadi — o'rnida alt matni ko'rinadi:</p>
<img src="yoq-rasm.jpg" alt="Bu yerda daryo manzarasi bo'lishi kerak edi">
@end

## alt nima uchun shart

- **Ko'zi ojiz** foydalanuvchilarning ekran o'quvchi dasturi rasmni alt matni orqali "o'qiydi".
- Rasm **yuklanmasa**, o'rnida alt matni chiqadi.
- **Qidiruv tizimlari** rasm mazmunini alt dan biladi.

Yaxshi alt rasmda **nima** borligini qisqa aytadi: "Toshkent teleminorasi kechqurun". "rasm", "foto", "img123" — yomon alt.

::: info Bezak rasmlari
Agar rasm faqat bezak bo'lsa (chiziq, fon naqshi), `alt=""` (bo'sh) yozing — ekran o'quvchi uni tashlab ketadi. `alt` ni umuman yozmaslik esa xato.
:::

## width va height

```html
<img src="logo.png" alt="Respect logotipi" width="200" height="80">
```

O'lchamlarni (piksellarda, birliksiz) yozish foydali: brauzer rasm yuklanmasdan oldin uning joyini band qiladi va sahifa "sakramaydi". Rasm o'lchamini ko'rinish uchun o'zgartirish — CSS ishi.

## loading="lazy"

`loading="lazy"` — rasm faqat foydalanuvchi unga yaqin aylantirganda yuklanadi. Uzun sahifalarda trafik va vaqtni tejaydi. Sahifaning eng tepasidagi asosiy rasmga qo'ymang.

## figure va figcaption

Izohli rasm (yoki diagramma, kod) uchun: `<figure>` — o'ram, `<figcaption>` — izoh.

@demo 230
<figure>
  <img src="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='110'><rect width='200' height='110' fill='%2322c55e'/><polygon points='20,100 80,30 140,100' fill='%23166534'/><polygon points='90,100 140,45 190,100' fill='%2315803d'/></svg>" alt="Yashil fonda ikkita tog' cho'qqisi" width="200" height="110">
  <figcaption>1-rasm. Chimyon tog'lari (sxema).</figcaption>
</figure>
@end

## Rasm formatlari

| Format | Qachon |
|---|---|
| JPEG (`.jpg`) | fotosuratlar |
| PNG (`.png`) | shaffof fon, aniq chiziqlar, skrinshot |
| WebP / AVIF | zamonaviy, hajmi kichik — fotosurat ham, grafika ham |
| SVG (`.svg`) | logotip, ikonka — har qanday o'lchamda tiniq |

@task Alt matni
Ikkala rasmga ham ma'noli `alt` yozing: birinchisi — mahsulot rasmi, ikkinchisi — faqat bezak (unga bo'sh `alt=""`).
--- html
<img src="choynak.jpg">
<img src="chiziq.png">
--- yechim-html
<img src="choynak.jpg" alt="Oq chinni choynak">
<img src="chiziq.png" alt="">
--- tekshir
img[src="choynak.jpg"] | @attr:alt | !yo'q
img[src="choynak.jpg"] | @attr:alt | !
img[src="chiziq.png"] | @attr:alt | =
@end

@task Izohli rasm
Rasmni `<figure>` ga o'rang va ostiga `<figcaption>` bilan izoh qo'shing: **Registon maydoni**.
--- html
<img src="registon.jpg" alt="Samarqanddagi Registon maydoni" width="300" height="200">
--- yechim-html
<figure>
  <img src="registon.jpg" alt="Samarqanddagi Registon maydoni" width="300" height="200">
  <figcaption>Registon maydoni</figcaption>
</figure>
--- tekshir
figure img | @bor | ha
figure figcaption | @matn | =Registon maydoni
@end

@amaliyot Galereya
Uchta rasmdan iborat kichik galereya yasaymiz.
--- html
<h2>Galereya</h2>
--- qadam
Uchta `<img>` qo'shing (fayl nomlari istalgan), hammasida bo'sh bo'lmagan `alt` bo'lsin.
--- tekshir
img[alt]:not([alt=""]) | @soni | 3
--- qadam
Hamma rasmlarga `loading="lazy"` qo'shing.
--- tekshir
img[loading="lazy"] | @soni | 3
--- qadam
Rasmlarga `width="200"` va `height="150"` bering.
--- tekshir
img[width="200"][height="150"] | @soni | 3
--- yechim-html
<h2>Galereya</h2>
<img src="buxoro.jpg" alt="Buxorodagi Minorai Kalon" loading="lazy" width="200" height="150">
<img src="xiva.jpg" alt="Xivadagi Ichan qal'a devorlari" loading="lazy" width="200" height="150">
<img src="samarqand.jpg" alt="Samarqanddagi Shohi Zinda" loading="lazy" width="200" height="150">
@end

@test
? Rasm fayli manzili qaysi atributda?
+ `src`
- `href`
- `alt`
- `file`
> source — manba.

? `alt` atributi nima uchun kerak?
+ Rasm mazmunini matn bilan tushuntirish uchun
- Rasmni kattalashtirish uchun
- Rasmni havolaga aylantirish uchun
- Rasmni yashirish uchun
> Ekran o'quvchilar, yuklanmagan rasm va qidiruv tizimlari uchun.

? Faqat bezak bo'lgan rasm uchun to'g'ri yozuv?
+ `alt=""`
- `alt` umuman yozilmaydi
- `alt="rasm"`
- `alt="bezak rasm fayli"`
> Bo'sh alt ekran o'quvchiga "bu rasmni o'tkazib yubor" deydi.

? `loading="lazy"` nima qiladi?
+ Rasmni unga yaqinlashganda yuklaydi
- Rasmni sekin ko'rsatadi (animatsiya)
- Rasm sifatini pasaytiradi
- Rasmni keshdan o'chiradi
> Sahifa tezroq ochiladi, trafik tejaladi.

? Rasm izohi uchun qaysi juftlik?
+ `<figure>` va `<figcaption>`
- `<img>` va `<caption>`
- `<picture>` va `<title>`
- `<div>` va `<label>`
> `<caption>` — jadval sarlavhasi.
@end
