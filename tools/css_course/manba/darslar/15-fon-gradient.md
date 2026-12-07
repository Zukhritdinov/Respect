---
title: Fon va gradientlar
module: Quti modeli
goal: Fon rangi, fon rasmi va uning o'lchami, joylashuvi, takrorlanishini boshqarish; chiziqli, radial va konussimon gradientlar yasash.
mdn: Learn_web_development/Core/Styling_basics/Backgrounds_and_borders, Web/CSS/background, Web/CSS/background-size, Web/CSS/gradient/linear-gradient, Web/CSS/gradient/radial-gradient, Web/CSS/gradient/conic-gradient
---
Fon element qutisining **content va padding** qismini (odatda chegara ostini ham) qoplaydi. Fon bir nechta xossadan tashkil topadi.

## Fon xossalari

| Xossa | Vazifasi | Misol |
|---|---|---|
| `background-color` | fon rangi | `#f1f5f9` |
| `background-image` | rasm yoki gradient | `url("bg.jpg")` |
| `background-repeat` | takrorlanishi | `no-repeat`, `repeat-x` |
| `background-position` | joylashuvi | `center`, `right top`, `20px 50%` |
| `background-size` | o'lchami | `cover`, `contain`, `100px auto` |
| `background-attachment` | aylantirishda | `fixed` — joyida qotib turadi |
| `background-clip` | qayergacha chiziladi | `padding-box`, `content-box`, `text` |

## background-size: cover va contain

- `cover` — rasm butun qutini **to'liq qoplaydi**, ortiqchasi kesiladi. Banner va fon rasmlar uchun.
- `contain` — rasm **to'liq ko'rinadi**, qutida bo'sh joy qolishi mumkin.

@demo 190
<div class="b cover">cover</div>
<div class="b contain">contain</div>
--- css
.b {
  display: inline-block;
  width: 200px;
  height: 140px;
  margin-right: 10px;
  border: 2px solid #334155;
  color: white;
  font-weight: bold;
  padding: 6px;
  vertical-align: top;
  /* Rasm o'rniga SVG: 3 ta rangli doira */
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='150'%3E%3Crect width='300' height='150' fill='%230ea5e9'/%3E%3Ccircle cx='60' cy='75' r='50' fill='%23f97316'/%3E%3Ccircle cx='150' cy='75' r='50' fill='%2322c55e'/%3E%3Ccircle cx='240' cy='75' r='50' fill='%23e11d48'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: center;
  background-color: #e2e8f0;
}

.cover   { background-size: cover; }
.contain { background-size: contain; }
@end

## Qisqa yozuv: background

Barcha xossalarni bitta `background` ga yozish mumkin:

```css
background: #0f172a url("hero.jpg") center / cover no-repeat;
/*          rang     rasm           joyi / o'lchami  takror */
```

`position / size` — o'lcham joylashuvdan keyin **`/`** bilan yoziladi.

::: warn Qisqa yozuv qolganlarni nolga tushiradi
`background: red;` yozsangiz, avvalroq berilgan `background-image` ham bekor bo'ladi (qisqa yozuv yozilmagan qismlarni boshlang'ich qiymatga qaytaradi). Faqat rang kerak bo'lsa — `background-color` yozing.
:::

## Gradientlar

Gradient — bu CSS chizgan **rasm**, shuning uchun u `background-image` (yoki `background`) ga yoziladi, `background-color` ga emas.

### linear-gradient — chiziqli

```css
background: linear-gradient(to right, #6366f1, #ec4899);
background: linear-gradient(135deg, gold, tomato 60%, purple);
background: linear-gradient(red 50%, blue 50%);  /* keskin chegara */
```

Yo'nalish: `to right`, `to bottom right` yoki burchak (`45deg`). Har bir rangdan keyin uning joyi (`60%`) yozilishi mumkin.

### radial-gradient — markazdan doira bo'ylab

```css
background: radial-gradient(circle, white, steelblue);
background: radial-gradient(circle at top left, gold, transparent 60%);
```

### conic-gradient — markaz atrofida aylana bo'ylab

Doiraviy diagrammalar (pie chart) uchun ajoyib:

@demo 200
<div class="g lin">linear</div>
<div class="g rad">radial</div>
<div class="g con">conic</div>
<div class="g stripes">chiziqlar</div>
--- css
.g {
  display: inline-grid;
  place-items: center;
  width: 130px;
  height: 130px;
  margin: 4px;
  border-radius: 14px;
  color: white;
  font-weight: bold;
  text-shadow: 0 1px 3px rgb(0 0 0 / .5);
}

