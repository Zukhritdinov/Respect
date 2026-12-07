---
title: O'lchamlar, overflow va rasmlar
module: Quti modeli
goal: width/height ni min-, max- bilan cheklash, aspect-ratio, sig'may qolgan mazmunni overflow bilan boshqarish va rasmlarni object-fit bilan joylashtirish.
mdn: Learn_web_development/Core/Styling_basics/Sizing, Learn_web_development/Core/Styling_basics/Overflow, Web/CSS/aspect-ratio, Web/CSS/object-fit, Web/CSS/overflow
---
## Ichki va tashqi o'lcham

Element o'lchami ikki manbadan keladi:

- **Ichki o'lcham** (intrinsic) — mazmunning o'zidan: rasmning asl o'lchami, matn uzunligi.
- **Tashqi o'lcham** (extrinsic) — siz bergan `width`, `height`.

Blok element odatda kengligi bo'yicha ota-onani to'ldiradi, balandligi esa mazmuniga qarab o'sadi. Balandlikni qat'iy berish xavfli — matn ko'paysa, sig'may qoladi.

## min- va max- o'lchamlar

| Xossa | Vazifasi |
|---|---|
| `min-width` / `min-height` | bundan **kichik** bo'lmasin |
| `max-width` / `max-height` | bundan **katta** bo'lmasin |

```css
.container { max-width: 1100px; }  /* katta ekranda cho'zilib ketmasin */
.card { min-height: 200px; }       /* kamida 200px, mazmun ko'p bo'lsa o'sadi */
img { max-width: 100%; }           /* rasm konteynerdan chiqib ketmasin */
```

`height` o'rniga `min-height` — bu muhim odat: blok kamida kerakli balandlikda bo'ladi, lekin mazmun ko'paysa, o'sishi mumkin.

## Kalit so'zli o'lchamlar

| Qiymat | Ma'nosi |
|---|---|
| `auto` | brauzer o'zi hisoblaydi (standart) |
| `fit-content` | mazmunga yetarlicha, lekin ota-onadan oshmasdan |
| `min-content` | eng uzun so'z sig'adigan eng tor kenglik |
| `max-content` | matn bitta qatorga sig'adigan kenglik |

@demo 210
<div class="w auto">auto: ota-onaning butun kengligi</div>
<div class="w fit">fit-content: matn uzunligicha</div>
<div class="w min">min-content: eng tor kenglik</div>
--- css
.w {
  background: #e0e7ff;
  border: 2px solid #6366f1;
  padding: 6px 10px;
  margin-bottom: 8px;
}

.auto { width: auto; }
.fit  { width: fit-content; }
.min  { width: min-content; }
@end

## aspect-ratio — nisbat

`aspect-ratio` kenglik va balandlik nisbatini beradi. Kenglik o'zgarsa, balandlik o'zi moslashadi:

