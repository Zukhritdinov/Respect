---
title: Blok va satr elementlari, margin qulashi
module: Quti modeli
goal: block, inline va inline-block farqini, display ning ichki va tashqi turini hamda margin qulashi (collapse) hodisasini tushunish.
mdn: Web/CSS/display, Web/CSS/CSS_box_model/Mastering_margin_collapsing, Learn_web_development/Core/CSS_layout/Introduction
---
Quti modeli hamma elementda bir xil, lekin qutilar sahifada **turlicha joylashadi**. Buni `display` xossasi boshqaradi.

## block va inline

| | `block` | `inline` |
|---|---|---|
| Misollar | `div`, `p`, `h1`–`h6`, `ul`, `section` | `span`, `a`, `strong`, `em`, `img`* |
| Yangi qatordan boshlanadimi | ha | yo'q, matn oqimida qoladi |
| Kengligi | ota-onaning **butun** kengligi | faqat mazmuni kengligi |
| `width`/`height` ishlaydimi | ha | **yo'q** |
| Vertikal `margin`/`padding` | qo'shni elementlarni suradi | ko'rinadi, lekin qatorlarni **surmaydi** |

\* `img` — inline, lekin "almashtirilgan" element: unga `width`/`height` ishlaydi.

@demo 220
<p>Bu paragraf ichida <span class="in">inline span</span> bor — u matn oqimida qoladi va yuqori-past padding qatorlarni surmaydi.</p>
<div class="bl">block div — butun kenglik</div>
<span class="ib">inline-block 1</span>
<span class="ib">inline-block 2</span>
--- css
.in {
  background: gold;
  padding: 10px;
  width: 300px;      /* inline da ishlamaydi! */
}

.bl {
  background: lightblue;
  padding: 10px;
  margin: 10px 0;
}

.ib {
  display: inline-block;
  width: 140px;
  padding: 10px;
  background: plum;
}
@end

## inline-block

`inline-block` — ikkisining o'rtasi: tashqaridan inline kabi (qatorda yonma-yon turadi), ichidan block kabi (`width`, `height`, vertikal `padding` to'liq ishlaydi). Tugmalar, teglar, ikonkalar uchun qulay.

## display ning boshqa qiymatlari

| Qiymat | Natija |
|---|---|
| `none` | element **umuman yo'q** — joy ham egallamaydi |
| `flex` | flexbox konteyner (23–24-darslar) |
| `grid` | grid konteyner (25–26-darslar) |
| `inline-flex`, `inline-grid` | tashqaridan inline, ichidan flex/grid |
| `contents` | elementning o'zi yo'qoladi, farzandlari ota-onaga "ko'chadi" |
| `list-item` | `li` kabi marker bilan |

