---
title: Qiymatlar va o'lchov birliklari
module: Qiymatlar va birliklar
goal: Absolyut (px) va nisbiy (em, rem, %, vw, vh, ch) birliklarni farqlash va qaysi joyda qaysi birini ishlatishni bilish.
mdn: Learn_web_development/Core/Styling_basics/Values_and_units, Web/CSS/length, Web/CSS/percentage, Web/CSS/CSS_values_and_units
---
CSS da har bir xossa ma'lum turdagi qiymat qabul qiladi: rang, son, uzunlik, foiz, kalit so'z (`auto`, `bold`)… Bu darsda eng ko'p ishlatiladigan tur — **uzunlik** (length) bilan tanishamiz.

## Absolyut birliklar

| Birlik | Ma'nosi |
|---|---|
| `px` | piksel — ekrandagi asosiy birlik |
| `cm`, `mm`, `in`, `pt` | santimetr, millimetr, dyuym, punkt — asosan chop etish uchun |

`px` — o'lchami hech narsaga bog'liq emas, oldindan aytib bo'ladi. Chegaralar, soyalar, kichik bezaklar uchun qulay.

## Nisbiy birliklar

Nisbiy birliklar boshqa narsaga — shrift o'lchamiga yoki ekran o'lchamiga — bog'liq.

| Birlik | Nimaga nisbatan |
|---|---|
| `em` | **shu elementning** shrift o'lchami (`font-size` da esa — ota-onaniki) |
| `rem` | **ildiz** (`html`) elementning shrift o'lchami — odatda 16px |
| `%` | ota-ona o'lchamiga (xossaga qarab: kenglik, shrift…) |
| `vw` / `vh` | ko'rish oynasi (viewport) kengligi / balandligining 1% i |
| `dvh` | mobil brauzer panellarini hisobga olgan "dinamik" balandlik |
| `vmin` / `vmax` | `vw` va `vh` ning kichigi / kattasi |
| `ch` | `0` raqamining kengligi — matn kengligini cheklash uchun |
| `lh` | elementning qator balandligi |

## em va rem farqi

`em` **ota-onaga bog'liq va to'planadi**: ichma-ich elementlarda har biri oldingisiga ko'paytiriladi. `rem` esa doim `html` ga bog'liq — oldindan aytib bo'ladi.

@demo 230
<div class="em-box">
  em: 1.3em
  <div class="em-box">
    ichida yana 1.3em
    <div class="em-box">yana… o'sib ketdi!</div>
  </div>
</div>
<div class="rem-box">
  rem: 1.3rem
  <div class="rem-box">
    ichida yana 1.3rem
    <div class="rem-box">hammasi bir xil</div>
  </div>
</div>
--- css
.em-box {
  font-size: 1.3em;
  border-left: 3px solid tomato;
  padding-left: 8px;
}

.rem-box {
  font-size: 1.3rem;
  border-left: 3px solid royalblue;
  padding-left: 8px;
}
@end

::: tip Qaysi birini qachon ishlatish
- **Shrift o'lchami** — `rem`. Foydalanuvchi brauzer sozlamalarida shriftni kattalashtirsa, butun sayt mutanosib kattalashadi (px da bu ishlamaydi).
- **Tugma ichki chekinishi** — `em`: tugma shrifti kattalashsa, padding ham mos ravishda o'sadi.
- **Chegara, soya** — `px`.
- **Matn ustuni kengligi** — `ch`: `max-width: 65ch` — qulay o'qiladigan qator uzunligi.
- **Butun ekranli blok** — `100vh` yoki `100dvh`.
:::

## Foizlar

Foiz nimaga nisbatan bo'lishi xossaga bog'liq: `width: 50%` — ota-ona kengligining yarmi; `font-size: 120%` — ota-ona shriftining 1.2 hissasi.

@demo 170
<div class="outer">
  <div class="inner">50% kenglik</div>
  <div class="inner wide">80% kenglik</div>
</div>
--- css
.outer {
  width: 300px;
  background: #e2e8f0;
  padding: 8px;
}

.inner {
  width: 50%;
  background: teal;
  color: white;
  margin-bottom: 6px;
  padding: 4px;
}

.wide {
  width: 80%;
}
@end

Natija oynasini toraytirsangiz o'zgarmaydi — chunki `.outer` qat'iy `300px`. Uni `width: 80%` ga almashtirib, oynani o'zgartirib ko'ring.

## Viewport birliklari

@demo 160
<div class="hero">50vw kenglik, 25vh balandlik</div>
--- css
.hero {
  width: 50vw;
  height: 25vh;
  background: linear-gradient(135deg, #6366f1, #ec4899);
  color: white;
  display: grid;
  place-items: center;
  border-radius: 12px;
}
@end

Bu misol natija oynasi (iframe) o'lchamiga bog'liq: oynani kengaytirsangiz, blok ham kattalashadi.

## Birliksiz sonlar

Ba'zi xossalar birliksiz son oladi: `line-height: 1.5` (shrift o'lchamining 1.5 hissasi), `opacity: 0.5`, `z-index: 10`, `flex-grow: 1`. Nol uzunlikda birlik yozish shart emas: `margin: 0`.

