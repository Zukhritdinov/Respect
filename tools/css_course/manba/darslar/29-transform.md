---
title: Transformatsiyalar
module: Harakat va animatsiya
goal: translate, rotate, scale, skew funksiyalari va individual xossalar bilan elementni siljitish, aylantirish, kattalashtirish; transform-origin va 3D transformatsiyalar.
mdn: Web/CSS/transform, Web/CSS/transform-function, Web/CSS/transform-origin, Web/CSS/CSS_transforms/Using_CSS_transforms, Web/CSS/perspective
---
`transform` elementni **ko'rinish jihatdan** o'zgartiradi: siljitadi, aylantiradi, kattalashtiradi, qiyshaytiradi. Muhim xususiyati — element **joyini o'zgartirmaydi**: atrofdagi elementlar u hali eski joyida deb hisoblaydi (xuddi `position: relative` kabi). Shuning uchun transform animatsiya uchun ideal va juda tez ishlaydi.

## Asosiy funksiyalar

| Funksiya | Vazifasi | Misol |
|---|---|---|
| `translate(x, y)` | siljitish | `translate(20px, -10px)`, `translateX(50%)` |
| `rotate(burchak)` | aylantirish | `rotate(45deg)`, `rotate(-0.25turn)` |
| `scale(n)` | kattalashtirish/kichraytirish | `scale(1.2)`, `scale(1, 0.5)` |
| `skew(x, y)` | qiyshaytirish | `skew(10deg)`, `skewX(-15deg)` |

@demo 200
<div class="row">
  <div class="sq">asl</div>
  <div class="sq t">translate</div>
  <div class="sq r">rotate</div>
  <div class="sq s">scale</div>
  <div class="sq k">skew</div>
</div>
--- css
.row {
  display: flex;
  gap: 24px;
  padding: 30px 20px;
}

.sq {
  width: 80px;
  height: 80px;
  display: grid;
  place-items: center;
  background: #6366f1;
  color: white;
  font-size: 13px;
  border-radius: 8px;
  outline: 2px dashed #cbd5e1;
  outline-offset: 0;
}

.t { transform: translate(10px, 20px); }
.r { transform: rotate(30deg); }
.s { transform: scale(1.25); }
.k { transform: skew(15deg); }
@end

## Bir nechta transformatsiya

Funksiyalar bo'sh joy bilan yoziladi va **o'ngdan chapga** qo'llanadi (tartib natijaga ta'sir qiladi!):

```css
transform: translateX(100px) rotate(45deg);   /* avval aylantiradi, keyin siljitadi */
transform: rotate(45deg) translateX(100px);   /* boshqa natija: aylangan o'q bo'ylab siljiydi */
```

::: warn Ikkinchi transform birinchisini o'chiradi
```css
.a { transform: rotate(10deg); }
.a:hover { transform: scale(1.1); }   /* rotate yo'qoldi! */
```
`transform` — bitta xossa, yangi qiymat eskisini to'liq almashtiradi. Ikkalasi kerak bo'lsa: `transform: rotate(10deg) scale(1.1)`. Yoki quyidagi individual xossalardan foydalaning.
:::

## Individual xossalar: translate, rotate, scale

Zamonaviy CSS da uchta alohida xossa bor — ular bir-birini o'chirmaydi:

```css
.card {
  rotate: 5deg;
}
.card:hover {
  scale: 1.1;          /* rotate saqlanib qoladi */
  translate: 0 -4px;
}
```

## transform-origin — aylanish nuqtasi

Standart holatda element **markazi** atrofida aylanadi va kattalashadi. `transform-origin` bu nuqtani o'zgartiradi:

@demo 200
<div class="row">
  <div class="box c">center</div>
  <div class="box tl">top left</div>
  <div class="box br">bottom right</div>
</div>
--- css
.row { display: flex; gap: 50px; padding: 40px 30px; }

