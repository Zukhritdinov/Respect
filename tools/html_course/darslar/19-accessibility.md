---
title: Hamma uchun qulay sahifa (accessibility)
module: Qo'shimcha imkoniyatlar
goal: Accessibility (a11y) tamoyillarini bilish: semantik elementlar, alt, label, klaviatura bilan boshqarish, sarlavhalar tartibi, aria-label va aria atributlarini qachon ishlatish.
mdn: Learn_web_development/Core/Accessibility/What_is_accessibility, Learn_web_development/Core/Accessibility/HTML, Web/Accessibility/ARIA
---
**Accessibility** (qisqacha **a11y** — "a", 11 harf, "y") — sahifadan **hamma** foydalana olishi: ko'zi ojiz (ekran o'quvchi bilan), sichqoncha ishlata olmaydigan (faqat klaviatura), rangni farqlamaydigan, eshitmaydigan, hatto quyosh ostida telefon ekraniga qarab turgan odam ham.

Yaxshi xabar: to'g'ri yozilgan HTML'ning o'zi allaqachon katta qismini hal qiladi.

## 1. Semantik elementlar

`<button>` klaviatura bilan fokuslanadi, Enter va Probel bilan bosiladi, ekran o'quvchi uni "tugma" deb aytadi — hammasi tekin. `<div onclick="...">` da bularning hech biri yo'q.

```html
<!-- Yomon -->
<div class="btn" onclick="saqla()">Saqlash</div>

<!-- Yaxshi -->
<button type="button" onclick="saqla()">Saqlash</button>
```

Xuddi shunday: havola — `<a href>`, ro'yxat — `<ul>`, navigatsiya — `<nav>`, asosiy qism — `<main>`.

## 2. Rasm — alt, maydon — label

