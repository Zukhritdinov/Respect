---
title: Quti modeli (box model)
module: Quti modeli
goal: Har bir element content, padding, border va margin qatlamlaridan iboratligini tushunish va box-sizing bilan o'lchamni boshqarish.
mdn: Learn_web_development/Core/Styling_basics/Box_model, Web/CSS/CSS_box_model/Introduction_to_the_CSS_box_model, Web/CSS/box-sizing, Web/CSS/padding, Web/CSS/margin
---
CSS da **har bir element — to'rtburchak quti**. Hatto doira ko'rinishidagi tugma ham aslida quti, faqat burchaklari yumaloqlangan. Bu qutini tushunish — maket (layout) qurishning asosi.

## To'rt qatlam

Ichkaridan tashqariga:

1. **Content** — mazmun: matn, rasm. O'lchami `width` va `height` bilan beriladi.
2. **Padding** — ichki chekinish: mazmun bilan chegara orasidagi bo'shliq. Fon rangi shu yerga ham yoyiladi.
3. **Border** — chegara chizig'i.
4. **Margin** — tashqi chekinish: qutini boshqa elementlardan uzoqlashtiradi. Har doim shaffof.

@demo 230
<div class="box">Content</div>
--- css
.box {
  width: 200px;
  height: 60px;
  padding: 20px;
  border: 8px solid darkslateblue;
  margin: 24px;
  background: lightsteelblue;
}

/* Ota-ona foni: margin (shaffof) qayergacha ekani ko'rinsin */
body {
  margin: 0;
  display: flow-root;
  background: repeating-linear-gradient(45deg, #f8fafc 0 6px, #e2e8f0 6px 12px);
}
@end

DevTools da elementni tanlab, **Computed** varag'ida quti modeli diagrammasini ko'ring — har bir qatlam o'lchami rangli yozilgan.

## padding va margin yozilishi

Har ikkalasi to'rt tomonli: `-top`, `-right`, `-bottom`, `-left`. Qisqa yozuvda qiymatlar **soat mili bo'yicha** (yuqoridan boshlab) beriladi:

| Yozuv | Ma'nosi |
|---|---|
| `padding: 10px;` | to'rt tomon 10px |
| `padding: 10px 20px;` | yuqori-past 10px, o'ng-chap 20px |
| `padding: 10px 20px 30px;` | yuqori 10, o'ng-chap 20, past 30 |
| `padding: 10px 20px 30px 40px;` | yuqori, o'ng, past, chap |
| `padding-left: 5px;` | faqat chap |

Eslab qolish: **T**epa **O**'ng **P**ast **Ch**ap — soat mili yo'nalishida. Yoki inglizcha "TRouBLe" (Top Right Bottom Left).

::: info Mantiqiy xossalar
Zamonaviy CSS da yo'nalishga bog'liq bo'lmagan nomlar ham bor: `padding-inline` (chap+o'ng), `padding-block` (yuqori+past), `margin-inline: auto`. Arab tili kabi o'ngdan chapga yoziladigan saytlarda ular avtomatik to'g'ri ishlaydi.
:::

## Kenglik qanday hisoblanadi: box-sizing

Odatiy holatda (`box-sizing: content-box`) `width` faqat **content** ga qo'llanadi. Padding va border **ustiga qo'shiladi**:

> haqiqiy kenglik = width + padding chap + padding o'ng + border chap + border o'ng
> 200 + 20 + 20 + 8 + 8 = **256px**

Bu chalkash: 200px deb yozasiz, 256px chiqadi. Shuning uchun deyarli barcha zamonaviy saytlar `box-sizing: border-box` ishlatadi — bunda `width` **border bilan birga** hisoblanadi, padding ichkariga "yeydi":

@demo 200
<div class="b content">content-box: 200px + padding + border</div>
<div class="b border">border-box: aniq 200px</div>
--- css
.b {
  width: 200px;
  padding: 20px;
  border: 8px solid teal;
  margin-bottom: 10px;
  background: #ccfbf1;
}

.content { box-sizing: content-box; }
.border  { box-sizing: border-box; }
@end

::: tip Har bir loyihaning boshida
```css
*, *::before, *::after {
  box-sizing: border-box;
}
```
Bu qator deyarli har bir CSS faylning boshida turadi. Keyingi darslarda ham shuni nazarda tutamiz.
:::

## Manfiy margin va auto

- `margin` manfiy bo'lishi mumkin: `margin-top: -10px` elementni yuqoriga tortadi. Padding esa manfiy bo'lmaydi.
- `margin: 0 auto` — kengligi berilgan blok elementni **gorizontal markazga** qo'yadi: brauzer chap va o'ngdagi bo'sh joyni teng bo'ladi.

@demo 120
<div class="center">Markazdagi blok</div>
--- css
.center {
  width: 260px;
  margin: 20px auto;
  padding: 14px;
  background: gold;
  text-align: center;
  border-radius: 8px;
}
@end

