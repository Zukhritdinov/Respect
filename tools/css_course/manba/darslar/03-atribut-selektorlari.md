---
title: Atribut selektorlari
module: Selektorlar
goal: Elementlarni atributi bor-yo'qligi va atribut qiymati bo'yicha tanlash.
mdn: Learn_web_development/Core/Styling_basics/Attribute_selectors, Web/CSS/Attribute_selectors
---
HTML elementlarida atributlar bor: `href`, `type`, `title`, `lang`, `data-*` va hokazo. **Atribut selektorlari** elementlarni shu atributlar bo'yicha tanlaydi. Ular kvadrat qavs `[ ]` ichida yoziladi.

## Bor-yo'qligi va aniq qiymat

| Selektor | Nimani tanlaydi |
|---|---|
| `[title]` | `title` atributi **bor** elementlar (qiymati muhim emas) |
| `[type="email"]` | `type` qiymati **aynan** `email` bo'lgan elementlar |
| `a[target="_blank"]` | yangi oynada ochiladigan havolalar |

@demo 200
<p><input type="text" placeholder="Ism"></p>
<p><input type="email" placeholder="Email"></p>
<p><input type="password" placeholder="Parol" required></p>
<p><abbr title="Cascading Style Sheets">CSS</abbr> va <abbr>HTML</abbr></p>
--- css
[type="email"] {
  border: 2px solid royalblue;
}

[required] {
  border: 2px solid crimson;
}

abbr[title] {
  color: purple;
  cursor: help;
}
@end

## Qiymatning bir qismi bo'yicha

Ba'zan qiymatning faqat boshi, oxiri yoki o'rtasi muhim bo'ladi:

| Selektor | Qachon mos keladi | Misol |
|---|---|---|
| `[href^="https"]` | qiymat shu bilan **boshlansa** | xavfsiz havolalar |
| `[href$=".pdf"]` | qiymat shu bilan **tugasa** | PDF fayllarga havolalar |
| `[href*="youtube"]` | qiymat ichida shu matn **bo'lsa** | YouTube havolalari |
| `[class~="card"]` | bo'sh joy bilan ajratilgan ro'yxatda shu **so'z** bo'lsa | `class="big card"` |
| `[lang\|="uz"]` | qiymat `uz` yoki `uz-` bilan boshlansa | `uz`, `uz-Latn` |

Belgilarni eslab qolish oson: `^` — boshi (regex dagi kabi), `$` — oxiri, `*` — istalgan joy.

@demo 190
<ul>
  <li><a href="https://developer.mozilla.org">MDN (https)</a></li>
  <li><a href="http://example.com">Eski sayt (http)</a></li>
  <li><a href="/files/darslik.pdf">Darslik (PDF)</a></li>
  <li><a href="https://youtube.com/watch?v=1">Video</a></li>
</ul>
--- css
a[href^="https"] {
  color: green;
}

a[href$=".pdf"] {
  color: crimson;
  font-weight: bold;
}

a[href*="youtube"] {
  background-color: #fee2e2;
}
@end

## Katta-kichik harfni farqlamaslik

Odatda atribut qiymati katta-kichik harfga sezgir. Yopuvchi qavs oldidan `i` qo'yilsa, farqlanmaydi:

```css
a[href$=".pdf" i] { ... }   /* .pdf, .PDF, .Pdf — hammasi */
```

## data-* atributlari

HTML da o'zingiz `data-` bilan boshlanadigan atributlar o'ylab topishingiz mumkin. Ular bilan holatni belgilab, CSS da tanlash qulay:

@demo 170
<div class="task" data-status="done">Uy vazifasi</div>
<div class="task" data-status="todo">Kitob o'qish</div>
<div class="task" data-status="urgent">To'lov qilish</div>
--- css
.task {
  padding: 8px 12px;
  margin-bottom: 6px;
  border-radius: 6px;
  background: #f1f5f9;
}

[data-status="done"] {
  text-decoration: line-through;
  color: gray;
}

[data-status="urgent"] {
  background: #fee2e2;
  font-weight: bold;
}
@end

::: tip Qachon ishlatiladi
Atribut selektorlari ayniqsa **formalarda** (`input[type="checkbox"]`), **havolalarda** (tashqi havolalar, fayl turlari) va JavaScript holat bildiradigan joylarda (`[aria-expanded="true"]`, `[data-theme="dark"]`) foydali. Bu sayt ham qorong'i mavzu uchun `:root[data-theme="dark"]` selektoridan foydalanadi.
:::

@task Forma maydonlari
`type="password"` li maydonning fon rangi `lightyellow` bo'lsin. `disabled` atributi bor maydonning matn rangi (`color`) `gray` bo'lsin.
--- html
<p><input type="text" value="ali"></p>
<p><input type="password" value="12345"></p>
<p><input type="text" value="o'zgartirib bo'lmaydi" disabled></p>
--- css
--- yechim
input[type="password"] {
  background-color: lightyellow;
}

