---
title: O'tishlar (transition)
module: Harakat va animatsiya
goal: Xossa qiymati o'zgarganda silliq o'tish yaratish: transition-property, duration, timing-function, delay va qaysi xossalarni animatsiya qilish samarali ekanini bilish.
mdn: Web/CSS/CSS_transitions/Using_CSS_transitions, Web/CSS/transition, Web/CSS/transition-timing-function, Web/CSS/easing-function
---
Odatda xossa qiymati o'zgarganda (masalan `:hover` da rang) o'zgarish **bir zumda** sodir bo'ladi. `transition` uni **vaqt bo'yicha silliq** qiladi — interfeys "jonli" va tabiiy tuyuladi.

@demo 140
<button class="b no">transition siz</button>
<button class="b yes">transition bilan</button>
--- css
.b {
  padding: 12px 22px;
  margin: 10px;
  border: none;
  border-radius: 8px;
  background: #6366f1;
  color: white;
  font-size: 16px;
}

.b:hover {
  background: #db2777;
  transform: scale(1.08);
}

.yes {
  transition: background-color 0.4s, transform 0.4s;
}
@end

## transition xossalari

| Xossa | Vazifasi | Misol |
|---|---|---|
| `transition-property` | qaysi xossa | `background-color`, `transform`, `all` |
| `transition-duration` | davomiyligi | `0.3s`, `250ms` |
| `transition-timing-function` | tezlik egri chizig'i | `ease`, `linear`, `ease-in-out` |
| `transition-delay` | kechikish | `0.1s` |

Qisqa yozuv: `transition: xossa davomiylik egri-chiziq kechikish;`

```css
transition: opacity 0.3s ease-in-out;
transition: transform 0.2s, box-shadow 0.2s 0.05s;  /* vergul — bir nechta */
transition: all 0.3s;                               /* barcha o'zgaradiganlar */
```

::: tip transition ni qayerga yozish kerak?
`transition` ni **oddiy holatga** (`.btn`) yozing, `:hover` ga emas. Shunda o'tish ikki tomonga ham ishlaydi: kirganda ham, chiqqanda ham. Agar faqat `:hover` ga yozsangiz, sichqoncha chiqib ketganda element birdan "sakrab" qaytadi.
:::

## Tezlik egri chiziqlari (easing)

Harakat butun davomida bir xil tezlikda bo'lishi shart emas. Tabiatda narsalar asta tezlashadi va sekinlashadi:

| Qiymat | Harakat |
|---|---|
| `ease` (standart) | sekin boshlanib, tezlashib, oxirida sekinlashadi |
| `linear` | bir tekis |
| `ease-in` | sekin boshlanadi, tezlashib tugaydi |
| `ease-out` | tez boshlanib, sekin tugaydi — paydo bo'lish uchun yaxshi |
| `ease-in-out` | ikki uchida ham sekin |
| `cubic-bezier(x1, y1, x2, y2)` | o'z egri chizig'ingiz |
| `steps(4)` | silliq emas, 4 ta sakrash bilan |

@demo 260
<div class="track"><div class="ball" style="transition-timing-function: linear">linear</div></div>
<div class="track"><div class="ball" style="transition-timing-function: ease">ease</div></div>
<div class="track"><div class="ball" style="transition-timing-function: ease-in">ease-in</div></div>
<div class="track"><div class="ball" style="transition-timing-function: ease-out">ease-out</div></div>
<div class="track"><div class="ball" style="transition-timing-function: cubic-bezier(.5,-0.6,.5,1.6)">bezier</div></div>
<p>Natija oynasi ustiga sichqonchani olib boring ↑</p>
--- css
.track {
  background: #f1f5f9;
  margin-bottom: 6px;
  border-radius: 99px;
  padding: 3px;
}

.ball {
  width: 80px;
  padding: 4px 0;
  border-radius: 99px;
  background: #0ea5e9;
  color: white;
  font-size: 12px;
  text-align: center;
  transition: transform 1.2s;
}

body:hover .ball {
  transform: translateX(calc(100vw - 140px));
}

p { font-size: 13px; color: gray; margin: 6px 0 0; }
@end

## Qaysi xossalarni animatsiya qilish mumkin?

