---
title: Docker Hub'ga image yuklash
module: Image'lar bilan ishlash
goal: `login`, to'g'ri teglash va `push` orqali o'z image'ingizni Docker Hub'ga joylashni o'rganish.
---
Image'ni yuklab olish va boshqarishni bildik. Endi teskarisi — o'z image'ingizni **Docker Hub**'ga yuklab, boshqalar (yoki serveringiz) foydalanishi mumkin bo'ladi.

## 1. Docker Hub'da akkaunt

Avval [hub.docker.com](https://hub.docker.com/) da bepul akkaunt oching. Foydalanuvchi nomingiz (masalan `aliyev`) image nomining bir qismi bo'ladi.

## 2. Tizimga kirish: login

```bash
docker login
```

U foydalanuvchi nomi va parolni so'raydi. Muvaffaqiyatli kirsangiz "Login Succeeded" chiqadi.

::: info Parol o'rniga Access Token
Xavfsizlik uchun parol o'rniga Docker Hub'da yaratilgan **Access Token** ishlatish tavsiya etiladi. Akkaunt sozlamalarida token yaratib, parol so'ralganda o'shani kiritasiz.
:::

## 3. To'g'ri nom berish

Docker Hub'ga yuklanadigan image nomi `foydalanuvchi/image:teg` ko'rinishida bo'lishi shart:

```bash
docker tag mening-ilova:v1 aliyev/mening-ilova:v1
```

`aliyev` — sizning Docker Hub foydalanuvchi nomingiz. Busiz Docker image'ni qayerga yuklashni bilmaydi.

## 4. Yuklash: push

```bash
docker push aliyev/mening-ilova:v1
```

Docker image qatlamlarini birma-bir yuklaydi. Tugagach, image Docker Hub profilingizda paydo bo'ladi. Endi istalgan kompyuterda `docker pull aliyev/mening-ilova:v1` bilan uni olish mumkin.

::: warn Ommaviy va maxfiy
Bepul akkauntda yuklangan image odatda **ommaviy** (public) — uni hamma ko'ra oladi. Maxfiy kalit, parol yoki ichki kodni image ichiga joylamang. Maxfiy ma'lumot konteynerga **environment** orqali beriladi (keyingi mavzularda).
:::

## Umumiy oqim

```bash
docker build -t aliyev/mening-ilova:v1 .   # image qurish (6-mavzu)
docker login                               # kirish
docker push aliyev/mening-ilova:v1         # yuklash
```

Keyingi darsda image'larni arxivlash (save/load) va keraksizlarni tozalash (prune) ni ko'ramiz.

@test
? Docker Hub'ga yuklash uchun image nomi qanday bo'lishi kerak?
+ foydalanuvchi/image:teg (masalan aliyev/mening-ilova:v1)
- Faqat image:teg
- Faqat image
- Istalgan nom
> Foydalanuvchi nomisiz Docker qayerga yuklashni bilmaydi.

? `docker login` nima qiladi?
+ Docker Hub (registry) ga foydalanuvchi sifatida kiritadi
- Image quradi
- Konteyner ishga tushiradi
- Portni ochadi
> Muvaffaqiyatli kirsangiz "Login Succeeded" chiqadi.

? Parol o'rniga nimani ishlatish tavsiya etiladi?
+ Access Token
- Telefon raqami
- Email
- Image ID
> Token xavfsizroq; akkaunt sozlamalarida yaratiladi.

? `docker push` nima qiladi?
+ Lokal image'ni Docker Hub registry'ga yuklaydi
- Image'ni yuklab oladi
- Konteyner o'chiradi
- Loglarni ko'rsatadi
> push — yuklash, pull — olish.

? Bepul akkauntda yuklangan image odatda qanday bo'ladi?
+ Ommaviy (public) — uni hamma ko'ra oladi
- Doim maxfiy
- Faqat sizga ko'rinadi
- Avtomatik o'chadi
> Shu sababli maxfiy ma'lumotni image ichiga joylamang.

? Image ichiga nega parol/maxfiy kalit joylamaslik kerak?
+ Image ommaviy bo'lishi mumkin; maxfiy ma'lumot environment orqali beriladi
- Image hajmi oshadi
- Docker sekinlashadi
- Internet uziladi
> Maxfiy ma'lumot konteynerga environment orqali uzatiladi.
@end
