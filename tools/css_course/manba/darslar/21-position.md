---
title: Joylashuv: position va z-index
module: Maket (layout)
goal: static, relative, absolute, fixed va sticky joylashuvlarni farqlash, inset xossalari va z-index bilan qatlamlarni boshqarish.
mdn: Learn_web_development/Core/CSS_layout/Positioning, Web/CSS/position, Web/CSS/inset, Web/CSS/z-index, Web/CSS/CSS_positioned_layout/Stacking_context
---
Odatda elementlar **normal oqim** (normal flow) bo'yicha joylashadi: blok elementlar yuqoridan pastga, inline elementlar chapdan o'ngga, xuddi matn kabi. `position` xossasi elementni shu oqimdan **chiqarib**, aniq joyga qo'yish imkonini beradi.

| Qiymat | Oqimda qoladimi | Nimaga nisbatan siljiydi |
|---|---|---|
| `static` | ha | siljimaydi (standart) |
| `relative` | ha (joyi saqlanadi) | o'zining asl joyiga |
| `absolute` | **yo'q** | eng yaqin joylashgan (`static` bo'lmagan) ajdodga |
| `fixed` | **yo'q** | ko'rish oynasiga (ekranga) |
| `sticky` | ha | aylantirilganda chegaraga yopishadi |

Joylashgan elementni siljitish uchun `top`, `right`, `bottom`, `left` xossalari (yoki ularning qisqa yozuvi `inset`) ishlatiladi.

## relative

