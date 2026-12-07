---
title: Animatsiyalar (@keyframes)
module: Harakat va animatsiya
goal: @keyframes bilan ko'p bosqichli animatsiya yaratish va animation xossalari (davomiylik, takror, yo'nalish, to'ldirish rejimi) bilan boshqarish.
mdn: Web/CSS/CSS_animations/Using_CSS_animations, Web/CSS/@keyframes, Web/CSS/animation, Web/CSS/animation-fill-mode, Web/CSS/animation-iteration-count
---
`transition` faqat **A holatdan B holatga** o'tadi va biror o'zgarish (hover) bilan boshlanadi. **Animatsiya** esa:

- o'zi boshlanadi (sahifa ochilishi bilan);
- ko'p bosqichli bo'lishi mumkin (0% → 30% → 100%);
- cheksiz takrorlanishi mumkin.

## Ikki qism

**1. `@keyframes`** — animatsiya ssenariysi, nom bilan:

```css
@keyframes pulse {
  from { transform: scale(1); }      /* = 0% */
  50%  { transform: scale(1.15); }
  to   { transform: scale(1); }      /* = 100% */
}
```

**2. `animation`** — elementga ssenariyni ulash:

```css
.heart {
  animation: pulse 1s ease-in-out infinite;
}
```

@demo 170
<div class="row">
  <div class="heart">❤</div>
  <div class="spinner"></div>
  <div class="bounce">⬤</div>
</div>
--- css
.row { display: flex; gap: 50px; align-items: center; padding: 30px; }

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50%      { transform: scale(1.25); }
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50%      { transform: translateY(-30px); }
}

.heart {
  font-size: 48px;
  color: crimson;
  animation: pulse 1s ease-in-out infinite;
}

