---
title: Chegaralar, burchaklar va soyalar
module: Quti modeli
goal: border, border-radius, outline, box-shadow va filter xossalari bilan elementlarni bezash.
mdn: Web/CSS/border, Web/CSS/border-radius, Web/CSS/outline, Web/CSS/box-shadow, Web/CSS/filter
---
## border — chegara

Chegara uch qismdan iborat: **qalinlik**, **uslub** va **rang**.

```css
border: 2px solid #334155;     /* qisqa yozuv: qalinlik uslub rang */
border-bottom: 3px dashed red; /* faqat pastki tomon */
border-color: teal;            /* faqat rang, to'rt tomonga */
```

Uslublar: `solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `inset`, `outset`, `none`.

::: error Uslubsiz chegara ko'rinmaydi
`border-style` ning boshlang'ich qiymati — `none`. Shuning uchun `border-width: 3px; border-color: red;` yozsangiz, **hech narsa ko'rinmaydi**. Uslub (`solid` va h.k.) albatta kerak. Qisqa yozuvda ham: `border: 2px red` — ishlamaydi.
:::

@demo 170
<div class="b solid">solid</div>
<div class="b dashed">dashed</div>
<div class="b dotted">dotted</div>
<div class="b double">double</div>
<div class="b side">faqat chap</div>
--- css
.b {
  display: inline-block;
  padding: 14px;
  margin: 4px;
  width: 110px;
  text-align: center;
}

.solid  { border: 3px solid teal; }
.dashed { border: 3px dashed crimson; }
.dotted { border: 3px dotted purple; }
.double { border: 6px double navy; }
.side   { border-left: 6px solid orange; background: #fff7ed; }
@end

## border-radius — yumaloq burchaklar

```css
border-radius: 8px;          /* to'rt burchak */
border-radius: 50%;          /* kvadratdan doira */
border-radius: 99px;         /* "tabletka" shakli */
border-radius: 20px 0;       /* chap-yuqori va o'ng-past 20px */
border-top-left-radius: 30px;
```

@demo 170
<div class="s r1">8px</div>
<div class="s r2">50%</div>
<div class="s r3">99px</div>
<div class="s r4">20px 0</div>
<div class="s r5">tomchi</div>
--- css
.s {
  display: inline-grid;
  place-items: center;
  width: 100px;
  height: 100px;
  margin: 4px;
  background: #6366f1;
  color: white;
  font-weight: bold;
}

.r1 { border-radius: 8px; }
.r2 { border-radius: 50%; }
.r3 { border-radius: 99px; width: 140px; height: 50px; }
.r4 { border-radius: 20px 0; }
.r5 { border-radius: 50% 50% 50% 0; }
@end

## outline — kontur

`outline` chegaraga o'xshaydi, lekin:

- **joy egallamaydi** — atrofdagi elementlarni surmaydi;
- `border` dan **tashqarida** chiziladi; `outline-offset` bilan masofa beriladi;
- asosan **fokus** holatini ko'rsatish uchun ishlatiladi.

::: warn outline: none ni o'ylamasdan yozmang
Brauzer fokuslangan elementga kontur chizadi — klaviatura bilan ishlaydigan foydalanuvchilar qayerda turganini shu orqali biladi. Agar uni o'chirsangiz, o'rniga boshqa aniq fokus uslubi bering: `:focus-visible { outline: 3px solid royalblue; outline-offset: 2px; }`.
:::

## box-shadow — soya

```css
box-shadow: X Y xiralik yoyilish rang;
box-shadow: 0 4px 12px rgb(0 0 0 / 0.15);
box-shadow: inset 0 2px 4px rgb(0 0 0 / .2);   /* ichki soya */
box-shadow: 0 1px 2px #0002, 0 8px 24px #0003; /* bir nechta soya */
```

| Qiymat | Ma'nosi |
|---|---|
| X | gorizontal siljish (manfiy — chapga) |
| Y | vertikal siljish (musbat — pastga) |
| xiralik (blur) | qanchalik yoyilib xiralashadi |
| yoyilish (spread) | soya o'lchamini kattalashtiradi/kichraytiradi |
| `inset` | soya ichkariga tushadi |

@demo 200
<div class="c c1">yengil</div>
<div class="c c2">o'rtacha</div>
<div class="c c3">qatlamli</div>
<div class="c c4">inset</div>
<div class="c c5">rangli</div>
--- css
body { background: #f1f5f9; }

.c {
  display: inline-grid;
  place-items: center;
  width: 110px;
  height: 90px;
  margin: 12px 8px;
  background: white;
  border-radius: 12px;
  font-weight: 600;
}

.c1 { box-shadow: 0 1px 3px rgb(0 0 0 / .15); }
.c2 { box-shadow: 0 6px 16px rgb(0 0 0 / .18); }
.c3 { box-shadow: 0 1px 2px rgb(0 0 0 / .1), 0 12px 28px rgb(0 0 0 / .18); }
.c4 { box-shadow: inset 0 3px 8px rgb(0 0 0 / .25); }
.c5 { box-shadow: 0 8px 20px rgb(99 102 241 / .5); }
@end

::: tip Yaxshi soya sirlari
Haqiqiy soyalar **pastga** tushadi (Y musbat), **xira** va **och** bo'ladi. Qop-qora `0 0 10px black` dan ko'ra `0 4px 12px rgb(0 0 0 / .12)` ancha tabiiy ko'rinadi.
:::

## filter — rasm effektlari

`filter` butun elementga (rasm, matn, hammasiga) grafik effekt beradi:

@demo 170
<img class="f" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100'%3E%3Crect width='100' height='100' fill='%230ea5e9'/%3E%3Ccircle cx='50' cy='50' r='30' fill='%23f97316'/%3E%3C/svg%3E" alt="">
<img class="f gray" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100'%3E%3Crect width='100' height='100' fill='%230ea5e9'/%3E%3Ccircle cx='50' cy='50' r='30' fill='%23f97316'/%3E%3C/svg%3E" alt="">
<img class="f blur" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100'%3E%3Crect width='100' height='100' fill='%230ea5e9'/%3E%3Ccircle cx='50' cy='50' r='30' fill='%23f97316'/%3E%3C/svg%3E" alt="">
<img class="f hue" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100'%3E%3Crect width='100' height='100' fill='%230ea5e9'/%3E%3Ccircle cx='50' cy='50' r='30' fill='%23f97316'/%3E%3C/svg%3E" alt="">
--- css
.f { margin: 6px; border-radius: 10px; }
.gray { filter: grayscale(1); }
.blur { filter: blur(3px); }
.hue  { filter: hue-rotate(120deg) brightness(1.2); }
@end

Boshqa filtrlar: `contrast()`, `saturate()`, `sepia()`, `invert()`, `drop-shadow()` (shakl bo'yicha soya — shaffof PNG uchun). `backdrop-filter: blur(10px)` esa element **ortidagi** narsani xiralashtiradi ("shisha" effekti).

@task Kartochka bezagi
`.card` ga: `1px solid #e2e8f0` chegara, `12px` yumaloq burchak va `0 4px 12px rgb(0 0 0 / 0.1)` soya bering.
--- html
<div class="card">Chiroyli kartochka</div>
--- css
.card {
  background: white;
  padding: 20px;
  width: 220px;
}
--- yechim
.card {
  background: white;
  padding: 20px;
  width: 220px;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgb(0 0 0 / 0.1);
}
--- tekshir
.card | border-top-style | solid
.card | border-top-color | #e2e8f0
.card | border-top-left-radius | 12px
.card | box-shadow | 0 4px 12px rgb(0 0 0 / 0.1)
@end