.box {
  width: 80px;
  height: 80px;
  background: #f97316;
  color: white;
  font-size: 12px;
  display: grid;
  place-items: center;
  transform: rotate(25deg);
  outline: 2px dashed #cbd5e1;
}

.c  { transform-origin: center; }
.tl { transform-origin: top left; }
.br { transform-origin: bottom right; }
@end

## Amaliy foydalanish

@demo 210
<div class="cards">
  <div class="card">Ustiga olib boring</div>
  <div class="card">Men ham</div>
</div>
<button class="icon-btn">➜</button>
--- css
.cards { display: flex; gap: 14px; padding: 16px 4px; }

.card {
  width: 150px;
  padding: 24px 12px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgb(0 0 0 / .08);
  transition: transform .2s, box-shadow .2s;   /* silliq o'tish — keyingi dars */
}

.card:hover {
  transform: translateY(-6px);
  box-shadow: 0 10px 24px rgb(0 0 0 / .15);
}

.icon-btn {
  font-size: 22px;
  border: none;
  background: #10b981;
  color: white;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  transition: transform .3s;
}

.icon-btn:hover { transform: rotate(90deg) scale(1.1); }
@end

## 3D transformatsiyalar

3D uchun ota-onaga `perspective` (kuzatuvchi qanchalik uzoqda) beriladi va 3D funksiyalar ishlatiladi: `rotateX`, `rotateY`, `translateZ`, `rotate3d`.

@demo 220
<div class="scene">
  <div class="flip"><span>Oldi</span></div>
</div>
--- css
.scene {
  perspective: 600px;
  padding: 30px;
}

