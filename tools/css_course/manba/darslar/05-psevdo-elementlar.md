---
title: Psevdo-elementlar
module: Selektorlar
goal: Elementning bir qismini (birinchi harf, birinchi qator, marker) bezash va ::before / ::after bilan HTML ga tegmasdan bezak qo'shish.
mdn: Web/CSS/Pseudo-elements, Web/CSS/::before, Web/CSS/::after, Web/CSS/::marker, Web/CSS/content
---
Psevdo-klass element **holatini** tanlasa, **psevdo-element** elementning **bir qismini** yoki HTML da yo'q "virtual" elementni tanlaydi. Ular **ikki** nuqta `::` bilan yoziladi.

| Psevdo-element | Nimani tanlaydi |
|---|---|
| `::first-letter` | blokning birinchi harfi |
| `::first-line` | birinchi qator (ekran kengligiga qarab o'zgaradi) |
| `::before` | element ichida, mazmundan **oldin** yaratiladigan qism |
| `::after` | element ichida, mazmundan **keyin** yaratiladigan qism |
| `::marker` | ro'yxat belgisi (nuqta yoki raqam) |
| `::placeholder` | input ichidagi placeholder matni |
| `::selection` | foydalanuvchi sichqoncha bilan belgilagan matn |

::: info Bitta yoki ikkita ikki nuqta?
Eski CSS da `:before` deb ham yozilgan va brauzerlar uni hozir ham tushunadi. Zamonaviy qoida: psevdo-klass — `:`, psevdo-element — `::`.
:::

## Matn qismlari

@demo 190
<p class="story">Bir bor ekan, bir yo'q ekan, qadim zamonda bir dono bobo yashagan ekan. U har kuni ertalab bog'iga chiqib, daraxtlariga suv quyar va ularga ertak aytib berar ekan.</p>
--- css
.story::first-letter {
  font-size: 48px;
  font-weight: bold;
  color: crimson;
  float: left;
  line-height: 1;
  margin-right: 6px;
}

.story::first-line {
  font-variant: small-caps;
}

.story::selection {
  background: gold;
}
@end

Matnning bir qismini sichqoncha bilan belgilab ko'ring — `::selection` ishlaydi. Natija oynasini toraytirsangiz, `::first-line` boshqa so'zlarni qamraydi.

## ::before va ::after

Bu ikkisi eng ko'p ishlatiladi. Ular element **ichida**, haqiqiy mazmundan oldin/keyin bola element yaratadi. Asosiy shart — **`content`** xossasi bo'lishi shart, bo'lmasa psevdo-element umuman yaratilmaydi (hatto bo'sh `content: ""` ham yetarli).

@demo 170
<p class="tip">Kodni har kuni yozing.</p>
<p class="ext"><a href="#">Tashqi havola</a></p>
<p class="req">Ism</p>
--- css
.tip::before {
  content: "💡 Maslahat: ";
  font-weight: bold;
  color: darkorange;
}

.ext a::after {
  content: " ↗";
}

.req::after {
  content: " *";
  color: red;
}
@end

`content` ga nima yozish mumkin:

- matn: `content: "→ "`
- bo'sh: `content: ""` — keyin unga o'lcham va fon berib, **bezak shakl** qilinadi
- atribut qiymati: `content: attr(data-label)`
- hisoblagich: `content: counter(bob)` (20-darsda)

::: warn Muhim mazmunni ::before ga yozmang
Psevdo-element matnini belgilab nusxa olib bo'lmaydi va ekran o'quvchi dasturlar uni har doim ham o'qimaydi. U faqat **bezak** uchun. Muhim matn HTML da bo'lishi kerak.
:::

### Bezak shakllar

`content: ""` + o'lcham + `display: block` (yoki `inline-block`) bilan chiziqlar, nuqtalar, uchburchaklar yasaladi:

@demo 160
<h2 class="title">Bo'lim sarlavhasi</h2>
<p><span class="dot">Onlayn</span></p>
--- css
.title::after {
  content: "";
  display: block;
  width: 60px;
  height: 4px;
  background: royalblue;
  margin-top: 6px;
  border-radius: 2px;
}

.dot::before {
  content: "";
  display: inline-block;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: limegreen;
  margin-right: 6px;
}
@end

### attr() bilan ma'lumot ko'rsatish

@demo 110
<p><span class="tooltip" data-tip="Cascading Style Sheets">CSS</span> — bu uslub tili.</p>
--- css
.tooltip {
  border-bottom: 1px dashed;
}

.tooltip::after {
  content: " (" attr(data-tip) ")";
  color: gray;
  font-size: 14px;
}
@end

## ::marker va ::placeholder

@demo 170
<ul class="check">
  <li>Sut</li>
  <li>Non</li>
</ul>
<input placeholder="Qidirish...">
--- css
.check li::marker {
  content: "✔ ";
  color: green;
}

input::placeholder {
  color: plum;
  font-style: italic;
}
@end