::: error Birlik va son orasida bo'sh joy bo'lmaydi
`16 px` — xato, `16px` — to'g'ri. Shuningdek, nol bo'lmagan uzunlikda birlik majburiy: `width: 200` ishlamaydi.
:::

@task rem va em
`h1` shrifti `2rem` bo'lsin. `.btn` ning shrifti `1.25rem`, ichki chekinishi (`padding`) esa `0.5em 1em` bo'lsin.
--- html
<h1>Sarlavha</h1>
<button class="btn">Tugma</button>
--- css
--- yechim
h1 {
  font-size: 2rem;
}

.btn {
  font-size: 1.25rem;
  padding: 0.5em 1em;
}
--- tekshir
h1 | font-size | 32px
.btn | font-size | 20px
.btn | padding-top | 10px
.btn | padding-left | 20px
@end

@task O'qish uchun qulay ustun
`.text` ning maksimal kengligi (`max-width`) `40ch` bo'lsin, qator balandligi (`line-height`) birliksiz `1.6`.
--- html
<p class="text">CSS — veb-sahifalarning ko'rinishini belgilaydigan til. Juda uzun qatorlarni o'qish qiyin: ko'z keyingi qator boshini topa olmaydi. Shuning uchun matn ustuni kengligini cheklash foydali.</p>
--- css
--- yechim
.text {
  max-width: 40ch;
  line-height: 1.6;
}
--- tekshir
.text | max-width | 40ch
.text | line-height | 25.6px
@end

@amaliyot O'lchamli tugmalar
Uch o'lchamdagi tugma (kichik, o'rta, katta) yasaymiz. Sir shundaki, ichki chekinish va burchak radiusini `em` da yozsak, har bir tugmaga faqat `font-size` berish yetadi — qolgani o'zi moslashadi.
--- html
<div class="row">
  <button class="btn sm">Kichik</button>
  <button class="btn md">O'rta</button>
  <button class="btn lg">Katta</button>
</div>
<div class="card">Bu kartochka kengligi rem da berilgan</div>
--- css
.btn {
  border: none;
  background: #4f46e5;
  color: white;
  cursor: pointer;
}

.card {
  margin-top: 16px;
  padding: 12px;
  background: #eef2ff;
}
--- qadam
O'lchamlarni bering: `.sm` — `12px`, `.md` — `16px`, `.lg` — `22px`.
--- tekshir
.sm | font-size | 12px
.md | font-size | 16px
.lg | font-size | 22px
--- qadam
Endi faqat `.btn` ga `padding: 0.5em 1em` va `border-radius: 0.5em` yozing. Natijada katta tugmaning chap chekinishi `22px`, kichigining yuqori chekinishi `6px` bo'lishi kerak — `em` shrift o'lchamiga ko'paytiriladi.
--- tekshir
.lg | padding-left | 22px
.sm | padding-top | 6px
.lg | border-top-left-radius | 11px
--- qadam
Kartochka kengligini `20rem` qiling. `rem` — sahifa ildizining (`html`) shrift o'lchamiga nisbatan, standart 16px bo'lgani uchun natija `320px`.
--- tekshir
.card | width | 320px
--- yechim
.btn {
  border: none;
  background: #4f46e5;
  color: white;
  cursor: pointer;
  padding: 0.5em 1em;
  border-radius: 0.5em;
}

.sm { font-size: 12px; }
.md { font-size: 16px; }
.lg { font-size: 22px; }

.card {
  margin-top: 16px;
  padding: 12px;
  background: #eef2ff;
  width: 20rem;
}
@end

@test
? Ota elementning `font-size` i `20px`. Farzandda `font-size: 1.5em`. Natija?
- 15px
- 24px
+ 30px
- 1.5px
> `em` ota-ona shriftiga ko'paytiriladi: 20 × 1.5 = 30px.

? `rem` qaysi elementning shrift o'lchamiga nisbatan?
- ota elementning
+ ildiz `html` elementining
- `body` ning
- brauzer oynasining
> `r` — root (ildiz). Shuning uchun `rem` ichma-ich elementlarda ham o'zgarmaydi.

? `50vw` nimani anglatadi?
- ota element kengligining yarmi
+ brauzer oynasi kengligining yarmi
- 50 piksel
- ekran balandligining yarmi
> `vw` — viewport width'ning 1% i; `vh` — balandlikniki.

? `width: 50%` nimaga nisbatan hisoblanadi?
+ ota-ona (konteyner) kengligiga
- elementning o'z mazmuniga
- brauzer oynasiga
- shrift o'lchamiga
> Foiz kenglik uchun konteynerning kengligidan olinadi.

? Qaysi qiymat birliksiz yozilishi mumkin?
- `width: 100`
- `margin: 20`
+ `line-height: 1.5`
- `font-size: 16`
> `line-height` uchun birliksiz son — shrift o'lchamiga ko'paytiruvchi. `0` dan boshqa uzunliklar birliksiz yozilmaydi.
@end