- Har `<img>` da `alt` (bezak bo'lsa — `alt=""`);
- Har forma maydonida bog'langan `<label>`;
- iframe'da `title`.

## 3. Sarlavhalar tartibi

Ekran o'quvchi foydalanuvchilarining ko'pchiligi sahifani sarlavhalar bo'yicha "varaqlaydi". Bitta `<h1>`, darajalarni sakratmaslik — muhim.

## 4. Klaviatura

Sahifadagi hamma narsaga **Tab** bilan yetib borish va Enter bilan ishlatish mumkin bo'lsin. Fokus belgisini (`outline`) CSS da o'chirib tashlamang. `tabindex="0"` — o'z-o'zidan fokuslanmaydigan elementni Tab tartibiga qo'shadi; musbat `tabindex` (1, 2...) ishlatmang — tartibni buzadi.

@demo 170
<p>Tab tugmasini bosib, fokus qanday yurishini kuzating:</p>
<a href="#">Havola</a>
<button>Tugma</button>
<input placeholder="Maydon">
<div>Oddiy div (fokus olmaydi)</div>
<div tabindex="0">tabindex="0" li div (fokus oladi)</div>
@end

## 5. Matnli havolalar va tugmalar

Havola matni o'zi tushunarli bo'lsin: "Batafsil" emas, "CSS kursi haqida batafsil". Ekran o'quvchi havolalarni alohida ro'yxat qilib o'qishi mumkin — u yerda o'nta "Batafsil" hech narsa demaydi.

## 6. Rang yagona belgi bo'lmasin

"Qizil maydonlarni to'ldiring" — rangni ajrata olmaydigan odam uchun foydasiz. Rang bilan birga matn yoki belgi ishlating ("* majburiy").

## ARIA

**ARIA** atributlari HTML yetmagan joyda ekran o'quvchiga qo'shimcha ma'lumot beradi:

| Atribut | Vazifasi |
|---|---|
| `aria-label` | ko'rinadigan matni yo'q element nomi (masalan, ikonka-tugma) |
| `aria-labelledby` | boshqa element matnini nom qilib olish |
| `aria-describedby` | qo'shimcha izoh (masalan, parol talablari) |
| `aria-hidden="true"` | ekran o'quvchidan yashirish (bezak ikonkalar) |
| `aria-expanded` | ochiluvchi menyu ochiq/yopiqligi |
| `aria-current="page"` | menyudagi joriy sahifa |

@demo 130
<button aria-label="Qidirish">🔍</button>
<button aria-label="Menyuni ochish" aria-expanded="false">☰</button>
<span aria-hidden="true">★★★★☆</span> <span>Reyting: 4 / 5</span>
@end

::: warn ARIA ning birinchi qoidasi
Agar kerakli ma'noga ega HTML element bo'lsa — ARIA emas, **o'sha elementni** ishlating. `<div role="button">` dan `<button>` yaxshi. Noto'g'ri ARIA umuman ARIA yo'qligidan yomonroq.
:::

@task Ikonka tugmalar
Tugmalarda faqat belgi bor — ekran o'quvchi ularni tushunmaydi. Ularga `aria-label` bering: **Yopish** va **Sozlamalar**.
--- html
<button>✕</button>
<button>⚙</button>
--- yechim-html
<button aria-label="Yopish">✕</button>
<button aria-label="Sozlamalar">⚙</button>
--- tekshir
button:first-of-type | @attr:aria-label | =Yopish
button:last-of-type | @attr:aria-label | =Sozlamalar
@end

@task div emas, button
"Tugma" vazifasini bajarayotgan `div` ni haqiqiy `<button type="button">` ga almashtiring (klass saqlansin).
--- html
<div class="btn">Savatga qo'shish</div>
--- css
.btn { background: #16a34a; color: white; padding: 8px 14px; border-radius: 8px; border: 0; font: inherit; }
--- yechim-html
<button type="button" class="btn">Savatga qo'shish</button>
--- tekshir
button.btn | @matn | =Savatga qo'shish
div.btn | @bor | yo'q
@end

@amaliyot Qulay sahifani tuzatish
Quyidagi kichik sahifada accessibility xatolarini tuzatamiz.
--- html
<div class="nav"><a href="/">Bosh sahifa</a> <a href="/kurslar">Kurslar</a></div>
<img src="banner.jpg">
<p>Email <input type="email" name="email"></p>
<a href="/kurslar/html">Batafsil</a>
--- qadam
Navigatsiya `div` ini `<nav>` ga almashtiring va menyudagi joriy sahifaga (`Bosh sahifa`) `aria-current="page"` bering.
--- tekshir
nav a | @soni | 2
nav a[aria-current="page"] | @matn | =Bosh sahifa
--- qadam
Rasmga ma'noli `alt` yozing.
--- tekshir
img | @attr:alt | !yo'q
img | @attr:alt | !
--- qadam
Email maydoniga bog'langan `<label>` qiling (maydonni label ichiga oling yoki `for`/`id`), "Batafsil" havolasini tushunarli qiling: matni **HTML kursi haqida batafsil**.
--- tekshir
label input[name="email"] | @bor | ha
a[href="/kurslar/html"] | @matn | =HTML kursi haqida batafsil
--- yechim-html
<nav><a href="/" aria-current="page">Bosh sahifa</a> <a href="/kurslar">Kurslar</a></nav>
<img src="banner.jpg" alt="Respect o'quv markazi: yangi guruhlarga qabul">
<p><label>Email <input type="email" name="email"></label></p>
<a href="/kurslar/html">HTML kursi haqida batafsil</a>
@end

@test
? "a11y" nimani bildiradi?
+ Accessibility — hamma uchun qulaylik
- Animatsiya kutubxonasi
- 11-versiya
- Avtomatik test
> a + 11 harf + y.

? Bosiladigan element uchun eng to'g'ri tanlov?
+ `<button>`
- `<div onclick>`
- `<span onclick>`
- `<p onclick>`
> button klaviatura va ekran o'quvchi bilan tekin ishlaydi.

? Faqat ikonkasi bor tugmaga nom berish uchun?
+ `aria-label`
- `alt`
- `title` majburiy
- `name`
> alt — faqat rasmlar uchun.

? Musbat `tabindex` (masalan, 5) ishlatish tavsiya etiladimi?
+ Yo'q, u fokus tartibini buzadi
- Ha, doim
- Faqat formalarda
- Faqat havolalarda
> `0` yoki `-1` dan foydalaning.

? ARIA ning birinchi qoidasi?
+ Mos HTML element bo'lsa, ARIA emas, o'sha elementni ishlating
- Har elementga ARIA qo'shing
- ARIA faqat rasmlar uchun
- ARIA HTML o'rnini to'liq bosadi
> Noto'g'ri ARIA zararli.
@end
