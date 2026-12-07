---
title: CSS nima va u qanday ulanadi
module: Boshlash
goal: CSS ning vazifasini tushunish, uni HTML ga uch xil usulda ulash va CSS qoidasining tuzilishini o'rganish.
mdn: Learn_web_development/Core/Styling_basics/What_is_CSS, Learn_web_development/Core/Styling_basics/Getting_started, Web/CSS/Syntax
---
**CSS** (Cascading Style Sheets — "kaskadli uslublar jadvali") — veb-sahifaning **ko'rinishini** belgilaydigan til. HTML sahifaning *mazmuni va tuzilishini* beradi: sarlavha, paragraf, rasm, ro'yxat. CSS esa ularning *qanday ko'rinishini* aytadi: rangi, o'lchami, shrifti, joylashuvi, animatsiyasi.

Oddiy taqqoslash: HTML — uyning g'isht va devorlari, CSS — bo'yoq, mebel va bezak.

::: info Kurs qanday tuzilgan
Kurs MDN Web Docs dagi CSS bo'limi (o'quv qo'llanmalari va ma'lumotnoma) tartibida yozilgan. Har darsda **jonli misollar** bor: kodni o'zgartirsangiz, natija darhol o'ng tomonda (yoki pastda) yangilanadi. **Mashqlar** da esa "Tekshirish" tugmasi kodingizni avtomatik baholaydi. Har dars oxirida MDN dagi tegishli sahifalarga havolalar bor.
:::

## Birinchi misol

Quyidagi misolda HTML bitta sarlavha va paragrafdan iborat. CSS esa sarlavhani ko'k, paragrafni kulrang qiladi. **CSS** varag'idagi `navy` so'zini `crimson` ga almashtirib ko'ring:

@demo 150
<h1>Salom, CSS!</h1>
<p>Bu paragraf CSS yordamida bezatildi.</p>
--- css
h1 {
  color: navy;
  font-size: 32px;
}

p {
  color: gray;
}
@end

## CSS qoidasining tuzilishi

CSS fayli **qoidalar** (rules) dan iborat. Har bir qoida ikki qismdan tuziladi:

```css
h1 {                 /* selektor — QAYSI elementlarga */
  color: navy;       /* deklaratsiya: xossa: qiymat; */
  font-size: 32px;   /* yana bir deklaratsiya */
}
```

| Atama | Ma'nosi | Misolda |
|---|---|---|
| **Selektor** | Qaysi HTML elementlariga qo'llanishini tanlaydi | `h1` |
| **Deklaratsiyalar bloki** | Jingalak qavslar `{ }` ichidagi qism | `{ color: navy; ... }` |
| **Xossa** (property) | Nimani o'zgartiramiz | `color`, `font-size` |
| **Qiymat** (value) | Qanday qilib | `navy`, `32px` |

Qoidalar:

- Xossa va qiymat orasiga **ikki nuqta** `:` qo'yiladi.
- Har bir deklaratsiya **nuqtali vergul** `;` bilan tugaydi. Oxirgisidan keyin majburiy emas, lekin doim qo'yish odat — keyin yangi qator qo'shganda xato qilmaysiz.
- Bo'sh joylar va yangi qatorlar ahamiyatsiz: `h1{color:navy}` ham ishlaydi, lekin o'qish qiyin.
- Xossa nomlari kichik harf bilan, so'zlar chiziqcha bilan yoziladi: `font-size`, `background-color`.

::: error Xato bo'lsa nima bo'ladi?
Brauzer tushunmagan deklaratsiyani **jimgina tashlab yuboradi** va keyingisiga o'tadi. Masalan `colr: red;` yoki `color: qizil;` hech qanday xato chiqarmaydi — shunchaki ishlamaydi. Shuning uchun "nega ishlamayapti?" deganda birinchi navbatda yozuvni tekshiring.
:::

Buni o'zingiz sinab ko'ring — ikkinchi qatordagi xato butun qoidani buzmaydi, faqat o'zi ishlamaydi:

@demo 120
<p>Men qanday ko'rinaman?</p>
--- css
p {
  color: white;
  backgrond: teal;       /* xato: "background" bo'lishi kerak */
  padding: 12px;
  background-color: purple;
}
@end

## Izohlar