@demo 200
<div class="ratio wide">16 / 9</div>
<div class="ratio square">1 / 1</div>
--- css
.ratio {
  display: inline-grid;
  place-items: center;
  vertical-align: top;
  margin-right: 10px;
  background: linear-gradient(135deg, #14b8a6, #0ea5e9);
  color: white;
  font-weight: bold;
  border-radius: 10px;
}

.wide   { width: 260px; aspect-ratio: 16 / 9; }
.square { width: 140px; aspect-ratio: 1; }
@end

Video joyi, kvadrat kartochkalar, avatarlar uchun juda qulay.

## overflow — sig'magan mazmun

Mazmun qutiga sig'masa, u **tashqariga chiqib ketadi** (standart `overflow: visible`). Buni boshqarish:

| Qiymat | Natija |
|---|---|
| `visible` | chiqib ketadi (standart) |
| `hidden` | ortiqchasi kesiladi |
| `scroll` | doim aylantirish paneli |
| `auto` | kerak bo'lganda aylantirish paneli |
| `clip` | `hidden` ga o'xshaydi, lekin dastur bilan ham aylantirib bo'lmaydi |

`overflow-x` va `overflow-y` alohida ham beriladi.

@demo 200
<div class="o visible">visible: Bu matn juda uzun va qutiga sig'maydi, shuning uchun pastga chiqib ketadi.</div>
<div class="o hidden">hidden: Bu matn juda uzun va qutiga sig'maydi, shuning uchun kesiladi.</div>
<div class="o auto">auto: Bu matn juda uzun va qutiga sig'maydi, shuning uchun aylantirish paneli paydo bo'ladi.</div>
--- css
.o {
  display: inline-block;
  vertical-align: top;
  width: 150px;
  height: 80px;
  margin-right: 10px;
  border: 2px solid #475569;
  padding: 6px;
  font-size: 14px;
}

.visible { overflow: visible; }
.hidden  { overflow: hidden; }
.auto    { overflow: auto; }
@end

### Uzun matnni "…" bilan qisqartirish

```css
.title {
  white-space: nowrap;      /* bitta qatorda */
  overflow: hidden;         /* ortiqchasini kes */
  text-overflow: ellipsis;  /* oxiriga … qo'y */
}
```

Bir necha qatordan keyin kesish uchun: `display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;` yoki zamonaviy `line-clamp: 3`.

## Rasmlar: object-fit

`img` ga kenglik va balandlik bersangiz, rasm **cho'zilib** buziladi. `object-fit` buni hal qiladi — xuddi `background-size` kabi:

@demo 190
<img class="i fill" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='100'%3E%3Crect width='200' height='100' fill='%23fde68a'/%3E%3Ccircle cx='100' cy='50' r='40' fill='%23dc2626'/%3E%3C/svg%3E" alt="">
<img class="i cover" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='100'%3E%3Crect width='200' height='100' fill='%23fde68a'/%3E%3Ccircle cx='100' cy='50' r='40' fill='%23dc2626'/%3E%3C/svg%3E" alt="">
<img class="i contain" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='100'%3E%3Crect width='200' height='100' fill='%23fde68a'/%3E%3Ccircle cx='100' cy='50' r='40' fill='%23dc2626'/%3E%3C/svg%3E" alt="">
<p>chapdan: fill (cho'zilgan), cover, contain</p>
--- css
.i {
  width: 130px;
  height: 130px;
  border: 2px solid #334155;
  background: #e2e8f0;
  margin-right: 6px;
}

.fill    { object-fit: fill; }
.cover   { object-fit: cover; }
.contain { object-fit: contain; }
@end

::: tip Har bir loyihada rasm uchun
```css
img {
  max-width: 100%;
  height: auto;
  display: block;
}
```
`display: block` — rasm ostidagi kichik "tushuntirib bo'lmas" bo'shliqni yo'qotadi (inline element matn tayanch chizig'ida turgani uchun paydo bo'ladi).
:::

@task Moslashuvchan konteyner
`.container` ning kengligi maksimal `500px` bo'lsin, minimal balandligi `120px`.
--- html
<div class="container">Konteyner</div>
--- css
.container {
  background: #ecfeff;
  border: 2px solid #06b6d4;
  padding: 10px;
}
--- yechim
.container {
  background: #ecfeff;
  border: 2px solid #06b6d4;
  padding: 10px;
  max-width: 500px;
  min-height: 120px;
}
--- tekshir
.container | max-width | 500px
.container | min-height | 120px
@end

@task Kvadrat rasm
`.thumb` rasmi `150px` kenglikda, `aspect-ratio: 1` (kvadrat) bo'lsin va cho'zilmasdan qutini qoplasin (`object-fit: cover`).
--- html
<img class="thumb" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='120'%3E%3Crect width='300' height='120' fill='%23a7f3d0'/%3E%3Ccircle cx='150' cy='60' r='45' fill='%230f766e'/%3E%3C/svg%3E" alt="">
--- css
.thumb {
  border-radius: 12px;
}
--- yechim
.thumb {
  border-radius: 12px;
  width: 150px;
  aspect-ratio: 1;
  object-fit: cover;
}
--- tekshir
.thumb | width | 150px
.thumb | height | 150px
.thumb | object-fit | cover
@end

@task Uzun sarlavhani qisqartirish
`.title` bitta qatorda tursin, sig'maganda oxiri `…` bilan kesilsin.
--- html
<h3 class="title">Bu juda uzun sarlavha va u kichik qutiga sig'maydi, shuning uchun qisqartirilishi kerak</h3>
--- css
.title {
  width: 260px;
  background: #fef9c3;
  padding: 6px;
}
--- yechim
.title {
  width: 260px;
  background: #fef9c3;
  padding: 6px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
--- tekshir
.title | white-space | nowrap
.title | overflow-x | hidden
.title | text-overflow | ellipsis
@end

@amaliyot Instagram post
Ijtimoiy tarmoqdagi post kartochkasi: rasm har doim kvadrat, uzun izoh bitta qatorda "…" bilan kesiladi, sharhlar esa kichik aylantiriladigan oynada.
--- html
<div class="post">
  <img class="photo" alt="Quyosh"
    src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='600' height='300'><rect width='600' height='300' fill='%23f59e0b'/><circle cx='300' cy='150' r='90' fill='%23fff7ed'/></svg>">
  <p class="caption"><b>sayohatchi_uz</b> Samarqanddagi quyosh botishi — hayotimdagi eng go'zal manzaralardan biri bo'ldi, albatta yana boraman!</p>
  <div class="comments">
    <p>Ajoyib surat! 😍</p>
    <p>Qaysi joydan olingan?</p>
    <p>Registon yonidanmi?</p>
    <p>Men ham borishni xohlayman</p>
    <p>Rang juda chiroyli chiqibdi</p>
  </div>
</div>
--- css
.post {
  width: 280px;
  border: 1px solid #e5e7eb;
  font-family: sans-serif;
  font-size: 14px;
}

.caption,
.comments {
  padding: 0 10px;
}
--- qadam
Rasm (`.photo`) post kengligini to'ldirsin (`width: 100%`), `display: block`, har doim kvadrat bo'lsin (`aspect-ratio: 1 / 1`) va cho'zilmasdan kesilsin (`object-fit: cover`).
--- tekshir
.photo | width | 100%
.photo | display | block
.photo | aspect-ratio | 1 / 1
.photo | object-fit | cover
--- qadam
Izoh (`.caption`) bitta qatorda qolsin va sig'maganini "…" bilan kessin: `white-space: nowrap`, `overflow: hidden`, `text-overflow: ellipsis`.
--- tekshir
.caption | white-space | nowrap
.caption | overflow-x | hidden
.caption | text-overflow | ellipsis
--- qadam
Sharhlar oynasi (`.comments`) balandligi `80px` dan oshmasin (`max-height`), ortiqchasi aylantirilsin: `overflow-y: auto`.
--- tekshir
.comments | max-height | 80px
.comments | overflow-y | auto
--- yechim
.post {
  width: 280px;
  border: 1px solid #e5e7eb;
  font-family: sans-serif;
  font-size: 14px;
}

.photo {
  display: block;
  width: 100%;
  aspect-ratio: 1 / 1;
  object-fit: cover;
}

.caption,
.comments {
  padding: 0 10px;
}

.caption {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.comments {
  max-height: 80px;
  overflow-y: auto;
}
@end

@test
? `max-width: 600px` nima qiladi?
- kenglikni doim 600px qiladi
+ element 600px dan kengayib ketmasligini ta'minlaydi
- kenglik kamida 600px bo'ladi
- faqat rasmlarga ishlaydi
> `max-width` yuqori chegara; tor ekranda element undan ham kichrayishi mumkin.

? `overflow: hidden` nima qiladi?
+ quti chegarasidan chiqqan mazmunni kesib, yashiradi
- mazmunni kichraytiradi
- aylantirish chizig'ini doim ko'rsatadi
- elementni yashiradi
> `auto` — kerak bo'lsa scroll, `scroll` — har doim scroll, `hidden` — kesish.

? `text-overflow: ellipsis` ishlashi uchun yana nimalar kerak?
- faqat `width`
+ `white-space: nowrap` va `overflow: hidden`
- `display: inline`
- `font-size`
> Uchala xossa birga ishlaydi: bitta qator, kesish, "…".

? `aspect-ratio: 16 / 9` nima beradi?
- shrift nisbati
+ kenglik va balandlik nisbatini 16:9 da saqlaydi
- rasm sifatini o'zgartiradi
- 16px va 9px o'lcham
> Kenglik berilsa, balandlik avtomatik hisoblanadi.

? `object-fit: cover` qaysi elementlarga ishlaydi?
- barcha `div` larga
+ `<img>` va `<video>` kabi almashtiriladigan elementlarga
- faqat fon rasmlariga
- matnga
> Fon rasmi uchun buning o'xshashi `background-size: cover`.
@end