.spinner {
  width: 44px;
  height: 44px;
  border: 5px solid #e2e8f0;
  border-top-color: #6366f1;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

.bounce {
  font-size: 30px;
  color: #10b981;
  animation: bounce 0.6s ease-in-out infinite;
}
@end

## animation xossalari

| Xossa | Vazifasi | Qiymatlar |
|---|---|---|
| `animation-name` | `@keyframes` nomi | `pulse` |
| `animation-duration` | bir aylanish davomiyligi | `2s` |
| `animation-timing-function` | tezlik egri chizig'i | `ease`, `linear`, `steps(8)` |
| `animation-delay` | boshlanishdan oldin kutish | `0.5s` (manfiy — o'rtasidan boshlaydi) |
| `animation-iteration-count` | necha marta | `3`, `infinite` |
| `animation-direction` | yo'nalish | `normal`, `reverse`, `alternate` (borib-qaytish) |
| `animation-fill-mode` | oldin/keyin qaysi holat | `none`, `forwards`, `backwards`, `both` |
| `animation-play-state` | pauza | `running`, `paused` |

Qisqa yozuv: `animation: nom davomiylik egri-chiziq kechikish takror yo'nalish to'ldirish;` — kamida **nom va davomiylik** kerak.

## fill-mode — tugagandan keyin

Standart holatda animatsiya tugagach, element **asl holatiga qaytadi**. `forwards` — oxirgi kadrda qoladi. Bir martalik "paydo bo'lish" animatsiyalarida juda kerak:

@demo 200
<div class="card c1">1</div>
<div class="card c2">2</div>
<div class="card c3">3</div>
<p><button onclick="document.querySelectorAll('.card').forEach(c=>{c.style.animation='none';c.offsetWidth;c.style.animation=''})">Qayta ko'rsatish</button></p>
--- css
@keyframes fade-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.card {
  display: inline-grid;
  place-items: center;
  width: 90px;
  height: 90px;
  margin: 6px;
  border-radius: 12px;
  background: #6366f1;
  color: white;
  font-size: 28px;
  opacity: 0;
  animation: fade-up 0.5s ease-out forwards;
}

/* Ketma-ket chiqishi uchun kechikish */
.c2 { animation-delay: 0.15s; }
.c3 { animation-delay: 0.3s; }
@end

(Misoldagi tugma kichik JavaScript bilan animatsiyani qayta ishga tushiradi — CSS ning o'zida "qayta boshlash" buyrug'i yo'q.)

## alternate — borib-qaytish

`animation-direction: alternate` — animatsiya oldinga, keyin orqaga o'ynaladi. Tebranish, "nafas olish" effektlari uchun:

@demo 150
<div class="glow">Yangi xabar</div>
--- css
@keyframes glow {
  from { box-shadow: 0 0 0 0 rgb(99 102 241 / .7); }
  to   { box-shadow: 0 0 0 14px rgb(99 102 241 / 0); }
}

.glow {
  display: inline-block;
  margin: 30px;
  padding: 10px 18px;
  border-radius: 99px;
  background: #6366f1;
  color: white;
  animation: glow 1.2s ease-out infinite;
}
@end

## Ko'p bosqichli animatsiya

@demo 170
<div class="loader"><span></span><span></span><span></span></div>
<p class="typing">Yozilmoqda...</p>
--- css
@keyframes dot {
  0%, 80%, 100% { transform: scale(0.4); opacity: .4; }
  40%           { transform: scale(1);   opacity: 1; }
}

.loader { display: flex; gap: 8px; padding: 20px; }

.loader span {
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background: #0ea5e9;
  animation: dot 1.2s infinite ease-in-out;
}

.loader span:nth-child(2) { animation-delay: .15s; }
.loader span:nth-child(3) { animation-delay: .3s; }

@keyframes typing {
  from { width: 0; }
}

.typing {
  font-family: monospace;
  font-size: 20px;
  width: 13ch;
  white-space: nowrap;
  overflow: hidden;
  border-right: 2px solid;
  animation: typing 2s steps(13) infinite;
}
@end

`steps(13)` — animatsiya silliq emas, 13 ta sakrash bilan: har sakrashda bitta harf ochiladi ("mashinkada yozish" effekti).

::: warn Animatsiyani suiiste'mol qilmang
Doimiy harakatlanuvchi narsalar diqqatni chalg'itadi, ba'zi odamlarda bosh aylanishiga sabab bo'ladi. Animatsiyalar **qisqa** (0.2–0.5s interfeys uchun) va **ma'noli** bo'lsin. Foydalanuvchi sozlamasini hurmat qiling:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```
:::

::: info Scroll-driven animatsiyalar
Eng yangi CSS imkoniyati — animatsiyani vaqtga emas, **sahifa aylantirilishiga** bog'lash: `animation-timeline: scroll()` yoki `view()`. Masalan, sahifa yuqorisidagi o'qish progressi chizig'i yoki ekranga kirganda paydo bo'ladigan bloklar JavaScript siz yasaladi.
:::

@task Aylanuvchi yuklagich
`@keyframes spin` yozing: oxirida (`to`) `transform: rotate(360deg)`. Uni `.loader` ga ulang: davomiyligi `1s`, `linear`, cheksiz (`infinite`).
--- html
<div class="loader"></div>
--- css
.loader {
  width: 50px;
  height: 50px;
  margin: 20px;
  border: 6px solid #e2e8f0;
  border-top-color: #10b981;
  border-radius: 50%;
}
--- yechim
@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.loader {
  width: 50px;
  height: 50px;
  margin: 20px;
  border: 6px solid #e2e8f0;
  border-top-color: #10b981;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}
--- tekshir
.loader | animation-name | spin
.loader | animation-duration | 1s
.loader | animation-timing-function | linear
.loader | animation-iteration-count | infinite
@end

@task Bir martalik paydo bo'lish
`@keyframes appear` yozing: `from { opacity: 0; }` va `to { opacity: 1; }`. `.toast` ga `appear 0.6s` animatsiyasini **`forwards`** rejimida ulang.
--- html
<div class="toast">Saqlandi ✓</div>
--- css
.toast {
  display: inline-block;
  padding: 12px 18px;
  background: #1e293b;
  color: white;
  border-radius: 8px;
}
--- yechim
@keyframes appear {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.toast {
  display: inline-block;
  padding: 12px 18px;
  background: #1e293b;
  color: white;
  border-radius: 8px;
  animation: appear 0.6s forwards;
}
--- tekshir
.toast | animation-name | appear
.toast | animation-duration | 0.6s
.toast | animation-fill-mode | forwards
@end

@amaliyot Quyosh tizimi va yuklanish spinneri
Ikkita animatsiya: sahifa yuklanayotganini bildiruvchi aylanuvchi spinner va Quyosh atrofida aylanuvchi sayyoralar. Bitta `@keyframes` ni bir nechta elementda turli tezlikda ishlatamiz.
--- html
<div class="row">
  <div class="spinner"></div>
  <span>Yuklanmoqda...</span>
</div>
<div class="system">
  <div class="sun"></div>
  <div class="orbit earth"><div class="planet"></div></div>
  <div class="orbit mars"><div class="planet"></div></div>
</div>
--- css
.row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: sans-serif;
}

.spinner {
  width: 32px;
  height: 32px;
  border: 4px solid #e5e7eb;
  border-top-color: #6366f1;
  border-radius: 50%;
}

.system {
  position: relative;
  width: 220px;
  height: 220px;
  margin-top: 16px;
  background: #0f172a;
  border-radius: 12px;
}

.sun {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 40px;
  height: 40px;
  margin: -20px 0 0 -20px;
  border-radius: 50%;
  background: #facc15;
  box-shadow: 0 0 20px #facc15;
}

.orbit {
  position: absolute;
  top: 50%;
  left: 50%;
  border: 1px dashed #475569;
  border-radius: 50%;
}

.earth { width: 110px; height: 110px; margin: -55px 0 0 -55px; }
.mars  { width: 180px; height: 180px; margin: -90px 0 0 -90px; }

.planet {
  position: absolute;
  top: -6px;
  left: 50%;
  width: 12px;
  height: 12px;
  margin-left: -6px;
  border-radius: 50%;
}

.earth .planet { background: #38bdf8; }
.mars .planet  { background: #f97316; }
--- qadam
`@keyframes spin { to { transform: rotate(360deg); } }` yarating va spinnerga ulang: `animation: spin 1s linear infinite`.
--- tekshir
.spinner | animation-name | spin
.spinner | animation-duration | 1s
.spinner | animation-timing-function | linear
.spinner | animation-iteration-count | infinite
--- qadam
Orbitalar ham shu `spin` bilan aylansin: `.earth` — `6s`, `.mars` — `10s` (ikkalasi `linear infinite`). Uzoqroq sayyora sekinroq aylanadi!
--- tekshir
.earth | animation-name | spin
.earth | animation-duration | 6s
.mars | animation-duration | 10s
.mars | animation-iteration-count | infinite
--- qadam
Quyosh "nafas olsin": `@keyframes pulse { to { transform: scale(1.15); } }` va `.sun` ga `animation: pulse 1.5s ease-in-out infinite alternate`.
--- tekshir
.sun | animation-name | pulse
.sun | animation-direction | alternate
.sun | animation-duration | 1.5s
--- yechim
@keyframes spin {
  to { transform: rotate(360deg); }
}

@keyframes pulse {
  to { transform: scale(1.15); }
}

.row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: sans-serif;
}

.spinner {
  width: 32px;
  height: 32px;
  border: 4px solid #e5e7eb;
  border-top-color: #6366f1;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

.system {
  position: relative;
  width: 220px;
  height: 220px;
  margin-top: 16px;
  background: #0f172a;
  border-radius: 12px;
}

.sun {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 40px;
  height: 40px;
  margin: -20px 0 0 -20px;
  border-radius: 50%;
  background: #facc15;
  box-shadow: 0 0 20px #facc15;
  animation: pulse 1.5s ease-in-out infinite alternate;
}

.orbit {
  position: absolute;
  top: 50%;
  left: 50%;
  border: 1px dashed #475569;
  border-radius: 50%;
}

.earth { width: 110px; height: 110px; margin: -55px 0 0 -55px; animation: spin 6s linear infinite; }
.mars  { width: 180px; height: 180px; margin: -90px 0 0 -90px; animation: spin 10s linear infinite; }

.planet {
  position: absolute;
  top: -6px;
  left: 50%;
  width: 12px;
  height: 12px;
  margin-left: -6px;
  border-radius: 50%;
}

.earth .planet { background: #38bdf8; }
.mars .planet  { background: #f97316; }
@end

@test
? `@keyframes` nima?
+ animatsiya bosqichlarini (qaysi vaqtda qanday ko'rinish) belgilaydigan qoida
- animatsiyani ishga tushiruvchi xossa
- tugma bosilishini kuzatuvchi hodisa
- transition ning boshqa nomi
> `@keyframes` — "ssenariy", `animation` — uni elementga "ulash".

? `animation-iteration-count: infinite` nima qiladi?
- animatsiyani bir marta bajaradi
+ animatsiyani cheksiz takrorlaydi
- animatsiyani to'xtatadi
- animatsiyani teskari bajaradi
> Son ham yozish mumkin: `3` — uch marta.

? `animation-direction: alternate` nima qiladi?
- animatsiyani tasodifiy tartibda bajaradi
+ har takrorda yo'nalishni almashtiradi (oldinga, orqaga, oldinga...)
- faqat orqaga bajaradi
- animatsiyani tezlashtiradi
> "Nafas olish", "tebranish" effektlari uchun qulay.

? Animatsiya tugagandan keyin element oxirgi kadrda qolishi uchun?
- `animation-play-state: paused`
+ `animation-fill-mode: forwards`
- `animation-direction: reverse`
- `animation-delay: end`
> Aks holda element animatsiyadan oldingi holatiga qaytadi.

? `transition` va `animation` ning asosiy farqi?
- farqi yo'q
+ `transition` holat o'zgarishiga javob beradi, `animation` o'z-o'zidan va ko'p bosqichli bo'lishi mumkin
- `animation` faqat rangga ishlaydi
- `transition` cheksiz takrorlanadi
> Hover effekt — transition; spinner, yuklanish — animation.
@end