.lin { background: linear-gradient(135deg, #6366f1, #ec4899); }
.rad { background: radial-gradient(circle at 30% 30%, #fde68a, #f97316 60%, #7c2d12); }
.con {
  background: conic-gradient(#22c55e 0 40%, #3b82f6 40% 75%, #f43f5e 75%);
  border-radius: 50%;
}
.stripes {
  background: repeating-linear-gradient(45deg, #0ea5e9 0 12px, #0369a1 12px 24px);
}
@end

## Bir nechta fon

Vergul bilan bir nechta fon qatlami beriladi — **birinchisi eng ustda**:

```css
background:
  linear-gradient(rgb(0 0 0 / .5), rgb(0 0 0 / .5)),  /* qorayturuvchi qatlam */
  url("photo.jpg") center / cover;                     /* rasm */
```

Bu usul rasm ustidagi oq matnni o'qiladigan qilish uchun juda ko'p ishlatiladi.

### Gradientli matn

@demo 100
<h1 class="grad">Gradientli sarlavha</h1>
--- css
.grad {
  background: linear-gradient(90deg, #6366f1, #ec4899, #f59e0b);
  background-clip: text;
  color: transparent;
  margin: 0;
  font-size: 40px;
}
@end

@task Banner foni
`.hero` ga chapdan o'ngga (`to right`) `#0ea5e9` dan `#6366f1` gacha chiziqli gradient fon bering.
--- html
<div class="hero">Kursga xush kelibsiz!</div>
--- css
.hero {
  color: white;
  padding: 40px 20px;
  font-size: 24px;
  border-radius: 12px;
}
--- yechim
.hero {
  color: white;
  padding: 40px 20px;
  font-size: 24px;
  border-radius: 12px;
  background: linear-gradient(to right, #0ea5e9, #6366f1);
}
--- tekshir
.hero | background-image | linear-gradient(to right, #0ea5e9, #6366f1)
@end

@task Fon rasmi sozlamalari
`.photo` dagi fon rasmi takrorlanmasin (`no-repeat`), markazda tursin (`center`) va qutini to'liq qoplasin (`cover`).
--- html
<div class="photo"></div>
--- css
.photo {
  height: 160px;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='60'%3E%3Crect width='80' height='60' fill='%2310b981'/%3E%3Ccircle cx='40' cy='30' r='20' fill='%23fde047'/%3E%3C/svg%3E");
}
--- yechim
.photo {
  height: 160px;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='60'%3E%3Crect width='80' height='60' fill='%2310b981'/%3E%3Ccircle cx='40' cy='30' r='20' fill='%23fde047'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: center;
  background-size: cover;
}
--- tekshir
.photo | background-repeat | no-repeat
.photo | background-position | center
.photo | background-size | cover
@end

@amaliyot Kino afishasi
Rasm faylisiz, faqat gradientlar bilan kino afishasini chizamiz: fon, yorliq, "premyera" nishoni va reyting doirasi.
--- html
<div class="poster">
  <span class="badge">YANGI</span>
  <h2 class="title">Yulduzlar sari</h2>
  <p class="sub">Premyera — 15-dekabr</p>
  <div class="pie"></div>
  <p class="rating">Reyting: 70%</p>
</div>
--- css
.poster {
  padding: 20px;
  color: white;
  background: #1f2937;
  font-family: sans-serif;
}

.badge {
  display: inline-block;
  padding: 10px;
  border-radius: 50%;
  font-size: 12px;
  font-weight: bold;
}

.title {
  display: inline-block;
  padding: 4px 10px;
}
--- qadam
Afishaga diagonal gradient fon bering: `background: linear-gradient(135deg, #1e3a8a, #9333ea)` va balandligi `300px` bo'lsin.
--- tekshir
.poster | background-image | ~linear-gradient
.poster | height | 300px
--- qadam
Sarlavha (`.title`) fonida chapdan o'ngga `linear-gradient(to right, #f59e0b, #ef4444)`, nishon (`.badge`) fonida esa markazdan tarqaluvchi `radial-gradient(circle, #fde047, #f97316)` bo'lsin.
--- tekshir
.title | background-image | ~linear-gradient
.badge | background-image | ~radial-gradient
--- qadam
Reyting doirasi: `.pie` — `120px × 120px`, `border-radius: 50%`, fon `conic-gradient(#22c55e 0 70%, #e5e7eb 0)` — 70% yashil, qolgani kulrang "pirog".
--- tekshir
.pie | width | 120px
.pie | height | 120px
.pie | border-top-left-radius | 50%
.pie | background-image | ~conic-gradient
--- yechim
.poster {
  height: 300px;
  padding: 20px;
  color: white;
  background: linear-gradient(135deg, #1e3a8a, #9333ea);
  font-family: sans-serif;
}

.badge {
  display: inline-block;
  padding: 10px;
  border-radius: 50%;
  font-size: 12px;
  font-weight: bold;
  background: radial-gradient(circle, #fde047, #f97316);
}

.title {
  display: inline-block;
  padding: 4px 10px;
  background: linear-gradient(to right, #f59e0b, #ef4444);
}

.pie {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: conic-gradient(#22c55e 0 70%, #e5e7eb 0);
}
@end

@test
? `linear-gradient(to right, red, blue)` qanday gradient chizadi?
- yuqoridan pastga qizildan ko'kka
+ chapdan o'ngga qizildan ko'kka
- markazdan tashqariga
- aylana bo'ylab
> `to right` — yo'nalish: o'ngga qarab.

? Gradient qaysi xossaga yoziladi?
- `color`
- `background-color`
+ `background-image` (yoki `background` qisqartmasi)
- `border-color`
> Gradient — bu rasm, rang emas. Shuning uchun `background-color` da ishlamaydi.

? `background-size: cover` nima qiladi?
+ rasmni nisbatini saqlab, butun maydonni qoplaydigan qilib kattalashtiradi
- rasmni maydonga to'liq sig'diradi, chetlarida bo'sh joy qolishi mumkin
- rasmni cho'zib, nisbatini buzadi
- rasmni takrorlaydi
> `cover` — qoplash (ortiqcha qismlar kesiladi), `contain` — sig'dirish.

? Fon rasmi takrorlanmasligi uchun nima yoziladi?
- `background-repeat: none`
+ `background-repeat: no-repeat`
- `background-repeat: false`
- `background: once`
> Standart qiymat `repeat`.

? Doiraviy diagramma (pirog) chizish uchun qaysi gradient eng qulay?
- `linear-gradient`
- `radial-gradient`
+ `conic-gradient`
- `repeating-linear-gradient`
> `conic-gradient` ranglarni markaz atrofida burchak bo'yicha joylashtiradi.
@end
