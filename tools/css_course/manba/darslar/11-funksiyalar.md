---
title: Matematik funksiyalar: calc, min, max, clamp
module: Qiymatlar va birliklar
goal: Turli birliklarni hisob-kitobda birlashtirish va moslashuvchan o'lchamlarni min(), max(), clamp() bilan berish.
mdn: Web/CSS/calc, Web/CSS/min, Web/CSS/max, Web/CSS/clamp, Web/CSS/CSS_values_and_units/CSS_value_functions
---
CSS da qiymat o'rniga **funksiya** yozish mumkin. Siz allaqachon `rgb()`, `hsl()`, `attr()` larni ko'rdingiz. Bu darsda o'lchamlarni hisoblaydigan to'rtta muhim funksiyani o'rganamiz.

## calc() — hisob-kitob

`calc()` ichida `+`, `-`, `*`, `/` amallari bajariladi va eng muhimi — **turli birliklarni aralashtirish** mumkin:

```css
width: calc(100% - 40px);         /* ota-onadan 40px kam */
height: calc(100vh - 60px);       /* ekran balandligi minus sarlavha */
padding: calc(1rem + 2px);
width: calc(100% / 3);
```

@demo 160
<div class="wrap">
  <aside class="side">200px</aside>
  <main class="main">calc(100% - 200px - 12px)</main>
</div>
--- css
.wrap {
  background: #e2e8f0;
  padding: 6px;
}

.side, .main {
  display: inline-block;
  vertical-align: top;
  padding: 10px;
  color: white;
  box-sizing: border-box;
}

.side {
  width: 200px;
  background: slateblue;
}

.main {
  width: calc(100% - 200px - 12px);
  background: teal;
}
@end

::: error Amallar atrofida bo'sh joy shart
`+` va `-` atrofida **bo'sh joy majburiy**: `calc(100%-40px)` ishlamaydi, `calc(100% - 40px)` ishlaydi. (`*` va `/` uchun shart emas, lekin har doim qo'yish odat.)
:::

## min() va max()

- `min(a, b, ...)` — qiymatlardan **eng kichigini** oladi.
- `max(a, b, ...)` — **eng kattasini** oladi.

```css
width: min(600px, 100%);   /* 600px gacha, lekin ota-onadan oshmasin */
font-size: max(16px, 1.2vw); /* hech qachon 16px dan kichik emas */
```

`width: min(600px, 100%)` — bitta qatorda `width: 100%; max-width: 600px;` ning o'rnini bosadi. Bu chalkash tuyulishi mumkin: "eng **kattasi** 600px bo'lsin" degan narsa `min()` bilan yoziladi!

@demo 150
<div class="box">min(400px, 100%) — oynani toraytirib ko'ring</div>
--- css
.box {
  width: min(400px, 100%);
  background: coral;
  color: white;
  padding: 16px;
  box-sizing: border-box;
  border-radius: 8px;
}
@end

## clamp() — chegaralangan qiymat

`clamp(MIN, ISTALGAN, MAX)` — qiymat odatda o'rtadagisi bo'ladi, lekin MIN dan kichik ham, MAX dan katta ham bo'lmaydi.

```css
font-size: clamp(1.5rem, 4vw, 3rem);
```

Ma'nosi: shrift ekran kengligining 4% i, lekin 1.5rem dan kichik emas va 3rem dan katta emas. Bitta qator bilan **moslashuvchan (fluid) tipografiya** — media query larsiz!

@demo 170
<h1 class="fluid">Moslashuvchan sarlavha</h1>
<p>Natija oynasi kengligini o'zgartiring: sarlavha silliq kattalashadi, lekin chegaradan chiqmaydi.</p>
--- css
.fluid {
  font-size: clamp(20px, 6vw, 56px);
  margin: 0 0 8px;
  color: darkslateblue;
}
@end

::: tip Konteyner uchun mashhur qator
```css
.container {
  width: min(1100px, 100% - 2rem);
  margin-inline: auto;
}
```
Kontent 1100px dan kengaymaydi, kichik ekranda esa chetlardan 1rem joy qoladi. (`min()` ichida `calc()` siz ham hisob-kitob qilish mumkin.)
:::

@task Sarlavha balandligini hisoblash
`.content` ning balandligi (`height`) `calc(100% - 50px)` bo'lsin — `.page` ichida `.header` dan qolgan joyni egallasin.
--- html
<div class="page">
  <div class="header">Sarlavha (50px)</div>
  <div class="content">Qolgan joy</div>
</div>
--- css
.page {
  height: 200px;
  background: #f1f5f9;
}

.header {
  height: 50px;
  background: slategray;
  color: white;
}

.content {
  background: lightsteelblue;
}
--- yechim
.page {
  height: 200px;
  background: #f1f5f9;
}

.header {
  height: 50px;
  background: slategray;
  color: white;
}