::: check O'zingizni tekshiring
`width: 300px; padding: 10px 15px; border: 2px solid;` bo'lgan elementning haqiqiy kengligi `content-box` da necha piksel? `border-box` da-chi? (Javob: 334px va 300px.)
:::

@task Kartochka qutisi
`.card` uchun: ichki chekinish yuqori-past `16px`, o'ng-chap `24px`; chegara `2px solid slategray`; pastki tashqi chekinish `20px`. Qisqa yozuvdan foydalaning.
--- html
<div class="card">Birinchi kartochka</div>
<div class="card">Ikkinchi kartochka</div>
--- css
.card {
  background: #f8fafc;
}
--- yechim
.card {
  background: #f8fafc;
  padding: 16px 24px;
  border: 2px solid slategray;
  margin-bottom: 20px;
}
--- tekshir
.card | padding-top | 16px
.card | padding-left | 24px
.card | border-top-style | solid
.card | border-top-color | slategray
.card | margin-bottom | 20px
@end

@task Aniq 250 piksel
`.panel` ning **umumiy** kengligi padding va chegarasi bilan birga aniq `250px` bo'lishi kerak. `box-sizing` ni to'g'rilang.
--- html
<div class="panel">Panel</div>
--- css
.panel {
  width: 250px;
  padding: 20px;
  border: 5px solid crimson;
}
--- yechim
.panel {
  width: 250px;
  padding: 20px;
  border: 5px solid crimson;
  box-sizing: border-box;
}
--- tekshir
.panel | box-sizing | border-box
@end

@amaliyot Narx kartochkasi
Obuna tarifining narx kartochkasini yasaymiz. Asosiy savol: kenglik `300px` deb yozilsa, kartochka **haqiqatda** necha piksel bo'ladi?
--- html
<div class="plan">
  <h3>Pro</h3>
  <p class="price">49 000 so'm <small>/ oy</small></p>
  <ul class="features">
    <li>Cheksiz loyihalar</li>
    <li>10 GB joy</li>
    <li>Ustuvor yordam</li>
  </ul>
  <button class="btn">Obuna bo'lish</button>
</div>
--- css
.plan {
  font-family: sans-serif;
  background: white;
}

.btn {
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: #4f46e5;
  color: white;
}
--- qadam
Kartochkaga `width: 300px`, `padding: 24px` va `border: 2px solid #e2e8f0` bering. Natija oynasida o'lchab ko'ring: kartochka 300 emas, 300 + 48 + 4 = **352px** bo'lib qoldi!
--- tekshir
.plan | width | 300px
.plan | padding-top | 24px
.plan | border-top-style | solid
.plan | border-top-color | #e2e8f0
--- qadam
Endi `.plan` ga `box-sizing: border-box` qo'shing — padding va chegara 300px ning ichiga kiradi. Tugma (`.btn`) `display: block` va `width: 100%` bo'lsin.
--- tekshir
.plan | box-sizing | border-box
.btn | display | block
.btn | width | 100%
--- qadam
Narx (`.price`) yuqori va pastdan `16px` tashqi chekinishga ega bo'lsin (`margin: 16px 0`), shrifti `28px`. Ro'yxatning (`.features`) chap ichki chekinishi `20px`.
--- tekshir
.price | margin-top | 16px
.price | margin-bottom | 16px
.price | font-size | 28px
.features | padding-left | 20px
--- yechim
.plan {
  box-sizing: border-box;
  width: 300px;
  padding: 24px;
  border: 2px solid #e2e8f0;
  font-family: sans-serif;
  background: white;
}

.price {
  margin: 16px 0;
  font-size: 28px;
}

.features {
  padding-left: 20px;
}

.btn {
  display: block;
  width: 100%;
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: #4f46e5;
  color: white;
}
@end

@test
? Quti modeli qatlamlari ichkaridan tashqariga qanday tartibda?
+ content → padding → border → margin
- margin → border → padding → content
- content → border → padding → margin
- padding → content → margin → border
> Mazmun, ichki chekinish, chegara, tashqi chekinish.

? `box-sizing: content-box` (standart) da `width: 200px; padding: 10px; border: 5px solid` element umumiy kengligi?
- 200px
- 215px
+ 230px
- 220px
> 200 + 10×2 + 5×2 = 230px.

? `box-sizing: border-box` da `width` nimani o'z ichiga oladi?
- faqat mazmunni
+ mazmun + padding + border
- mazmun + padding + border + margin
- faqat padding ni
> Shuning uchun ko'p loyihalarda `*, *::before, *::after { box-sizing: border-box; }` yoziladi.

? `padding: 10px 20px` nimani bildiradi?
- yuqori 10px, qolganlari 20px
+ yuqori va past 10px, o'ng va chap 20px
- chap 10px, o'ng 20px
- hamma tomon 30px
> Ikki qiymat: vertikal, gorizontal.

? Ikki blok element orasida yuqoridagisida `margin-bottom: 30px`, pastdagisida `margin-top: 20px`. Oradagi masofa?
- 50px
+ 30px
- 20px
- 10px
> Vertikal marginlar "qulaydi" (collapse): kattasi qoladi.
@end
