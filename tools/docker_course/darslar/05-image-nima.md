---
title: Image nima
module: Image va Container
goal: Docker Image — read-only shablon, qatlamlar (layers) va registry tushunchalarini chuqur anglash.
---
Birinchi konteynerni ishga tushirdik. Endi uning asosi — **Image** nima ekanini yaxshilab tushunib olamiz, chunki butun Docker shu tushunchaga tayanadi.

## Image — o'zgarmas shablon

**Docker Image** — bu dasturingiz va u ishlashi uchun kerak bo'lgan hamma narsaning (kod, runtime, kutubxonalar, sozlamalar, operatsion tizimning minimal qismi) **o'zgarmas, o'qish uchun mo'ljallangan (read-only) shabloni**.

Image'ni **oshpaz retsepti** deb tasavvur qiling: unda nima kerakligi va qanday tayyorlash yozilgan, lekin retseptning o'zi ovqat emas. Ovqat — bu retsept asosida tayyorlangan Container.

## Image qatlamlardan (layers) iborat

Image bitta yaxlit fayl emas — u **qatlamlardan (layers)** tashkil topadi. Har bir qatlam o'zidan oldingisi ustiga qo'shiladi.

Masalan, Python ilovasi image'i taxminan shunday qatlamlardan iborat:

1. asosiy operatsion tizim (masalan, minimal Linux);
2. Python o'rnatilgan qatlam;
3. kutubxonalar (`pip install ...`) qatlami;
4. sizning kodingiz qatlami.

::: info Qatlamlar nega muhim?
Qatlamlar **qayta ishlatiladi va keshlanadi**. Agar siz faqat kodni o'zgartirsangiz, Docker pastki qatlamlarni (OT, Python, kutubxonalar) qaytadan qurmaydi — ularni keshdan oladi va faqat kod qatlamini yangilaydi. Shu sababli ikkinchi marta qurish ancha tez bo'ladi. Bu Dockerfile mavzusida juda qo'l keladi.
:::

## Registry — image'lar ombori

Image'lar **registry**da saqlanadi. Eng mashhuri — **Docker Hub**. Image bilan ishlashda uchta asosiy harakat bor:

- **pull** — registry'dan image'ni kompyuterga yuklab olish;
- **build** — Dockerfile'dan o'z image'ingizni qurish (keyingi mavzularda);
- **push** — o'z image'ingizni registry'ga yuklash (boshqalar foydalanishi uchun).

Lokal (kompyuteringizdagi) image'lar ro'yxatini ko'rish:

```bash
docker images
```

Bu buyruq har bir image'ning nomi (REPOSITORY), tegi (TAG), identifikatori (IMAGE ID) va hajmini ko'rsatadi.

## Image o'zgarmaydi

Image **read-only** — ya'ni ishga tushgandan keyin o'zgarmaydi. Agar konteyner ichida biror fayl o'zgarsa, bu o'zgarish image'ga emas, konteynerning o'ziga yoziladi. Shuning uchun bitta image'dan yaratilgan har bir konteyner bir xil toza holatdan boshlanadi.

Keyingi darsda Image'dan yaratiladigan **Container**ni batafsil ko'ramiz.

@test
? Docker Image nima?
+ Dastur va qaramliklarning o'zgarmas, read-only shabloni
- Ishlab turgan jonli dastur
- Kompyuterdagi oddiy papka
- Internet sahifasi
> Image — retsept/chizma; o'zgarmas va o'qish uchun mo'ljallangan.

? Image nimalardan tashkil topadi?
+ Ketma-ket qatlamlardan (layers)
- Bitta yaxlit fayldan
- Faqat koddan
- Rasmlardan
> Har bir qatlam oldingisi ustiga qo'shiladi.

? Qatlamlarning asosiy foydasi nima?
+ Qayta ishlatilib keshlanadi — qayta qurish tezlashadi
- Image hajmini oshiradi
- Internetni tezlashtiradi
- Parolni saqlaydi
> Faqat o'zgargan qatlam qayta quriladi, qolgani keshdan olinadi.

? "pull" nima qiladi?
+ Registry'dan image'ni kompyuterga yuklab oladi
- Image'ni registry'ga yuklaydi
- Konteynerni o'chiradi
- Yangi kod yozadi
> pull — olish, push — yuklash, build — qurish.

? Lokal image'lar ro'yxatini qaysi buyruq ko'rsatadi?
+ docker images
- docker ps
- docker pull
- docker run
> `docker images` nomi, tegi, ID va hajmni ko'rsatadi.

? Konteyner ichida fayl o'zgarsa, Image'ga nima bo'ladi?
+ Image o'zgarmaydi — o'zgarish faqat konteynerga yoziladi
- Image ham o'zgaradi
- Image o'chadi
- Yangi registry yaratiladi
> Image read-only; har konteyner bir xil toza holatdan boshlanadi.
@end
