---
title: Volume turlari va buyruqlari
module: Volumes — ma'lumot saqlash
goal: Named volume va bind mount farqini, ularning buyruqlarini va qachon qaysi birini ishlatishni bilish.
---
Volume nega kerakligini bildik. Endi uning ikki asosiy turini — **named volume** va **bind mount** — va ular bilan ishlash buyruqlarini ko'ramiz.

## Named volume (nomli volume)

Docker o'zi boshqaradigan, nom bilan ataladigan ombor. Ma'lumot host'ning Docker tomonidan boshqariladigan qismida saqlanadi.

```bash
docker run -d -v baza-data:/var/lib/postgresql/data postgres:16
```

`baza-data` — named volume. Qayerda joylashganini Docker o'zi hal qiladi. **Baza ma'lumoti** uchun eng mos tur.

## Bind mount (host papkasini ulash)

Host'ning **aniq papkasini** konteynerga ulaydi:

```bash
docker run -d -v /home/aliyev/kod:/app mening-ilova
```

Bu yerda host'ning `/home/aliyev/kod` papkasi konteynerdagi `/app`ga ulanadi. Host'da faylni o'zgartirsangiz — konteynerda ham darhol o'zgaradi.

::: info Qachon qaysi biri?
- **Named volume** — baza va dastur ma'lumoti uchun (Docker boshqaradi, ishonchli). Production'da shu.
- **Bind mount** — ishlab chiqish (development) paytida kodni ulab, har o'zgarishni darhol ko'rish uchun qulay. Masalan `-v ./app:/app` — kodni tahrirlasangiz konteyner darhol yangi kod bilan ishlaydi.
:::

Farqni ajratish oson: `nom:/path` (nomli) — named volume; `/host/path:/path` (yo'l bilan boshlanadi) — bind mount. Foydalangan docker-compose fayllaringizda `./app:/app` — bu bind mount, `landing-data:/var/lib/postgresql/data` — named volume.

## Volume buyruqlari

```bash
docker volume create baza-data     # volume yaratish
docker volume ls                   # barcha volume'lar ro'yxati
docker volume inspect baza-data    # batafsil ma'lumot (qayerda saqlanadi)
docker volume rm baza-data         # o'chirish
docker volume prune                # ishlatilmayotganlarni tozalash
```

::: warn Volume o'chsa — ma'lumot ketadi
`docker volume rm` yoki `prune` — Volume ichidagi ma'lumotni butunlay o'chiradi va qaytarib bo'lmaydi. Baza Volume'ini o'chirishdan oldin ikki marta o'ylang.
:::

## -v va --mount

Yangi, aniqroq sintaksis `--mount` ham bor:

```bash
docker run -d --mount source=baza-data,target=/var/lib/postgresql/data postgres:16
```

`-v` qisqaroq va ko'p ishlatiladi; `--mount` batafsilroq va aniqroq. Ikkalasi ham ishlaydi.

Shu bilan Volumes mavzusini yakunladik. Keyingi mavzuda **Network** — konteynerlar bir-biri bilan qanday gaplashishini ko'ramiz.

@test
? Named volume va bind mount'ni sintaksisdan qanday ajratasiz?
+ `nom:/path` — named; `/host/yo'l:/path` (yo'l bilan) — bind mount
- Ularni ajratib bo'lmaydi
- Ikkalasi bir xil yoziladi
- Faqat rang bilan
> Yo'l bilan boshlansa — bind mount.

? Baza ma'lumoti (production) uchun qaysi tur mos?
+ Named volume (Docker boshqaradi, ishonchli)
- Bind mount
- Hech qanaqa
- Faqat -p
> Named volume baza uchun eng mos.

? Bind mount qachon ayniqsa qulay?
+ Ishlab chiqishda — kodni ulab, o'zgarishni darhol ko'rish uchun
- Faqat production'da
- Image yuklashda
- Hech qachon
> Masalan `-v ./app:/app` — kod tahrirlansa konteyner yangi kod bilan ishlaydi.

? Barcha volume'lar ro'yxatini qaysi buyruq ko'rsatadi?
+ docker volume ls
- docker ps
- docker images
- docker network ls
> `docker volume ls`.

? `docker volume rm` haqida nima to'g'ri?
+ Volume'ni va ichidagi ma'lumotni butunlay o'chiradi (qaytmaydi)
- Faqat vaqtincha yashiradi
- Ma'lumotni saqlab qoladi
- Konteynerni tezlashtiradi
> Baza volume'ini o'chirishdan oldin ehtiyot bo'ling.

? `docker-compose`da `./app:/app` qaysi tur?
+ Bind mount (host papkasi ulangani uchun)
- Named volume
- Network
- Image
> Yo'l (`./app`) bilan boshlangani — bind mount.
@end