@task Doira avatar
`.avatar` ni doira qiling (`border-radius: 50%`) va atrofiga `4px solid white` chegara, `0 0 0 3px teal` soya bering (soya bilan ikkinchi "halqa" hosil bo'ladi).
--- html
<div class="avatar">AB</div>
--- css
body { background: #f1f5f9; }

.avatar {
  width: 90px;
  height: 90px;
  background: #6366f1;
  color: white;
  display: grid;
  place-items: center;
  font-size: 28px;
  font-weight: bold;
  margin: 12px;
}
--- yechim
body { background: #f1f5f9; }

.avatar {
  width: 90px;
  height: 90px;
  background: #6366f1;
  color: white;
  display: grid;
  place-items: center;
  font-size: 28px;
  font-weight: bold;
  margin: 12px;
  border-radius: 50%;
  border: 4px solid white;
  box-shadow: 0 0 0 3px teal;
}
--- tekshir
.avatar | border-top-left-radius | 50%
.avatar | border-top-color | white
.avatar | box-shadow | 0 0 0 3px teal
@end

@amaliyot Bosiladigan 3D tugma
O'yinlardagidek "bosiladigan" tugma yasaymiz: pastki soya qalinlik illyuziyasini beradi, bosilganda esa tugma pastga "botadi". Yoniga zamonaviy pill (kapsula) tugma va soyali kartochka qo'shamiz.
--- html
<div class="card">
  <h3>Tayyormisiz?</h3>
  <p>O'yinni boshlash uchun tugmani bosing.</p>
  <button class="btn3d">BOSHLASH</button>
  <button class="pill">Keyinroq</button>
</div>
--- css
.card {
  padding: 24px;
  background: white;
  font-family: sans-serif;
}

.btn3d {
  padding: 12px 28px;
  font-weight: bold;
  cursor: pointer;
}

.pill {
  padding: 10px 24px;
  margin-left: 10px;
  color: #f43f5e;
  cursor: pointer;
}
--- qadam
3D tugma: `.btn3d` foni `#f43f5e`, matni `white`, chegarasi yo'q (`border: none`), `border-radius: 10px` va qalinlik soyasi `box-shadow: 0 6px 0 #9f1239`.
--- tekshir
.btn3d | background-color | #f43f5e
.btn3d | border-top-style | none
.btn3d | border-top-left-radius | 10px
.btn3d | box-shadow | 0 6px 0 #9f1239
--- qadam
Pill tugma: `.pill` — `border: 2px solid #f43f5e`, foni shaffof (`background: transparent`), burchaklari to'liq yumaloq (`border-radius: 999px`).
--- tekshir
.pill | border-top-style | solid
.pill | border-top-color | #f43f5e
.pill | background-color | =rgba(0, 0, 0, 0)
.pill | border-top-left-radius | 999px
--- qadam
Kartochkaga yumshoq soya: `box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15)` va `border-radius: 16px`.
--- tekshir
.card | box-shadow | 0 10px 30px rgba(0, 0, 0, 0.15)
.card | border-top-left-radius | 16px
--- qadam
Bonus (o'zingiz tekshirasiz): `.btn3d:active` holatida tugma `transform: translateY(4px)` bilan pastga tushsin va soyasi `0 2px 0 #9f1239` ga kamaysin. Tugmani bosib ko'ring — u haqiqatan "botadi"!
--- yechim
.card {
  padding: 24px;
  background: white;
  font-family: sans-serif;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.btn3d {
  padding: 12px 28px;
  font-weight: bold;
  cursor: pointer;
  color: white;
  background: #f43f5e;
  border: none;
  border-radius: 10px;
  box-shadow: 0 6px 0 #9f1239;
}

.btn3d:active {
  transform: translateY(4px);
  box-shadow: 0 2px 0 #9f1239;
}

.pill {
  padding: 10px 24px;
  margin-left: 10px;
  color: #f43f5e;
  cursor: pointer;
  background: transparent;
  border: 2px solid #f43f5e;
  border-radius: 999px;
}
@end

@test
? `border: 2px solid red` qisqartmasida qaysi qism majburiy, aks holda chegara ko'rinmaydi?
- `2px`
+ `solid` (chegara uslubi)
- `red`
- hammasi ixtiyoriy
> Uslub (`border-style`) standartda `none` — uni yozmasangiz chegara chizilmaydi.

? `border-radius: 50%` kvadrat elementni qanday shaklga keltiradi?
- yumaloq burchakli kvadrat
+ doira
- uchburchak
- o'zgarmaydi
> Kvadratda 50% radius — to'liq doira; to'rtburchakda — ellips.

? `box-shadow: 0 4px 8px gray` dagi `8px` nima?
- gorizontal siljish
- vertikal siljish
+ xiralashish (blur) radiusi
- soya kengligi
> Tartib: X siljish, Y siljish, blur, (spread), rang.

? Ichki soya (element ichiga tushadigan) uchun qaysi kalit so'z kerak?
- `outset`
+ `inset`
- `inner`
- `inside`
> `box-shadow: inset 0 2px 4px gray;`

? `outline` ning `border` dan asosiy farqi?
- `outline` faqat yumaloq bo'ladi
+ `outline` joy egallamaydi va maketni surmaydi
- `outline` faqat matnga qo'llanadi
- farqi yo'q
> Shuning uchun fokus ramkasi uchun `outline` ishlatiladi.
@end
