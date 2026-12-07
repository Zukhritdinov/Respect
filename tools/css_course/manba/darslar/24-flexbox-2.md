---
title: Flexbox 2: elementlar
module: Maket (layout)
goal: flex-grow, flex-shrink, flex-basis va flex qisqa yozuvi bilan elementlar o'lchamini boshqarish; order, align-self va margin: auto dan foydalanish.
mdn: Web/CSS/CSS_flexible_box_layout/Controlling_ratios_of_flex_items_along_the_main_axis, Web/CSS/flex, Web/CSS/flex-grow, Web/CSS/flex-basis, Web/CSS/align-self, Web/CSS/order
---
Oldingi darsdagi xossalar **konteynerga** yozilardi. Bu darsdagilari esa **flex elementlarning o'ziga** yoziladi va ular bo'sh joyni qanday bo'lishib olishini boshqaradi.

## flex-basis — boshlang'ich o'lcham

Element bo'sh joy taqsimlanishidan **oldingi** asosiy o'q bo'yicha o'lchami. Standart `auto` — `width` (yoki mazmun) bo'yicha.

## flex-grow — o'sish

Konteynerda **ortiqcha joy** qolsa, element uning qancha qismini olishini belgilaydi. Standart `0` — o'smaydi.

@demo 230
<div class="row"><div class="a">grow: 0</div><div class="b">grow: 0</div><div class="c">grow: 0</div></div>
<div class="row"><div class="a">grow: 1</div><div class="b g1">grow: 1</div><div class="c">grow: 0</div></div>
<div class="row"><div class="a g1">grow: 1</div><div class="b g2">grow: 2</div><div class="c g1">grow: 1</div></div>
--- css
.row {
  display: flex;
  gap: 6px;
  background: #f1f5f9;
  padding: 6px;
  margin-bottom: 8px;
}

.row > div {
  padding: 10px;
  color: white;
  font-weight: bold;
  font-size: 14px;
}

