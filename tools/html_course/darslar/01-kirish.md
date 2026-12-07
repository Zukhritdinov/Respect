---
title: HTML nima: teg, element, atribut
module: Boshlash
goal: HTML ning vazifasini tushunish, teg, element va atribut nima ekanini bilish, oddiy sahifaning tuzilishini o'qiy olish.
mdn: Learn_web_development/Core/Structuring_content/Basic_HTML_syntax, Web/HTML, Glossary/HTML
---
**HTML** (HyperText Markup Language — "gipermatn belgilash tili") — veb-sahifaning **mazmuni va tuzilishini** belgilaydigan til. U dasturlash tili emas: unda shart, sikl yoki hisob-kitob yo'q. HTML brauzerga "bu sarlavha", "bu paragraf", "bu rasm", "bu havola" deb aytadi, xolos.

Veb-sahifani uch qatlam deb tasavvur qiling:

| Qatlam | Til | Vazifasi |
|---|---|---|
| Tuzilma | **HTML** | nima bor: sarlavha, matn, rasm, forma |
| Ko'rinish | CSS | qanday ko'rinadi: rang, shrift, joylashuv |
| Xatti-harakat | JavaScript | nima qiladi: tugma bosilganda, ma'lumot kelganda |

## Teg va element

HTML hujjat **teglar** bilan yoziladi. Teg burchakli qavslar ichidagi nom: `<p>`. Ko'pchilik teglar juft bo'ladi — **ochuvchi** `<p>` va **yopuvchi** `</p>` (yopuvchida `/` bor). Ular orasidagi narsa — **mazmun**.

Ochuvchi teg + mazmun + yopuvchi teg birgalikda **element** deyiladi:

```html
<p>Men paragrafman.</p>
```

@demo 150
<h1>Salom, dunyo!</h1>
<p>Bu mening birinchi sahifam.</p>
<p>HTML — sahifaning <strong>suyagi</strong>.</p>
@end

Muharrirda matnni o'zgartirib ko'ring — natija darhol yangilanadi.

## Ichma-ich elementlar

Element ichida boshqa element bo'lishi mumkin. Yuqorida `<strong>` paragraf **ichida** turibdi. Qoida: ichkarida ochilgan element ichkarida yopiladi — teglar kesishmasligi kerak.

```html
<p>To'g'ri: <strong>qalin</strong> matn.</p>
<p>Noto'g'ri: <strong>qalin</p></strong>
```

## Bo'sh elementlar

Ba'zi elementlarning mazmuni bo'lmaydi va yopuvchi tegi yo'q: `<br>` (yangi qator), `<hr>` (gorizontal chiziq), `<img>` (rasm), `<input>` (forma maydoni). Ular **bo'sh** (void) elementlar deyiladi.

## Atributlar

Atribut — elementga qo'shimcha ma'lumot. U ochuvchi teg ichida `nom="qiymat"` ko'rinishida yoziladi:

```html
<a href="https://developer.mozilla.org">MDN sayti</a>
<p class="izoh" title="Sichqonchani olib keling">Izohli paragraf</p>
```

- `href` — havola qayerga olib boradi;
- `class` — elementga nom (CSS va JS shu nom orqali topadi);
- `title` — sichqoncha ustiga kelganda chiqadigan maslahat.

Qiymatni doim qo'shtirnoqqa oling. Atributlar orasiga bo'sh joy qo'yiladi.

@demo 120
<p title="Men maslahatman!">Sichqonchani shu matn ustiga olib keling.</p>
<a href="https://developer.mozilla.org/ru/" title="MDN ochiladi">MDN havolasi</a>
@end

::: tip Katta-kichik harf
Teg nomlari katta-kichik harfga sezgir emas (`<P>` ham ishlaydi), lekin hamma kichik harf bilan yozadi — shunday odat qiling.
:::

## Sahifaning to'liq tuzilishi

Har bir HTML fayl shunday "skelet"dan boshlanadi:

```html
<!DOCTYPE html>
<html lang="uz">
  <head>
    <meta charset="utf-8">
    <title>Sahifa nomi</title>
  </head>
  <body>
    <h1>Ko'rinadigan mazmun shu yerda</h1>
  </body>
</html>
```

- `<!DOCTYPE html>` — brauzerga "bu zamonaviy HTML" deydi;
- `<html lang="uz">` — butun hujjatning ildizi, `lang` — sahifa tili;
- `<head>` — sahifa haqidagi ma'lumot (ko'rinmaydi): kodlash, nom, uslublar;
- `<body>` — foydalanuvchi ko'radigan hamma narsa.

Jonli misollarda biz faqat `<body>` ichini yozamiz — qolgan qismni sayt o'zi qo'shadi.

::: info Uyda mashq qilish
Kompyuterda `index.html` fayl yarating, yuqoridagi skeletni yozing va faylni brauzerda oching. O'zgartirgandan keyin sahifani yangilang (F5). Kod uchun VS Code kabi muharrir qulay.
:::

@task Birinchi sarlavha
Sahifaga `<h1>` sarlavha qo'shing, matni: **Mening sahifam**. Uning ostiga bitta paragraf (`<p>`) yozing — matni istalgan.
--- html
<!-- shu yerga yozing -->
--- yechim-html
<h1>Mening sahifam</h1>
<p>Bu yerda men HTML o'rganaman.</p>
--- tekshir
h1 | @matn | =Mening sahifam
p | @soni | >=1
@end

@task Atribut qo'shish
Paragrafga `title` atributini qo'shing, qiymati: **Maslahat**. Havolaga esa `href="https://developer.mozilla.org"` atributini bering.
--- html
<p>Ustimga sichqonchani olib keling.</p>
<a>MDN ga o'tish</a>
--- yechim-html
<p title="Maslahat">Ustimga sichqonchani olib keling.</p>
<a href="https://developer.mozilla.org">MDN ga o'tish</a>
--- tekshir
p | @attr:title | =Maslahat
a | @attr:href | =https://developer.mozilla.org
@end

@amaliyot Tanishuv kartochkasi
O'zingiz haqingizda kichik kartochka yasaymiz.
--- html
<!-- kartochkani shu yerga yozing -->
--- qadam
Ismingizni `<h1>` sarlavha qilib yozing.
--- tekshir
h1 | @bor | ha
--- qadam
Sarlavha ostiga o'zingiz haqingizda **ikkita** paragraf yozing.
--- tekshir
p | @soni | >=2
--- qadam
Paragraflardan birida bir so'zni `<strong>` bilan ajratib ko'rsating.
--- tekshir
p strong | @bor | ha
--- yechim-html
<h1>Aziz Karimov</h1>
<p>Men <strong>o'qituvchiman</strong>.</p>
<p>Hozir HTML o'rganyapman.</p>
@end

@test
? HTML nima?
+ Sahifa mazmuni va tuzilishini belgilash tili
- Dasturlash tili
- Ma'lumotlar bazasi tili
- Rang va shriftlar tili
> HTML tuzilmani belgilaydi; ko'rinish — CSS, harakat — JavaScript.

? Element nimadan iborat?
+ Ochuvchi teg, mazmun va yopuvchi teg
- Faqat ochuvchi tegdan
- Atribut va qiymatdan
- Fayl nomidan
> Masalan: `<p>Matn</p>` — bitta element.

? Qaysi biri bo'sh (void) element?
+ `<br>`
- `<p>`
- `<h1>`
- `<strong>`
> `<br>`, `<hr>`, `<img>`, `<input>` ning yopuvchi tegi yo'q.

? Atribut qayerda yoziladi?
+ Ochuvchi teg ichida
- Yopuvchi teg ichida
- Element mazmunida
- `<head>` ichida
> `<a href="...">` — atribut ochuvchi tegda.

? Foydalanuvchi ko'radigan mazmun qaysi element ichida bo'ladi?
+ `<body>`
- `<head>`
- `<title>`
- `<meta>`
> `<head>` da sahifa haqidagi ko'rinmas ma'lumot turadi.
@end
