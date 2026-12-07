---
title: Konteyner so'rovlari (container queries)
module: Moslashuvchan dizayn
goal: Komponentni ekran emas, o'z konteyneri kengligiga qarab moslashtirish: container-type, @container va cqi birliklari.
mdn: Web/CSS/CSS_containment/Container_queries, Web/CSS/@container, Web/CSS/container-type, Web/CSS/container-name
---
Media so'rovlar **ekran** (viewport) kengligiga qaraydi. Lekin bitta kartochka komponenti sahifaning turli joylarida ishlatilishi mumkin: keng asosiy qismda ham, tor yon panelda ham. Ekran keng bo'lsa ham, yon paneldagi kartochka tor joyda turibdi!

**Konteyner so'rovlari** komponentni uning **o'z konteyneri** o'lchamiga qarab moslashtiradi. Bu komponentlarni haqiqatan mustaqil va qayta ishlatiladigan qiladi.

## Ikki qadam

**1. Konteynerni e'lon qilish** — kuzatiladigan ota-onaga:

```css
.card-wrap {
  container-type: inline-size;   /* kengligi kuzatiladi */
}
```

**2. So'rov yozish** — `@media` o'rniga `@container`:

```css
@container (min-width: 400px) {
  .card { display: flex; }   /* konteyner 400px dan keng bo'lsa */
}
```

`@container` eng yaqin konteyner ajdodning o'lchamini tekshiradi.

## Misol: bir xil kartochka, ikki joyda

@demo 330
<div class="layout">
  <aside class="slot narrow">
    <div class="card"><div class="img"></div><div><h4>Tor joyda</h4><p>Rasm tepada, matn pastda.</p></div></div>
  </aside>
  <main class="slot">
    <div class="card"><div class="img"></div><div><h4>Keng joyda</h4><p>Xuddi shu komponent — rasm chapda, matn o'ngda. CSS bir xil!</p></div></div>
  </main>
</div>
--- css
.layout {
  display: grid;
  grid-template-columns: 180px 1fr;
  gap: 12px;
}

.slot {
  container-type: inline-size;
}

.card {
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  padding: 10px;
  background: #f8fafc;
}

