---
title: Zamonaviy CSS: nesting, @layer, @supports
module: Zamonaviy CSS
goal: CSS ichma-ich yozish (nesting), kaskad qatlamlari (@layer) bilan uslublar tartibini boshqarish va @supports bilan brauzer imkoniyatini tekshirish.
mdn: Web/CSS/CSS_nesting/Using_CSS_nesting, Web/CSS/Nesting_selector, Web/CSS/@layer, Web/CSS/@supports, Web/CSS/@scope
---
So'nggi yillarda CSS ga avval faqat Sass/Less kabi qo'shimcha vositalarda bo'lgan imkoniyatlar qo'shildi. Ular barcha zamonaviy brauzerlarda ishlaydi.

## CSS nesting — ichma-ich yozish

Bir komponentga oid qoidalarni bitta blok ichida yozish mumkin:

```css
/* Oldin */
.card { padding: 16px; }
.card h3 { margin: 0; }
.card:hover { box-shadow: 0 4px 12px #0002; }
.card .btn { color: white; }

/* Nesting bilan */
.card {
  padding: 16px;

  h3 { margin: 0; }

  &:hover { box-shadow: 0 4px 12px #0002; }

  .btn { color: white; }
}
```

`&` — **ota selektorning o'zi**. Psevdo-klass yoki klassni bo'sh joysiz qo'shish uchun kerak: `&:hover` → `.card:hover`, `&.active` → `.card.active`. `&` siz yozilgan ichki selektor avlod selektori hisoblanadi: `h3` → `.card h3`.

@demo 230
<div class="card">
  <h3>Nesting</h3>
  <p>Barcha uslub bitta blokda.</p>
  <button class="btn">Ochish</button>
</div>
<div class="card featured">
  <h3>Tanlangan</h3>
  <p>&.featured bilan variant.</p>
  <button class="btn">Ochish</button>
</div>
--- css
.card {
  display: inline-block;
  width: 200px;
  vertical-align: top;
  margin: 6px;
  padding: 14px;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  transition: box-shadow .2s;

  h3 {
    margin: 0 0 6px;
    color: #4f46e5;
  }

  p {
    margin: 0 0 10px;
    font-size: 14px;
    color: #64748b;
  }

  &:hover {
    box-shadow: 0 8px 20px rgb(0 0 0 / .12);
  }

  &.featured {
    border-color: #f59e0b;
    background: #fffbeb;

    h3 { color: #b45309; }
  }

  .btn {
    border: none;
    background: #4f46e5;
    color: white;
    padding: 6px 12px;
    border-radius: 6px;
  }

  @media (max-width: 400px) {
    width: 100%;
  }
}
@end

`@media` ham ichkariga yozilishi mumkin — komponentning moslashuvchan uslubi u bilan birga turadi.

::: warn Juda chuqur kirmang
Nesting qulay, lekin 3–4 daraja chuqurlikda selektorlar uzun va spetsifikligi yuqori bo'lib ketadi (`.page .content .card .body p a`). Odatda 1–2 daraja yetarli.
:::

## @layer — kaskad qatlamlari

7-darsda ko'rdik: to'qnashuvda **spetsifiklik** hal qiladi. Katta loyihada bu muammo bo'ladi: tashqi kutubxonaning `#app .btn` qoidasini sizning oddiy `.btn` qoidangiz yenga olmaydi.

`@layer` uslublarni **qatlamlarga** ajratadi. Qatlamlar tartibi spetsifiklikdan **oldin** tekshiriladi: keyingi qatlam doim ustun, ichidagi selektor qanchalik kuchli bo'lishidan qat'i nazar.

```css
/* 1) Qatlamlar tartibini e'lon qilish: keyingisi kuchliroq */
@layer reset, base, components, utilities;

@layer reset {
  * { margin: 0; box-sizing: border-box; }
}

@layer components {
  #app .btn { background: gray; }       /* spetsifikligi yuqori... */
}

@layer utilities {
  .bg-red { background: crimson; }      /* ...lekin bu qatlam keyinroq — g'olib! */
}
```

@demo 140
<div id="app">
  <button class="btn bg-red">Qaysi rang?</button>
</div>
--- css
@layer components, utilities;

@layer components {
  #app .btn {
    background: gray;
    color: white;
    padding: 10px 18px;
    border: none;
    border-radius: 8px;
  }
}

