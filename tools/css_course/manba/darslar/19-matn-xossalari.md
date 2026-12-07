---
title: Matnni bezash
module: Matn
goal: Matnni tekislash, qator va harf oralig'i, bezak chiziqlari, harf registri, soya va so'z ko'chirishni boshqarish.
mdn: Learn_web_development/Core/Text_styling/Fundamentals, Web/CSS/text-align, Web/CSS/line-height, Web/CSS/text-decoration, Web/CSS/text-shadow, Web/CSS/white-space
---
## Tekislash: text-align

`text-align` blok **ichidagi** matn va inline elementlarni gorizontal tekislaydi: `left`, `right`, `center`, `justify` (ikki chetga), shuningdek mantiqiy `start` / `end`.

::: info text-align blokning o'zini markazlamaydi
`text-align: center` blokning **ichidagi** matnni markazga qo'yadi, blokning o'zini emas. Blokni markazga qo'yish — `margin: 0 auto` (13-dars) yoki flex/grid.
:::

## Qator balandligi: line-height

Qatorlar orasidagi masofa matn o'qilishiga eng ko'p ta'sir qiladigan xossa. Asosiy matn uchun **1.5–1.7**, sarlavhalar uchun **1.1–1.3** yaxshi. Birliksiz son ishlating — u har bir elementning o'z shrift o'lchamiga ko'paytiriladi.

@demo 230
<p class="tight">line-height: 1 — qatorlar bir-biriga yopishib qolgan, o'qish qiyin. Ko'z keyingi qatorni topishga qiynaladi.</p>
<p class="good">line-height: 1.6 — qatorlar orasida yetarli havo bor, matn bemalol o'qiladi. Bu odatiy tanlov.</p>
--- css
p {
  max-width: 420px;
  font-size: 16px;
  background: #f8fafc;
  padding: 8px;
}

.tight { line-height: 1; }
.good  { line-height: 1.6; }
@end

## Oraliqlar

| Xossa | Vazifasi |
|---|---|
| `letter-spacing` | harflar orasidagi masofa: `0.05em`, `2px`, manfiy ham bo'ladi |
| `word-spacing` | so'zlar orasidagi masofa |
| `text-indent` | birinchi qator chekinishi (xat boshi): `2em` |

`letter-spacing` ko'pincha katta harfli kichik sarlavhalar bilan ishlatiladi.

## Harf registri: text-transform

`uppercase` — BARCHASI KATTA, `lowercase` — barchasi kichik, `capitalize` — Har So'z Bosh Harf Bilan. HTML dagi matn o'zgarmaydi, faqat ko'rinishi.

## Bezak chiziqlari: text-decoration

```css
text-decoration: underline;                 /* tagiga chiziq */
text-decoration: line-through;              /* ustidan chiziq */
text-decoration: none;                      /* havolalardagi chiziqni olib tashlash */
text-decoration: underline wavy crimson 2px;/* chiziq turi, rangi, qalinligi */
text-underline-offset: 4px;                 /* chiziqni matndan uzoqlashtirish */
```

@demo 220
<p class="up">kichik sarlavha</p>
<p class="cap">har so'z bosh harf bilan</p>
<p><span class="old">120 000</span> <strong>95 000 so'm</strong></p>
<p><a class="link" href="#">Chiroyli tagiga chizilgan havola</a></p>
<p class="wavy">Imloviy xato</p>
--- css
.up {
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 13px;
  font-weight: 700;
  color: #6366f1;
}

.cap  { text-transform: capitalize; }
.old  { text-decoration: line-through; color: gray; }

.link {
  color: #0f766e;
  text-decoration-thickness: 2px;
  text-underline-offset: 5px;
}

.wavy { text-decoration: underline wavy crimson; }
@end

## text-shadow — matn soyasi

```css
text-shadow: X Y xiralik rang;
text-shadow: 0 2px 4px rgb(0 0 0 / .4);
text-shadow: 0 0 8px #fff, 0 0 16px #0ff;  /* bir nechta — "neon" */
```

