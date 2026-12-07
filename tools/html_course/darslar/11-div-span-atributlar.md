---
title: div, span, blok va satr elementlari, global atributlar
module: Sahifa tuzilmasi
goal: Blok va satr elementlari farqini bilish, div va span ni qachon ishlatishni tushunish, id, class, title, hidden, lang va data-* atributlarini qo'llash.
mdn: Web/HTML/Element/div, Web/HTML/Element/span, Web/HTML/Global_attributes, Web/HTML/Global_attributes/data-*
---
## Blok va satr elementlari

HTML elementlarining ko'pchiligi ikki xil joylashadi:

- **Blok** elementlar yangi qatordan boshlanadi va butun enni egallaydi: `<p>`, `<h1>`–`<h6>`, `<ul>`, `<div>`, `<section>`, `<table>`.
- **Satr** (inline) elementlar matn ichida oqadi va faqat kerakli joyni egallaydi: `<a>`, `<strong>`, `<em>`, `<span>`, `<img>`, `<code>`.

@demo 190
<p style="background:#dbeafe">Paragraf — blok (butun en)</p>
<div style="background:#fde68a">div — blok</div>
<p>Matn ichida <span style="background:#bbf7d0">span</span>, <a href="#">havola</a> va <strong>strong</strong> — hammasi satr ichida.</p>
@end

Ko'rinishni CSS (`display`) bilan o'zgartirish mumkin, lekin elementni **ma'nosiga** qarab tanlang.

## div va span — ma'nosiz qutilar

- `<div>` — **blok** quti: bir nechta elementni guruhlash (masalan, CSS bilan kartochka yasash uchun).
- `<span>` — **satr** quti: matnning bir qismini ajratish (masalan, rang berish uchun).

Ularning hech qanday ma'nosi yo'q. Avval mos semantik element bormi — qarang (`<nav>`, `<article>`, `<strong>`...). Bo'lmasa — `div` yoki `span`.

## Global atributlar

Bu atributlarni **istalgan** elementga yozish mumkin:

| Atribut | Vazifasi |
|---|---|
| `id` | sahifada **yagona** nom: havola (`#id`), label, JavaScript uchun |
| `class` | bir nechta elementga umumiy nom (CSS uchun); bo'sh joy bilan bir nechta klass |
| `title` | maslahat matni |
| `hidden` | elementni yashiradi |
| `lang` | shu element tili (masalan, inglizcha iqtibos) |
| `dir` | yozuv yo'nalishi: `rtl` (arab, ibroniy) |
| `tabindex` | Tab tugmasi bilan fokuslanish tartibi |
| `data-*` | o'zingizning ma'lumotlaringiz (JavaScript o'qiydi) |

@demo 200
<p id="kirish" class="matn muhim">id va ikkita klassli paragraf</p>
<p title="Salom!">Ustimga sichqonchani olib keling</p>
<p hidden>Men yashirinman — ko'rinmayman</p>
<p lang="en">This paragraph is in English.</p>
<p dir="rtl">Bu matn o'ngdan chapga tekislanadi</p>
<button data-mahsulot-id="42" data-narx="15000">Savatga qo'shish</button>
@end

::: warn id takrorlanmasin
Bitta sahifada ikkita elementga bir xil `id` berish — xato. Takrorlanadigan nom kerak bo'lsa, `class` ishlating.
:::

## data-* atributlari

`data-` bilan boshlanadigan atributlar — o'zingiz o'ylab topgan ma'lumotlar uchun. Brauzer ularni ko'rsatmaydi, JavaScript esa oson o'qiydi (`tugma.dataset.narx`). Masalan, mahsulot kartochkasida id, narx, kategoriya.

@task Klass va id
Birinchi paragrafga `id="asosiy"`, ikkala paragrafga ham `class="izoh"` bering.
--- html
<p>Birinchi izoh</p>
<p>Ikkinchi izoh</p>
--- yechim-html
<p id="asosiy" class="izoh">Birinchi izoh</p>
<p class="izoh">Ikkinchi izoh</p>
--- tekshir
p#asosiy | @matn | =Birinchi izoh
p.izoh | @soni | 2
@end

@task Rangli so'z
Paragrafdagi "qizil" so'zini `<span class="qizil">` ga o'rang (CSS tayyor).
--- html
<p>Svetoforning qizil chirog'ida to'xtang.</p>
--- css
.qizil { color: red; font-weight: bold; }
--- yechim-html
<p>Svetoforning <span class="qizil">qizil</span> chirog'ida to'xtang.</p>
--- tekshir
span.qizil | @matn | =qizil
span.qizil | color | red
@end

@amaliyot Mahsulot kartochkasi
Do'kon uchun mahsulot kartochkasini yasaymiz.
--- html
<!-- kartochka -->
--- css
.card { border: 1px solid #cbd5e1; border-radius: 10px; padding: 12px; width: 220px; }
.narx { color: #16a34a; font-weight: bold; }
--- qadam
`<div class="card">` yarating, ichida `<h3>` (mahsulot nomi) bo'lsin.
--- tekshir
div.card h3 | @bor | ha
--- qadam
Kartochkaga paragraf qo'shing, unda narx `<span class="narx">` ichida bo'lsin.
--- tekshir
div.card p span.narx | @bor | ha
--- qadam
Kartochkaga `data-id="101"` atributini bering.
--- tekshir
div.card | @attr:data-id | =101
--- yechim-html
<div class="card" data-id="101">
  <h3>Choynak</h3>
  <p>Narxi: <span class="narx">45 000 so'm</span></p>
</div>
@end

@test
? Qaysi biri blok element?
+ `<div>`
- `<span>`
- `<a>`
- `<strong>`
> div butun enni egallaydi, yangi qatordan boshlanadi.

? `<span>` nima uchun ishlatiladi?
+ Matnning bir qismini ma'nosiz ajratish uchun (masalan, uslub berish)
- Sahifa navigatsiyasi uchun
- Yangi qatorga o'tish uchun
- Rasm qo'yish uchun
> Satr ichidagi ma'nosiz quti.

? Sahifada yagona bo'lishi shart bo'lgan atribut?
+ `id`
- `class`
- `title`
- `data-id`
> Takrorlanadigan nom uchun `class`.

? `hidden` atributi nima qiladi?
+ Elementni yashiradi
- Elementni o'chiradi
- Elementni shaffof qiladi, joyi qoladi
- Matnni qalin qiladi
> Element ko'rinmaydi va joy egallamaydi.

? O'zingizning ma'lumotingizni elementda saqlash uchun qaysi atributlar?
+ `data-*`
- `info-*`
- `my-*`
- `value-*`
> JavaScript ularni `dataset` orqali o'qiydi.
@end
