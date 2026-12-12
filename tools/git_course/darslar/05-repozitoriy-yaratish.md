---
title: Repozitoriy yaratish: init va clone
module: Git asoslari
goal: Mavjud papkada yangi Git repozitoriy ochishni (git init) va tayyor repozitoriyni nusxalashni (git clone) bilish.
---
Git bilan ishlashni boshlash uchun avval **repozitoriy** kerak. Repozitoriy (qisqacha **repo**) — bu Git kuzatib boradigan loyiha: uning fayllari va butun o'zgarishlar tarixi. Repozitoriyga ega bo'lishning ikki yo'li bor:

1. mavjud papkangizni Git repozitoriyga **aylantirish** (`git init`);
2. boshqa joyda turgan tayyor repozitoriyni **nusxalab olish** (`git clone`).

## 1-yo'l: git init

Agar sizda allaqachon loyiha papkasi bor bo'lsa (yoki yangi bo'sh papka ochsangiz) va uni Git kuzatishini xohlasangiz, o'sha papka ichiga kirib `git init` yozasiz.

```bash
# loyiha papkasiga kiramiz
cd mening-loyiham
# shu papkada Git repozitoriy ochamiz
git init
```

`git init` papka ichida yashirin `.git` degan papka yaratadi. Eslang (2-darsdan): aynan shu `.git` papkasi butun tarixni va Git ma'lumotlarini saqlaydi. Shu papka paydo bo'lishi bilan papkangiz Git repozitoriyga aylandi.

::: info Hali hech narsa kuzatilmayapti
`git init` dan keyin Git papkangizni *kuzatishga tayyor*, lekin hali hech bir faylni kuzatmayapti. Fayllarni kuzatishni boshlash uchun ularni `git add` bilan qo'shib, `git commit` bilan birinchi suratni saqlashingiz kerak (buni keyingi darsda ko'ramiz).
:::

## 2-yo'l: git clone

Ko'pincha siz noldan boshlamaysiz — balki GitHub'da yoki boshqa joyda turgan tayyor loyiha ustida ishlamoqchi bo'lasiz. Bunday holatda o'sha repozitoriyni **nusxalab olasiz** (`git clone`).

```bash
git clone https://github.com/foydalanuvchi/loyiha.git
```

Bu buyruq:

- `loyiha` degan yangi papka yaratadi;
- o'sha repozitoriyning **hamma fayllarini** yuklab oladi;
- eng muhimi — loyihaning **butun tarixini** ham olib keladi (taqsimlangan tizim, 1-darsni eslang: sizda to'liq nusxa bo'ladi).

Papkaga boshqa nom bermoqchi bo'lsangiz, oxiriga nom qo'shasiz:

```bash
git clone https://github.com/foydalanuvchi/loyiha.git mening-nusxam
```

Endi `mening-nusxam` degan papka ichida loyihaning to'liq nusxasi bo'ladi.

::: tip init yoki clone?
Qoida oddiy: **noldan o'z loyihangizni** boshlayotgan bo'lsangiz — `git init`. **Tayyor loyihani** (masalan, GitHub'dan) olmoqchi bo'lsangiz — `git clone`. Bu kursning keyingi darslarida asosan `git init` bilan ochilgan o'z loyihamiz bilan ishlaymiz.
:::

## Qayerda ekanini tekshirish

Papka Git repozitoriy ekanini bilish uchun `git status` buyrug'ini yozib ko'ring (uni keyingi darsda batafsil o'rganamiz):

```bash
git status
```

Agar papka repozitoriy bo'lsa, Git uning holatini ko'rsatadi. Agar bo'lmasa, `fatal: not a git repository` degan xato chiqadi — demak, bu papkada hali `git init` qilinmagan.

@test
? Git repozitoriy (repo) nima?
+ Git kuzatadigan loyiha: uning fayllari va butun o'zgarishlar tarixi
- Faqat bitta fayl
- Internetdagi sayt
- Matn muharririning nomi
> Repozitoriy — loyiha fayllari va ularning tarixini o'z ichiga oladi.

? Mavjud papkani yangi Git repozitoriyga aylantirish uchun qaysi buyruq?
+ `git init`
- `git clone`
- `git new`
- `git start`
> `git init` papka ichida `.git` yaratib, uni repozitoriyga aylantiradi.

? `git init` aniq nima yaratadi?
+ Papka ichida yashirin `.git` papkasini
- Yangi fayl `index.html` ni
- Internetda yangi sayt
- Hech narsa
> `.git` papkasi butun tarix va Git ma'lumotlarini saqlaydi.

? Tayyor (masalan, GitHub'dagi) repozitoriyni nusxalab olish uchun qaysi buyruq?
+ `git clone <manzil>`
- `git init <manzil>`
- `git copy <manzil>`
- `git download <manzil>`
> `git clone` repozitoriyni fayllari va butun tarixi bilan yuklab oladi.

? `git clone` repozitoriyning nimasini yuklab oladi?
+ Hamma fayllarni va butun o'zgarishlar tarixini
- Faqat oxirgi faylni
- Faqat fayl nomlarini
- Faqat tarixni, fayllarsiz
> Taqsimlangan tizim bo'lgani uchun klon to'liq nusxa — tarixi bilan.

? Noldan o'z yangi loyihangizni boshlayapsiz. Qaysi buyruq to'g'ri?
+ `git init`
- `git clone`
- `git pull`
- `git fetch`
> O'z loyihangizni noldan boshlasangiz `git init`; tayyorini olsangiz `git clone`.

? `git status` yozsangiz `fatal: not a git repository` chiqdi. Bu nimani bildiradi?
+ Bu papkada hali `git init` qilinmagan (repozitoriy emas)
- Git buzilgan
- Internet yo'q
- Fayllar o'chib ketgan
> Bu xato papka Git repozitoriy emasligini bildiradi; `git init` qilish kerak.
@end