@layer utilities {
  .bg-red {
    background: crimson;
  }
}
@end

`@layer components, utilities;` qatorida tartibni `utilities, components` ga almashtiring — endi kulrang yutadi.

Muhim qoidalar:

- Qatlamga **kirmagan** uslublar barcha qatlamlardan kuchli.
- Tashqi faylni qatlamga yuklash mumkin: `@import url("library.css") layer(library);`
- Tailwind CSS kabi zamonaviy vositalar ichkarida `@layer` dan foydalanadi.

## @supports — imkoniyatni tekshirish

Brauzer biror xossani qo'llab-quvvatlasagina uslub qo'llash uchun:

```css
.grid { display: flex; flex-wrap: wrap; }   /* zaxira variant */

@supports (display: grid) {
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); }
}

@supports not (aspect-ratio: 1) {
  .square { height: 200px; }               /* eski brauzerlar uchun */
}

@supports selector(:has(a)) {
  /* :has() ishlasa */
}
```

Bu **progressiv yaxshilash** (progressive enhancement) g'oyasi: hamma uchun ishlaydigan asos, yangi brauzerlarda esa qo'shimcha imkoniyatlar.

::: tip Brauzer qo'llab-quvvatlashini qayerdan bilish
Har bir MDN sahifasining pastida **Browser compatibility** jadvali bor. Yana bir mashhur sayt — [caniuse.com](https://caniuse.com). Yangi xossani ishlatishdan oldin tekshiring.
:::

## Boshqa zamonaviy imkoniyatlar

| Imkoniyat | Qisqacha |
|---|---|
| `@scope` | uslubni DOM ning ma'lum qismi bilan cheklash: `@scope (.card) to (.content) { ... }` |
| `@property` | o'zgaruvchiga tur berish, uni animatsiya qilish |
| `:has()` | ota-ona selektori (4-dars) |
| `color-mix()`, `oklch()`, nisbiy ranglar | `oklch(from var(--brand) calc(l + .1) c h)` — rangdan yangi rang |
| `field-sizing: content` | `textarea` matnga qarab o'sadi |
| `text-wrap: balance` | chiroyli sarlavha qatorlari (19-dars) |
| View transitions | sahifalar orasida silliq o'tish animatsiyasi |
| Anchor positioning | elementni boshqa elementga "langar" qilib joylash (tooltip, menyu) |
| `popover` + `:popover-open` | JavaScript siz qalqib chiquvchi oynalar |

@task Nesting bilan yozish
Quyidagi uchta qoidani **bitta** `.alert` bloki ichida nesting bilan qayta yozing: `.alert` paddingi `12px`, ichidagi `strong` rangi `darkred`, `&.success` holatda fon `honeydew`.
--- html
<div class="alert"><strong>Xato:</strong> nimadir noto'g'ri.</div>
<div class="alert success"><strong>Tayyor:</strong> saqlandi.</div>
--- css
.alert {
  background: mistyrose;
  border-radius: 8px;
  margin-bottom: 8px;
}
--- yechim
.alert {
  background: mistyrose;
  border-radius: 8px;
  margin-bottom: 8px;
  padding: 12px;

  strong {
    color: darkred;
  }

  &.success {
    background: honeydew;
  }
}
--- tekshir
.alert | padding-top | 12px
.alert strong | color | darkred
.alert.success | background-color | honeydew
@end

@task Qatlamlar tartibi
Hozir `.btn` kulrang, chunki `base` qatlamidagi selektor kuchli. **Faqat birinchi qatordagi qatlamlar tartibini** o'zgartirib, `theme` qatlamini g'olib qiling — tugma `seagreen` bo'lsin.
--- html
<main id="page"><button class="btn">Tugma</button></main>
--- css
@layer theme, base;

@layer base {
  #page button.btn {
    background-color: gray;
    color: white;
    padding: 10px 16px;
    border: none;
  }
}

@layer theme {
  .btn {
    background-color: seagreen;
  }
}
--- yechim
@layer base, theme;

@layer base {
  #page button.btn {
    background-color: gray;
    color: white;
    padding: 10px 16px;
    border: none;
  }
}

@layer theme {
  .btn {
    background-color: seagreen;
  }
}
--- tekshir
.btn | background-color | seagreen
@end

