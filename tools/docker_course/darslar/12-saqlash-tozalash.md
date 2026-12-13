---
title: Arxivlash va tozalash
module: Image'lar bilan ishlash
goal: `inspect`, `history`, `save/load` va `prune` buyruqlari bilan image'larni tekshirish, ko'chirish va diskni tozalash.
---
Image'larni olish va yuklashni bildik. Endi ularni tekshirish, internetsiz ko'chirish va diskni keraksiz narsalardan tozalashni o'rganamiz.

## Image tarixini ko'rish: history

Image qaysi qatlamlardan tashkil topganini ko'rish:

```bash
docker history nginx
```

Har bir qator — bitta qatlam (layer) va u qaysi buyruqdan hosil bo'lgani. Bu image nega katta ekanini tushunishda foydali.

## Batafsil ma'lumot: inspect

```bash
docker inspect nginx
```

Image haqida to'liq texnik ma'lumot (qatlamlar, muhit o'zgaruvchilari, standart buyruq va h.k.) JSON ko'rinishida.

## Internetsiz ko'chirish: save va load

Image'ni fayl (tar-arxiv) ga saqlash:

```bash
docker save -o nginx.tar nginx
```

Shu faylni boshqa kompyuterga (masalan, interneti yo'q serverga) ko'chirib, qayta yuklash:

```bash
docker load -i nginx.tar
```

Bu Docker Hub' siz image'ni bir joydan ikkinchisiga ko'chirishning usuli.

::: info save va push farqi
`push` image'ni **registry** (Docker Hub) orqali tarqatadi — internet kerak. `save/load` esa image'ni **fayl** sifatida qo'lda ko'chiradi — internetsiz, lekin faylni o'zingiz tashiysiz.
:::

## Diskni tozalash: prune

Vaqt o'tib, ishlatilmayotgan image'lar, to'xtagan konteynerlar va volume'lar disk joyini egallaydi. Ularni tozalash:

```bash
docker image prune        # ishlatilmayotgan (dangling) image'lar
docker container prune    # to'xtagan konteynerlar
docker volume prune       # ishlatilmayotgan volume'lar
docker system prune       # hammasini birdaniga (ehtiyot bo'ling)
```

::: warn prune — qaytarib bo'lmaydi
`prune` o'chirgan narsani qaytarib bo'lmaydi. Ayniqsa `docker system prune` keng ta'sir qiladi — ishlatilmayotgan hamma narsani o'chiradi. Buyruq nima o'chirishini so'raganda (y/N) diqqat bilan o'qing.
:::

Shu bilan konteyner va image buyruqlarini yakunladik. Keyingi mavzuda **Dockerfile** — o'z image'ingizni qurishni boshlaymiz.

@test
? `docker history` nima ko'rsatadi?
+ Image qaysi qatlamlardan va buyruqlardan hosil bo'lganini
- Konteyner loglarini
- Internet tarixini
- Foydalanuvchilar ro'yxatini
> Image hajmini tahlil qilishda foydali.

? `docker save -o nginx.tar nginx` nima qiladi?
+ Image'ni tar-arxiv fayliga saqlaydi
- Image'ni o'chiradi
- Konteyner yaratadi
- Docker Hub'ga yuklaydi
> Keyin `docker load -i nginx.tar` bilan boshqa joyda qayta yuklanadi.

? `save/load` va `push/pull` farqi nima?
+ save/load faylda internetsiz ko'chiradi, push/pull registry orqali
- Ikkalasi bir xil
- save konteyner uchun, push image uchun
- load image'ni o'chiradi
> save/load — qo'lda fayl bilan; push/pull — Docker Hub orqali.

? `docker container prune` nima qiladi?
+ To'xtagan konteynerlarni o'chiradi
- Image'larni yuklaydi
- Ishlab turgan konteynerlarni o'chiradi
- Portlarni yopadi
> Faqat to'xtaganlarni; ishlab turganlar tegilmaydi.

? `docker system prune` haqida nima to'g'ri?
+ Ishlatilmayotgan hamma narsani o'chiradi — ehtiyotkorlik talab qiladi
- Faqat bitta konteynerni o'chiradi
- Hech narsani o'chirmaydi
- Image yaratadi
> Keng ta'sir qiladi; so'rovni diqqat bilan o'qib tasdiqlang.

? `prune` bilan o'chirilgan narsani qaytarib bo'ladimi?
+ Yo'q — qaytarib bo'lmaydi
- Ha, doim
- Faqat 1 soat ichida
- Faqat Linuxda
> Shuning uchun nima o'chayotganini oldindan tekshiring.
@end
