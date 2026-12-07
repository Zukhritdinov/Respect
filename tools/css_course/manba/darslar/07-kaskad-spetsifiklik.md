---
title: Kaskad va spetsifiklik
module: Kaskad va meros
goal: Bir elementga bir nechta qoida to'qnashganda qaysi biri g'olib bo'lishini aniqlash: manba, tartib, spetsifiklik va !important.
mdn: Learn_web_development/Core/Styling_basics/Handling_conflicts, Web/CSS/Cascade, Web/CSS/Specificity, Web/CSS/important
---
CSS nomidagi **C** — *Cascading* (kaskad, sharshara). Bitta elementga bir nechta qoida bir xil xossani berishi juda ko'p uchraydi. Masalan:

```css
p { color: gray; }
.intro { color: navy; }
```

`<p class="intro">` qaysi rangda bo'ladi? Bu savolga **kaskad algoritmi** javob beradi. U to'qnashuvni quyidagi tartibda hal qiladi — birinchi bosqichda g'olib aniqlansa, keyingilariga qaralmaydi:

1. **Kelib chiqishi va muhimligi** — brauzer uslubi, sizning uslubingiz, `!important`.
2. **Kaskad qatlamlari** (`@layer`, 32-dars).
3. **Spetsifiklik** — selektor qanchalik "aniq".
4. **Tartib** — teng bo'lsa, **keyin yozilgani** g'olib.

## Tartib: keyingisi yutadi

Spetsifikligi bir xil ikki qoidada pastdagisi ustun:

@demo 100
<p>Men qanday rangdaman?</p>
--- css
p { color: crimson; }
p { color: seagreen; }
@end

Ikkala qoida teng — `seagreen` keyin yozilgani uchun g'olib. Ular o'rnini almashtirib ko'ring.

## Spetsifiklik

Selektor qanchalik **aniq** bo'lsa, shunchalik kuchli. Spetsifiklik uch ustunli son sifatida hisoblanadi: **(id, klass, teg)**.

| Ustun | Nimalar sanaladi |
|---|---|
| **A — id** | `#nav` |
| **B — klass** | `.btn`, atributlar `[type="text"]`, psevdo-klasslar `:hover` |
| **C — teg** | `p`, `div`, psevdo-elementlar `::before` |

`*` va kombinatorlar (`>`, `+`, bo'sh joy) hech narsa qo'shmaydi. `:where()` — nol. `:is()`, `:not()`, `:has()` — ichidagi eng kuchli selektorniki.

| Selektor | (A, B, C) |
|---|---|
| `p` | (0, 0, 1) |
| `ul li a` | (0, 0, 3) |
| `.intro` | (0, 1, 0) |
| `p.intro` | (0, 1, 1) |
| `.nav a:hover` | (0, 2, 1) |
| `#main` | (1, 0, 0) |
| `#main .card p` | (1, 1, 1) |

Taqqoslash **chapdan o'ngga**: avval A lar, teng bo'lsa B lar, keyin C lar. Bitta id (1,0,0) **istalgancha** klassdan (0,15,0) kuchliroq — ustunlar o'nlik son kabi "o'tib ketmaydi".

@demo 130
<p class="intro" id="first">Qaysi rang g'olib?</p>
--- css
#first {
  color: purple;
}

.intro {
  color: navy;
}

p {
  color: gray;
}
@end

`#first` qoidasi eng yuqorida bo'lsa ham g'olib — chunki spetsifiklik tartibdan **oldin** tekshiriladi. Uni o'chirib ko'ring: endi `.intro` yutadi.

## Inline uslub

`style="..."` atributidagi deklaratsiyalar istalgan selektordan kuchliroq (ularni (1,0,0,0) deb tasavvur qilish mumkin). Shuning uchun inline uslubni CSS fayldan bekor qilish qiyin — undan qochish sabablaridan biri.

## !important

Deklaratsiya oxiriga `!important` qo'yilsa, u oddiy deklaratsiyalarning hammasidan (inline dan ham) ustun bo'ladi:

```css
.btn { color: white !important; }
```

::: warn !important — oxirgi chora
`!important` kaskadning tabiiy ishlashini buzadi. Uni bekor qilish uchun yana `!important` va kuchliroq selektor kerak bo'ladi — bu "qurollanish poygasi" ga olib keladi. Faqat tashqi kutubxona uslubini majburan o'zgartirish yoki yordamchi klasslar (`.hidden { display: none !important; }`) kabi kam holatlarda ishlating.
:::

## Kelib chiqish tartibi

Pastdagi qatorlar kuchliroq:

1. Brauzer (user agent) uslublari
2. Foydalanuvchi uslublari (brauzer sozlamalari)
3. **Sizning** (muallif) uslublaringiz
4. Animatsiyalar
5. Muallifning `!important` lari
6. Foydalanuvchining `!important` lari
7. Brauzerning `!important` lari
8. Transition lar

Shuning uchun sizning har qanday `h1 { font-size: 20px }` qoidangiz brauzerning standart `h1` o'lchamini bosib ketadi — hatto spetsifiklik teng bo'lsa ham.

## Amaliy maslahatlar

- Ko'p hollarda **bitta klassli** selektorlar yetarli — spetsifiklik past va teng bo'ladi, tartibni boshqarish oson.
- Uslub ishlamasa, DevTools → Styles da ustidan chizilgan qoidani toping: yonida qaysi qoida uni bosib ketgani ko'rinadi.
- Spetsifiklikni oshirish uchun id qo'shishdan ko'ra, selektorni qayta ko'rib chiqing.