@amaliyot Tugmalar kutubxonasi
O'zimizning kichik "UI kutubxona"mizni yozamiz: CSS nesting bilan tartibli kod, `@layer` bilan esa kutubxona uslublari loyiha uslublarini bosib ketmasligini ta'minlaymiz.
--- html
<button class="btn primary">Saqlash</button>
<button class="btn danger">O'chirish</button>
<button class="btn ghost">Bekor qilish</button>
<button class="btn primary promo">🔥 Aksiya</button>
--- css
.btn {
  padding: 10px 18px;
  border: none;
  border-radius: 8px;
  font: bold 15px sans-serif;
  color: white;
  background: #9ca3af;
  cursor: pointer;
}

/* Loyiha uslubi: aksiya tugmasi doim to'q sariq bo'lishi kerak */
.promo {
  background: #f59e0b;
}
--- qadam
`.btn` qoidasining **ichida** nesting bilan variantlarni yozing: `&.primary { background: #4f46e5; }` va `&.danger { background: #dc2626; }`.
--- tekshir
.primary | background-color | #4f46e5
.danger | background-color | #dc2626
--- qadam
Yana bitta variant — `&.ghost`: foni shaffof (`transparent`), chegarasi `2px solid #4f46e5`, matni `#4f46e5`. Hover holatini ham ichma-ich yozing: `&:hover { filter: brightness(1.1); }`.
--- tekshir
.ghost | background-color | =rgba(0, 0, 0, 0)
.ghost | border-top-style | solid
.ghost | color | #4f46e5
--- qadam
Muammo: aksiya tugmasi (`.promo`) ham ko'k bo'lib qoldi — `.btn.primary` spetsifikligi `.promo` dan yuqori. Butun `.btn { ... }` blokini `@layer components { ... }` ichiga oling. Qatlamsiz `.promo` qoidasi har qanday qatlamdan kuchli bo'ladi va tugma yana to'q sariq bo'ladi.
--- tekshir
.promo | background-color | #f59e0b
.primary | background-color | #4f46e5
--- yechim
@layer components {
  .btn {
    padding: 10px 18px;
    border: none;
    border-radius: 8px;
    font: bold 15px sans-serif;
    color: white;
    background: #9ca3af;
    cursor: pointer;

    &:hover {
      filter: brightness(1.1);
    }

    &.primary {
      background: #4f46e5;
    }

    &.danger {
      background: #dc2626;
    }

    &.ghost {
      background: transparent;
      border: 2px solid #4f46e5;
      color: #4f46e5;
    }
  }
}

/* Loyiha uslubi: aksiya tugmasi doim to'q sariq bo'lishi kerak */
.promo {
  background: #f59e0b;
}
@end

@test
? CSS nesting da `&` belgisi nimani bildiradi?
+ tashqi (ota) qoidaning selektorini
- har qanday elementni
- `body` ni
- keyingi qoidani
> `.btn { &:hover {} }` → `.btn:hover`.

? `.card { .title { color: red; } }` qanday selektorga teng?
- `.card.title`
+ `.card .title`
- `.card > .title`
- `.title.card`
> `&` siz ichki selektor avlod sifatida (bo'sh joy bilan) ulanadi.

? `@layer` qatlamlari orasida qaysi biri g'olib?
- spetsifikligi yuqori qoida, qaysi qatlamda bo'lmasin
+ keyinroq e'lon qilingan qatlam (spetsifiklikdan qat'i nazar)
- birinchi e'lon qilingan qatlam
- tasodifiy
> Qatlamlar tartibi spetsifiklikdan oldin hal qilinadi.

? Qatlamga kirmagan (qatlamsiz) oddiy qoidalar qatlamdagi qoidalarga nisbatan qanday?
- har doim kuchsizroq
+ har doim kuchliroq
- teng
- umuman ishlamaydi
> Shuning uchun kutubxonalarni qatlamga solish loyiha kodini "himoya" qiladi.

? `@supports (display: grid) { ... }` nima qiladi?
- grid ni yoqadi
+ brauzer `display: grid` ni qo'llab-quvvatlasagina ichidagi qoidalarni qo'llaydi
- grid ni o'chiradi
- xato beradi
> Yangi xususiyatlarni xavfsiz ishlatish uchun shartli qoida.
@end
