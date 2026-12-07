---
title: Matnni belgilash: strong, em, mark, code va boshqalar
module: Matn
goal: Matn ichidagi so'zlarga ma'no beruvchi elementlarni (strong, em, mark, small, sub, sup, code, kbd, abbr, q, blockquote) to'g'ri qo'llash.
mdn: Learn_web_development/Core/Structuring_content/Emphasis_and_importance, Web/HTML/Element/strong, Web/HTML/Element/em, Web/HTML/Element/blockquote, Web/HTML/Element/abbr
---
Paragraf ichidagi ayrim so'zlarga alohida **ma'no** berish mumkin. Bu elementlar **satr ichida** (inline) ishlaydi — yangi qatorga o'tkazmaydi.

## Muhim va urg'u: strong va em

- `<strong>` — **muhim** matn (ogohlantirish, asosiy fikr). Odatda qalin chiqadi.
- `<em>` — **urg'u**: gapni o'qiganda ovoz bilan ta'kidlanadigan so'z. Odatda qiya chiqadi.

@demo 130
<p><strong>Diqqat!</strong> Imtihon ertaga soat 9:00 da.</p>
<p>Men <em>ertaga</em> boraman dedim, bugun emas.</p>
@end

::: info b va i haqida
`<b>` va `<i>` ham qalin va qiya qiladi, lekin ularda "muhim" yoki "urg'u" ma'nosi yo'q. Ko'rinish uchun CSS, ma'no uchun `<strong>`/`<em>` ishlating. `<i>` ba'zan atama yoki chet so'z uchun qo'llanadi.
:::

## Boshqa satr elementlari

| Element | Ma'nosi | Misol |
|---|---|---|
| `<mark>` | ajratib ko'rsatilgan (marker bilan) | qidiruvdagi topilgan so'z |
| `<small>` | kichik izoh, huquqiy yozuv | © 2026 |
| `<sub>` | pastki indeks | H₂O |
| `<sup>` | yuqori indeks | x² |
| `<code>` | kod parchasi | `let x = 1` |
| `<kbd>` | klaviatura tugmasi | Ctrl + C |
| `<abbr title="...">` | qisqartma, to'liq nomi `title` da | HTML |
| `<q>` | qisqa iqtibos (qo'shtirnoq o'zi qo'yiladi) | |
| `<del>` / `<ins>` | o'chirilgan / qo'shilgan matn | eski narx |

@demo 260
<p>Suv formulasi: H<sub>2</sub>O, kvadrat: x<sup>2</sup></p>
<p>Nusxa olish: <kbd>Ctrl</kbd> + <kbd>C</kbd></p>
<p>O'zgaruvchi: <code>let ism = "Ali"</code></p>
<p><abbr title="HyperText Markup Language">HTML</abbr> ustiga sichqonchani olib keling.</p>
<p>Narxi: <del>100 000</del> <ins>80 000</ins> so'm</p>
<p>Qidiruv: "HTML" so'zi <mark>HTML</mark> kursida topildi.</p>
<p><small>© 2026 Respect. Barcha huquqlar himoyalangan.</small></p>
@end

## Iqtiboslar: q va blockquote

- `<q>` — gap ichidagi qisqa iqtibos, brauzer qo'shtirnoqni o'zi qo'shadi.
- `<blockquote>` — alohida blok bo'lib turadigan uzun iqtibos. Manbani `cite` atributida ko'rsatish mumkin.

@demo 170
<p>Ustoz aytdi: <q>Har kuni ozgina o'qish — katta natija.</q></p>
<blockquote cite="https://developer.mozilla.org">
  <p>HTML — vebning eng asosiy qurilish bloki.</p>
</blockquote>
@end

@task Muhim va urg'u
Birinchi paragrafdagi "Ogohlantirish:" so'zini `<strong>` ga, ikkinchi paragrafdagi "faqat" so'zini `<em>` ga o'rang.
--- html
<p>Ogohlantirish: pol ho'l.</p>
<p>Men faqat choy ichaman.</p>
--- yechim-html
<p><strong>Ogohlantirish:</strong> pol ho'l.</p>
<p>Men <em>faqat</em> choy ichaman.</p>
--- tekshir
strong | @matn | =Ogohlantirish:
em | @matn | =faqat
@end

@task Formulalar
Formulalardagi raqamlarni to'g'rilang: CO2 da `2` pastki indeks (`<sub>`), E = mc2 da `2` yuqori indeks (`<sup>`) bo'lsin.
--- html
<p>Karbonat angidrid: CO2</p>
<p>Eynshteyn formulasi: E = mc2</p>
--- yechim-html
<p>Karbonat angidrid: CO<sub>2</sub></p>
<p>Eynshteyn formulasi: E = mc<sup>2</sup></p>
--- tekshir
sub | @matn | =2
sup | @matn | =2
@end

@amaliyot Darslik sahifasi
Dasturlash darsligidan bir parchani belgilab chiqamiz.
--- html
<p>HTML sahifani saqlash uchun Ctrl + S bosing.</p>
<p>Paragraf teg p bilan yoziladi.</p>
<p>Esda tuting: teglar yopilishi shart.</p>
--- qadam
Birinchi paragrafda `Ctrl` va `S` ni alohida-alohida `<kbd>` ga o'rang.
--- tekshir
kbd | @soni | 2
--- qadam
Ikkinchi paragrafdagi `p` harfini `<code>` ga o'rang.
--- tekshir
code | @matn | =p
--- qadam
Uchinchi paragrafdagi "Esda tuting:" ni `<strong>` qiling, `HTML` so'zini esa `<abbr title="HyperText Markup Language">` ga o'rang.
--- tekshir
strong | @matn | =Esda tuting:
abbr | @attr:title | =HyperText Markup Language
--- yechim-html
<p><abbr title="HyperText Markup Language">HTML</abbr> sahifani saqlash uchun <kbd>Ctrl</kbd> + <kbd>S</kbd> bosing.</p>
<p>Paragraf teg <code>p</code> bilan yoziladi.</p>
<p><strong>Esda tuting:</strong> teglar yopilishi shart.</p>
@end

@test
? `<strong>` ning ma'nosi nima?
+ Muhim matn
- Faqat qalin shrift, ma'nosiz
- Kod parchasi
- Iqtibos
> Ko'rinish uchun CSS, ma'no uchun `<strong>`.

? Gapda ovoz bilan urg'u beriladigan so'z uchun qaysi element?
+ `<em>`
- `<mark>`
- `<small>`
- `<kbd>`
> `<em>` — emphasis, urg'u.

? H₂O dagi 2 uchun qaysi element?
+ `<sub>`
- `<sup>`
- `<small>`
- `<code>`
> Pastki indeks — subscript.

? Qisqartmaning to'liq nomi qayerda yoziladi?
+ `<abbr>` ning `title` atributida
- `<abbr>` ning `href` atributida
- `<q>` ichida
- `<head>` da
> Sichqoncha ustiga kelganda ko'rinadi.

? Uzun, alohida blok iqtibos uchun qaysi element?
+ `<blockquote>`
- `<q>`
- `<cite>` faqat
- `<pre>`
> `<q>` — gap ichidagi qisqa iqtibos.
@end