::: check Spetsifiklikni hisoblang
`.menu > li a` , `#header .logo`, `a:hover`, `div::before`, `:where(.x) p`. Javob: (0,1,2), (1,1,0), (0,1,1), (0,0,2), (0,0,1).
:::

@task Kim g'olib?
Matn `green` bo'lishi kerak, lekin hozir `red`. **Mavjud qoidalarni o'chirmasdan va `!important` ishlatmasdan**, oxiriga kuchliroq selektorli yangi qoida qo'shing. Maslahat: `.text` yoki `.box .text` id dan kuchsiz — selektorda id **va** yana nimadir bo'lishi kerak.
--- html
<div class="box">
  <p class="text" id="msg">Men yashil bo'lishim kerak</p>
</div>
--- css
#msg {
  color: red;
}

.box .text {
  color: blue;
}
--- yechim
#msg {
  color: red;
}

.box .text {
  color: blue;
}

.box #msg {
  color: green;
}
--- tekshir
#msg | color | green
@end

@task Tartibni tuzating
Tugma `hover` bo'lganda `orange` bo'lishi kerak, lekin ishlamayapti: qoidalar noto'g'ri tartibda yozilgan. Qoidalar **o'rnini almashtiring** (ichini o'zgartirmang), shunda oddiy holatda tugma `steelblue` bo'lib qolsin. Bu mashqda natijani sichqonchani tugma ustiga olib borib tekshiring.
--- html
<button class="btn">Bosing</button>
--- css
.btn:hover {
  background-color: orange;
}

button.btn {
  background-color: steelblue;
  color: white;
  border: none;
  padding: 10px 16px;
}
--- yechim
button.btn {
  background-color: steelblue;
  color: white;
  border: none;
  padding: 10px 16px;
}

button.btn:hover {
  background-color: orange;
}
@end

@amaliyot CSS detektivi
Siz — CSS detektivisiz. Boshlang'ich kodda bir-biri bilan "urushayotgan" qoidalar bor. Har qadamda avval **taxmin qiling**: hozir qaysi qoida g'olib va nega? Keyin vazifani bajaring. Mavjud qoidalarni o'chirmang — g'alabani to'g'ri usul bilan qo'lga kiriting.
--- html
<div class="page">
  <p id="hero" class="text big">Sirli matn qaysi rangda?</p>
  <button class="btn primary">Asosiy tugma</button>
  <p class="note" style="color: orange">Inline uslubli eslatma</p>
</div>
--- css
/* 1-ish: matn rangi */
p { color: black; }
.text { color: blue; }
p.text.big { color: red; }
#hero { color: green; }

/* 2-ish: tugma */
.page button.btn { background: gray; color: white; }
.primary { background: #2563eb; }

/* 3-ish: eslatma */
.page .note { color: teal; }
--- qadam
**1-ish.** Matn hozir yashil — chunki `#hero` (1,0,0) hammadan kuchli. Uni `purple` qiling: buning uchun `#hero` dan ham kuchliroq selektor yozing, masalan `p#hero` yoki `#hero.text`. Mavjud qoidalarni o'zgartirmang!
--- tekshir
#hero | color | purple
--- qadam
**2-ish.** `.primary` qoidasi tugmani ko'k qila olmayapti: `.page button.btn` (0,2,1) uning (0,1,0) dan kuchli. Spetsifikligi undan yuqori selektor bilan tugma fonini `#2563eb` qiling (masalan, `.page button.btn.primary`).
--- tekshir
.primary | background-color | #2563eb
--- qadam
**3-ish.** Eslatmaning `style="..."` atributidagi inline uslub har qanday selektordan kuchli. HTML ga tegmasdan uni `teal` rangga keltiring — buning bitta yo'li bor: `!important`.
--- tekshir
.note | color | teal
--- yechim
/* 1-ish: matn rangi */
p { color: black; }
.text { color: blue; }
p.text.big { color: red; }
#hero { color: green; }
p#hero { color: purple; }

/* 2-ish: tugma */
.page button.btn { background: gray; color: white; }
.primary { background: #2563eb; }
.page button.btn.primary { background: #2563eb; }

/* 3-ish: eslatma */
.page .note { color: teal !important; }
@end

@test
? Qaysi selektorning spetsifikligi eng yuqori?
- `div p span`
- `.menu .item`
+ `#nav a`
- `ul li a:hover`
> `#nav a` = (1,0,1). Bitta ID istalgancha klass va tegdan kuchli.

? Ikki qoidaning spetsifikligi bir xil bo'lsa, qaysi biri g'olib?
- birinchi yozilgani
+ keyin yozilgani
- qisqaroq yozilgani
- brauzer tasodifiy tanlaydi
> Teng kuchda manba tartibi hal qiladi: pastroqdagi qoida g'olib.

? `.btn.primary` selektorining spetsifikligi qancha?
- (0,1,0)
+ (0,2,0)
- (1,1,0)
- (0,1,1)
> Ikki klass — o'rtadagi ustunga 2.

? `style="color: red"` inline uslubini CSS fayldan qanday yengish mumkin?
- `#id` selektori bilan
- uchta klass bilan
+ `!important` bilan
- hech qanday yo'l bilan yengib bo'lmaydi
> Inline uslub har qanday selektordan kuchli; uni faqat `!important` yengadi.

? Kaskadda tartib qanday? (kuchlidan kuchsizga)
+ `!important` → inline uslub → spetsifiklik → manba tartibi
- manba tartibi → spetsifiklik → inline → `!important`
- spetsifiklik → `!important` → inline → manba tartibi
- inline → `!important` → manba tartibi → spetsifiklik
> Avval muhimlik, keyin kim yozgani (inline), keyin selektor kuchi, oxirida tartib.
@end