.a { background: #e11d48; }
.b { background: #2563eb; }
.c { background: #16a34a; }

.row:nth-child(2) .a { flex-grow: 1; }
.g1 { flex-grow: 1; }
.g2 { flex-grow: 2; }
@end

`grow: 2` lik element ortiqcha joydan `grow: 1` likdan **ikki baravar ko'p** oladi (o'zi ikki baravar katta emas — faqat qo'shimcha joydan oladigan ulushi!).

## flex-shrink — siqilish

Joy **yetmasa**, element qanchalik siqilishini belgilaydi. Standart `1` — hamma teng siqiladi. `0` — umuman siqilmaydi (masalan, ikonka yoki avatar buzilmasligi uchun).

## flex — qisqa yozuv

Amalda uchta xossani alohida emas, `flex` bilan yoziladi: `flex: grow shrink basis`.

| Yozuv | Ma'nosi | Qachon |
|---|---|---|
| `flex: 1` | `1 1 0%` — barcha bo'sh joyni teng bo'lishadi | teng ustunlar |
| `flex: auto` | `1 1 auto` — mazmuniga qarab, keyin o'sadi | |
| `flex: none` | `0 0 auto` — qotgan o'lcham | ikonka, tugma |
| `flex: 0 0 200px` | aniq 200px, o'smaydi, siqilmaydi | yon panel |
| `flex: 1 1 250px` | 250px dan boshlab, o'sadi va siqiladi | moslashuvchan kartochka |

@demo 190
<div class="layout">
  <aside class="side">Yon panel<br>flex: 0 0 140px</aside>
  <main class="main">Asosiy qism<br>flex: 1 — qolgan hamma joy</main>
</div>
--- css
.layout {
  display: flex;
  gap: 10px;
  min-height: 150px;
}

.side {
  flex: 0 0 140px;
  background: #334155;
  color: white;
  padding: 12px;
}

.main {
  flex: 1;
  background: #e2e8f0;
  padding: 12px;
}
@end

### Moslashuvchan kartochkalar

`flex-wrap: wrap` + `flex: 1 1 180px` — kartochkalar kamida 180px, joy bo'lsa kengayadi, sig'masa keyingi qatorga o'tadi. Media query siz!

@demo 260
<div class="cards">
  <div class="card">Kartochka 1</div>
  <div class="card">Kartochka 2</div>
  <div class="card">Kartochka 3</div>
  <div class="card">Kartochka 4</div>
  <div class="card">Kartochka 5</div>
</div>
--- css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.card {
  flex: 1 1 180px;
  min-height: 90px;
  padding: 14px;
  border-radius: 10px;
  background: linear-gradient(135deg, #a78bfa, #6366f1);
  color: white;
  font-weight: bold;
}
@end

Natija oynasi kengligini o'zgartiring.

## align-self — bitta elementni tekislash

Konteynerning `align-items` qiymatini **bitta element uchun** bekor qiladi:

@demo 170
<div class="box">
  <div class="it">stretch</div>
  <div class="it start">flex-start</div>
  <div class="it center">center</div>
  <div class="it end">flex-end</div>
</div>
--- css
.box {
  display: flex;
  gap: 8px;
  height: 140px;
  background: #ecfeff;
  padding: 8px;
}

.it { background: #0891b2; color: white; padding: 8px; }
.start  { align-self: flex-start; }
.center { align-self: center; }
.end    { align-self: flex-end; }
@end

## order — tartib

Elementlar ko'rinish tartibini HTML ni o'zgartirmasdan almashtiradi. Standart `0`; kichik son oldinroq.

::: warn order va qulaylik
`order` faqat **ko'rinishni** o'zgartiradi. Klaviatura (Tab) va ekran o'quvchi dasturlar hamon HTML tartibida yuradi. Muhim tartib o'zgarishlarini HTML ning o'zida qiling.
:::

## margin: auto — kuchli hiyla

Flex elementdagi `auto` margin **barcha bo'sh joyni** yutib yuboradi. Bitta elementni qolganlaridan ajratib, chetga surish uchun ajoyib:

@demo 110
<nav class="bar">
  <a href="#">Bosh</a>
  <a href="#">Kurslar</a>
  <a href="#">Blog</a>
  <a href="#" class="login">Kirish</a>
</nav>
--- css
.bar {
  display: flex;
  gap: 14px;
  background: #1e293b;
  padding: 12px 16px;
  border-radius: 10px;
}

.bar a { color: #e2e8f0; text-decoration: none; }

.login {
  margin-left: auto;    /* chapdagi barcha bo'sh joyni egallaydi */
  background: #6366f1;
  padding: 2px 12px;
  border-radius: 6px;
}
@end

@task Teng ustunlar
`.col` elementlari konteynerdagi joyni **teng** bo'lishib olsin (`flex: 1`).
--- html
<div class="cols">
  <div class="col">Bir</div>
  <div class="col">Ikki</div>
  <div class="col">Uch</div>
</div>
--- css
.cols {
  display: flex;
  gap: 8px;
}

.col {
  background: #fde68a;
  padding: 12px;
}
--- yechim
.cols {
  display: flex;
  gap: 8px;
}

.col {
  background: #fde68a;
  padding: 12px;
  flex: 1;
}
--- tekshir
.col | flex-grow | 1
.col | flex-basis | 0%
@end

@task Siqilmaydigan avatar
Xabar qatorida `.avatar` hech qachon siqilmasin va doim `48px` bo'lsin (`flex: 0 0 48px`), `.text` esa qolgan joyni egallasin (`flex: 1`).
--- html
<div class="msg">
  <div class="avatar"></div>
  <div class="text">Bu juda uzun xabar matni. U qancha uzun bo'lmasin, avatar siqilmasligi va doira shaklida qolishi kerak. Matn esa qolgan joyni egallaydi.</div>
</div>
--- css
.msg {
  display: flex;
  gap: 10px;
  max-width: 360px;
  align-items: flex-start;
}

.avatar {
  height: 48px;
  border-radius: 50%;
  background: #f97316;
}
--- yechim
.msg {
  display: flex;
  gap: 10px;
  max-width: 360px;
  align-items: flex-start;
}

.avatar {
  height: 48px;
  border-radius: 50%;
  background: #f97316;
  flex: 0 0 48px;
}

.text {
  flex: 1;
}
--- tekshir
.avatar | flex-shrink | 0
.avatar | flex-basis | 48px
.text | flex-grow | 1
@end

@task Tugmani o'ngga surish
`.footer` ichida `.next` tugmasini `margin-left: auto` yordamida o'ng chetga suring.
--- html
<div class="footer">
  <button>Orqaga</button>
  <button>Saqlash</button>
  <button class="next">Keyingi →</button>
</div>
--- css
.footer {
  display: flex;
  gap: 8px;
  padding: 10px;
  background: #f1f5f9;
}
--- yechim
.footer {
  display: flex;
  gap: 8px;
  padding: 10px;
  background: #f1f5f9;
}

.next {
  margin-left: auto;
}
--- tekshir
.next | margin-left | !0px
@end

@amaliyot Messenjer maketi
To'liq chat ilovasining maketi: chapda doimiy kenglikdagi kontaktlar ro'yxati, o'ngda xabarlar maydoni (qolgan joyni egallaydi), xabar yozish qatori esa doim pastda.
--- html
<div class="app">
  <aside class="sidebar">
    <p>👤 Dilshod</p>
    <p>👤 Madina</p>
    <p>👤 Sardor</p>
  </aside>
  <section class="main">
    <header class="head">Dilshod</header>
    <div class="messages">
      <p>Salom!</p>
      <p>Bugun darsga borasanmi?</p>
      <p>Ha, soat 9 da.</p>
      <p>Men ham boraman.</p>
      <p>Kutubxona oldida uchrashamiz.</p>
      <p>Kelishdik 👍</p>
    </div>
    <form class="input">
      <input placeholder="Xabar yozing...">
      <button type="button">➤</button>
    </form>
  </section>
</div>
--- css
.app {
  border: 1px solid #e5e7eb;
  font-family: sans-serif;
  font-size: 14px;
}

.sidebar {
  background: #1e293b;
  color: white;
  padding: 8px;
}

.head {
  padding: 10px;
  font-weight: bold;
  border-bottom: 1px solid #e5e7eb;
}

.messages {
  padding: 0 10px;
  background: #f8fafc;
}

.input {
  padding: 8px;
  border-top: 1px solid #e5e7eb;
}
--- qadam
`.app` flex konteyner bo'lsin, balandligi `320px`. Kontaktlar (`.sidebar`) kengligi `130px` va siqilmasin (`flex-shrink: 0`).
--- tekshir
.app | display | flex
.app | height | 320px
.sidebar | width | 130px
.sidebar | flex-shrink | 0
--- qadam
Asosiy qism (`.main`) qolgan barcha joyni egallasin (`flex: 1`) va ichidagilarni ustun qilib joylashtirsin (`display: flex; flex-direction: column`).
--- tekshir
.main | flex-grow | 1
.main | display | flex
.main | flex-direction | column
--- qadam
Xabarlar maydoni (`.messages`) bo'sh vertikal joyni to'ldirsin (`flex: 1`) va sig'maganini aylantirsin (`overflow-y: auto`) — shunda yozish qatori doim pastda qoladi. Yozish qatori (`.input`) ham flex bo'lsin, maydon (`.input input`) esa kengayib, qolgan joyni olsin (`flex: 1`).
--- tekshir
.messages | flex-grow | 1
.messages | overflow-y | auto
.input | display | flex
.input input | flex-grow | 1
--- yechim
.app {
  display: flex;
  height: 320px;
  border: 1px solid #e5e7eb;
  font-family: sans-serif;
  font-size: 14px;
}

.sidebar {
  width: 130px;
  flex-shrink: 0;
  background: #1e293b;
  color: white;
  padding: 8px;
}

.main {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.head {
  padding: 10px;
  font-weight: bold;
  border-bottom: 1px solid #e5e7eb;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 0 10px;
  background: #f8fafc;
}

.input {
  display: flex;
  gap: 8px;
  padding: 8px;
  border-top: 1px solid #e5e7eb;
}

.input input {
  flex: 1;
}
@end

@test
? `flex: 1` qisqartmasi odatda nimani anglatadi?
+ element bo'sh joyni boshqa `flex: 1` elementlar bilan teng bo'lishib egallaydi
- element kengligi 1px
- element faqat bitta qatorda turadi
- element birinchi bo'lib chiqadi
> `flex: 1` ≈ `flex-grow: 1; flex-shrink: 1; flex-basis: 0`.

? `flex-shrink: 0` nima qiladi?
- elementni yashiradi
+ joy yetmaganda element siqilmaydi
- elementni kattalashtiradi
- elementni oxiriga o'tkazadi
> Yon panel yoki ikonka o'lchami o'zgarmasligi kerak bo'lganda ishlatiladi.

? `flex-wrap: wrap` nima qiladi?
- elementlarni teskari tartibga qo'yadi
+ sig'magan elementlarni keyingi qatorga o'tkazadi
- elementlarni siqib bitta qatorga joylaydi
- matnni o'raydi
> Standart `nowrap` — hammasi bir qatorda siqiladi.

? Bitta flex elementni ko'ndalang o'qda boshqacha tekislash uchun?
- `justify-self`
+ `align-self`
- `align-content`
- `place-self: main`
> `align-self` konteynerdagi `align-items` ni shu element uchun bekor qiladi.

? `order: -1` berilgan element qayerda chiqadi?
- oxirida
+ boshqalardan oldin (boshida)
- yashirinadi
- o'rtada
> Standart `order: 0`; kichik qiymat oldinroq. HTML tartibi o'zgarmaydi.
@end