Faqat **oraliq qiymati** bor xossalar: ranglar, uzunliklar, `opacity`, `transform`, soyalar, `filter`… `display: none → block` kabi qiymatlar orasida "o'rtasi" yo'q (zamonaviy brauzerlarda `transition-behavior: allow-discrete` bilan buni ham qilsa bo'ladi).

::: info Samaradorlik: transform va opacity
Brauzer sahifani chizishda uch bosqichdan o'tadi: **Layout** (joylashuvni hisoblash) → **Paint** (piksellarni chizish) → **Composite** (qatlamlarni birlashtirish). `width`, `height`, `top`, `margin` o'zgarsa — hamma bosqich qayta bajariladi (sekin). `transform` va `opacity` esa faqat oxirgi bosqichga ta'sir qiladi — **eng tez va silliq**. Shuning uchun:

- siljitish uchun `left` emas, `transform: translate()`;
- kattalashtirish uchun `width` emas, `transform: scale()`;
- yashirish uchun `opacity`.
:::

## Amaliy misollar

@demo 230
<div class="menu">
  <a href="#">Bosh sahifa</a>
  <a href="#">Kurslar</a>
  <a href="#">Aloqa</a>
</div>
<div class="photo">
  <div class="caption">Rasm izohi</div>
</div>
--- css
/* Tagidan o'sadigan chiziq */
.menu a {
  position: relative;
  margin-right: 18px;
  color: #1e293b;
  text-decoration: none;
  font-weight: 600;
}

.menu a::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -4px;
  width: 100%;
  height: 2px;
  background: #6366f1;
  transform: scaleX(0);
  transform-origin: left;
  transition: transform .3s ease-out;
}

.menu a:hover::after { transform: scaleX(1); }

/* Paydo bo'ladigan izoh */
.photo {
  position: relative;
  margin-top: 24px;
  width: 260px;
  height: 140px;
  border-radius: 12px;
  overflow: hidden;
  background: linear-gradient(135deg, #f59e0b, #ef4444);
}

.caption {
  position: absolute;
  inset: auto 0 0 0;
  padding: 10px;
  background: rgb(0 0 0 / .6);
  color: white;
  transform: translateY(100%);
  opacity: 0;
  transition: transform .35s ease-out, opacity .35s;
}

.photo:hover .caption {
  transform: translateY(0);
  opacity: 1;
}
@end

@task Silliq tugma
`.btn` ga `background-color` uchun `0.3s` davom etadigan `ease-in-out` o'tish yozing. Hover holati allaqachon bor.
--- html
<button class="btn">Saqlash</button>
--- css
.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  background-color: #0ea5e9;
  color: white;
  font-size: 16px;
}

.btn:hover {
  background-color: #0369a1;
}
--- yechim
.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  background-color: #0ea5e9;
  color: white;
  font-size: 16px;
  transition: background-color 0.3s ease-in-out;
}

.btn:hover {
  background-color: #0369a1;
}
--- tekshir
.btn | transition-property | background-color
.btn | transition-duration | 0.3s
.btn | transition-timing-function | ease-in-out
@end

