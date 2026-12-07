---
title: Kombinatorlar
module: Selektorlar
goal: Elementlarni HTML daraxtidagi munosabatiga ko'ra tanlash: avlod, farzand, qo'shni va ukalar.
mdn: Learn_web_development/Core/Styling_basics/Combinators, Web/CSS/Descendant_combinator, Web/CSS/Child_combinator, Web/CSS/Next-sibling_combinator, Web/CSS/Subsequent-sibling_combinator
---
HTML — bu **daraxt**: elementlar bir-birining ichida joylashadi. Ichidagisi — *farzand* (child), uning ichidagilari ham — *avlod* (descendant), bir ota-onaning farzandlari — *aka-uka* (sibling). **Kombinatorlar** selektorlarni shu munosabatlar orqali bog'laydi.

```html
<article>            <!-- ota-ona -->
  <h2>Sarlavha</h2>  <!-- farzand -->
  <p>Matn <a>havola</a></p>  <!-- p — farzand, a — avlod (nevara) -->
  <p>Yana matn</p>   <!-- birinchi p ning ukasi -->
</article>
```

| Kombinator | Yozilishi | Ma'nosi |
|---|---|---|
| Avlod | `A B` (bo'sh joy) | A ichidagi **istalgan chuqurlikdagi** B |
| Farzand | `A > B` | A ning **bevosita** farzandi B |
| Keyingi qo'shni | `A + B` | A dan **darhol keyin** kelgan B |
| Keyingi ukalar | `A ~ B` | A dan keyin kelgan **barcha** B ukalar |

## Avlod kombinatori (bo'sh joy)

```css
article a { color: crimson; }   /* article ichidagi barcha havolalar */
.menu li { display: inline; }   /* .menu ichidagi barcha li lar */
```

Bu eng ko'p ishlatiladigan kombinator. "Shu bo'lim ichidagi" degan ma'noni beradi.

## Farzand kombinatori `>`

Faqat **birinchi darajadagi** farzandlarni tanlaydi, nevaralarni emas. Ichma-ich ro'yxatlarda farq yaqqol ko'rinadi:

@demo 220
<ul class="tree">
  <li>Mevalar
    <ul>
      <li>Olma</li>
      <li>Nok</li>
    </ul>
  </li>
  <li>Sabzavotlar</li>
</ul>
--- css
/* Faqat tashqi ro'yxatning bevosita farzandlari */
.tree > li {
  color: navy;
  font-weight: bold;
}

/* Ichki ro'yxatdagi li lar — o'z uslubi */
.tree li li {
  color: gray;
  font-weight: normal;
}
@end

`.tree > li` ni `.tree li` ga almashtirib ko'ring va ikkinchi qoidani o'chiring — ichki elementlar ham ko'k va qalin bo'ladi.

## Keyingi qo'shni `+`

Elementdan **darhol keyin** turgan bitta ukasini tanlaydi. Klassik misol — sarlavhadan keyingi birinchi paragraf:

@demo 200
<h2>Maqola</h2>
<p>Sarlavhadan keyingi birinchi paragraf — kirish so'zi.</p>
<p>Ikkinchi paragraf oddiy.</p>
<p>Uchinchi paragraf ham oddiy.</p>
--- css
h2 + p {
  font-size: 19px;
  color: teal;
}
@end

Yana bir mashhur usul — "lobotomized owl": `* + *` yoki `.stack > * + *` — birinchisidan boshqa har bir elementga yuqoridan oraliq berish.

## Keyingi ukalar `~`

Elementdan keyin keladigan **barcha** ukalarni tanlaydi (darhol keyin bo'lishi shart emas):

@demo 170
<p>Oldingi paragraf — tanlanmaydi</p>
<h3>Sarlavha</h3>
<p>Keyingi 1</p>
<div>Div (p emas)</div>
<p>Keyingi 2</p>
--- css
h3 ~ p {
  color: purple;
  font-style: italic;
}
@end

Bu ko'pincha checkbox bilan ishlatilgan: `input:checked ~ .panel { display: block; }`. Hozir `:has()` ko'p hollarda qulayroq.

## Kombinatorlarni birga ishlatish

```css
.card > .card-body p + p { margin-top: 8px; }
/* .card ning bevosita farzandi .card-body ichidagi, boshqa p dan keyin kelgan p */
```

::: tip Selektorni juda uzun qilmang
`body div.main ul.nav > li a` kabi uzun zanjirlar mo'rt: HTML biroz o'zgarsa, ishlamay qoladi va spetsifikligi oshib ketadi. Iloji bo'lsa, kerakli elementga klass bering: `.nav-link`. Odatda 1–3 qismli selektor yetarli.
:::

::: check O'zingizni tekshiring
`div p`, `div > p`, `div + p`, `div ~ p` — har biri qaysi `p` larni tanlaydi? Bir varaqqa kichik HTML chizib, javob bering.
:::

@task Faqat bevosita farzandlar
`.nav` ning **bevosita farzandi** bo'lgan `a` havolalar rangi `white`, foni `darkslateblue` bo'lsin. Ichki `.sub` dagi havola o'zgarmasin.
--- html
<nav class="nav">
  <a href="#">Bosh sahifa</a>
  <a href="#">Kurslar</a>
  <div class="sub"><a href="#">Ichki havola</a></div>
</nav>
--- css
.nav a {
  padding: 4px 8px;
}
--- yechim
.nav a {
  padding: 4px 8px;
}

.nav > a {
  color: white;
  background-color: darkslateblue;
}
--- tekshir
.nav > a | color | white
.nav > a | background-color | darkslateblue
.sub a | background-color | =rgba(0, 0, 0, 0)
@end

@task Rasm izohi
`img` dan **darhol keyin** kelgan `p` ning matni `gray` rangda va `font-size: 14px` bo'lsin. Boshqa paragraflar o'zgarmasin.
--- html
<p>Kirish matni.</p>
<img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='50'%3E%3Crect width='120' height='50' fill='%2393c5fd'/%3E%3C/svg%3E" alt="">
<p>Rasm izohi: ko'k to'rtburchak.</p>
<p>Davomi.</p>
--- css
--- yechim
img + p {
  color: gray;
  font-size: 14px;
}
--- tekshir
p:nth-of-type(2) | color | gray
p:nth-of-type(2) | font-size | 14px
p:nth-of-type(3) | font-size | 16px
@end

@amaliyot Chat oynasi
Messenjer suhbati. Klasslar kam — ishning ko'p qismini kombinatorlar (`>`, `+`, `~`, bo'sh joy) bajaradi.
--- html
<div class="chat">
  <h4 class="title">Dilshod</h4>
  <div class="msg them">Salom! Darsga borasanmi?</div>
  <div class="msg me">Ha, albatta</div>
  <div class="msg me">10 daqiqada chiqaman</div>
  <div class="msg them">
    Zo'r. Mana kecha yozganing:
    <div class="reply"><div class="msg">Ertaga CSS dan nazorat bor</div></div>
  </div>
  <p class="time">Bugun, 08:42</p>
</div>
--- css
.chat {
  max-width: 320px;
  padding: 12px;
  background: #f1f5f9;
  font-family: sans-serif;
}

.me {
  background: #4f46e5;
  color: white;
  margin-left: 60px;
}

.them {
  background: white;
  margin-right: 60px;
}
--- qadam
Faqat `.chat` ning **bevosita** farzandi bo'lgan xabarlarga (`.chat > .msg`) `padding: 8px 12px` va `border-radius: 12px` bering. Iqtibos ichidagi xabar (`.reply .msg`) bularni olmasin.
--- tekshir
.chat > .msg | padding-top | 8px
.chat > .msg | border-top-left-radius | 12px
.reply .msg | padding-top | =0px
--- qadam
Ketma-ket kelgan xabarlar orasida joy bo'lsin: xabardan **darhol keyin** kelgan xabarga (`.msg + .msg`) `margin-top: 6px` bering. Iqtibos ichidagi xabarni bezang: `.reply` uchun chap chegara `3px solid #a5b4fc`, ichidagi matn (`.reply .msg`) `gray` rangda.
--- tekshir
.msg + .msg | margin-top | 6px
.reply | border-left-style | solid
.reply | border-left-color | #a5b4fc
.reply .msg | color | gray
--- qadam
Sarlavhadan keyingi **barcha** qo'shni elementlar orasidan vaqt yozuvini toping: `.title ~ .time` — shrift `12px`, rangi `gray`, o'ngga tekislangan (`text-align: right`).
--- tekshir
.title ~ .time | font-size | 12px
.title ~ .time | color | gray
.title ~ .time | text-align | right
--- yechim
.chat {
  max-width: 320px;
  padding: 12px;
  background: #f1f5f9;
  font-family: sans-serif;
}

.chat > .msg {
  padding: 8px 12px;
  border-radius: 12px;
}

.msg + .msg {
  margin-top: 6px;
}

.me {
  background: #4f46e5;
  color: white;
  margin-left: 60px;
}

.them {
  background: white;
  margin-right: 60px;
}

.reply {
  margin-top: 6px;
  padding-left: 8px;
  border-left: 3px solid #a5b4fc;
}

.reply .msg {
  color: gray;
}

.title ~ .time {
  font-size: 12px;
  color: gray;
  text-align: right;
}
@end

@test
? `nav a` (bo'sh joy bilan) nimani tanlaydi?
- faqat `nav` ning bevosita farzandi bo'lgan havolalarni
+ `nav` ichidagi istalgan chuqurlikdagi havolalarni
- `nav` dan keyin kelgan havolani
- `nav` va barcha havolalarni
> Bo'sh joy — avlod kombinatori: ichida qayerda bo'lmasin.

? `ul > li` dagi `>` nimani anglatadi?
+ faqat bevosita farzand
- istalgan avlod
- keyingi qo'shni
- barcha qo'shnilar
> `>` ichma-ich ro'yxatdagi nevara `li` larni tanlamaydi.

? `h2 + p` qaysi `p` ni tanlaydi?
- `h2` ichidagi `p` ni
- `h2` dan oldingi `p` ni
+ `h2` dan darhol keyin turgan bitta `p` ni
- `h2` dan keyingi barcha `p` larni
> `+` — darhol keyingi qo'shni. Barcha keyingi qo'shnilar uchun `~` ishlatiladi.

? HTML: `<h2></h2><img><p>A</p><p>B</p>`. `h2 ~ p` nechta elementni tanlaydi?
- 0
- 1
+ 2
- 3
> `~` orada boshqa element bo'lsa ham keyingi barcha `p` qo'shnilarni tanlaydi.

? `.menu > li > a` selektori qaysi havolani tanlamaydi?
- `.menu` ning farzandi `li` ichidagi to'g'ridan-to'g'ri `a` ni
+ `li` ichidagi `span` ga o'ralgan `a` ni
- birinchi `li` dagi `a` ni
- oxirgi `li` dagi `a` ni
> Har bir `>` — bir pog'ona. `span` qo'shimcha pog'ona qo'shib, zanjirni uzadi.
@end
