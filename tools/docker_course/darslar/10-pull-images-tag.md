---
title: Image olish, ko'rish va teglash
module: Image'lar bilan ishlash
goal: `pull`, `images`, `tag`, `rmi` va `search` bilan image'larni boshqarishni o'rganish.
---
Konteynerlar image'dan tug'iladi. Endi image'larning o'zini — olish, ko'rish, teglash va o'chirishni — batafsil ko'ramiz.

## Image olish: pull

Image'ni oldindan yuklab olish (konteyner ishga tushirmasdan):

```bash
docker pull postgres:16
```

`run` ham kerak bo'lsa avtomatik `pull` qiladi, lekin `pull` bilan oldindan olib qo'yish mumkin (masalan, internet bor paytda).

## Image'larni ko'rish: images

```bash
docker images
```

Ustunlar: REPOSITORY (nomi), TAG (versiya), IMAGE ID, CREATED (qachon yaratilgan), SIZE (hajmi).

## Teg qo'yish: tag

Bitta image'ga yangi nom/versiya berish:

```bash
docker tag postgres:16 mening-baza:v1
```

Bu `postgres:16` ni nusxalamaydi — shunchaki unga yana bir nom (`mening-baza:v1`) beradi. Bu ayniqsa o'z image'ingizni Docker Hub'ga yuklashdan oldin to'g'ri nom berishda kerak (keyingi dars).

::: info latest — bu "eng yangi" degani emas
`latest` shunchaki standart teg nomi; u avtomatik ravishda eng yangi versiyani anglatmaydi. Productionda aniq versiyani (`postgres:16`) yozish afzal — `latest` kutilmaganda o'zgarib, loyihangizni buzishi mumkin.
:::

## Qidirish: search

Docker Hub'dan image qidirish (terminaldan):

```bash
docker search nginx
```

Natijada image nomlari, tavsifi va yulduzlar (mashhurlik) soni ko'rinadi. Rasmiy image'larni tanlash xavfsizroq.

## O'chirish: rmi

Kerak bo'lmagan image'ni o'chirish:

```bash
docker rmi mening-baza:v1
```

Agar shu image'dan konteyner mavjud bo'lsa, Docker o'chirishni rad etadi — avval konteynerni o'chiring. Image ID bilan ham o'chirish mumkin: `docker rmi a1b2c3`.

::: warn Image joy egallaydi
Image'lar diskda ancha joy egallaydi (ba'zan yuzlab MB yoki GB). Vaqti-vaqti bilan keraksizlarini tozalash kerak — buni 12-darsda `prune` bilan ko'ramiz.
:::

Keyingi darsda o'z image'ingizni qurib, Docker Hub'ga yuklashni o'rganamiz.

@test
? `docker pull postgres:16` nima qiladi?
+ postgres:16 image'ini oldindan yuklab oladi (konteyner ishga tushirmasdan)
- Konteyner yaratadi
- Image'ni o'chiradi
- Portni ochadi
> `run` ham avtomatik pull qiladi, lekin `pull` oldindan olib qo'yadi.

? `docker tag postgres:16 mening-baza:v1` nima qiladi?
+ Image'ga yana bir nom beradi (nusxalamaydi)
- Yangi image quradi
- Image'ni o'chiradi
- Konteyner ishga tushiradi
> Teg — bitta image'ga qo'shimcha nom; Hub'ga yuklashdan oldin kerak bo'ladi.

? `latest` tegi haqida qaysi gap to'g'ri?
+ U standart teg nomi; avtomatik "eng yangi" degani emas
- Doim eng yangi versiyani kafolatlaydi
- Image'ni o'chiradi
- Faqat Linuxda ishlaydi
> Productionda aniq versiya yozish xavfsizroq.

? `docker rmi` qachon image'ni o'chira olmaydi?
+ Shu image'dan konteyner mavjud bo'lsa — avval konteynerni o'chirish kerak
- Hech qachon
- Image kichik bo'lsa
- Internet yo'q bo'lsa
> Konteyner bog'liq bo'lsa, Docker image'ni o'chirishni rad etadi.

? `docker search` nima qiladi?
+ Docker Hub'dan image qidiradi (nomi, tavsifi, yulduzlar)
- Konteyner ichidan fayl qidiradi
- Loglarni qidiradi
- Portni qidiradi
> Rasmiy image'larni tanlash xavfsizroq.

? `docker images` dagi SIZE ustuni nimani ko'rsatadi?
+ Image diskda egallagan hajmni
- Konteyner sonini
- Port raqamini
- Yulduzlar sonini
> Image'lar ko'p joy egallaydi; keraksizlarini tozalash kerak.
@end
