---
title: Meros (inheritance)
module: Kaskad va meros
goal: Qaysi xossalar ota-onadan farzandga o'tishini bilish va inherit, initial, unset, revert kalit so'zlari bilan merosni boshqarish.
mdn: Web/CSS/Inheritance, Web/CSS/inherit, Web/CSS/initial, Web/CSS/unset, Web/CSS/revert, Web/CSS/all
---
`body { color: navy; }` yozsangiz, sahifadagi barcha paragraflar, ro'yxatlar, sarlavhalar ham ko'k bo'ladi — garchi ularga alohida qoida yozmagan bo'lsangiz ham. Bu **meros**: ba'zi xossalar qiymati ota-onadan farzandga avtomatik o'tadi.

## Qaysi xossalar meros olinadi?

Umumiy qoida: **matnga** oid xossalar meros olinadi, **qutiga** (o'lcham, chegara, joylashuv) oid xossalar — yo'q.

| Meros olinadi ✅ | Meros olinmaydi ❌ |
|---|---|
| `color` | `background` |
| `font-family`, `font-size`, `font-weight` | `border` |
| `line-height`, `letter-spacing` | `margin`, `padding` |
| `text-align`, `text-transform` | `width`, `height` |
| `list-style` | `display`, `position` |
| `visibility`, `cursor` | `box-shadow`, `opacity` |

Mantiqan o'ylab ko'ring: agar `border` meros olinsa, chegarali `div` ichidagi har bir so'z ham chegara bilan o'ralib qolardi!

@demo 170
<div class="parent">
  Ota-ona matni
  <p>Farzand paragraf — rang va shriftni meros oldi, chegarani emas.</p>
</div>
--- css
.parent {
  color: darkgreen;
  font-family: Georgia, serif;
  border: 3px solid orange;
  padding: 10px;
}
@end

Har bir xossa meros olinishi MDN sahifasidagi "Formal definition" jadvalida yozilgan: *Inherited: yes / no*.

::: info Meros va kaskad
Merosdan kelgan qiymat — eng **kuchsiz** qiymat. Elementning o'ziga yozilgan istalgan qoida (hatto `*` selektori bilan ham) merosdan ustun. Masalan, `body { color: navy }` bo'lsa ham, havolalar ko'k bo'lib qoladi — chunki brauzerning `a` uchun o'z qoidasi bor.
:::

## Merosni boshqarish: maxsus qiymatlar

Har qanday xossaga quyidagi universal qiymatlardan birini berish mumkin:

| Qiymat | Ma'nosi |
|---|---|
| `inherit` | ota-onaning qiymatini ol (meros olinmaydigan xossada ham) |
| `initial` | CSS spetsifikatsiyasidagi boshlang'ich qiymat |
| `unset` | meros olinadigan xossa uchun `inherit`, aks holda `initial` |
| `revert` | brauzerning standart uslubiga qaytar |

@demo 200
<div class="box">
  <a href="#">1. Oddiy havola (brauzer rangi)</a><br>
  <a href="#" class="inh">2. inherit — ota-onaning rangi</a><br>
  <a href="#" class="ini">3. initial — boshlang'ich (qora)</a><br>
  <button class="btn">4. Tugma: font: inherit</button>
</div>
--- css
.box {
  color: crimson;
  font-family: Georgia, serif;
  font-size: 18px;
}

.inh { color: inherit; }
.ini { color: initial; }

.btn {
  font: inherit;
}
@end

::: tip Mashhur foydali qatorlar
```css
a { color: inherit; }            /* havola atrofidagi matn rangida bo'lsin */
button, input, select, textarea {
  font: inherit;                 /* forma elementlari sahifa shriftini olsin */
}
```
Brauzerlar forma elementlariga meros bermaydi — ular o'z shriftida ko'rinadi. `font: inherit` buni tuzatadi.
:::

## all xossasi

`all` — barcha xossalarni birdaniga bekor qiladi:

```css
.widget { all: unset; }   /* hamma narsani tozalab, noldan boshlash */
```

Ko'pincha tugmani "yalang'och" qilib, o'zingiz bezash uchun ishlatiladi: `button.link { all: unset; cursor: pointer; }`.

@task Meros bilan bitta qoida
Faqat **`.article` ga** bitta qoida yozing: matn rangi `#334155`, shrift `Georgia, serif`. Ichidagi `h2` va `p` ular meros orqali olsin.
--- html
<div class="article">
  <h2>Sarlavha</h2>
  <p>Paragraf matni.</p>
</div>
--- css
--- yechim
.article {
  color: #334155;
  font-family: Georgia, serif;
}
--- tekshir
.article h2 | color | #334155
.article p | font-family | Georgia, serif
@end

@task Havolalar va tugmalar
`.card` matni `white`. Undagi havola ham **ota-ona rangini** olsin (`inherit`), tugma esa ota-onaning shriftini olsin (`font: inherit`).
--- html
<div class="card">
  Matn va <a href="#">havola</a>
  <button>Tugma</button>
</div>
--- css
.card {
  background: darkslateblue;
  color: white;
  font-family: Georgia, serif;
  font-size: 18px;
  padding: 14px;
}
--- yechim
.card {
  background: darkslateblue;
  color: white;
  font-family: Georgia, serif;
  font-size: 18px;
  padding: 14px;
}

.card a {
  color: inherit;
}

.card button {
  font: inherit;
}
--- tekshir
.card a | color | white
.card button | font-family | Georgia, serif
.card button | font-size | 18px
@end

@amaliyot Blog maqolasi
Blog maqolasini bezaymiz va meros qanday ishlashini kuzatamiz: ba'zi xossalar farzandlarga o'z-o'zidan o'tadi, ba'zilari esa yo'q.
--- html
<article class="post">
  <h2>Toshkentda kuz</h2>
  <p class="meta">12-noyabr · <a href="#">Sayohat</a></p>
  <p>Kuz — shaharning eng go'zal fasli. Chinorlar sarg'ayib, ko'chalar oltin rangga kiradi.</p>
  <div class="comment">
    <input placeholder="Fikringiz...">
    <button>Yuborish</button>
  </div>
</article>
--- css
.post {
  max-width: 420px;
  padding: 16px;
}
--- qadam
Faqat `.post` ga `color: #334155` va `font-family: Georgia, serif` yozing. Sarlavha va paragraflar bu qiymatlarni **meros** qilib olishiga ishonch hosil qiling. `.post` ga `border: 2px solid #cbd5e1` ham bering — u farzandlarga o'tmaydi.
--- tekshir
.post p | color | #334155
.post h2 | font-family | Georgia, serif
.post | border-top-style | solid
.post p | border-top-style | none
--- qadam
Forma elementlari shriftni meros qilmaydi! `.post input` va `.post button` uchun `font: inherit` yozing — ular ham Georgia bo'lsin.
--- tekshir
.post input | font-family | Georgia, serif
.post button | font-family | Georgia, serif
--- qadam
Havola o'z rangida (ko'k) qolgan. `.post a` ga `color: inherit` yozing — u atrofdagi matn rangini olsin. Meta qatori (`.meta`) `14px` bo'lsin; ichidagi havola ham buni meros qilib oladi.
--- tekshir
.post a | color | #334155
.meta | font-size | 14px
.meta a | font-size | 14px
--- yechim
.post {
  max-width: 420px;
  padding: 16px;
  color: #334155;
  font-family: Georgia, serif;
  border: 2px solid #cbd5e1;
}

