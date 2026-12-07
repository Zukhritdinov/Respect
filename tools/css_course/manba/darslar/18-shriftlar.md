---
title: Shriftlar
module: Matn
goal: font-family, font-size, font-weight, font-style va font qisqa yozuvini ishlatish; @font-face va Google Fonts orqali veb-shrift ulash.
mdn: Learn_web_development/Core/Text_styling/Fundamentals, Learn_web_development/Core/Text_styling/Web_fonts, Web/CSS/font-family, Web/CSS/font-weight, Web/CSS/@font-face, Web/CSS/font
---
Saytdagi ma'lumotning katta qismi — matn. Shrift tanlash va uni to'g'ri sozlash sayt qanchalik "professional" ko'rinishini belgilaydi.

## font-family — shrift oilasi

```css
body {
  font-family: "Segoe UI", Roboto, Arial, sans-serif;
}
```

Bu **zaxira ro'yxati** (font stack): brauzer chapdan o'ngga qarab, foydalanuvchi kompyuterida **bor** birinchi shriftni oladi. Ro'yxat oxirida doim **umumiy oila** turishi kerak:

| Umumiy oila | Ko'rinishi | Misollar |
|---|---|---|
| `serif` | harflar uchida "oyoqchalar" bor | Times New Roman, Georgia |
| `sans-serif` | oyoqchasiz, zamonaviy | Arial, Helvetica, Roboto |
| `monospace` | har harf bir xil kenglikda | Consolas, Courier New |
| `cursive` | qo'lyozmaga o'xshash | Comic Sans MS |
| `system-ui` | operatsion tizimning o'z shrifti | Segoe UI, San Francisco |

Bo'sh joyli shrift nomi qo'shtirnoqqa olinadi: `"Times New Roman"`.

@demo 190
<p class="serif">Serif: Georgia — kitob va gazeta uslubi</p>
<p class="sans">Sans-serif: Arial — toza va zamonaviy</p>
<p class="mono">Monospace: Consolas — kod uchun</p>
<p class="sys">system-ui: tizimingiz shrifti</p>
--- css
p { font-size: 20px; margin: 6px 0; }

.serif { font-family: Georgia, "Times New Roman", serif; }
.sans  { font-family: Arial, Helvetica, sans-serif; }
.mono  { font-family: Consolas, "Courier New", monospace; }
.sys   { font-family: system-ui, sans-serif; }
@end

## font-size — o'lcham

```css
html { font-size: 100%; }  /* brauzer standarti, odatda 16px */
body { font-size: 1rem; }
h1 { font-size: 2.5rem; }
small { font-size: 0.875rem; }
```

9-darsda aytilganidek, shrift uchun `rem` eng yaxshi tanlov: foydalanuvchi brauzerda shriftni kattalashtirsa, sayt ham moslashadi. Kalit so'zlar ham bor: `small`, `medium`, `large`, `x-large`, `smaller`, `larger`.

## font-weight — qalinlik

`normal` (= 400), `bold` (= 700) yoki 100 dan 900 gacha son: 100 juda ingichka, 300 yengil, 400 oddiy, 500 o'rtacha, 600 yarim qalin, 700 qalin, 900 eng qalin.

::: info Qalinlik shriftning o'zida bo'lishi kerak
`font-weight: 300` faqat shriftning yengil varianti mavjud bo'lsa ishlaydi. Aks holda brauzer eng yaqinini oladi yoki "sun'iy" qalinlashtiradi. Google Fonts dan shrift ulaganda kerakli qalinliklarni tanlab olish shuning uchun muhim.
:::

## font-style va boshqalar

