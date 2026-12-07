---
title: Havolalar
module: Havolalar va media
goal: a elementi bilan boshqa sahifa, sahifa ichidagi joy, email va telefonga havola qilish; mutlaq va nisbiy yo'llar, target va rel atributlarini bilish.
mdn: Learn_web_development/Core/Structuring_content/Creating_links, Web/HTML/Element/a, Web/HTML/Attributes/rel
---
Havola (link) — vebni "veb" qiladigan narsa: sahifalarni bir-biriga bog'laydi. Havola `<a>` (anchor — "langar") elementi bilan yoziladi, manzil `href` atributida.

```html
<a href="https://developer.mozilla.org">MDN sayti</a>
```

`<a>` ichidagi matn — foydalanuvchi bosadigan qism. U **aniq** bo'lsin: "bu yerni bosing" emas, "HTML kursi dasturi".

## Mutlaq va nisbiy manzil

- **Mutlaq** (absolute) — to'liq manzil, protokol bilan: `https://respect.uz/kurslar`. Boshqa saytlarga havola uchun.
- **Nisbiy** (relative) — joriy faylga nisbatan yo'l. O'z saytingiz ichida:

| Yozuv | Ma'nosi |
|---|---|
| `about.html` | shu papkadagi fayl |
| `kurslar/html.html` | ichki papkadagi fayl |
| `../index.html` | bir papka yuqoridagi fayl |
| `/kontakt.html` | sayt ildizidan boshlab |

## Sahifa ichidagi havola

Elementga `id` bering va havolada `#id` yozing — bosilganda sahifa shu joyga aylanadi. Uzun sahifalarda mundarija uchun qulay.

@demo 220
<p><a href="#xulosa">Xulosaga o'tish ↓</a></p>
<p style="height:300px">Uzun matn... (pastga aylantiring yoki havolani bosing)</p>
<h2 id="xulosa">Xulosa</h2>
<p>Siz shu yerga keldingiz!</p>
@end

## Email va telefon

```html
<a href="mailto:info@respect.uz">Bizga yozing</a>
<a href="tel:+998901234567">+998 90 123 45 67</a>
```

`mailto:` pochta dasturini, `tel:` telefonda qo'ng'iroqni ochadi.

## target va rel

`target="_blank"` — havolani **yangi varaqda** ochadi. Tashqi saytlar uchun ko'pincha `rel="noopener"` ham qo'shiladi: yangi sahifa sizning sahifangizni boshqara olmasin.

```html
<a href="https://developer.mozilla.org" target="_blank" rel="noopener">MDN (yangi varaqda)</a>
```

::: tip Ehtiyot bo'ling
Har havolani yangi varaqda ochavermang — foydalanuvchi "Orqaga" tugmasidan foydalana olmay qoladi. Odatda faqat tashqi saytlar yoki ish paytida yo'qotmaslik kerak bo'lgan sahifalar uchun.
:::

## download

`download` atributi bilan havola faylni ochish o'rniga **yuklab oladi**: `<a href="dastur.pdf" download>Dasturni yuklab olish</a>`.

## Havola ichida boshqa elementlar

`<a>` ichida rasm yoki butun kartochka bo'lishi mumkin — u holda hamma qism bosiladigan bo'ladi.

@demo 150
<a href="https://developer.mozilla.org/ru/docs/Web/HTML" title="MDN dagi HTML bo'limi">HTML qo'llanmasi</a> ·
<a href="mailto:info@example.com">Email</a> ·
<a href="tel:+998901234567">Qo'ng'iroq</a>
@end

@task Tashqi havola
Havola `https://developer.mozilla.org` ga olib borsin va yangi varaqda ochilsin (`target="_blank"`, `rel="noopener"`).
--- html
<a>MDN Web Docs</a>
--- yechim-html
<a href="https://developer.mozilla.org" target="_blank" rel="noopener">MDN Web Docs</a>
--- tekshir
a | @attr:href | =https://developer.mozilla.org
a | @attr:target | =_blank
a | @attr:rel | ~noopener
@end

@task Mundarija
Birinchi havola "Narxlar" sarlavhasiga olib borsin: sarlavhaga `id="narxlar"` bering va havolaning `href` ini `#narxlar` qiling.
--- html
<a href="">Narxlarga o'tish</a>
<h2>Narxlar</h2>
<p>Oyiga 300 000 so'm.</p>
--- yechim-html
<a href="#narxlar">Narxlarga o'tish</a>
<h2 id="narxlar">Narxlar</h2>
<p>Oyiga 300 000 so'm.</p>
--- tekshir
a | @attr:href | =#narxlar
h2 | @attr:id | =narxlar
@end

@amaliyot Aloqa bloki
Sayt pastidagi "Aloqa" blokini yasaymiz.
--- html
<h2>Aloqa</h2>
--- qadam
Email havolasi: `href="mailto:info@respect.uz"`, matni **info@respect.uz**.
--- tekshir
a[href^="mailto:"] | @attr:href | =mailto:info@respect.uz
--- qadam
Telefon havolasi: `href="tel:+998901234567"`.
--- tekshir
a[href^="tel:"] | @attr:href | =tel:+998901234567
--- qadam
Telegram kanaliga tashqi havola qo'shing (`https://t.me/...`), u yangi varaqda ochilsin.
--- tekshir
a[href^="https://t.me/"] | @attr:target | =_blank
--- yechim-html
<h2>Aloqa</h2>
<p><a href="mailto:info@respect.uz">info@respect.uz</a></p>
<p><a href="tel:+998901234567">+998 90 123 45 67</a></p>
<p><a href="https://t.me/respect_uz" target="_blank" rel="noopener">Telegram kanalimiz</a></p>
@end

@test
? Havola manzili qaysi atributda yoziladi?
+ `href`
- `src`
- `link`
- `url`
> hypertext reference.

? Sahifa ichidagi `id="top"` elementiga havola qanday yoziladi?
+ `href="#top"`
- `href="top"`
- `href="id:top"`
- `href=".top"`
> `#` — sahifa ichidagi joy.

? `target="_blank"` nima qiladi?
+ Havolani yangi varaqda ochadi
- Havolani yashiradi
- Faylni yuklab oladi
- Havolani o'chiradi
> Yangi varaq (tab) ochiladi.

? `../index.html` qanday yo'l?
+ Bir papka yuqoridagi fayl
- Shu papkadagi fayl
- Boshqa sayt
- Ichki papkadagi fayl
> `..` — ota papka.

? Email havolasi qanday boshlanadi?
+ `mailto:`
- `email:`
- `tel:`
- `https://mail`
> `mailto:` pochta dasturini ochadi.
@end
