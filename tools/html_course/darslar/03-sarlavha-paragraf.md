---
title: Sarlavhalar, paragraflar va bo'shliqlar
module: Matn
goal: h1–h6 sarlavhalar darajasini to'g'ri qo'llash, paragraf, br va hr bilan ishlash, HTML bo'shliqlarni qanday qabul qilishini tushunish.
mdn: Learn_web_development/Core/Structuring_content/Headings_and_paragraphs, Web/HTML/Element/Heading_Elements, Web/HTML/Element/p, Web/HTML/Element/br
---
Matnning ikki asosiy qurilish bloki — **sarlavha** va **paragraf**.

## Sarlavhalar: h1 dan h6 gacha

HTML da olti darajali sarlavha bor. `<h1>` — eng muhimi (sahifa nomi), `<h2>` — bo'limlar, `<h3>` — bo'lim ichidagi kichik bo'limlar va hokazo.

@demo 290
<h1>h1 — sahifa sarlavhasi</h1>
<h2>h2 — bo'lim</h2>
<h3>h3 — kichik bo'lim</h3>
<h4>h4</h4>
<h5>h5</h5>
<h6>h6</h6>
@end

Sarlavhalar kitobning mundarijasiga o'xshaydi: brauzer, qidiruv tizimlari va ekran o'quvchilar sahifa tuzilishini aynan shular orqali tushunadi.

::: tip Qoidalar
- Sahifada odatda **bitta** `<h1>` bo'ladi.
- Darajalarni sakrab o'tmang: `<h2>` dan keyin to'g'ridan-to'g'ri `<h4>` emas, `<h3>`.
- Sarlavhani matnni kattalashtirish uchun ishlatmang — o'lcham CSS ning ishi.
:::

## Paragraf

`<p>` — matn paragrafi. Brauzer har paragraf ustida va ostida bo'sh joy qoldiradi.

## Bo'shliqlar "yutiladi"

HTML da kod ichidagi bir nechta bo'shliq, tab va yangi qatorlar **bitta bo'shliqqa** aylanadi:

@demo 150
<p>Bu     so'zlar      orasida
ko'p    bo'shliq    bor,
lekin   brauzer   bittasini   ko'rsatadi.</p>
@end

Shuning uchun yangi qatorga o'tish uchun Enter bosish yetmaydi.

## br — qator ko'chirish

`<br>` — matn ichida majburiy yangi qator. U she'r, manzil kabi qator tuzilishi muhim bo'lgan joylarda ishlatiladi. Paragraflar orasida joy ochish uchun `<br><br>` yozmang — buning uchun alohida `<p>` yarating.

@demo 150
<p>Toshkent shahri,<br>
Amir Temur ko'chasi, 1-uy,<br>
100000</p>
@end

## hr — mavzu almashishi

`<hr>` — gorizontal chiziq. Ma'nosi: matnda **mavzu almashdi** (masalan, hikoyada sahna o'zgardi).

## pre — formatni saqlash

`<pre>` ichida bo'shliqlar va qatorlar **aynan** saqlanadi, shrift odatda bir xil enli bo'ladi. Kod yoki ASCII-rasm uchun qulay.

@demo 140
<pre>
  /\_/\
 ( o.o )
  > ^ <   mushuk
</pre>
@end

@task Maqola tuzilmasi
Maqolaga tuzilma bering: birinchi qatorni `<h1>`, "Kirish" va "Xulosa" so'zlarini `<h2>` qiling, qolgan matnlarni `<p>` ga o'rang.
--- html
Mening sevimli kitobim
Kirish
Bu kitob menga juda yoqdi.
Xulosa
Hammaga o'qishni maslahat beraman.
--- yechim-html
<h1>Mening sevimli kitobim</h1>
<h2>Kirish</h2>
<p>Bu kitob menga juda yoqdi.</p>
<h2>Xulosa</h2>
<p>Hammaga o'qishni maslahat beraman.</p>
--- tekshir
h1 | @matn | =Mening sevimli kitobim
h2 | @soni | 2
p | @soni | 2
@end

@task She'r qatorlari
She'r bitta paragrafda turibdi, lekin qatorlar birlashib ketgan. Har qator oxiriga `<br>` qo'ying (jami 3 ta).
--- html
<p>Bahor keldi, gullar ochildi,
Qushlar qaytdi uyasiga,
Quyosh nurin sochdi,
Shodlik kirdi har uyga.</p>
--- yechim-html
<p>Bahor keldi, gullar ochildi,<br>
Qushlar qaytdi uyasiga,<br>
Quyosh nurin sochdi,<br>
Shodlik kirdi har uyga.</p>
--- tekshir
p br | @soni | 3
@end

@amaliyot Retsept sahifasi
Palov retsepti uchun to'g'ri sarlavha tuzilmasini yaratamiz.
--- html
<!-- retsept -->
--- qadam
Sahifa nomi: `<h1>` ichida **O'zbek palovi**.
--- tekshir
h1 | @matn | =O'zbek palovi
--- qadam
Ikkita bo'lim sarlavhasi (`<h2>`): **Masalliqlar** va **Tayyorlash**.
--- tekshir
h2 | @soni | 2
h2 | @matn | =Masalliqlar
--- qadam
Har bo'lim ostiga kamida bitta paragraf yozing, bo'limlar orasiga `<hr>` qo'ying.
--- tekshir
p | @soni | >=2
hr | @bor | ha
--- yechim-html
<h1>O'zbek palovi</h1>
<h2>Masalliqlar</h2>
<p>Guruch, go'sht, sabzi, piyoz, yog'.</p>
<hr>
<h2>Tayyorlash</h2>
<p>Avval go'shtni qovuring, keyin sabzi va guruchni qo'shing.</p>
@end

@test
? Sahifada odatda nechta `<h1>` bo'ladi?
+ Bitta
- Oltita
- Har paragrafda bitta
- Umuman bo'lmaydi
> `<h1>` — sahifaning asosiy sarlavhasi.

? `<h2>` dan keyin kichik bo'lim uchun qaysi sarlavha to'g'ri?
+ `<h3>`
- `<h4>`
- `<h6>`
- `<h1>`
> Darajalar sakrab o'tilmaydi.

? Kodda 5 ta bo'shliq yozilsa, brauzer nechta ko'rsatadi (oddiy paragrafda)?
+ Bitta
- Beshta
- Hech qancha
- Ikkita
> Ketma-ket bo'shliqlar bittaga aylanadi.

? Manzil kabi matnda yangi qatorga o'tish uchun nima ishlatiladi?
+ `<br>`
- `<hr>`
- Bir nechta bo'shliq
- `<h6>`
> `<br>` — majburiy qator ko'chirish.

? Qaysi element bo'shliq va qatorlarni aynan saqlaydi?
+ `<pre>`
- `<p>`
- `<br>`
- `<span>`
> `<pre>` — oldindan formatlangan matn.
@end