@demo 140
<h1 class="neon">NEON</h1>
--- css
body { background: #0f172a; }

.neon {
  color: #fff;
  font-size: 56px;
  margin: 10px 0;
  text-align: center;
  letter-spacing: 0.1em;
  text-shadow: 0 0 6px #fff, 0 0 14px #22d3ee, 0 0 28px #22d3ee;
}
@end

## Bo'sh joy va ko'chirish

| Xossa | Qiymatlar va vazifasi |
|---|---|
| `white-space` | `normal` — odatiy; `nowrap` — qatorga ko'chirmaslik; `pre` — bo'sh joy va qatorlarni HTML dagidek saqlash; `pre-wrap` — saqlash + ko'chirish |
| `overflow-wrap` | `anywhere` / `break-word` — juda uzun so'z (URL) sig'masa, bo'lib yuborish |
| `word-break` | `break-all` — istalgan harfda bo'lish |
| `hyphens` | `auto` — tilga qarab so'zni defis bilan bo'lish (`lang` atributi kerak) |
| `text-wrap` | `balance` — sarlavha qatorlarini teng uzunlikda; `pretty` — oxirgi qatorda yolg'iz so'z qoldirmaslik |

@demo 200
<h2 class="bal">Bu sarlavha bir necha qatorga bo'linganda chiroyli ko'rinishi kerak</h2>
<p class="url">https://example.com/juda/uzun/manzil/ozgarmas/sozlar/bilan/toldirilgan/sahifa</p>
--- css
.bal {
  max-width: 380px;
  text-wrap: balance;
}

.url {
  width: 220px;
  background: #fef3c7;
  padding: 6px;
  overflow-wrap: anywhere;
}
@end

`text-wrap: balance` ni o'chirib, farqni ko'ring.

## vertical-align

Inline elementlarni (ikonka, rasm, belgi) qator ichida vertikal tekislaydi: `baseline`, `middle`, `top`, `bottom`, `super`, `sub`. Blok elementlarga **ta'sir qilmaydi** — vertikal markazlash uchun flex/grid kerak.

@task Kichik sarlavha
`.eyebrow` matni katta harflarda (`uppercase`), harf oralig'i `2px`, o'lchami `12px` va markazda (`center`) bo'lsin.
--- html
<p class="eyebrow">Yangi kurs</p>
<h2 style="text-align:center">CSS ni noldan o'rganing</h2>
--- css
.eyebrow {
  color: #6366f1;
  font-weight: bold;
}
--- yechim
.eyebrow {
  color: #6366f1;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 2px;
  font-size: 12px;
  text-align: center;
}
--- tekshir
.eyebrow | text-transform | uppercase
.eyebrow | letter-spacing | 2px
.eyebrow | font-size | 12px
.eyebrow | text-align | center
@end

@task O'qiladigan maqola
`.article` matnining qator balandligi `1.7`, ikki chetga tekislangan (`justify`) va birinchi qator chekinishi (`text-indent`) `2em` bo'lsin. Havolalardan tagidagi chiziqni olib tashlang.
--- html
<p class="article">Veb-dizaynda matnning o'qilishi juda muhim. Qatorlar orasidagi masofa, harflar o'lchami va ustun kengligi — barchasi o'quvchining charchamasligiga ta'sir qiladi. <a href="#">Batafsil</a></p>
--- css
.article {
  max-width: 420px;
  font-size: 16px;
}
--- yechim
.article {
  max-width: 420px;
  font-size: 16px;
  line-height: 1.7;
  text-align: justify;
  text-indent: 2em;
}

.article a {
  text-decoration: none;
}
--- tekshir
.article | line-height | 27.2px
.article | text-align | justify
.article | text-indent | 32px
.article a | text-decoration-line | none
@end

@amaliyot Gazeta va neon
Ikki xil uslub: klassik gazeta maqolasi (ustunli sarlavha, abzas chekinishi, tekis qirralar) va tungi neon yozuv.
--- html
<article class="paper">
  <h2 class="headline">Shaharda yangi kutubxona ochildi</h2>
  <p class="article">Kecha poytaxtning markazida zamonaviy kutubxona o'z eshiklarini ochdi. Unda yuz mingdan ortiq kitob, kompyuter zallari va bolalar uchun alohida bo'lim bor. Tashrif buyuruvchilar kutubxonaning yorug' va keng zallarini yuqori baholashdi.</p>
</article>
<div class="night">
  <p class="neon">OCHIQ</p>
</div>
--- css
.paper {
  max-width: 420px;
  padding: 16px;
  background: #fafaf9;
  font-family: Georgia, serif;
}

.night {
  margin-top: 16px;
  padding: 24px;
  background: #0f172a;
  text-align: center;
}

.neon {
  margin: 0;
  font: bold 40px sans-serif;
}
--- qadam
Sarlavha (`.headline`) katta harflarda (`text-transform: uppercase`), harflar orasi `2px` (`letter-spacing`) va markazda (`text-align: center`) bo'lsin.
--- tekshir
.headline | text-transform | uppercase
.headline | letter-spacing | 2px
.headline | text-align | center
--- qadam
Maqola matni (`.article`) ikki chetdan tekislansin (`text-align: justify`), qator balandligi `1.6`, birinchi qator chekinishi `2em` (`text-indent`).
--- tekshir
.article | text-align | justify
.article | line-height | 1.6
.article | text-indent | 2em
--- qadam
Neon: `.neon` rangi `#ecfeff`, yorug'lik `text-shadow: 0 0 5px #22d3ee, 0 0 20px #22d3ee` (vergul bilan ikkita soya).
--- tekshir
.neon | color | #ecfeff
.neon | text-shadow | 0 0 5px #22d3ee, 0 0 20px #22d3ee
--- yechim
.paper {
  max-width: 420px;
  padding: 16px;
  background: #fafaf9;
  font-family: Georgia, serif;
}

.headline {
  text-transform: uppercase;
  letter-spacing: 2px;
  text-align: center;
}

.article {
  text-align: justify;
  line-height: 1.6;
  text-indent: 2em;
}

.night {
  margin-top: 16px;
  padding: 24px;
  background: #0f172a;
  text-align: center;
}

.neon {
  margin: 0;
  font: bold 40px sans-serif;
  color: #ecfeff;
  text-shadow: 0 0 5px #22d3ee, 0 0 20px #22d3ee;
}
@end

@test
? Matnni katta harflarga o'tkazish uchun qaysi xossa?
- `font-variant: upper`
+ `text-transform: uppercase`
- `text-case: upper`
- `font-style: capital`
> HTML dagi matn o'zgarmaydi — faqat ko'rinishi.

? `text-decoration: none` ko'pincha nima uchun ishlatiladi?
+ havolalar ostidagi chiziqni olib tashlash uchun
- matnni yashirish uchun
- shriftni olib tashlash uchun
- soyani o'chirish uchun
> Havolalarda standart `underline` bo'ladi.

? `line-height: 1.5` uchun eng to'g'ri izoh?
- qatorlar orasi 1.5px
+ qator balandligi shrift o'lchamining 1.5 baravari
- 1.5 qator bo'sh joy
- faqat sarlavhalarga ishlaydi
> Birliksiz qiymat farzandlarga ham to'g'ri meros bo'ladi.

? `text-shadow: 2px 2px 4px black` dagi qiymatlar tartibi?
- blur, X, Y, rang
+ X siljish, Y siljish, blur, rang
- Y, X, blur, rang
- rang, X, Y, blur
> `text-shadow` da `spread` va `inset` yo'q (`box-shadow` dan farqli).

? Matnni ikki chetdan tekislash uchun?
- `text-align: center`
- `text-align: both`
+ `text-align: justify`
- `text-align: full`
> So'zlar orasidagi bo'shliq cho'zilib, qatorlar chetlari tekis chiqadi.
@end