CSS da izoh `/*` bilan boshlanib `*/` bilan tugaydi. Izohni brauzer o'qimaydi — u odamlar uchun. Bir qatorli `//` izoh CSS da **yo'q**!

```css
/* Sarlavhalar uchun asosiy rang */
h1 { color: navy; }

/*
  Bir necha qatorli
  izoh ham shunday yoziladi
*/
```

Izoh deklaratsiyani vaqtincha o'chirib turish uchun ham qulay: `/* color: red; */`.

## CSS ni HTML ga ulashning uch usuli

### 1. Tashqi fayl (eng to'g'ri usul)

CSS alohida `.css` faylga yoziladi va HTML ning `<head>` qismida `<link>` orqali ulanadi:

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <title>Mening sahifam</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Salom!</h1>
</body>
</html>
```

```css
/* style.css */
h1 { color: navy; }
```

Afzalligi: bitta CSS fayl **yuzlab sahifaga** ulanadi. Rangni bir joyda o'zgartirsangiz, butun saytda o'zgaradi. Brauzer faylni bir marta yuklab, keshda saqlaydi.

### 2. Ichki uslub — `<style>` tegi

CSS to'g'ridan-to'g'ri HTML ichida, `<head>` dagi `<style>` tegida yoziladi:

```html
<head>
  <style>
    h1 { color: navy; }
  </style>
</head>
```

Bitta sahifali kichik loyiha yoki tajriba uchun qulay. Ko'p sahifali saytda har sahifaga takrorlash kerak bo'ladi — noqulay.

### 3. Inline uslub — `style` atributi

CSS bitta elementning `style` atributiga yoziladi (selektor va qavslarsiz):

```html
<h1 style="color: navy; font-size: 32px;">Salom!</h1>
```

Bu usuldan **qochish kerak**: uslub mazmun bilan aralashib ketadi, qayta ishlatib bo'lmaydi va (keyingi darslarda ko'rasiz) uni boshqa qoidalar bilan bekor qilish qiyin. Odatda faqat JavaScript dinamik ravishda uslub qo'yganda ishlatiladi.

::: tip Bu kursda
Jonli misollarda CSS alohida varaqda turadi — xuddi tashqi fayl kabi. Uyda mashq qilish uchun kompyuterda papka ochib, `index.html` va `style.css` fayllarini yarating va yuqoridagi `<link>` bilan ulang. Faylni brauzerda ochib, o'zgarishlarni ko'rish uchun sahifani yangilang (F5).
:::

## Brauzerning standart uslublari

Siz hech qanday CSS yozmasangiz ham `<h1>` katta va qalin, havolalar ko'k va tagiga chizilgan, ro'yxatlar nuqtali bo'ladi. Buni brauzerning o'z uslublar jadvali (**user agent stylesheet**) qiladi. Sizning CSS ingiz shu standart uslublar ustidan yoziladi.

Misolda hech qanday CSS yo'q — barcha ko'rinish brauzerniki:

@demo 230
<h1>Sarlavha (h1)</h1>
<h2>Kichikroq sarlavha (h2)</h2>
<p>Oddiy paragraf va <a href="#">havola</a>, <strong>qalin</strong> va <em>qiya</em> matn.</p>
<ul>
  <li>Ro'yxat elementi</li>
  <li>Yana bittasi</li>
</ul>
--- css
/* Hozircha bo'sh — hammasi brauzerning standart uslubi */
@end

## Brauzer vositalari (DevTools)

Har bir brauzerda ishlab chiquvchi vositalari bor — CSS o'rganishda eng muhim yordamchi. Sahifadagi istalgan elementga **sichqonchaning o'ng tugmasi → "Kodni ko'rish" / "Inspect"** ni bosing (yoki **F12**). Ochilgan oynada:

- **Elements** — HTML daraxti; elementni tanlang.
- **Styles** — shu elementga qaysi CSS qoidalari qo'llangani; ustidan chizilganlari — bekor qilingan qoidalar. Qiymatlarni shu yerning o'zida o'zgartirib, natijani darhol ko'rish mumkin.
- **Computed** — element yakunda olgan aniq qiymatlar.

::: check O'zingizni tekshiring
1. `p { color: red }` qoidasida selektor, xossa va qiymat qaysi?
2. Nega tashqi CSS fayl inline uslubdan yaxshiroq?
3. `// izoh` CSS da ishlaydimi?
:::