.content {
  background: lightsteelblue;
  height: calc(100% - 50px);
}
--- tekshir
.content | height | 150px
@end

@task clamp bilan shrift
`.title` ning shrift o'lchamini `clamp(24px, 5vw, 40px)` qiling, `.card` ning kengligini esa `min(300px, 100%)`.
--- html
<div class="card"><h2 class="title">Kurs</h2></div>
--- css
.card {
  background: #fef3c7;
  padding: 12px;
  box-sizing: border-box;
}
--- yechim
.card {
  background: #fef3c7;
  padding: 12px;
  box-sizing: border-box;
  width: min(300px, 100%);
}

.title {
  font-size: clamp(24px, 5vw, 40px);
}
--- tekshir
.card | width | 300px
.title | font-size | clamp(24px, 5vw, 40px)
@end

@amaliyot Moslashuvchan blog sarlavhasi
Blog boshini shunday yasaymizki, u har qanday ekranga o'zi moslashsin — media query larsiz, faqat `clamp()`, `calc()` va `min()` bilan. Natija oynasining kengligini o'zgartirib (brauzer oynasini toraytirib) ko'ring.
--- html
<div class="container">
  <h1 class="title">Dasturchi kundaligi</h1>
  <p class="lead">CSS, JavaScript va dasturlash haqida qisqa va foydali maqolalar.</p>
  <div class="progress"><div class="bar"></div></div>
  <p class="step">3 qadamdan 1-si bajarildi</p>
</div>
--- css
.container {
  background: #f8fafc;
  padding: 16px;
}

.progress {
  height: 10px;
  background: #e2e8f0;
  border-radius: 5px;
}

.bar {
  height: 100%;
  background: #6366f1;
  border-radius: 5px;
}
--- qadam
Sarlavha (`.title`) shrifti ekranga qarab o'zgarsin, lekin `24px` dan kichik va `48px` dan katta bo'lmasin: `font-size: clamp(24px, 6vw, 48px)`. Qatorlar orasini `line-height: 1.1` qiling.
--- tekshir
.title | font-size | clamp(24px, 6vw, 48px)
.title | line-height | 1.1
--- qadam
Progress chizig'i (`.bar`) uchdan birini ko'rsatsin: `width: calc(100% / 3)`. `.lead` matni `calc(1rem + 2px)` o'lchamda bo'lsin.
--- tekshir
.bar | width | calc(100% / 3)
.lead | font-size | 18px
--- qadam
Konteyner ekranning chetiga yopishmasin va juda keng ham bo'lmasin: `width: min(100% - 32px, 600px)` va o'rtaga turishi uchun `margin: 0 auto`.
--- yechim
.container {
  background: #f8fafc;
  padding: 16px;
  width: min(100% - 32px, 600px);
  margin: 0 auto;
}

.title {
  font-size: clamp(24px, 6vw, 48px);
  line-height: 1.1;
}

.lead {
  font-size: calc(1rem + 2px);
}

.progress {
  height: 10px;
  background: #e2e8f0;
  border-radius: 5px;
}

.bar {
  height: 100%;
  width: calc(100% / 3);
  background: #6366f1;
  border-radius: 5px;
}
@end

@test
? `width: calc(100% - 40px)` qanday ishlaydi?
- ishlamaydi, foiz va pikselni aralashtirib bo'lmaydi
+ konteyner kengligidan 40px ayiradi
- 60% beradi
- faqat `px` larni qo'shadi
> `calc()` turli birliklarni aralashtira oladi — bu uning asosiy kuchi.

? `calc(100%-40px)` nega ishlamaydi?
- qavslar noto'g'ri
+ `-` atrofida bo'sh joy bo'lishi shart
- `calc` ichida foiz yozilmaydi
- `px` bilan foiz qo'shilmaydi
> `+` va `-` belgilari ikki tomondan bo'sh joy bilan yozilishi kerak: `100% - 40px`.

? `clamp(16px, 4vw, 32px)` qanday qiymat beradi?
- har doim 16px
- har doim 32px
+ `4vw`, lekin 16px dan kichik va 32px dan katta emas
- 16, 4 va 32 ning o'rtachasi
> `clamp(MIN, IDEAL, MAX)` — chegaralangan moslashuvchan qiymat.

? `width: min(90%, 800px)` keng ekranda nima beradi?
- 90%
+ 800px
- 890px
- 0
> `min()` ikkalasidan kichigini oladi. Keng ekranda 90% 800px dan katta bo'lib ketadi, shuning uchun 800px.

? `max(300px, 50%)` qachon `300px` qaytaradi?
- har doim
+ 50% 300px dan kichik bo'lganda (tor konteynerda)
- 50% 300px dan katta bo'lganda
- hech qachon
> `max()` kattasini oladi — kenglik 300px dan kichrayib ketmaydi.
@end