::: info Ikki qismli display
Zamonaviy spetsifikatsiyada `display` aslida ikki qismdan iborat: **tashqi** tur (element o'zi qanday joylashadi: `block` / `inline`) va **ichki** tur (farzandlarini qanday joylashtiradi: `flow` / `flex` / `grid`). `display: inline flex` = `inline-flex`, `display: block flow` = `block`.
:::

### display: none va visibility: hidden farqi

- `display: none` — element yo'qoladi, **joyi ham** yo'qoladi.
- `visibility: hidden` — element ko'rinmaydi, lekin **joyini egallab turadi**.

@demo 160
<span class="b">A</span><span class="b gone">B</span><span class="b">C</span>
<br><br>
<span class="b">A</span><span class="b hidden">B</span><span class="b">C</span>
--- css
.b {
  display: inline-block;
  width: 60px;
  padding: 10px;
  text-align: center;
  background: teal;
  color: white;
  margin-right: 4px;
}

.gone   { display: none; }
.hidden { visibility: hidden; }
@end

## Margin qulashi (margin collapsing)

Bu yangi boshlovchilarni ko'p chalg'itadigan hodisa: ikki blok elementning **vertikal** marginlari ustma-ust tushganda ular **qo'shilmaydi** — kattasi qoladi.

@demo 220
<div class="a">margin-bottom: 30px</div>
<div class="c">margin-top: 20px</div>
<p class="note">Oraliq 50px emas, 30px! Kattasi g'olib.</p>
--- css
.a {
  margin-bottom: 30px;
  background: salmon;
  padding: 8px;
}

.c {
  margin-top: 20px;
  background: lightgreen;
  padding: 8px;
}

.note {
  color: gray;
  font-size: 14px;
}
@end

Margin qulashi qachon bo'ladi:

1. **Qo'shni** blok elementlar orasida (yuqoridagi misol).
2. **Ota-ona va birinchi/oxirgi farzand** orasida — farzandning `margin-top` i ota-onadan "tashqariga chiqib ketadi", agar ota-onada padding, border yoki boshqa to'siq bo'lmasa.
3. **Bo'sh** blokning o'z yuqori va pastki marginlari orasida.

Qachon **bo'lmaydi**: gorizontal marginlarda; flex va grid elementlarida; `display: flow-root` yoki padding/border bor ota-onada.

::: tip Amaliy usul
Ko'p dizaynerlar faqat **bir yo'nalishdagi** margin ishlatadi (masalan, faqat `margin-bottom`). Shunda qulash haqida o'ylash kerak bo'lmaydi. Flex/grid dagi `gap` esa umuman qulamaydi.
:::

@task Yonma-yon teglar
`.tag` elementlari (`span`) yonma-yon tursin, lekin har biriga `width: 90px` va `padding: 8px` ishlasin. Buning uchun ularga to'g'ri `display` qiymatini bering.
--- html
<span class="tag">HTML</span>
<span class="tag">CSS</span>
<span class="tag">JS</span>
--- css
.tag {
  width: 90px;
  padding: 8px;
  background: lavender;
  text-align: center;
}
--- yechim
.tag {
  display: inline-block;
  width: 90px;
  padding: 8px;
  background: lavender;
  text-align: center;
}
--- tekshir
.tag | display | inline-block
.tag | width | 90px
@end

@task Yashirish
`.secret` elementi joyini ham egallamay **butunlay** yo'qolsin, `.ghost` esa ko'rinmasin, lekin joyi saqlansin.
--- html
<p>Birinchi</p>
<p class="secret">Maxfiy</p>
<p class="ghost">Arvoh</p>
<p>Oxirgi</p>
--- css
--- yechim
.secret {
  display: none;
}

.ghost {
  visibility: hidden;
}
--- tekshir
.secret | display | none
.ghost | visibility | hidden
.ghost | display | block
@end

@amaliyot Teg buluti va yashirin xabar
Blog uchun teglar buluti, gorizontal menyu va ikki xil yashirish usulini sinab ko'ramiz. Hammasi `display` va `visibility` xossalari atrofida.
--- html
<ul class="menu">
  <li>Bosh sahifa</li>
  <li>Maqolalar</li>
  <li>Aloqa</li>
</ul>
<div class="tags">
  <a class="tag" href="#">css</a>
  <a class="tag" href="#">html</a>
  <a class="tag" href="#">dizayn</a>
  <a class="tag" href="#">flexbox</a>
  <a class="tag" href="#">grid</a>
</div>
<p class="secret">Bu xabar umuman ko'rinmasligi va joy egallamasligi kerak.</p>
<p class="ghost">Bu xabar ko'rinmaydi, lekin joyi qoladi.</p>
<p>Oxirgi qator — yuqorida bo'sh joy qolganini ko'ring.</p>
--- css
.tags {
  margin-top: 12px;
}

.tag {
  background: #e0e7ff;
  color: #3730a3;
  text-decoration: none;
}
--- qadam
Menyu bandlari (`.menu li`) bir qatorda tursin: `display: inline`, o'ngdan `margin-right: 16px`.
--- tekshir
.menu li | display | inline
.menu li | margin-right | 16px
--- qadam
Teglar (`.tag`) — `display: inline-block`, `padding: 4px 12px`, `margin: 4px`, `border-radius: 999px`. Inline-block bo'lgani uchun yuqori/pastki margin ham ishlaydi!
--- tekshir
.tag | display | inline-block
.tag | padding-left | 12px
.tag | margin-top | 4px
.tag | border-top-left-radius | 999px
--- qadam
`.secret` ni `display: none` bilan butunlay yo'qoting, `.ghost` ni esa `visibility: hidden` bilan yashiring. Natijada farqni ko'ring: ghost o'rnida bo'sh joy qoladi.
--- tekshir
.secret | display | none
.ghost | visibility | hidden
--- yechim
.menu li {
  display: inline;
  margin-right: 16px;
}

.tags {
  margin-top: 12px;
}

.tag {
  display: inline-block;
  padding: 4px 12px;
  margin: 4px;
  border-radius: 999px;
  background: #e0e7ff;
  color: #3730a3;
  text-decoration: none;
}

.secret {
  display: none;
}

.ghost {
  visibility: hidden;
}
@end

@test
? Quyidagilardan qaysi biri standart holatda blok element?
+ `<div>`
- `<span>`
- `<a>`
- `<strong>`
> Blok elementlar yangi qatordan boshlanadi va butun kenglikni egallaydi.

? Inline elementga `width: 200px` berilsa nima bo'ladi?
- kenglik 200px bo'ladi
+ hech narsa — inline elementga kenglik ta'sir qilmaydi
- element blokka aylanadi
- element yo'qoladi
> Kenglik/balandlik kerak bo'lsa `inline-block` yoki `block` ishlating.

? `display: none` va `visibility: hidden` farqi?
- farqi yo'q
+ `none` joyni ham olib tashlaydi, `hidden` joyni saqlaydi
- `hidden` joyni olib tashlaydi, `none` saqlaydi
- `none` faqat rasmlarga ishlaydi
> `visibility: hidden` — "ko'rinmas, lekin joyida".

? `inline-block` ning afzalligi nima?
- yangi qatordan boshlanadi
+ qatorda turadi, lekin kenglik, balandlik va vertikal margin oladi
- faqat matnga ishlaydi
- sahifadan chiqib ketadi
> Teglar, tugmalar va nishonchalar uchun qulay.

? Blok elementni gorizontal markazlash uchun nima yoziladi (kengligi berilgan)?
- `text-align: center`
+ `margin: 0 auto`
- `align: center`
- `padding: auto`
> Chap va o'ng `auto` marginlar bo'sh joyni teng bo'ladi.
@end
