---
title: GitHub'da repozitoriy yaratish va lokalni ulash
module: GitHub va hamkorlik
goal: GitHub'da yangi repozitoriy yaratish, lokal loyihani unga ulash va birinchi push qilishni bilish.
---
Hisob tayyor. Endi loyihamizни GitHub'ga yuboramiz. Ikki holat bor: (1) GitHub'да yangi repozitoriy yaratib, lokal loyihani unга ulash; (2) GitHub'даги tayyor loyihani kompyuterга olish (clone). Bu darsда birinchisини, eng ko'p kerak bo'ladiganини ko'ramiz.

## 1-qadam: GitHub'да repozitoriy yaratish

1. GitHub'да o'ng yuqoridaги **+** belgisини bosib, **New repository** ni tanlang.
2. **Repository name** — loyiha nomини yozing (masalan, `mening-loyiham`).
3. **Public** (hammaga ochiq) yoki **Private** (faqat siz) ni tanlang.
4. Pastdaги "Add a README" kabi qutilarни hozircha **belgilamang** (lokal loyihamiz bor).
5. **Create repository** tugmasини bosing.

Repozitoriy yaratilgач, GitHub sizга uning **manzilини** (URL) va ulash buyruqlarини ko'rsatadi. Manzil shunday ko'rinadi:

```text
https://github.com/sizning-nomingiz/mening-loyiham.git
```

## 2-qadam: lokal loyihani ulash

Endi kompyuterdaги loyiha papkangizга o'tib (u `git init` qilingan bo'lishi kerak — 5-darsни eslang), uni shu GitHub repozitoriyга ulaysiz. 11-darsдaги `git remote add` ni ishlatamiz:

```bash
git remote add origin https://github.com/sizning-nomingiz/mening-loyiham.git
```

Bu lokal loyihangizни GitHub'daги repozitoriyga bog'ladi (unга `origin` deb nom berdik).

## 3-qadam: birinchi push

Endi lokaldaги commitlarни GitHub'ga yuboramiz:

```bash
git push -u origin main
```

`-u` (18-darsни eslang) branchни bog'laydi, shunда keyin shunchaki `git push` yetarli bo'ladi.

::: info Birinchi push'да tizimga kirish
Birinchi marta push qilganда GitHub sizdan **kim ekaningizни tasdiqlashни** so'raydi (parol yoki token orqali). Hozirги GitHub oddiy parolни qabul qilmaydi — brauzer orqali tasdiqlash yoki maxsus **token** ishlatiladi. Windows'да odatda brauzer oynasi ochilib, "Authorize" tugmasини bossangiz kifoya. Bu bir marta bo'ladi, keyin kompyuteringiz eslab qoladi.
:::

Push tugagach, GitHub sahifangizни yangilasangiz — fayllaringiz o'shanда paydo bo'ladi. Tabriklaymiz, kodingiz endi bulutда!

## Ikkinchi holat: tayyorni clone qilish

Agar loyiha allaqachon GitHub'да bo'lsa (masalan, jamoангиз yaratgan), uni kompyuteringizga olish uchun `git clone` ishlatasiz (5-darsни eslang):

```bash
git clone https://github.com/jamoa/loyiha.git
```

Bu loyihani butun tarixи bilan yuklab oladi va `origin` ni avtomatik ulab qo'yadi. Clone qilганда `git remote add` qilish **shart emas** — hammasи tayyor bo'ladi.

## Qisqa xulosa

| Holat | Qadamlar |
|---|---|
| Lokal loyiham bor, GitHub'ga qo'ymoqchiman | GitHub'да repo yarat → `git remote add origin ...` → `git push -u origin main` |
| GitHub'да tayyor loyiha bor, olmoqchiman | `git clone <manzil>` |

::: tip Qaysi birini ishlataman?
- O'z loyihangizни **birinchi marta** GitHub'ga qo'yyapsizmi → `remote add` + `push`.
- Tayyor (GitHub'даги) loyihани **olmoqchimisiz** → `clone`.

Buni ajrata olsangiz, GitHub bilan ishlash yarmи bajarilди.
:::

@test
? Lokal loyihangizni birinchi marta GitHub'ga qo'yish uchun qadamlar tartibi qaysi?
+ GitHub'da repo yaratish → `git remote add origin ...` → `git push -u origin main`
- Faqat `git clone`
- Faqat `git init`
- `git pull` → `git merge`
> Avval GitHub'da repo yaratiladi, lokal unga ulanadi, keyin push qilinadi.

? GitHub'да yangi repo yaratganда, lokal loyihangiz bor bo'lsa, "Add a README" qutisini nega belgilamaysiz?
+ Chunki lokal loyihangiz bor; keraksiz README konflikt/chalkashlik keltirishi mumkin
- Chunki README zararli
- Chunki README pullik
- README har doim belgilanishi shart
> Bo'sh repo yaratib, lokal loyihani ulash eng toza yo'l.

? Lokal loyihani GitHub repozitoriyga ulash uchun qaysi buyruq?
+ `git remote add origin <manzil>`
- `git clone <manzil>`
- `git init <manzil>`
- `git push <manzil>`
> `git remote add origin` lokalni GitHub'dagi repoga bog'laydi.

? Lokal commitlarni birinchi marta GitHub'ga yuborish uchun qaysi buyruq?
+ `git push -u origin main`
- `git pull origin main`
- `git clone origin main`
- `git remote main`
> `git push -u origin main` yuboradi va branchни bog'laydi.

? Hozirgi GitHub oddiy parolни push uchun qabul qiladimi?
+ Yo'q — brauzer orqali tasdiqlash yoki token ishlatiladi (odatda bir marta)
- Ha, har safar parol yoziladi
- Parol umuman kerak emas
- Faqat SMS kod bilan
> Birinchi push'да brauzer orqali "Authorize" qilasiz; keyin eslab qolinadi.

? GitHub'даги tayyor loyihани kompyuterга olish uchun qaysi buyruq?
+ `git clone <manzil>`
- `git remote add origin <manzil>`
- `git push <manzil>`
- `git init <manzil>`
> `git clone` loyihani tarixи bilan yuklab, `origin` ni avtomatik ulaydi.

? `git clone` qilganда `git remote add` qilish kerakmi?
+ Yo'q — clone `origin` ni avtomatik ulab qo'yadi
- Ha, har doim kerak
- Faqat Public repolar uchun
- Faqat Windows'да
> Clone qilganда remote avtomatik sozlanadi, qo'shimcha ulash shart emas.
@end
