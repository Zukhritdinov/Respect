---
title: O'chirish, nusxalash va tekshirish
module: Konteynerlar bilan ishlash
goal: `rm`, `kill`, `pause/unpause`, `inspect` va `cp` buyruqlari bilan konteynerni to'liq boshqarish.
---
Konteynerlarni ishga tushirish va boshqarishni bildik. Endi ularni o'chirish, ichidan fayl ko'chirish va batafsil ma'lumot olishni ko'ramiz.

## O'chirish: rm va kill

To'xtagan konteynerni o'chirish:

```bash
docker rm mening-web
```

Ishlab turgan konteynerni o'chirib bo'lmaydi — avval to'xtatish kerak. Yoki majburan (to'xtatib + o'chirib):

```bash
docker rm -f mening-web
```

`kill` — konteynerni **darhol** (xushmuomalalik bilan emas) to'xtatadi:

```bash
docker kill mening-web
```

`stop` konteynerga "tugat" signalini berib, biroz kutadi; `kill` esa zudlik bilan uzadi. Odatda `stop` afzal.

::: info Bir vaqtda bir nechtasini o'chirish
Bir nechta konteynerni birdata o'chirish mumkin: `docker rm konteyner1 konteyner2`. Barcha to'xtagan konteynerlarni tozalash uchun esa `docker container prune` (keyingi mavzuda).
:::

## Pauza: pause / unpause

Konteynerni butunlay to'xtatmasdan, vaqtincha "muzlatib" qo'yish:

```bash
docker pause mening-web      # jarayonlarni muzlatadi
docker unpause mening-web    # davom ettiradi
```

Bu kamroq ishlatiladi, lekin resurslarni vaqtincha bo'shatish kerak bo'lganda qo'l keladi.

## Batafsil ma'lumot: inspect

Konteyner haqida hamma narsani (IP manzil, portlar, volume'lar, sozlamalar) JSON ko'rinishida olish:

```bash
docker inspect mening-web
```

Bu uzun natija beradi; kerakli qismini qidirishda foydali.

## Fayl ko'chirish: cp

Host va konteyner orasida fayl ko'chirish:

```bash
docker cp index.html mening-web:/usr/share/nginx/html/   # host -> konteyner
docker cp mening-web:/etc/nginx/nginx.conf ./            # konteyner -> host
```

::: warn cp — vaqtinchalik yechim
`docker cp` bir martalik ko'chirish uchun qulay, lekin konteyner o'chsa o'zgarishlar yo'qoladi. Doimiy ma'lumot va fayllar uchun **Volumes** ishlatiladi (7-mavzu).
:::

Keyingi mavzuda image'lar bilan ishlashni — yuklash, nomlash, Docker Hub'ga joylashni o'rganamiz.

@test
? Ishlab turgan konteynerni bitta buyruq bilan to'xtatib + o'chirish uchun?
+ docker rm -f konteyner
- docker rm konteyner
- docker stop konteyner
- docker pause konteyner
> Oddiy `rm` faqat to'xtagan konteynerni o'chiradi; `-f` majburan.

? `stop` va `kill` farqi nima?
+ stop xushmuomala signal berib kutadi, kill darhol uzadi
- Ikkalasi bir xil
- stop o'chiradi, kill to'xtatadi
- kill image'ni o'chiradi
> Odatda `stop` afzal; `kill` zudlik bilan uzadi.

? `docker inspect` nima beradi?
+ Konteyner haqida batafsil ma'lumot (IP, portlar, sozlamalar) JSON'da
- Faqat konteyner nomini
- Loglarni
- Image ro'yxatini
> inspect — chuqur texnik ma'lumot manbai.

? `docker cp index.html mening-web:/.../html/` nima qiladi?
+ Host'dagi faylni konteyner ichiga ko'chiradi
- Konteynerdan host'ga ko'chiradi
- Faylni o'chiradi
- Yangi konteyner yaratadi
> Tartib: `docker cp manba maqsad`; bu yerda host → konteyner.

? `pause` konteynerga nima qiladi?
+ Jarayonlarni vaqtincha muzlatadi (unpause bilan davom etadi)
- Butunlay o'chiradi
- Portni yopadi
- Image yaratadi
> Resurslarni vaqtincha bo'shatish kerak bo'lganda qo'l keladi.

? Doimiy ma'lumot saqlash uchun `docker cp` o'rniga nima ishlatiladi?
+ Volumes
- docker logs
- docker inspect
- docker kill
> `cp` bir martalik; konteyner o'chsa yo'qoladi. Volumes doimiy saqlaydi.
@end