input[disabled] {
  color: gray;
}
--- tekshir
input[type="password"] | background-color | lightyellow
input[disabled] | color | gray
@end

@task Fayl turlari
`.zip` bilan tugaydigan havolalar `darkorange`, `mailto:` bilan boshlanadigan havolalar `seagreen` rangda bo'lsin.
--- html
<p><a href="arxiv.zip">Arxivni yuklash</a></p>
<p><a href="mailto:info@example.com">Xat yozish</a></p>
<p><a href="about.html">Biz haqimizda</a></p>
--- css
--- yechim
a[href$=".zip"] {
  color: darkorange;
}

a[href^="mailto:"] {
  color: seagreen;
}
--- tekshir
a[href$=".zip"] | color | darkorange
a[href^="mailto:"] | color | seagreen
@end

@amaliyot Kontaktlar sahifasi
Kompaniyaning aloqa sahifasi. Havolalar turiga qarab (telefon, email, xavfsiz sayt, PDF) turlicha ko'rinishi kerak — HTML ga klass qo'shmasdan, faqat atribut selektorlari bilan.
--- html
<h3>Biz bilan bog'laning</h3>
<ul class="contacts">
  <li><a href="tel:+998901234567">+998 90 123 45 67</a></li>
  <li><a href="mailto:info@kurs.uz">info@kurs.uz</a></li>
  <li><a href="https://t.me/kurs_uz">Telegram kanal</a></li>
  <li><a href="http://eski-sayt.uz">Eski sayt</a></li>
  <li><a href="/fayllar/narxlar.PDF">Narxlar (PDF)</a></li>
</ul>
<form class="sub">
  <input type="email" placeholder="Email">
  <input type="text" placeholder="Ism" required>
  <button type="button">Obuna</button>
</form>
--- css
.contacts li {
  margin-bottom: 6px;
}
--- qadam
`tel:` bilan boshlanadigan havola `green`, `mailto:` bilan boshlanadigani `royalblue` rangda bo'lsin.
--- tekshir
a[href^="tel:"] | color | green
a[href^="mailto:"] | color | royalblue
--- qadam
`https` bilan boshlanadigan havolalar qalin (`bold`) bo'lsin (eski `http` sayt oddiy qolsin). `.pdf` bilan tugaydigan havola katta-kichik harfga qaramay (`i` belgisi bilan) `crimson` bo'lsin — fayl nomi `.PDF` katta harfda yozilganiga e'tibor bering!
--- tekshir
a[href^="https"] | font-weight | bold
a[href^="http:"] | font-weight | 400
a[href$=".PDF"] | color | crimson
--- qadam
`required` atributi bor maydonga `2px solid orange` chegara, `type="email"` maydoniga `#f0f9ff` fon bering.
--- tekshir
input[required] | border-top-style | solid
input[required] | border-top-color | orange
input[type="email"] | background-color | #f0f9ff
--- yechim
.contacts li {
  margin-bottom: 6px;
}

a[href^="tel:"] {
  color: green;
}

a[href^="mailto:"] {
  color: royalblue;
}

a[href^="https"] {
  font-weight: bold;
}

a[href$=".pdf" i] {
  color: crimson;
}

input[required] {
  border: 2px solid orange;
}

input[type="email"] {
  background-color: #f0f9ff;
}
@end

@test
? `a[href$=".zip"]` qaysi havolalarni tanlaydi?
- manzili `.zip` bilan boshlanadiganlarni
+ manzili `.zip` bilan tugaydiganlarni
- manzilida `zip` so'zi bo'lganlarni
- faqat `class="zip"` havolalarni
> `$` — qiymat oxiri, `^` — boshi, `*` — istalgan joyi.

? `[href*="youtube"]` dagi `*` belgisi nimani anglatadi?
- qiymat shu bilan boshlanadi
- qiymat shu bilan tugaydi
+ qiymat ichida shu matn bor
- atribut bo'sh
> `*=` — "ichida bor". Masalan `https://youtube.com/...` mos keladi.

? Qaysi selektor `disabled` atributi bor maydonlarni tanlaydi?
+ `input[disabled]`
- `input.disabled`
- `input#disabled`
- `input(disabled)`
> Kvadrat qavsdagi atribut nomi — "shu atributi bor" degani. `.disabled` esa klass.

? `a[href$=".pdf" i]` dagi `i` nima uchun?
- faqat ichki havolalar uchun
+ katta-kichik harfni farqlamaslik uchun (`.PDF` ham mos keladi)
- qiya (italic) shrift berish uchun
- birinchi mos elementni tanlash uchun
> `i` — case-insensitive: harf registri hisobga olinmaydi.

? HTML: `<div data-status="done">`. Uni qaysi selektor tanlaydi?
- `.done`
- `#done`
+ `[data-status="done"]`
- `div:done`
> `data-*` atributlari ham oddiy atribut kabi tanlanadi.
@end