@task Ko'tariluvchi kartochka
`.card` ga `transform` va `box-shadow` uchun `0.25s` lik o'tish bering (vergul bilan ikkita). `:hover` da `transform: translateY(-8px)` bo'lsin.
--- html
<div class="card">Ustimga olib keling</div>
--- css
body { padding: 20px; background: #f1f5f9; }

.card {
  width: 200px;
  padding: 30px 16px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgb(0 0 0 / .1);
}

.card:hover {
  box-shadow: 0 12px 24px rgb(0 0 0 / .2);
}
--- yechim
body { padding: 20px; background: #f1f5f9; }

.card {
  width: 200px;
  padding: 30px 16px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgb(0 0 0 / .1);
  transition: transform 0.25s, box-shadow 0.25s;
}

.card:hover {
  box-shadow: 0 12px 24px rgb(0 0 0 / .2);
  transform: translateY(-8px);
}
--- tekshir
.card | transition-property | transform, box-shadow
.card | transition-duration | 0.25s, 0.25s
@end

@amaliyot Hover effektlar galereyasi
Uchta jonli effekt: ko'tariladigan kartochkalar, rangi silliq o'zgaradigan tugma va ostidan chiziq "o'sib chiqadigan" havola. Hammasi `transition` bilan.
--- html
<div class="gallery">
  <div class="item">🏔️ Tog'lar</div>
  <div class="item">🌊 Dengiz</div>
  <div class="item">🌲 O'rmon</div>
</div>
<p><button class="btn">Batafsil</button> <a class="link" href="#">Barcha suratlar</a></p>
--- css
body {
  font-family: sans-serif;
}

.gallery {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
}

.item {
  flex: 1;
  padding: 30px 10px;
  text-align: center;
  background: #eef2ff;
  border-radius: 12px;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  color: white;
  background: #6366f1;
}

.link {
  display: inline-block;
  margin-left: 12px;
  color: #6366f1;
  text-decoration: none;
}
--- qadam
Kartochkalarga (`.item`) ikki xossa uchun o'tish bering: `transition: transform 0.3s ease, box-shadow 0.3s ease`. So'ng `.item:hover` da `transform: translateY(-6px)` va `box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15)` yozing — sichqoncha bilan sinab ko'ring.
--- tekshir
.item | transition-property | transform, box-shadow
.item | transition-duration | 0.3s, 0.3s
--- qadam
Tugma (`.btn`) foni silliq o'zgarsin: `transition: background-color 0.2s`, `.btn:hover` da esa `background: #4338ca`.
--- tekshir
.btn | transition-property | background-color
.btn | transition-duration | 0.2s
--- qadam
"O'sib chiquvchi" chiziq: `.link::after` — `content: ""`, `display: block`, `height: 2px`, `width: 0`, `background: currentColor`, `transition: width 0.3s`. `.link:hover::after` da esa `width: 100%`.
--- tekshir
.link::after | display | block
.link::after | width | =0px
.link::after | height | 2px
.link::after | transition-property | width
--- yechim
body {
  font-family: sans-serif;
}

.gallery {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
}

.item {
  flex: 1;
  padding: 30px 10px;
  text-align: center;
  background: #eef2ff;
  border-radius: 12px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.item:hover {
  transform: translateY(-6px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  color: white;
  background: #6366f1;
  transition: background-color 0.2s;
}

.btn:hover {
  background: #4338ca;
}

.link {
  display: inline-block;
  margin-left: 12px;
  color: #6366f1;
  text-decoration: none;
}

.link::after {
  content: "";
  display: block;
  width: 0;
  height: 2px;
  background: currentColor;
  transition: width 0.3s;
}

.link:hover::after {
  width: 100%;
}
@end

@test
? `transition` qaysi elementga (qaysi holatga) yoziladi?
+ asosiy holatga (masalan `.btn`), `:hover` ga emas
- faqat `:hover` ga
- `body` ga
- `@keyframes` ichiga
> Asosiy holatda yozilsa, o'tish ikkala yo'nalishda (kirish va chiqish) silliq bo'ladi.

? `transition: all 0.3s` ning kamchiligi nima?
- ishlamaydi
+ keraksiz xossalarni ham animatsiya qilib, sekinlashtirishi mumkin
- faqat rangga ishlaydi
- 3 soniya davom etadi
> Aniq xossalarni ko'rsatish yaxshiroq: `transition: transform 0.3s`.

? Qaysi xossani transition bilan silliq o'zgartirib BO'LMAYDI?
- `opacity`
- `transform`
+ `display`
- `background-color`
> `display` ning oraliq qiymati yo'q. O'rniga `opacity` va `visibility` ishlatiladi.

? `transition: opacity 0.5s ease-in 0.2s` dagi `0.2s` nima?
- davomiylik
+ kechikish (delay)
- takrorlanishlar soni
- tezlik
> Birinchi vaqt — davomiylik, ikkinchisi — kechikish.

? Silliq animatsiya uchun qaysi ikki xossa eng "arzon" (tez)?
+ `transform` va `opacity`
- `width` va `height`
- `margin` va `padding`
- `top` va `left`
> Ular maketni qayta hisoblatmaydi — brauzer ularni GPU da bajaradi.
@end
