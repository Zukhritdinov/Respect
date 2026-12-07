---
title: Float va ko'p ustunli matn
module: Maket (layout)
goal: Rasmni matn bilan o'rash uchun float va clear dan foydalanish, flow-root bilan float ni o'rash va matnni gazetadek ustunlarga bo'lish.
mdn: Learn_web_development/Core/CSS_layout/Floats, Learn_web_development/Core/CSS_layout/Multiple-column_Layout, Web/CSS/float, Web/CSS/clear, Web/CSS/columns
---
## float — matn bilan o'rash

`float` dastlab bitta maqsad uchun yaratilgan: **rasmni chapga yoki o'ngga surib, matnni uning atrofidan oqizish** — xuddi gazeta va jurnallardagidek.

@demo 230
<div class="article">
  <div class="pic">Rasm</div>
  <p>Float qilingan element o'z qatorining chap (yoki o'ng) chetiga suriladi, matn va inline elementlar esa uning atrofidan oqib o'tadi. Bu usul jurnal sahifalariga o'xshash ko'rinish beradi. Matn rasmning yonidan davom etadi va rasm tugagach, yana butun kenglikka yoyiladi. Shuning uchun float maqolalarda rasm joylashtirish uchun hamon ishlatiladi.</p>
</div>
--- css
.pic {
  float: left;
  width: 120px;
  height: 100px;
  margin: 0 14px 8px 0;
  background: linear-gradient(135deg, #f59e0b, #ef4444);
  color: white;
  display: grid;
  place-items: center;
  border-radius: 8px;
}

.article p {
  margin: 0;
  line-height: 1.6;
}
@end

`float: left` ni `right` ga o'zgartiring.

::: info Float — maket uchun emas
Flexbox va Grid paydo bo'lishidan oldin (2015 yilgacha) butun sayt maketlari float bilan qurilgan: ustunlar, menyular… Bu "hiyla" edi va ko'p muammo tug'dirgan. Bugun float faqat **o'z vazifasi** uchun — matnni rasm atrofida oqizish uchun ishlatiladi. Ustunli maket uchun 23–26-darslardagi flex va grid ishlatiladi.
:::

## clear — floatdan keyin

`clear` elementni float elementlar **ostidan** boshlashga majbur qiladi: `clear: left`, `clear: right`, `clear: both`.

@demo 200
<div class="pic">Float</div>
<p>Bu paragraf rasm yonidan oqadi.</p>
<p class="after">Bu paragraf clear: both — rasm ostidan boshlanadi.</p>
--- css
.pic {
  float: left;
  width: 100px;
  height: 90px;
  margin-right: 12px;
  background: #6366f1;
  color: white;
  display: grid;
  place-items: center;
}

.after {
  clear: both;
  background: #fef3c7;
  padding: 6px;
}
@end

## Float ni o'rash muammosi: flow-root

Float element ota-onasining balandligiga **hisoblanmaydi**. Agar ota-onada faqat float element bo'lsa, ota-ona "yiqilib" qoladi — balandligi nol bo'ladi va foni/chegarasi float ni o'ramaydi.

Zamonaviy yechim — ota-onaga `display: flow-root`. U yangi **blok formatlash konteksti** (BFC) yaratadi va float larni to'liq o'raydi:

@demo 230
<div class="wrap broken">
  <div class="fl">Float</div>
  Ota-ona float ni o'ramayapti
</div>
<div class="wrap fixed">
  <div class="fl">Float</div>
  display: flow-root bilan to'g'ri
</div>
--- css
.wrap {
  border: 3px solid #0f766e;
  background: #ccfbf1;
  padding: 6px;
  margin-bottom: 70px;
}

.fixed { display: flow-root; }

.fl {
  float: left;
  width: 90px;
  height: 90px;
  margin-right: 10px;
  background: #f97316;
  color: white;
  display: grid;
  place-items: center;
}
@end

(Eski kodlarda bu muammo `.clearfix::after { content: ""; display: table; clear: both; }` "hiylasi" bilan hal qilingan — uni ko'rsangiz tanib oling.)

### shape-outside

Float elementga **shakl** berish mumkin — matn doira yoki boshqa shakl atrofidan oqadi:

```css
.round {
  float: left;
  width: 150px;
  height: 150px;
  border-radius: 50%;
  shape-outside: circle(50%);
}
```

## Ko'p ustunli matn (multicol)

Uzun matnni gazetadek bir nechta ustunga bo'lish uchun:

| Xossa | Vazifasi |
|---|---|
| `column-count` | ustunlar soni |
| `column-width` | ustunning minimal kengligi — sig'ganicha ustun bo'ladi |
| `columns` | ikkalasining qisqa yozuvi |
| `column-gap` | ustunlar orasidagi masofa |
| `column-rule` | ustunlar orasidagi chiziq (border kabi) |
| `column-span: all` | element (masalan sarlavha) barcha ustunlarni egallaydi |
| `break-inside: avoid` | element ikki ustunga bo'linib ketmasin |

@demo 240
<div class="news">
  <h3>Yangiliklar</h3>
  <p>CSS ning ko'p ustunli maketi matnni avtomatik ravishda ustunlarga taqsimlaydi. Brauzer matnni birinchi ustunga to'ldiradi, keyin ikkinchisiga o'tadi.</p>
  <p>column-width bilan ishlaganda ustunlar soni ekran kengligiga qarab o'zgaradi: keng ekranda ko'proq, tor ekranda kamroq ustun bo'ladi. Bu moslashuvchan dizayn uchun qulay.</p>
  <p>Ustunlar orasidagi chiziq column-rule bilan beriladi va u border kabi yoziladi. Sarlavha esa column-span bilan barcha ustunlarni egallashi mumkin.</p>
</div>
--- css
.news {
  column-width: 180px;
  column-gap: 24px;
  column-rule: 1px solid #cbd5e1;
}

.news h3 {
  column-span: all;
  margin-top: 0;
}

.news p {
  margin: 0 0 10px;
  font-size: 14px;
  line-height: 1.5;
}
@end

Natija oynasi kengligini o'zgartiring — ustunlar soni o'zgaradi.

@task Rasmni o'ngga surish
`.photo` ni o'ngga suring (`float: right`) va chap tomondan `16px` tashqi chekinish bering (matn yopishib qolmasin).
--- html
<div class="photo"></div>
<p>Bu matn rasmning chap tomonidan oqib o'tishi kerak. Float qilingan rasm o'ng chetga suriladi, matn esa bo'sh qolgan joyni egallaydi va rasm tugagach, butun kenglikka yoyiladi.</p>
--- css
.photo {
  width: 110px;
  height: 90px;
  background: #22c55e;
  border-radius: 8px;
}
--- yechim
.photo {
  width: 110px;
  height: 90px;
  background: #22c55e;
  border-radius: 8px;
  float: right;
  margin-left: 16px;
}
--- tekshir
.photo | float | right
.photo | margin-left | 16px
@end

@task Uch ustunli matn
`.text` ni `3` ustunga bo'ling, ustunlar orasini `30px` qiling va orasiga `1px solid gray` chiziq qo'ying.
--- html
<div class="text">Ko'p ustunli maket katta hajmdagi matnni o'qishni osonlashtiradi. Har bir ustun tor bo'lgani uchun ko'z bir qatordan ikkinchisiga oson o'tadi. Bu usul gazeta va jurnallardan olingan va veb-sahifalarda ham qo'llaniladi. Ammo juda uzun matnda o'quvchi pastga va yana yuqoriga aylantirishi kerak bo'lishi mumkin.</div>
--- css
--- yechim
.text {
  column-count: 3;
  column-gap: 30px;
  column-rule: 1px solid gray;
}
--- tekshir
.text | column-count | 3
.text | column-gap | 30px
.text | column-rule-style | solid
.text | column-rule-color | gray
@end

@amaliyot Jurnal sahifasi
Bosma jurnaldagidek sahifa: rasm atrofini matn o'rab oladi, asosiy matn ikki ustunda, pastki qism esa float dan "tozalangan".
--- html
<article class="mag">
  <div class="photo">FOTO</div>
  <p class="intro">Qadimiy Buxoro ko'chalari bo'ylab sayr qilganingizda, har bir g'isht tarixdan so'zlaydi. Minoralar, gumbazlar va madrasalar asrlar davomida shaharning ruhini saqlab kelmoqda. Bu yerda vaqt sekinroq oqayotgandek tuyuladi.</p>
  <div class="columns">
    <p>Ark qal'asi shaharning eng qadimiy inshootlaridan biri hisoblanadi. U ko'p asrlar davomida hukmdorlar qarorgohi bo'lgan.</p>
    <p>Poyi Kalon majmuasi esa o'zining ulug'vor minorasi bilan mashhur. Minora balandligi qariyb 47 metrni tashkil etadi.</p>
    <p>Lyabi Hovuz atrofidagi choyxonalarda dam olish — har bir sayyohning sevimli mashg'uloti.</p>
  </div>
  <p class="footer">Matn: Sayohat jurnali, 2026</p>
</article>
--- css
.mag {
  max-width: 520px;
  font-family: Georgia, serif;
  line-height: 1.5;
}

.photo {
  height: 110px;
  background: linear-gradient(135deg, #f59e0b, #b45309);
  color: white;
  display: grid;
  place-items: center;
}

.footer {
  color: gray;
  font-size: 13px;
}
--- qadam
Rasm (`.photo`) chapga suzsin (`float: left`), kengligi `140px`, o'ngdan `12px` va pastdan `8px` tashqi chekinishga ega bo'lsin — matn uni o'rab oladi.
--- tekshir
.photo | float | left
.photo | width | 140px
.photo | margin-right | 12px
.photo | margin-bottom | 8px
--- qadam
`.columns` ichidagi matn ikki ustunga bo'linsin: `column-count: 2`, ustunlar orasi `24px` (`column-gap`), orada `1px solid #d6d3d1` chiziq (`column-rule`).
--- tekshir
.columns | column-count | 2
.columns | column-gap | 24px
.columns | column-rule-style | solid
--- qadam
Pastki yozuv (`.footer`) hech qanday float yonida turmasin: `clear: both`. Bundan tashqari `.columns` ham float dan tozalansin.
--- tekshir
.footer | clear | both
.columns | clear | both
--- yechim
.mag {
  max-width: 520px;
  font-family: Georgia, serif;
  line-height: 1.5;
}

.photo {
  float: left;
  width: 140px;
  margin: 0 12px 8px 0;
  height: 110px;
  background: linear-gradient(135deg, #f59e0b, #b45309);
  color: white;
  display: grid;
  place-items: center;
}

.columns {
  clear: both;
  column-count: 2;
  column-gap: 24px;
  column-rule: 1px solid #d6d3d1;
}

.footer {
  clear: both;
  color: gray;
  font-size: 13px;
}
@end

@test
? `float: left` qilingan rasm atrofida matn qanday joylashadi?
- rasm ostiga tushadi
+ rasmning o'ng tomonini o'rab oladi
- rasm ustiga chiqadi
- yashirinadi
> Float aynan shu maqsadda — gazeta uslubidagi o'rab olish uchun yaratilgan.

? `clear: both` nima qiladi?
- floatni o'chiradi
+ elementni chap va o'ngdagi barcha floatlardan pastga tushiradi
- elementni markazga qo'yadi
- elementni yashiradi
> `left` — faqat chapdagi, `right` — faqat o'ngdagi floatlardan.

? Ota element ichidagi hamma farzandlar float bo'lsa, ota balandligi nima bo'ladi?
+ 0 ga tushib qoladi ("qulaydi")
- eng baland farzand balandligida bo'ladi
- 100px bo'ladi
- avtomatik 100% bo'ladi
> Yechim: otaga `display: flow-root` berish.

? Matnni uch ustunga bo'lish uchun?
- `columns: 3px`
+ `column-count: 3`
- `display: columns(3)`
- `grid-columns: 3`
> Yoki `columns: 3`, yoki `column-width` bilan minimal kenglik berish.

? `column-rule` nima?
- ustun kengligi
+ ustunlar orasidagi ajratuvchi chiziq
- ustunlar soni
- ustun ichidagi chekinish
> `border` ga o'xshab yoziladi: `column-rule: 1px solid gray`.
@end