.flip {
  width: 160px;
  height: 120px;
  margin: auto;
  background: linear-gradient(135deg, #ec4899, #8b5cf6);
  color: white;
  display: grid;
  place-items: center;
  font-size: 22px;
  border-radius: 12px;
  transform: rotateY(35deg) rotateX(15deg);
  transition: transform .6s;
}

.scene:hover .flip { transform: rotateY(180deg); }
@end

Sichqonchani kartochka ustiga olib boring. Kartochkaning orqa tomonini yashirish uchun `backface-visibility: hidden` ishlatiladi — "aylanuvchi kartochka" effektlari shu bilan yasaladi.

@task Hover da kattalashish
`.btn` ustiga sichqoncha borganda `scale(1.1)` bo'lsin. Oddiy holatda esa elementni **`rotate: -3deg`** individual xossasi bilan biroz qiyshaytiring.
--- html
<button class="btn">Bosing</button>
--- css
.btn {
  margin: 30px;
  padding: 12px 24px;
  font-size: 18px;
  background: #6366f1;
  color: white;
  border: none;
  border-radius: 8px;
}
--- yechim
.btn {
  margin: 30px;
  padding: 12px 24px;
  font-size: 18px;
  background: #6366f1;
  color: white;
  border: none;
  border-radius: 8px;
  rotate: -3deg;
}

.btn:hover {
  transform: scale(1.1);
}
--- tekshir
.btn | rotate | -3deg
@end

@task Markazga qo'yish
`.dot` ni `.stage` ning aniq markaziga qo'ying: `position: absolute`, `top: 50%`, `left: 50%` va `transform: translate(-50%, -50%)`.
--- html
<div class="stage"><div class="dot"></div></div>
--- css
.stage {
  position: relative;
  height: 160px;
  background: #f1f5f9;
}

.dot {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: crimson;
}
--- yechim
.stage {
  position: relative;
  height: 160px;
  background: #f1f5f9;
}

.dot {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: crimson;
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}
--- tekshir
.dot | position | absolute
.dot | top | 50%
.dot | left | 50%
.dot | transform | translate(-50%, -50%)
@end

@amaliyot Aylanuvchi 3D kartochka
Sichqoncha ustiga kelganda orqa tomoni ochiladigan "flip" kartochka: old tomonda savol, orqa tomonda javob. 3D transformatsiyalarning eng mashhur namunasi.
--- html
<div class="scene">
  <div class="card">
    <div class="face front">❓ CSS nima?</div>
    <div class="face back">Cascading Style Sheets — sahifa ko'rinishini belgilovchi til</div>
  </div>
</div>
--- css
.scene {
  width: 240px;
  height: 160px;
  margin: 20px;
}

.card {
  width: 100%;
  height: 100%;
}

.face {
  display: grid;
  place-items: center;
  padding: 16px;
  border-radius: 14px;
  font-family: sans-serif;
  text-align: center;
  box-sizing: border-box;
}

.front { background: #6366f1; color: white; font-size: 22px; }
.back { background: #fef3c7; color: #78350f; }
--- qadam
Sahnaga chuqurlik bering: `.scene` — `perspective: 800px`. Kartochka (`.card`) — `position: relative`, `transform-style: preserve-3d` va `transition: transform 0.6s`.
--- tekshir
.scene | perspective | 800px
.card | position | relative
.card | transform-style | preserve-3d
.card | transition-duration | 0.6s
--- qadam
Ikkala tomon (`.face`) bir-birining ustida tursin: `position: absolute; inset: 0;` va orqa tomoni ko'rinmasin: `backface-visibility: hidden`.
--- tekshir
.face | position | absolute
.face | top | 0px
.face | backface-visibility | hidden
--- qadam
Orqa tomon (`.back`) oldindan teskari burilgan bo'lsin: `transform: rotateY(180deg)`.
--- tekshir
.back | transform | rotateY(180deg)
--- qadam
Bonus (o'zingiz tekshirasiz): `.scene:hover .card { transform: rotateY(180deg); }` yozing va sichqonchani kartochka ustiga olib boring — u aylanib, javobni ko'rsatadi!
--- yechim
.scene {
  width: 240px;
  height: 160px;
  margin: 20px;
  perspective: 800px;
}

.card {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  transition: transform 0.6s;
}

.scene:hover .card {
  transform: rotateY(180deg);
}

.face {
  position: absolute;
  inset: 0;
  backface-visibility: hidden;
  display: grid;
  place-items: center;
  padding: 16px;
  border-radius: 14px;
  font-family: sans-serif;
  text-align: center;
  box-sizing: border-box;
}

.front { background: #6366f1; color: white; font-size: 22px; }
.back { background: #fef3c7; color: #78350f; transform: rotateY(180deg); }
@end

@test
? `transform: translateX(50px)` nima qiladi?
+ elementni 50px o'ngga suradi, boshqa elementlar joyidan qo'zg'almaydi
- elementni 50px o'ngga suradi va qo'shnilarni ham suradi
- elementni 50px kengaytiradi
- elementni 50 gradusga buradi
> Transform maketga ta'sir qilmaydi — faqat chizishda siljitadi.

? `transform: scale(1.5)` nima qiladi?
- elementni 1.5px kattalashtiradi
+ elementni 1.5 baravar kattalashtiradi
- elementni 150% shaffof qiladi
- elementni 15 gradusga buradi
> `scale(0.5)` — ikki baravar kichraytiradi.

? Bir nechta transformatsiyani qanday yozamiz?
- `transform: rotate(45deg); transform: scale(2);`
+ `transform: rotate(45deg) scale(2);`
- `transform: rotate(45deg), scale(2);`
- `transform: rotate(45deg) + scale(2);`
> Ikkinchi `transform` deklaratsiyasi birinchisini bekor qiladi. Funksiyalar bo'sh joy bilan yoziladi.

? `transform-origin` nimani belgilaydi?
- animatsiya davomiyligini
+ aylantirish/kattalashtirish qaysi nuqta atrofida bajarilishini
- elementning boshlang'ich joyini
- 3D chuqurlikni
> Standart — markaz (`50% 50%`).

? 3D effekt ko'rinishi uchun ota elementga nima beriladi?
- `transform: 3d`
+ `perspective`
- `z-index`
- `depth`
> `perspective` — ko'z bilan sahna orasidagi masofa; kichik qiymat — kuchliroq effekt.
@end
