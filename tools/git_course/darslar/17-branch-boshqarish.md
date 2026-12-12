---
title: Branchlarni boshqarish va ish uslublari
module: Vetvlar (branch)
goal: Branchlarni ko'rish, o'chirish, nomini o'zgartirishni va "topic branch" ish uslubini bilish.
---
Branch yaratish, almashish va merge qilishni o'rgandik. Endi branchlarни **boshqarishni** (ro'yxat, o'chirish, nom) va ularни amalда qanday **uslubда ishlatishni** ko'ramiz.

## Branchlar ro'yxati

```bash
git branch
```

Bu barcha lokal branchlarни ko'rsatadi, joriysi `*` bilan. Qo'shimcha ma'lumot (har branchдaги oxirgi commit) bilan:

```bash
git branch -v
```

**Qaysi branchlar allaqachon `main` ga qo'shilgan** (merge qilingan) ekanini ko'rish — ularни o'chirish mumkinligini bilish uchun foydali:

```bash
git branch --merged
```

Bu ro'yxatдaги branchlar allaqachon `main` да, demak ularни bemalol o'chirsa bo'ladi.

## Branch o'chirish

Ishi `main` ga qo'shilgan branchни xavfsiz o'chirish:

```bash
git branch -d eski-branch
```

Agar branch hali `main` ga qo'shilmagan bo'lsa, `-d` uni o'chirmaydi — Git sizni ogohlantiradi ("bu branchдaги ish yo'qoladi!"). Agar baribir, atayin o'chirmoqchi bo'lsangiz (ish kerak emas), katta `-D` ishlatasiz:

```bash
git branch -D kerak-emas-branch
```

::: warn -D ehtiyotkorlik talab qiladi
`-d` xavfsiz: faqat merge qilingan branchни o'chiradi. `-D` esa **majburlab** o'chiradi, hatto ish yo'qolsa ham. Shuning uchun `-D` ni faqat "bu branchдaги ish menga umuman kerak emas" deb aniq bilганингизда ishlating.
:::

## Branch nomini o'zgartirish

Joriy branch nomini o'zgartirish:

```bash
git branch -m yangi-nom
```

Boshqa branchninг nomini o'zgartirish (ikki nom: eski va yangi):

```bash
git branch -m eski-nom yangi-nom
```

## "Topic branch" uslubi

Endi eng muhim amaliy maslahat: **har bir alohida ish uchun alohida branch**. Buni **topic branch** (mavzuli branch) uslubi deyiladi.

G'oya oddiy:

- yangi imkoniyat qo'shyapsizmi — unга alohida branch oching (`xususiyat-login`);
- xato tuzatyapsizmi — unга alohida branch (`tuzatish-parol`);
- biror narsani sinab ko'ryapsizmi — unга alohida branch (`sinov`).

Ish tugagach, uni `main` ga merge qilasiz va branchни o'chirasiz. Agar ish kerak bo'lmay qolsa — branchни shunchaki o'chirasiz, `main` toza qoladi.

::: tip Nega bu uslub yaxshi?
- `main` har doim **toza va ishlaydigan** holatда qoladi (yarim ish unга tushmaydi);
- bir vaqtда bir nechta ish ustida ishlay olasiz, ular aralashmaydi;
- ishni tashlab qo'yish oson — shunchaki branchни o'chirasiz;
- jamoада har kim o'z branchida ishlab, bir-biriga xalaqit bermaydi.

Git'da branch arzon va tez bo'lgani uchun (13-darsni eslang), bunday ishlash tabiiy va qulay. Professional jamoalar aynan shunday ishlaydi.
:::

## Branch nomlarini yaxshi tanlang

Branch nomi uning vazifasини aytib tursin:

- yaxshi: `xususiyat-tolov`, `tuzatish-login-xato`, `yangilash-dizayn`;
- yomon: `test`, `yangi`, `ish`, `aaa`.

Yaxshi nom bilan `git branch` ro'yxatига qaraganda, har bir branch nima uchun ekanини darhol tushunasiz.

@test
? Barcha branchlarni oxirgi commiti bilan birga ko'rish uchun qaysi buyruq?
+ `git branch -v`
- `git branch -a`
- `git branch --all`
- `git log --branch`
> `-v` (verbose) har branch yonида oxirgi commit ma'lumotини ham ko'rsatadi.

? Allaqachon `main` ga qo'shilgan (o'chirsa bo'ladigan) branchlarни qaysi buyruq ko'rsatadi?
+ `git branch --merged`
- `git branch --done`
- `git branch -d`
- `git merged`
> `--merged` main'ga qo'shilgan — xavfsiz o'chiriladigan branchlarni ro'yxatlaydi.

? `git branch -d` va `git branch -D` farqi nima?
+ `-d` faqat merge qilingan branchni (xavfsiz) o'chiradi; `-D` majburlab, ish yo'qolsa ham o'chiradi
- Ular bir xil
- `-d` yaratadi, `-D` o'chiradi
- `-D` xavfsizroq
> `-D` ni faqat branchdagi ish kerak emasligiga ishonganда ishlating.

? Joriy branch nomini o'zgartirish uchun qaysi buyruq?
+ `git branch -m yangi-nom`
- `git branch -r yangi-nom`
- `git rename yangi-nom`
- `git branch -d yangi-nom`
> `-m` (move/rename) branch nomini o'zgartiradi.

? "Topic branch" uslubi nimani anglatadi?
+ Har bir alohida ish (imkoniyat, tuzatish, sinov) uchun alohida branch ochish
- Hamma ishni faqat `main` da qilish
- Branchlarni hech qachon o'chirmaslik
- Faqat bitta branch ishlatish
> Har ishga alohida branch — professional jamoalarning asosiy uslubi.

? Topic branch uslubining asosiy foydasi nima?
+ `main` har doim toza va ishlaydigan holatda qoladi
- Internet tezlashadi
- Fayllar kichrayadi
- Commitlar yo'qoladi
> Yarim tugagan ish main'ga tushmaydi; har ish o'z branchida.

? Qaysi branch nomi yaxshi tanlangan?
+ `tuzatish-login-xato`
- `aaa`
- `test`
- `ish`
> Yaxshi nom branchning vazifasini aytib turadi; `git branch` ro'yxatini tushunarli qiladi.
@end