@task Majburiy maydon belgisi
`.required` klassli `label` lar oxiriga `::after` yordamida `" *"` matnini qo'shing va uning rangini `red` qiling.
--- html
<p><label class="required">Ism</label></p>
<p><label>Telefon</label></p>
<p><label class="required">Email</label></p>
--- css
--- yechim
.required::after {
  content: " *";
  color: red;
}
--- tekshir
.required::after | content | =" *"
.required::after | color | red
@end

@task Sarlavha oldidagi chiziq
`h2` dan **oldin** `::before` yordamida `content: ""`, `display: inline-block`, kengligi `8px`, balandligi `24px` va fon rangi `teal` bo'lgan vertikal chiziq yarating.
--- html
<h2>Yangiliklar</h2>
--- css
h2::before {
  margin-right: 10px;
  vertical-align: middle;
}
--- yechim
h2::before {
  content: "";
  display: inline-block;
  width: 8px;
  height: 24px;
  background-color: teal;
  margin-right: 10px;
  vertical-align: middle;
}
--- tekshir
h2::before | content | =""
h2::before | width | 8px
h2::before | height | 24px
h2::before | background-color | teal
@end

@amaliyot Iqtibos bloki
Jurnaldagidek chiroyli iqtibos yasaymiz. Qo'shtirnoq, tire va katta bosh harf — hammasi HTML ga bitta ham belgi qo'shmasdan, psevdo-elementlar bilan.
--- html
<blockquote class="quote">
  <p class="text">Bilim — kuch. Lekin eng katta kuch — uni boshqalarga o'rgata olishdir.</p>
  <p class="author">Abu Rayhon Beruniy</p>
</blockquote>
--- css
.quote {
  position: relative;
  margin: 20px;
  padding: 20px 20px 20px 60px;
  background: #f8fafc;
  border-left: 4px solid #6366f1;
}
--- qadam
`.quote::before` yordamida katta qo'shtirnoq qo'shing: `content: "“"`, rangi `#6366f1`, shrift o'lchami `60px`. Uni chap yuqori burchakka joylashtirish uchun `position: absolute; left: 12px; top: 0;` yozing.
--- tekshir
.quote::before | content | ~“
.quote::before | color | #6366f1
.quote::before | font-size | 60px
.quote::before | position | absolute
--- qadam
Muallif ismi oldiga `.author::before` bilan `"— "` (uzun tire va bo'sh joy) qo'shing. Muallif qiya (`italic`) va `gray` rangda bo'lsin.
--- tekshir
.author::before | content | ~—
.author | font-style | italic
.author | color | gray
--- qadam
Iqtibosning birinchi harfi (`.text::first-letter`) `#6366f1` rangda, qalin (`bold`) va `32px` o'lchamda bo'lsin.
--- tekshir
.text::first-letter | color | #6366f1
.text::first-letter | font-weight | bold
.text::first-letter | font-size | 32px
--- yechim
.quote {
  position: relative;
  margin: 20px;
  padding: 20px 20px 20px 60px;
  background: #f8fafc;
  border-left: 4px solid #6366f1;
}

.quote::before {
  content: "“";
  position: absolute;
  left: 12px;
  top: 0;
  font-size: 60px;
  color: #6366f1;
}

.author::before {
  content: "— ";
}

.author {
  font-style: italic;
  color: gray;
}

.text::first-letter {
  color: #6366f1;
  font-weight: bold;
  font-size: 32px;
}
@end

@test
? `::before` psevdo-elementi ko'rinishi uchun qaysi xossa albatta kerak?
- `display`
+ `content`
- `position`
- `width`
> `content` bo'lmasa `::before` / `::after` umuman yaratilmaydi. Bo'sh bo'lsa ham `content: ""` yoziladi.

? Psevdo-klass va psevdo-element yozilishidagi farq qaysi?
- farqi yo'q
+ psevdo-klass bitta `:`, psevdo-element ikkita `::`
- psevdo-element bitta `:`, psevdo-klass ikkita `::`
- psevdo-element qavs bilan yoziladi
> `:hover` — holat (klass), `::before` — yangi "virtual" bo'lak (element).

? Ro'yxat belgisining (nuqta, raqam) rangini qaysi psevdo-element bilan o'zgartirish mumkin?
- `::before`
- `::first-letter`
+ `::marker`
- `::list`
> `li::marker { color: red; }` — faqat belgini bo'yaydi, matnni emas.

? `::placeholder` nimani bezaydi?
- maydonga kiritilgan matnni
+ maydon bo'sh bo'lganda ko'rinadigan izoh matnini
- maydon chegarasini
- forma sarlavhasini
> `placeholder` atributidagi kulrang matn.

? Foydalanuvchi sichqoncha bilan belgilagan matn rangini qaysi psevdo-element o'zgartiradi?
- `::first-line`
- `:focus`
+ `::selection`
- `::highlight`
> `::selection { background: yellow; }` — belgilangan matn fonini o'zgartiradi.
@end