@task Birinchi qoidalaringiz
Paragraf matnini `darkgreen` rangga, sarlavhani esa `orange` rangga bo'yang. Buning uchun ikkita qoida yozing: biri `h2` uchun, biri `p` uchun.
--- html
<h2>Mening bog'im</h2>
<p>Bog'imda olma, o'rik va gilos daraxtlari bor.</p>
--- css
/* Shu yerga yozing */
--- yechim
h2 {
  color: orange;
}

p {
  color: darkgreen;
}
--- tekshir
h2 | color | orange
p | color | darkgreen
@end

@task Xatolarni toping
Bu CSS da **uchta xato** bor, shuning uchun hech narsa ishlamayapti. Ularni tuzating: matn `white` rangda, foni `steelblue`, ichki chekinish (`padding`) `16px` bo'lsin.
--- html
<p class="note">Xatolar tuzatilsa, men ko'k fonda oq matn bo'laman.</p>
--- css
p {
  color white;
  background-color: steelblue
  padding: 16 px;
}
--- yechim
p {
  color: white;
  background-color: steelblue;
  padding: 16px;
}
--- tekshir
p | color | white
p | background-color | steelblue
p | padding-top | 16px
@end

@amaliyot Vizit kartochka
O'zingiz uchun oddiy vizit kartochka yasang. Faqat shu darsda o'rganganlaringiz yetarli: selektor, `color`, `background-color`, `font-size`, `padding`, `width`. Ism va ma'lumotlarni HTML varag'ida o'zingiznikiga almashtirishingiz mumkin.
--- html
<div class="card">
  <h2 class="name">Aziza Karimova</h2>
  <p class="job">Frontend dasturchi</p>
  <p class="contact">aziza@misol.uz · +998 90 123 45 67</p>
</div>
--- css
/* Kartochkani shu yerda bezang */
--- qadam
Kartochka (`.card`) foni `#eef2ff`, ichki chekinishi (`padding`) `20px` bo'lsin. Ism (`.name`) rangi `#312e81`.
--- tekshir
.card | background-color | #eef2ff
.card | padding-top | 20px
.name | color | #312e81
--- qadam
Kasb (`.job`) rangi `gray`, aloqa ma'lumotlari (`.contact`) shrift o'lchami `14px` bo'lsin.
--- tekshir
.job | color | gray
.contact | font-size | 14px
--- qadam
Kartochka kengligi (`width`) `320px`, ism shrifti `26px` bo'lsin.
--- tekshir
.card | width | 320px
.name | font-size | 26px
--- yechim
.card {
  background-color: #eef2ff;
  padding: 20px;
  width: 320px;
}

.name {
  color: #312e81;
  font-size: 26px;
}

.job {
  color: gray;
}

.contact {
  font-size: 14px;
}
@end

@test
? CSS qisqartmasi nimani anglatadi?
- Computer Style Sheets
+ Cascading Style Sheets
- Creative Style System
- Colorful Style Sheets
> Cascading — "kaskadli": qoidalar sharshara kabi bir-birini to'ldiradi va bekor qiladi.

? Quyidagi qoidada `color` nima deb ataladi?
```css
p { color: red; }
```
- selektor
+ xossa
- qiymat
- deklaratsiyalar bloki
> `p` — selektor, `color` — xossa, `red` — qiymat.

? Tashqi CSS faylni ulash uchun to'g'ri yozuv qaysi?
+ `<link rel="stylesheet" href="style.css">`
- `<style src="style.css">`
- `<css href="style.css">`
- `<script href="style.css">`
> Tashqi fayl `<head>` ichida `<link rel="stylesheet">` bilan ulanadi.

? Brauzer `colr: red;` deklaratsiyasini uchratsa nima bo'ladi?
- Sahifa ochilmay qoladi
- Butun CSS fayl ishlamay qoladi
+ Faqat shu deklaratsiya e'tiborsiz qoldiriladi
- Brauzer uni o'zi `color` deb tuzatadi
> Brauzer tushunmagan deklaratsiyani jimgina tashlab, keyingisiga o'tadi. Xato xabari chiqmaydi.

? CSS da izoh qanday yoziladi?
- `// izoh`
- `<!-- izoh -->`
+ `/* izoh */`
- `# izoh`
> CSS da faqat `/* ... */` izoh bor. `//` ishlamaydi.
@end
