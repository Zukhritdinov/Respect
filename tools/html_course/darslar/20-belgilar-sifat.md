---
title: Maxsus belgilar, izohlar va kod sifati
module: Qo'shimcha imkoniyatlar
goal: HTML maxsus belgilar (entity) bilan ishlash, izoh yozish, kodni toza va to'g'ri yozish qoidalari va validator bilan tekshirish.
mdn: Glossary/Character_reference, Learn_web_development/Core/Structuring_content/Debugging_HTML, Web/HTML/Element/meta
---
## Maxsus belgilar (entity)

`<` va `>` belgilari HTML da teg boshlanishi va oxiri. Agar matnda ularni **ko'rsatmoqchi** bo'lsangiz, brauzer adashadi. Buning uchun maxsus yozuvlar — **entity** (belgi havolalari) bor: `&` bilan boshlanib, `;` bilan tugaydi.

| Ko'rinadi | Yoziladi | Izoh |
|---|---|---|
| `<` | `&lt;` | less than |
| `>` | `&gt;` | greater than |
| `&` | `&amp;` | ampersand |
| `"` | `&quot;` | atribut ichida qo'shtirnoq |
| (bo'shliq) | `&nbsp;` | ajralmas bo'shliq |
| © | `&copy;` | |
| → | `&rarr;` | |

@demo 170
<p>Teg shunday yoziladi: &lt;p&gt;Matn&lt;/p&gt;</p>
<p>Tom &amp; Jerry · &copy; 2026 · Keyingi &rarr;</p>
<p>100&nbsp;000&nbsp;so'm — bu raqamlar qator oxirida bo'linmaydi.</p>
@end

`&nbsp;` — ajralmas bo'shliq: uning ikki tomonidagi so'zlar qator oxirida ajralib ketmaydi ("100 000", "5 kg"). Bo'shliq ko'paytirish uchun ishlatmang — buning uchun CSS bor.

UTF-8 da ©, →, emoji kabi belgilarni to'g'ridan-to'g'ri yozsa ham bo'ladi. Entity faqat `<`, `>`, `&` (va atribut ichidagi `"`) uchun shart.

## Izohlar

```html
<!-- Bu izoh: brauzer uni ko'rsatmaydi -->
<!-- TODO: aloqa formasini qo'shish -->
```

Izoh kodni tushuntirish yoki vaqtincha o'chirib qo'yish uchun. Lekin u sahifa kodida **hammaga ko'rinadi** (Ctrl+U) — parol yoki maxfiy ma'lumot yozmang.

## Toza kod qoidalari

- Teglar va atributlarni **kichik harf** bilan yozing.
- Atribut qiymatlarini doim **qo'shtirnoqqa** oling.
- Ichki elementlarni **chekinish** (2 yoki 4 bo'shliq) bilan yozing — tuzilma ko'rinib tursin.
- Har ochilgan tegni yoping (bo'sh elementlardan tashqari), teglar kesishmasin.
- `id` takrorlanmasin; `alt` va `label` ni unutmang.
- Ko'rinish uchun eski atributlar (`border`, `align`, `bgcolor`, `<font>`, `<center>`) emas — CSS.

@demo 200
<ul>
<li>Chekinishsiz kodni o'qish qiyin<li>Bu yerda li yopilmagan
</ul>
<p>Brauzer xatolarni "tuzatib" ko'rsatishga harakat qiladi — lekin har doim siz o'ylagandek emas.</p>
@end

## Validator

Brauzerlar HTML xatolarini kechiradi — sahifa baribir ochiladi, shuning uchun xato ko'zga tashlanmaydi. Uni topish uchun **validator** bor: [validator.w3.org](https://validator.w3.org/) — faylni yoki kodni joylab, xatolar ro'yxatini olasiz. Brauzerning dasturchi vositalari (F12 → Elements) ham brauzer kodingizni qanday "tushunganini" ko'rsatadi.

::: check O'zingizni tekshiring
Oldingi darslarda yozgan sahifangizni validator'da tekshiring. Eng ko'p uchraydigan xatolar: yopilmagan teg, takrorlangan `id`, `alt` siz rasm, `li` ning `ul` dan tashqarida turishi.
:::

@task Kodni ko'rsatish
Paragrafda HTML kodi ko'rinishi kerak, lekin brauzer uni teg deb tushunyapti. `<` va `>` ni `&lt;` va `&gt;` bilan almashtiring, shunda matnda **&lt;br&gt;** so'zi ko'rinsin.
--- html
<p>Qator ko'chirish uchun <br> tegi ishlatiladi.</p>
--- yechim-html
<p>Qator ko'chirish uchun &lt;br&gt; tegi ishlatiladi.</p>
--- tekshir
p | @matn | ~<br>
p br | @bor | yo'q
@end

@task Ajralmas bo'shliq
Narx qator oxirida bo'linib ketmasin: "250" va "000" orasidagi, "000" va "so'm" orasidagi bo'shliqlarni `&nbsp;` bilan almashtiring.
--- html
<p>Kurs narxi: 250 000 so'm</p>
--- yechim-html
<p>Kurs narxi: 250&nbsp;000&nbsp;so'm</p>
--- tekshir
p | @matn | ~250
p | @matn | !Kurs narxi: 250 000 so'm
@end

@amaliyot Kodni tozalash
Quyidagi eski uslubdagi kodni zamonaviy va to'g'ri qilamiz.
--- html
<CENTER><H1>Do'kon</H1></CENTER>
<P>Tom & Jerry o'yinchoqlari</P>
<ul>
<li>Mushuk
<li>Sichqon
</ul>
--- qadam
`<center>` ni olib tashlang (markazlash CSS bilan qilinadi), sarlavha qolsin.
--- tekshir
center | @bor | yo'q
h1 | @matn | =Do'kon
--- qadam
`&` belgisini `&amp;` bilan yozing — matnda "Tom & Jerry" ko'rinib tursin — va qolgan teglarni kichik harf bilan yozing.
--- qadam
Ro'yxat bandlarini to'g'ri yoping va ro'yxatga yana bitta band qo'shing (jami 3 ta).
--- tekshir
ul > li | @soni | 3
--- yechim-html
<h1>Do'kon</h1>
<p>Tom &amp; Jerry o'yinchoqlari</p>
<ul>
  <li>Mushuk</li>
  <li>Sichqon</li>
  <li>Kuchukcha</li>
</ul>
@end

@test
? `<` belgisini matnda ko'rsatish uchun nima yoziladi?
+ `&lt;`
- `&gt;`
- `&amp;`
- `\<`
> less than.

? `&nbsp;` nima?
+ Ajralmas bo'shliq — ikki tomonidagi so'zlar ajralmaydi
- Yangi qator
- Tab belgisi
- Bo'sh paragraf
> Masalan, "100 000" yoki "5 kg" uchun.

? HTML izohi qanday yoziladi?
+ `<!-- izoh -->`
- `// izoh`
- `/* izoh */`
- `# izoh`
> `//` va `/* */` — JavaScript/CSS izohlari.

? Izohga parol yozish xavfsizmi?
+ Yo'q — izoh sahifa kodida hammaga ko'rinadi
- Ha, brauzer uni ko'rsatmaydi
- Ha, agar `<head>` da bo'lsa
- Faqat https da xavfsiz
> Ctrl+U bilan istalgan kishi ko'radi.

? HTML xatolarini topish uchun qaysi vosita?
+ validator.w3.org
- Kalkulyator
- Brauzer tarixi
- Antivirus
> W3C validator.
@end
