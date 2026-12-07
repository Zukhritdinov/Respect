---
title: Ranglar
module: Qiymatlar va birliklar
goal: Rangni nom, HEX, rgb(), hsl() va oklch() ko'rinishida yozish, shaffoflik, currentColor va color-mix() dan foydalanish.
mdn: Web/CSS/color_value, Web/CSS/color_value/rgb, Web/CSS/color_value/hsl, Web/CSS/color_value/oklch, Web/CSS/color_value/color-mix, Web/CSS/opacity
---
Rang CSS da juda ko'p joyda ishlatiladi: matn (`color`), fon (`background-color`), chegara (`border-color`), soya (`box-shadow`), SVG… Rangni bir necha usulda yozish mumkin — natija bir xil, farq faqat qulaylikda.

## Rang nomlari

CSS da 140 dan ortiq tayyor nom bor: `red`, `navy`, `tomato`, `rebeccapurple`, `lightseagreen`… Tez sinash uchun qulay, lekin dizayndagi aniq rangni nom bilan berib bo'lmaydi.

Maxsus nomlar: `transparent` — to'liq shaffof; `currentColor` — elementning joriy `color` qiymati.

## HEX — o'n oltilik yozuv

`#RRGGBB` — qizil, yashil, ko'k kanallar 00 dan FF gacha (0–255):

```css
color: #ff0000;   /* qizil */
color: #1e293b;   /* to'q ko'k-kulrang */
color: #f00;      /* qisqa yozuv: #ff0000 */
color: #1e293b80; /* oxirgi ikki belgi — shaffoflik (80 ≈ 50%) */
```

Dizaynerlar (Figma) ko'pincha ranglarni HEX da beradi.

## rgb()

Xuddi HEX kabi, faqat o'nlik sonlarda. To'rtinchi qiymat `/` dan keyin — shaffoflik (alfa), 0 dan 1 gacha:

```css
color: rgb(255 0 0);          /* qizil */
color: rgb(30 41 59 / 0.5);   /* yarim shaffof */
color: rgba(255, 0, 0, 0.5);  /* eski yozuv — ham ishlaydi */
```

## hsl() — odam uchun qulay

`hsl(ton to'yinganlik yorug'lik)`:

- **Hue (ton)** — rang g'ildiragidagi burchak: 0 qizil, 120 yashil, 240 ko'k.
- **Saturation (to'yinganlik)** — 0% kulrang, 100% yorqin.
- **Lightness (yorug'lik)** — 0% qora, 50% sof rang, 100% oq.

Afzalligi: bitta rangning ochroq/to'qroq variantini yasash oson — faqat yorug'likni o'zgartirasiz.

@demo 150
<div class="row">
  <div class="sw" style="--l: 25%">25%</div>
  <div class="sw" style="--l: 40%">40%</div>
  <div class="sw" style="--l: 55%">55%</div>
  <div class="sw" style="--l: 70%">70%</div>
  <div class="sw" style="--l: 85%">85%</div>
</div>
--- css
.row {
  display: flex;
  gap: 8px;
}

.sw {
  /* ton 220 (ko'k), to'yinganlik 80%, yorug'lik — o'zgaruvchidan */
  background: hsl(220 80% var(--l));
  width: 80px;
  height: 80px;
  border-radius: 10px;
  display: grid;
  place-items: center;
  font-weight: bold;
  color: white;
}
@end

`220` ni `140` (yashil) yoki `10` (qizil) ga o'zgartiring — butun palitra bir zumda boshqa rangga o'tadi. (`--l` — CSS o'zgaruvchisi, 12-darsda o'rganamiz.)

## oklch() — zamonaviy rang maydoni

`oklch(yorug'lik xroma ton)` — inson ko'zi qabul qilishiga mos qurilgan. `hsl` da sariq va ko'k bir xil 50% yorug'likda turlicha yorqin ko'rinadi; `oklch` da esa bir xil yorug'lik — haqiqatan bir xil ko'rinadi. Zamonaviy dizayn tizimlari (masalan Tailwind CSS 4) shunga o'tgan.

```css
color: oklch(70% 0.15 250);   /* yorug'lik 70%, xroma 0.15, ton 250 (ko'k) */
```

## Shaffoflik: alfa va opacity

Ikki usul bor va ular **farq qiladi**:

- Rangning alfa kanali (`rgb(0 0 0 / 0.5)`) — faqat **shu rang** shaffof.
- `opacity: 0.5` — **butun element** (ichidagi matn va rasmlar bilan birga) shaffof.

@demo 160
<div class="bg">
  <div class="card alpha">Fon alfa bilan — matn tiniq</div>
  <div class="card op">opacity: 0.5 — matn ham xira</div>
</div>
--- css
.bg {
  background: repeating-linear-gradient(45deg, #fde68a 0 12px, #fca5a5 12px 24px);
  padding: 14px;
}

.card {
  padding: 12px;
  margin: 8px 0;
  font-weight: bold;
  color: black;
}

.alpha {
  background: rgb(255 255 255 / 0.6);
}

.op {
  background: white;
  opacity: 0.6;
}
@end

## currentColor

`currentColor` — elementning `color` qiymati. Chegara, soya, SVG ikonkani matn bilan bir rangda qilish uchun juda qulay: matn rangini o'zgartirsangiz, hammasi birga o'zgaradi.

@demo 120
<button class="tag">Teg</button>
<button class="tag green">Yashil</button>
--- css
.tag {
  color: crimson;
  background: none;
  border: 2px solid currentColor;
  padding: 6px 14px;
  border-radius: 99px;
  font-weight: bold;
}

.green {
  color: green;   /* chegara ham avtomatik yashil */
}
@end

## color-mix() — ranglarni aralashtirish

```css
background: color-mix(in srgb, royalblue 70%, white);  /* 70% ko'k + 30% oq */
```

Asosiy rangdan hover uchun to'qroq yoki fon uchun ochroq variant yasashda qulay.

@task Uch usulda bitta rang
Uchta blokka uch xil yozuvda rang bering: `.a` — HEX `#2563eb`, `.b` — `rgb(37 99 235)`, `.c` — `hsl(0 70% 50%)`. Barchasi `background-color` ga.
--- html
<div class="a">HEX</div>
<div class="b">RGB</div>
<div class="c">HSL</div>
--- css
div {
  color: white;
  padding: 10px;
  margin-bottom: 6px;
}
--- yechim
div {
  color: white;
  padding: 10px;
  margin-bottom: 6px;
}

.a {
  background-color: #2563eb;
}

.b {
  background-color: rgb(37 99 235);
}

.c {
  background-color: hsl(0 70% 50%);
}
--- tekshir
.a | background-color | #2563eb
.b | background-color | rgb(37, 99, 235)
.c | background-color | hsl(0 70% 50%)
@end

@task Yarim shaffof qoplama
`.overlay` ning fon rangi qora, lekin **50% shaffof** bo'lsin (alfa kanal bilan, `opacity` emas — ichidagi matn tiniq qolishi kerak).
--- html
<div class="photo">
  <div class="overlay">Rasm ustidagi matn</div>
</div>
--- css
.photo {
  background: linear-gradient(135deg, #f59e0b, #10b981);
  padding: 30px;
}

.overlay {
  color: white;
  padding: 12px;
}
--- yechim
.photo {
  background: linear-gradient(135deg, #f59e0b, #10b981);
  padding: 30px;
}

.overlay {
  color: white;
  padding: 12px;
  background-color: rgb(0 0 0 / 0.5);
}
--- tekshir
.overlay | background-color | rgb(0 0 0 / 0.5)
.overlay | opacity | 1
@end

@amaliyot Svetofor va palitra
Svetofor yasaymiz va har bir chiroqni **turli rang formatida** yozamiz: HEX, `rgb()`, `hsl()`. Keyin bitta tusdan (hue) uch xil yorqinlikdagi palitra tuzamiz.
--- html
<div class="traffic">
  <div class="light red"></div>
  <div class="light yellow off"></div>
  <div class="light green off"></div>
</div>
<div class="palette">
  <div class="c1">30%</div>
  <div class="c2">50%</div>
  <div class="c3">70%</div>
</div>
--- css
.traffic {
  display: inline-block;
  padding: 10px;
  background: #1f2937;
  border-radius: 14px;
}

.light {
  width: 50px;
  height: 50px;
  margin: 6px;
  border-radius: 50%;
  background: #6b7280;
}

.palette div {
  display: inline-block;
  width: 80px;
  padding: 20px 0;
  margin-top: 12px;
  text-align: center;
  color: white;
}
--- qadam
Chiroqlarni bo'yang: `.red` — `#ef4444` (HEX), `.yellow` — `rgb(250, 204, 21)`, `.green` — `hsl(142, 71%, 45%)`.
--- tekshir
.red | background-color | #ef4444
.yellow | background-color | rgb(250, 204, 21)
.green | background-color | hsl(142, 71%, 45%)
--- qadam
O'chgan chiroqlar (`.off`) xira ko'rinsin: `opacity: 0.3`. Yonib turgan qizil chiroq to'liq ko'rinib qolsin.
--- tekshir
.yellow | opacity | 0.3
.green | opacity | 0.3
.red | opacity | 1
--- qadam
Palitra: hammasi bir tus — `220`, to'yinganlik `80%`, faqat yorqinlik har xil: `.c1` — `hsl(220, 80%, 30%)`, `.c2` — `50%`, `.c3` — `70%`.
--- tekshir
.c1 | background-color | hsl(220, 80%, 30%)
.c2 | background-color | hsl(220, 80%, 50%)
.c3 | background-color | hsl(220, 80%, 70%)
--- yechim
.traffic {
  display: inline-block;
  padding: 10px;
  background: #1f2937;
  border-radius: 14px;
}

.light {
  width: 50px;
  height: 50px;
  margin: 6px;
  border-radius: 50%;
  background: #6b7280;
}

.red { background: #ef4444; }
.yellow { background: rgb(250, 204, 21); }
.green { background: hsl(142, 71%, 45%); }

.off {
  opacity: 0.3;
}

.palette div {
  display: inline-block;
  width: 80px;
  padding: 20px 0;
  margin-top: 12px;
  text-align: center;
  color: white;
}

.c1 { background: hsl(220, 80%, 30%); }
.c2 { background: hsl(220, 80%, 50%); }
.c3 { background: hsl(220, 80%, 70%); }
@end

@test
? `#ff0000` qaysi rang?
+ qizil
- yashil
- ko'k
- qora
> HEX: `#RRGGBB`. Qizil kanal `ff` (maksimal), qolganlari `00`.

? `hsl(120, 100%, 50%)` dagi `120` nima?
- yorqinlik
- shaffoflik
+ tus (rang doirasidagi burchak)
- to'yinganlik
> H — hue (0° qizil, 120° yashil, 240° ko'k), S — saturation, L — lightness.

? `rgb(0 0 0 / 50%)` qanday rang?
- to'liq qora
+ yarim shaffof qora
- kulrang, shaffof emas
- oq
> `/` dan keyingi qiymat — alfa kanal (shaffoflik).

? `opacity: 0.5` va `background: rgb(0 0 0 / 0.5)` farqi nimada?
- farqi yo'q
+ `opacity` butun elementni (matni bilan) xiralashtiradi, alfa esa faqat fonni
- alfa butun elementni xiralashtiradi
- `opacity` faqat rasmlarga ishlaydi
> Matn aniq qolishi kerak bo'lsa, fon rangida alfa ishlating.

? `currentColor` kalit so'zi nimani anglatadi?
- brauzerning asosiy rangini
+ elementning joriy `color` qiymatini
- ota elementning fon rangini
- tizim mavzusi rangini
> Masalan `border: 2px solid currentColor` — chegara matn bilan bir xil rangda bo'ladi.
@end