.post input,
.post button {
  font: inherit;
}

.post a {
  color: inherit;
}

.meta {
  font-size: 14px;
}
@end

@test
? Quyidagilardan qaysi xossa odatda meros qilib olinadi?
+ `color`
- `border`
- `padding`
- `background-color`
> Matnga oid xossalar (`color`, `font-*`, `line-height`) meros bo'ladi; quti xossalari bo'lmaydi.

? `inherit` qiymati nima qiladi?
- xossani brauzer standart qiymatiga qaytaradi
+ qiymatni ota elementdan oladi
- xossani butunlay o'chiradi
- qiymatni `:root` dan oladi
> `inherit` — "otamniki qanday bo'lsa, meniki ham shunday".

? Nega `<button>` ichidagi matn sahifa shriftini olmaydi?
- tugmalarga shrift berib bo'lmaydi
+ brauzer forma elementlariga o'z shriftini beradi, ular merosni kutmaydi
- tugma `display: inline` bo'lgani uchun
- shrift faqat `<p>` ga ishlaydi
> Shuning uchun ko'p loyihalarda `button, input { font: inherit; }` yoziladi.

? `all: unset` nima qiladi?
- faqat rangni tozalaydi
+ elementning barcha xossalarini meros/boshlang'ich holatiga qaytaradi
- elementni sahifadan yashiradi
- barcha farzandlarni o'chiradi
> `all` — hamma xossalar uchun bitta qisqartma.

? `initial` qiymati nimani beradi?
- ota elementning qiymatini
+ xossaning CSS spetsifikatsiyasidagi boshlang'ich qiymatini
- brauzer uslublar jadvalidagi qiymatni
- oxirgi ishlatilgan qiymatni
> Masalan `display: initial` — bu `inline`, hatto `<div>` uchun ham.
@end