.card .img {
  height: 70px;
  border-radius: 8px;
  background: linear-gradient(135deg, #22d3ee, #6366f1);
  margin-bottom: 8px;
}

.card h4 { margin: 0 0 4px; }
.card p  { margin: 0; font-size: 14px; color: #475569; }

/* Konteyner 300px dan keng bo'lsa — gorizontal */
@container (min-width: 300px) {
  .card {
    display: flex;
    gap: 12px;
    align-items: center;
  }

  .card .img {
    flex: 0 0 110px;
    margin: 0;
  }
}
@end

Ikkala kartochka bir xil HTML va CSS dan iborat, lekin turlicha ko'rinadi — chunki konteynerlari turli kenglikda. `.layout` dagi `180px` ni `320px` ga o'zgartiring — chapdagi kartochka ham gorizontal bo'ladi.

::: info Bu sayt ham shuni ishlatadi
Kursdagi jonli misol bloklari (muharrir + natija) `container-type: inline-size` bilan yozilgan: blok keng bo'lsa — muharrir va natija yonma-yon, tor bo'lsa — ustma-ust. Bu ekran kengligiga emas, aynan blok kengligiga bog'liq.
:::

## container-type qiymatlari

| Qiymat | Ma'nosi |
|---|---|
| `inline-size` | faqat kenglik kuzatiladi (deyarli har doim shu) |
| `size` | kenglik ham, balandlik ham (element balandligi mazmundan olinmaydi — ehtiyot bo'ling) |
| `normal` | konteyner emas (standart) |

## Konteynerga nom berish

Ichma-ich konteynerlar bo'lsa, kerakligini nom bilan tanlash mumkin:

```css
.sidebar {
  container-type: inline-size;
  container-name: sidebar;
  /* qisqa yozuv: container: sidebar / inline-size; */
}

@container sidebar (max-width: 250px) {
  .widget { font-size: 14px; }
}
```

## Konteyner birliklari

`vw` ekran kengligining 1% i bo'lgani kabi, konteyner birliklari **konteyner** o'lchamining 1% i:

| Birlik | Ma'nosi |
|---|---|
| `cqi` | konteyner kengligining (inline o'lcham) 1% i |
| `cqb` | konteyner balandligining (block o'lcham) 1% i |
| `cqw`, `cqh` | kenglik / balandlik |
| `cqmin`, `cqmax` | kichigi / kattasi |

```css
.card h3 {
  font-size: clamp(1rem, 5cqi, 2rem);   /* kartochka kengligiga qarab o'sadigan sarlavha */
}
```

@demo 200
<div class="box w1"><h3>Sarlavha</h3></div>
<div class="box w2"><h3>Sarlavha</h3></div>
--- css
.box {
  container-type: inline-size;
  background: #fef3c7;
  border-radius: 10px;
  padding: 0 10px;
  margin-bottom: 8px;
}

.w1 { width: 200px; }
.w2 { width: 90%; }

.box h3 {
  font-size: clamp(14px, 10cqi, 60px);
  margin: 6px 0;
}
@end

## Media yoki container?

- **Sahifa maketi** (ustunlar soni, yon panelni yashirish, menyu turi) — `@media`.
- **Komponent ichki ko'rinishi** (kartochka, vidjet, forma) — `@container`.

@task Kartochkani moslashtirish
1) `.wrap` ni konteyner qiling (`container-type: inline-size`). 2) `@container (min-width: 350px)` ichida `.item` ga `display: flex` bering. Hozirgi kenglikda kartochka gorizontal bo'lishi kerak.
--- html
<div class="wrap">
  <div class="item">
    <div class="pic"></div>
    <p>Mahsulot nomi va qisqacha ta'rif.</p>
  </div>
</div>
--- css
.wrap {
  width: 400px;
}

.item {
  gap: 10px;
  border: 1px solid #ccc;
  padding: 10px;
}

.pic {
  width: 80px;
  height: 60px;
  background: #34d399;
}
--- yechim
.wrap {
  width: 400px;
  container-type: inline-size;
}

.item {
  gap: 10px;
  border: 1px solid #ccc;
  padding: 10px;
}

@container (min-width: 350px) {
  .item {
    display: flex;
  }
}

.pic {
  width: 80px;
  height: 60px;
  background: #34d399;
}
--- tekshir
.wrap | container-type | inline-size
.item | display | flex
@end

@amaliyot Moslashuvchan mahsulot kartochkasi
Bitta kartochka ikki xil joyda: tor yon panelda — vertikal, keng asosiy qismda — gorizontal. Ekran kengligi bir xil, farq faqat **konteyner** kengligida. Aynan shu container query ning kuchi.
--- html
<div class="narrow">
  <div class="card">
    <div class="img">🎧</div>
    <div class="info"><h3 class="title">Simsiz quloqchin</h3><p class="price">590 000 so'm</p></div>
  </div>
</div>
<div class="wide">
  <div class="card">
    <div class="img">🎧</div>
    <div class="info"><h3 class="title">Simsiz quloqchin</h3><p class="price">590 000 so'm</p></div>
  </div>
</div>
--- css
.narrow { width: 240px; margin-bottom: 16px; }
.wide { width: 480px; }

.card {
  gap: 12px;
  padding: 12px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  font-family: sans-serif;
}

.img {
  font-size: 48px;
  text-align: center;
  background: #f1f5f9;
  border-radius: 8px;
}

.title {
  font-size: 18px;
  margin: 8px 0 4px;
}
--- qadam
Ikkala o'rovchini (`.narrow` va `.wide`) konteyner qiling: `container-type: inline-size`.
--- tekshir
.narrow | container-type | inline-size
.wide | container-type | inline-size
--- qadam
`@container (min-width: 400px)` ichida `.card` ga `display: flex` va `align-items: center` bering. Natijada faqat keng konteynerdagi kartochka gorizontal bo'ladi.
--- tekshir
.wide .card | display | flex
.wide .card | align-items | center
.narrow .card | display | block
--- qadam
Shu container query ichida keng kartochkada rasm (`.img`) kengligi `140px`, sarlavha (`.title`) `24px` bo'lsin. Tor kartochkada sarlavha `18px` qoladi.
--- tekshir
.wide .img | width | =140px
.wide .title | font-size | 24px
.narrow .title | font-size | 18px
--- yechim
.narrow { width: 240px; margin-bottom: 16px; }
.wide { width: 480px; }

.narrow,
.wide {
  container-type: inline-size;
}

.card {
  gap: 12px;
  padding: 12px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  font-family: sans-serif;
}

.img {
  font-size: 48px;
  text-align: center;
  background: #f1f5f9;
  border-radius: 8px;
}

.title {
  font-size: 18px;
  margin: 8px 0 4px;
}

@container (min-width: 400px) {
  .card {
    display: flex;
    align-items: center;
  }
  .img {
    width: 140px;
  }
  .title {
    font-size: 24px;
  }
}
@end

@test
? Container query media query dan nimasi bilan farq qiladi?
- farqi yo'q
+ ekran emas, ota konteyner o'lchamiga qarab ishlaydi
- faqat telefonlarda ishlaydi
- faqat balandlikka qaraydi
> Bitta komponent qayerga qo'yilsa, o'sha joyning kengligiga moslashadi.

? `@container` ishlashi uchun ota elementga nima yoziladi?
+ `container-type: inline-size`
- `display: container`
- `position: container`
- `@container: on`
> Konteynersiz `@container` qoidasi hech narsaga mos kelmaydi.

? `container-type: inline-size` da qaysi o'lcham kuzatiladi?
- balandlik
+ kenglik (inline o'q)
- ikkalasi
- shrift o'lchami
> `size` — ikkala o'lcham, lekin u balandlikni ham "qulflaydi".

? Nomlangan konteyner qanday yaratiladi?
- `container-id: sidebar`
+ `container-name: sidebar`
- `name: sidebar`
- `#sidebar { container }`
> Keyin `@container sidebar (min-width: 300px) { ... }`.

? `cqw` birligi nima?
- ekran kengligining 1%
+ konteyner kengligining 1%
- 1 santimetr
- shrift o'lchami
> `vw` ning konteynerga nisbatan varianti.
@end