| Xossa | Qiymatlar |
|---|---|
| `font-style` | `normal`, `italic` (qiya) |
| `font-variant` | `small-caps` — kichik bosh harflar |
| `line-height` | qator balandligi: `1.5` |
| `font-stretch` | shrift kengligi (agar shriftda bo'lsa) |

## font — qisqa yozuv

```css
font: italic bold 1.25rem/1.5 Georgia, serif;
/*    uslub  qalinlik o'lcham/qator-balandligi  oila */
```

O'lcham va oila **majburiy**, ular eng oxirida turadi. `/` dan keyin qator balandligi.

## Veb-shriftlar

Foydalanuvchi kompyuterida yo'q shriftni ishlatish uchun shrift fayli saytga ulanadi.

### 1. Google Fonts (eng oson yo'l)

[fonts.google.com](https://fonts.google.com) da shriftni tanlaysiz, sayt sizga tayyor kod beradi:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
```

```css
body { font-family: "Inter", sans-serif; }
```

@demo 170
<h2 class="title">Montserrat sarlavha</h2>
<p class="text">Lora shriftidagi matn — Google Fonts dan internet orqali yuklandi. Internet bo'lmasa, zaxira shrift ko'rinadi.</p>
--- css
@import url("https://fonts.googleapis.com/css2?family=Lora:ital@0;1&family=Montserrat:wght@800&display=swap");

.title {
  font-family: "Montserrat", sans-serif;
  font-weight: 800;
  margin: 0 0 8px;
}

.text {
  font-family: "Lora", Georgia, serif;
  font-size: 18px;
  font-style: italic;
}
@end

(Misolda `<link>` o'rniga CSS ichidagi `@import` ishlatildi — u ham shu ishni qiladi, lekin sahifa yuklanishini biroz sekinlashtiradi, shuning uchun haqiqiy saytda `<link>` afzal.)

### 2. @font-face — o'z faylingiz

Shrift faylini (`.woff2` formati eng yaxshisi) loyihangizga qo'yib, uni o'zingiz e'lon qilasiz:

```css
@font-face {
  font-family: "MyFont";                 /* o'zingiz bergan nom */
  src: url("fonts/myfont.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;                    /* yuklanguncha zaxira shrift ko'rinsin */
}

body { font-family: "MyFont", sans-serif; }
```

Har bir qalinlik/uslub uchun alohida `@font-face` bloki yoziladi (yoki bitta "variable font" fayli hammasini qamrab oladi).

::: warn Kirill va o'zbek harflari
Shrift tanlaganda u kerakli harflarni qo'llab-quvvatlashini tekshiring: lotin yozuvidagi `oʻ`, `gʻ` va kirill yozuvi (`ў`, `қ`, `ғ`, `ҳ`). Google Fonts da "Language" filtri bor.
:::

@task Shrift sozlamalari
`h1` uchun: shrift oilasi `Georgia, serif`, o'lcham `36px`, qalinlik `700`. `.subtitle` uchun: `italic` uslub va `300` qalinlik.
--- html
<h1>Mening blogim</h1>
<p class="subtitle">Dasturlash haqida qaydlar</p>
--- css
--- yechim
h1 {
  font-family: Georgia, serif;
  font-size: 36px;
  font-weight: 700;
}

.subtitle {
  font-style: italic;
  font-weight: 300;
}
--- tekshir
h1 | font-family | Georgia, serif
h1 | font-size | 36px
h1 | font-weight | 700
.subtitle | font-style | italic
.subtitle | font-weight | 300
@end

@task font qisqa yozuvi
`.quote` uchun **bitta** `font` xossasi bilan: `italic`, o'lcham `20px`, qator balandligi `1.6`, oila `Georgia, serif`.
--- html
<blockquote class="quote">Bilim — eng katta boylik.</blockquote>
--- css
--- yechim
.quote {
  font: italic 20px/1.6 Georgia, serif;
}
--- tekshir
.quote | font-style | italic
.quote | font-size | 20px
.quote | line-height | 32px
.quote | font-family | Georgia, serif
@end

@amaliyot To'y taklifnomasi
Nafis to'y taklifnomasi: kelin-kuyov ismlari qo'lyozma shriftida, matn esa klassik serif shriftda. Google Fonts dan shrift ulashni va `font` qisqartmasini mashq qilamiz.
--- html
<div class="invite">
  <p class="top">Sizni to'yimizga taklif qilamiz</p>
  <h1 class="names">Jasur &amp; Madina</h1>
  <p class="date">20-iyun, soat 18:00</p>
  <p>"Navro'z" to'yxonasi, Toshkent shahri</p>
</div>
--- css
/* 1-qadam: Google Fonts shriftini shu yerda @import bilan ulang */

.invite {
  max-width: 360px;
  padding: 24px;
  text-align: center;
  background: #fff7ed;
  border: 1px solid #fed7aa;
}
--- qadam
CSS boshida Google Fonts dan shrift ulang:
`@import url("https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap");`
Ismlar (`.names`) uchun `font-family: "Great Vibes", cursive` va `font-size: 48px`. (Internet bo'lmasa ham `cursive` zaxira shrifti ishlaydi.)
--- tekshir
.names | font-family | ~Great Vibes
.names | font-size | 48px
--- qadam
Butun taklifnoma (`.invite`) matni uchun **bitta** `font` qisqartmasi yozing: `font: italic 18px/1.6 Georgia, serif`.
--- tekshir
.invite | font-style | italic
.invite | font-size | 18px
.invite | font-family | Georgia, serif
--- qadam
Sana (`.date`) qalin (`font-weight: 700`), qiya bo'lmasin (`font-style: normal`), `22px` va `#9d174d` rangda bo'lsin.
--- tekshir
.date | font-weight | 700
.date | font-style | normal
.date | font-size | 22px
.date | color | #9d174d
--- yechim
@import url("https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap");

.invite {
  max-width: 360px;
  padding: 24px;
  text-align: center;
  background: #fff7ed;
  border: 1px solid #fed7aa;
  font: italic 18px/1.6 Georgia, serif;
}

.names {
  font-family: "Great Vibes", cursive;
  font-size: 48px;
  font-weight: normal;
}

.date {
  font-weight: 700;
  font-style: normal;
  font-size: 22px;
  color: #9d174d;
}
@end

@test
? `font-family: "Open Sans", Arial, sans-serif;` dagi `sans-serif` nima uchun?
- birinchi tanlanadigan shrift
+ oldingi shriftlar topilmasa ishlatiladigan umumiy oila
- shriftni qalin qiladi
- xato, uni olib tashlash kerak
> Ro'yxat oxiriga doim umumiy oila (`serif`, `sans-serif`, `monospace`...) yoziladi.

? Nega `"Open Sans"` qo'shtirnoqda yoziladi?
- hamma shrift nomlari qo'shtirnoqda yoziladi
+ nomida bo'sh joy borligi uchun
- Google shrifti bo'lgani uchun
- qo'shtirnoq shriftni yuklaydi
> Bo'sh joyli nomlarni qo'shtirnoqqa olish tavsiya etiladi.

? `font-weight: 700` nimaga teng?
- `normal`
+ `bold`
- `lighter`
- `italic`
> 400 — normal, 700 — bold.

? `font: italic bold 16px/1.5 Arial, sans-serif;` da `1.5` nima?
- shrift o'lchami
+ qator balandligi (`line-height`)
- harflar orasidagi masofa
- qalinlik
> Qisqartmada `o'lcham/qator-balandligi` slash bilan yoziladi.

? `font` qisqartmasida qaysi ikki qiymat majburiy?
- `font-style` va `font-weight`
+ `font-size` va `font-family`
- `font-weight` va `font-size`
- `line-height` va `font-family`
> Ikkalasidan biri bo'lmasa, butun deklaratsiya bekor bo'ladi.
@end