Element **joyini saqlab qoladi** (atrofdagilar uni hali ham o'sha joyda deb biladi), lekin ko'rinishi siljiydi:

@demo 170
<div class="box">1</div>
<div class="box moved">2 — relative, top: 20px; left: 40px</div>
<div class="box">3</div>
--- css
.box {
  background: #cbd5e1;
  padding: 10px;
  margin-bottom: 6px;
  width: 300px;
}

.moved {
  position: relative;
  top: 20px;
  left: 40px;
  background: coral;
}
@end

3-blok o'z joyida qoldi — 2-blokning bo'sh joyi saqlangan. `relative` ning asosiy vazifasi esa boshqa: **absolute farzandlar uchun tayanch nuqta** bo'lish.

## absolute

Element oqimdan butunlay **chiqadi** (boshqalar uni "ko'rmaydi") va eng yaqin **joylashgan ajdodiga** (`position` qiymati `static` dan boshqa bo'lgan) nisbatan joylashadi. Bunday ajdod bo'lmasa — sahifaning o'ziga.

Klassik juftlik: ota-onaga `position: relative`, farzandga `position: absolute`.

@demo 200
<div class="card">
  <span class="badge">YANGI</span>
  <button class="close">✕</button>
  <h3>Mahsulot kartochkasi</h3>
  <p>Belgi va yopish tugmasi absolute bilan burchaklarga qo'yilgan.</p>
</div>
--- css
.card {
  position: relative;          /* farzandlar uchun tayanch */
  width: 300px;
  padding: 20px;
  border: 1px solid #cbd5e1;
  border-radius: 12px;
  margin-top: 14px;
}

.badge {
  position: absolute;
  top: -12px;
  left: 16px;
  background: crimson;
  color: white;
  font-size: 12px;
  font-weight: bold;
  padding: 3px 10px;
  border-radius: 99px;
}

.close {
  position: absolute;
  top: 8px;
  right: 8px;
  border: none;
  background: #f1f5f9;
  border-radius: 50%;
  width: 28px;
  height: 28px;
}
@end

`.card` dan `position: relative` ni o'chirib ko'ring — belgi va tugma butun natija oynasining burchaklariga "qochib ketadi".

### inset va to'liq qoplash

```css
.overlay {
  position: absolute;
  inset: 0;   /* top: 0; right: 0; bottom: 0; left: 0; */
}
```

Bu ota-onani to'liq qoplaydigan qatlam — rasm ustidagi qorong'i parda, modal fon va hokazo uchun.

### Markazga qo'yish

```css
.center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);  /* o'z o'lchamining yarmiga orqaga */
}
```

## fixed

Ekranga nisbatan qotadi — sahifa aylantirilsa ham **joyidan qimirlamaydi**. "Yuqoriga" tugmasi, chat ikonkasi, doimiy menyu uchun.

@demo 220
<div class="content">
  <p>Natija oynasini pastga aylantiring ↓</p>
  <p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p><p>Matn...</p>
</div>
<button class="to-top">↑</button>
--- css
.to-top {
  position: fixed;
  right: 16px;
  bottom: 16px;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  border: none;
  background: #6366f1;
  color: white;
  font-size: 20px;
  box-shadow: 0 4px 12px rgb(0 0 0 / .25);
}
@end

## sticky

`relative` va `fixed` ning gibridi: element oddiy oqimda turadi, lekin aylantirilganda belgilangan chegaraga (`top: 0`) yetgach, **yopishib qoladi** — ota-onasining oxirigacha.

@demo 220
<div class="list">
  <h4 class="head">A harfi</h4><p>Anor</p><p>Apelsin</p><p>Avokado</p>
  <h4 class="head">B harfi</h4><p>Banan</p><p>Behi</p><p>Bodom</p>
  <h4 class="head">G harfi</h4><p>Gilos</p><p>Greypfrut</p><p>Gulxayri</p>
</div>
--- css
.head {
  position: sticky;
  top: 0;
  margin: 0;
  padding: 6px 10px;
  background: #1e293b;
  color: white;
}

.list p {
  margin: 0;
  padding: 10px;
  border-bottom: 1px solid #e2e8f0;
}
@end

::: warn sticky ishlamasa
1. `top` (yoki boshqa chegara) berilmagan. 2. Ajdodlardan birida `overflow: hidden` yoki `auto` bor — sticky shu ajdodga yopishadi. 3. Ota-ona element bilan bir xil balandlikda — yopishishga joy yo'q.
:::

## z-index — qatlamlar

Elementlar ustma-ust tushganda qaysi biri **ustda** turishini `z-index` belgilaydi: katta son — yuqoriroq. U faqat **joylashgan** elementlarda (`static` dan boshqa) va flex/grid farzandlarida ishlaydi.

@demo 180
<div class="sq a">z-index: 3</div>
<div class="sq b">z-index: 1</div>
<div class="sq c">z-index: 2</div>
--- css
.sq {
  position: absolute;
  width: 120px;
  height: 120px;
  padding: 8px;
  color: white;
  font-weight: bold;
  border-radius: 10px;
}

.a { background: #e11d48; top: 20px; left: 20px; z-index: 3; }
.b { background: #2563eb; top: 50px; left: 80px; z-index: 1; }
.c { background: #16a34a; top: 80px; left: 140px; z-index: 2; }
@end

::: info Stacking context (qatlam konteksti)
`z-index` global emas. Ba'zi xossalar (`z-index` bilan `position`, `opacity < 1`, `transform`, `filter`…) yangi **qatlam konteksti** yaratadi: ichidagi elementlar faqat o'zaro solishtiriladi. Shuning uchun `z-index: 9999` ba'zan "ishlamaydi" — ota-onasi past qatlamda turgan bo'ladi.
:::

@task Burchakdagi belgi
`.product` ni tayanch qiling (`position: relative`). `.sale` belgisini `absolute` qilib, yuqori o'ng burchakka qo'ying: `top: 10px`, `right: 10px`.
--- html
<div class="product">
  <span class="sale">-20%</span>
  <h3>Kitob</h3>
  <p>45 000 so'm</p>
</div>
--- css
.product {
  width: 220px;
  padding: 16px;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
}

.sale {
  background: crimson;
  color: white;
  padding: 4px 8px;
  border-radius: 6px;
}
--- yechim
.product {
  width: 220px;
  padding: 16px;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  position: relative;
}

.sale {
  background: crimson;
  color: white;
  padding: 4px 8px;
  border-radius: 6px;
  position: absolute;
  top: 10px;
  right: 10px;
}
--- tekshir
.product | position | relative
.sale | position | absolute
.sale | top | 10px
.sale | right | 10px
@end

@task Yopishqoq sarlavha
`.toolbar` aylantirilganda yuqoriga yopishib qolsin (`sticky`, `top: 0`) va boshqa elementlar ustida tursin (`z-index: 10`).
--- html
<div class="toolbar">Asboblar paneli</div>
<p>Matn 1</p><p>Matn 2</p><p>Matn 3</p><p>Matn 4</p><p>Matn 5</p><p>Matn 6</p><p>Matn 7</p><p>Matn 8</p>
--- css
.toolbar {
  background: #0f766e;
  color: white;
  padding: 10px;
}
--- yechim
.toolbar {
  background: #0f766e;
  color: white;
  padding: 10px;
  position: sticky;
  top: 0;
  z-index: 10;
}
--- tekshir
.toolbar | position | sticky
.toolbar | top | 0px
.toolbar | z-index | 10
@end

@amaliyot Bildirishnoma nishoni va yopishqoq sarlavha
Ikki klassik interfeys elementi: qo'ng'iroqcha ustidagi qizil raqamli nishon (`absolute`) va sahifa aylantirilganda tepada qoladigan sarlavha (`sticky`). Natija oynasini pastga aylantirib ko'ring.
--- html
<header class="top">
  <b>MyApp</b>
  <span class="icon">🔔<span class="badge">3</span></span>
</header>
<div class="content">
  <p>1. Yangi xabarlar shu yerda ko'rinadi.</p>
  <p>2. Pastga aylantiring...</p>
  <p>3. Sarlavha tepada qolishi kerak.</p>
  <p>4. Davom eting.</p>
  <p>5. Yana bir oz.</p>
  <p>6. Deyarli yetdingiz.</p>
  <p>7. Oxiri.</p>
</div>
--- css
.top {
  padding: 12px 16px;
  background: #1e293b;
  color: white;
  font-family: sans-serif;
}

.icon {
  float: right;
  font-size: 22px;
}

.badge {
  font-size: 11px;
  padding: 2px 6px;
  color: white;
}

.content p {
  margin: 0;
  padding: 18px 16px;
  border-bottom: 1px solid #e5e7eb;
}
--- qadam
Nishonni qo'ng'iroqchaning burchagiga joylashtiring: `.icon` ga `position: relative`, `.badge` ga `position: absolute; top: -6px; right: -10px;`.
--- tekshir
.icon | position | relative
.badge | position | absolute
.badge | top | -6px
.badge | right | -10px
--- qadam
Nishonni bezang: foni `#ef4444`, burchaklari to'liq yumaloq (`border-radius: 999px`).
--- tekshir
.badge | background-color | #ef4444
.badge | border-top-left-radius | 999px
--- qadam
Sarlavha (`.top`) aylantirilganda tepada yopishib tursin: `position: sticky; top: 0;` va boshqa elementlar ustida bo'lishi uchun `z-index: 10`.
--- tekshir
.top | position | sticky
.top | top | 0px
.top | z-index | 10
--- yechim
.top {
  position: sticky;
  top: 0;
  z-index: 10;
  padding: 12px 16px;
  background: #1e293b;
  color: white;
  font-family: sans-serif;
}

.icon {
  position: relative;
  float: right;
  font-size: 22px;
}

.badge {
  position: absolute;
  top: -6px;
  right: -10px;
  font-size: 11px;
  padding: 2px 6px;
  color: white;
  background: #ef4444;
  border-radius: 999px;
}

.content p {
  margin: 0;
  padding: 18px 16px;
  border-bottom: 1px solid #e5e7eb;
}
@end

@test
? `position: absolute` element nimaga nisbatan joylashadi?
- har doim brauzer oynasiga
+ eng yaqin joylashtirilgan (position: static bo'lmagan) ajdodiga
- ota elementiga, u qanday bo'lmasin
- o'zining oddiy joyiga
> Shuning uchun ota elementga `position: relative` beriladi.

? `position: relative; top: 20px;` nima qiladi?
+ elementni oddiy joyidan 20px pastga suradi, asl joyi bo'sh qoladi
- elementni sahifa tepasidan 20px pastga qo'yadi
- elementni oqimdan chiqarib yuboradi
- hech narsa qilmaydi
> Relative — "o'z joyiga nisbatan siljish".

? Sahifa aylantirilganda ham ekranda bir joyda qoladigan tugma uchun?
- `position: absolute`
+ `position: fixed`
- `position: relative`
- `position: static`
> `fixed` — viewport ga nisbatan; aylantirish unga ta'sir qilmaydi.

? `z-index` nima uchun?
- elementni kattalashtirish uchun
+ ustma-ust tushgan elementlardan qaysi biri ustida turishini belgilash uchun
- shaffoflik uchun
- elementlar orasidagi masofa uchun
> Katta `z-index` — oldinroqda. Faqat joylashtirilgan elementlarga ishlaydi.

? `position: sticky` ishlashi uchun yana nima kerak?
- `z-index`
+ `top` (yoki `bottom`, `left`, `right`) qiymati
- `display: block`
- `float`
> `top: 0` — "tepaga yetganda yopish" sharti.
@end
