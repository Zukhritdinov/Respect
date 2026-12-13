---
title: Nega Volume kerak
module: Volumes — ma'lumot saqlash
goal: Konteyner o'chganda ma'lumot yo'qolishi muammosini va Volume bu muammoni qanday hal qilishini tushunish.
---
Docker'ning eng muhim va boshlang'ichlar ko'p adashadigan mavzusiga keldik — **ma'lumotni saqlash**.

## Muammo: konteyner o'chsa, ma'lumot ketadi

Konteyner ichidagi hamma o'zgarish (yangi fayllar, bazadagi yozuvlar) konteynerning o'zida saqlanadi. Konteyner **o'chirilsa** — bu ma'lumotning hammasi **yo'qoladi**.

Buni sinab ko'raylik. PostgreSQL konteynerini ishga tushiring, unga ma'lumot yozing, so'ng:

```bash
docker rm -f mening-baza
```

Konteyner bilan birga bazadagi **barcha jadvallar va yozuvlar ham o'chadi**. Yangi konteyner ko'tarsangiz — bo'm-bo'sh baza.

::: warn Bu nega xavfli
Tasavvur qiling, serverda foydalanuvchilar bazasi konteynerda ishlab turibdi. Konteynerni yangilash uchun uni o'chirib, yangi versiyasini ko'tarsangiz — barcha foydalanuvchilar ma'lumoti yo'qoladi. Shuning uchun **baza ma'lumoti hech qachon konteyner ichida qolmasligi kerak**.
:::

## Yechim: Volume

**Volume** — bu ma'lumotni konteynerdan **tashqarida**, host kompyuterda saqlaydigan mexanizm. Konteyner o'chsa ham, Volume'dagi ma'lumot qoladi. Yangi konteyner shu Volume'ni ulab, eski ma'lumot bilan ishlaydi.

Oddiy o'xshatish: konteyner — **kompyuter**, Volume — **tashqi disk (fleshka)**. Kompyuterni almashtirsangiz ham, fleshkadagi fayllar joyida.

## Volume bilan baza

```bash
docker run -d --name mening-baza \
  -v baza-data:/var/lib/postgresql/data \
  -e POSTGRES_PASSWORD=pass \
  postgres:16
```

- `-v baza-data:/var/lib/postgresql/data` — `baza-data` nomli Volume'ni konteynerning baza papkasiga ulaydi;
- PostgreSQL ma'lumotni shu papkaga yozadi — ya'ni aslida Volume'ga, host'ga.

Endi `docker rm -f mening-baza` qilsangiz ham, `baza-data` Volume'i va undagi ma'lumot **qoladi**. Yangi konteynerni shu Volume bilan ko'tarsangiz — ma'lumot joyida.

::: info Ma'lumot qayda saqlanishini bilish
Konteyner qaysi papkaga ma'lumot yozishini uning hujjatidan bilib olish kerak. Masalan PostgreSQL — `/var/lib/postgresql/data`, MySQL — `/var/lib/mysql`. Shu papkani Volume'ga ulaymiz.
:::

Keyingi darsda Volume turlarini (named volume va bind mount) va buyruqlarini batafsil ko'ramiz.

@test
? Konteyner o'chirilganda ichidagi ma'lumotga nima bo'ladi?
+ Volume ishlatilmasa — yo'qoladi
- Avtomatik saqlanadi
- Image'ga ko'chadi
- Internetga yuklanadi
> Shuning uchun baza ma'lumoti konteyner ichida qolmasligi kerak.

? Volume nima qiladi?
+ Ma'lumotni konteynerdan tashqarida (host'da) saqlaydi — konteyner o'chsa ham qoladi
- Konteynerni tezlashtiradi
- Portni ochadi
- Image quradi
> Konteyner — kompyuter, Volume — tashqi disk (fleshka).

? `-v baza-data:/var/lib/postgresql/data` nima qiladi?
+ baza-data Volume'ini konteynerning baza papkasiga ulaydi
- Yangi konteyner yaratadi
- Portni ochadi
- Image yuklaydi
> Baza ma'lumotni Volume'ga (host'ga) yozadi.

? Volume bilan ishlaganda `docker rm -f` dan keyin ma'lumot?
+ Qoladi — yangi konteyner shu Volume bilan uni ko'radi
- Yo'qoladi
- Image'ga o'tadi
- Shifrlanadi
> Volume konteynerdan mustaqil yashaydi.

? PostgreSQL ma'lumotni qaysi papkaga yozadi?
+ /var/lib/postgresql/data
- /app
- /tmp
- /home
> Shu papkani Volume'ga ulaymiz; har baza uchun hujjatdan bilib olinadi.

? Baza konteynerini Volume'siz yangilasangiz nima bo'ladi?
+ Eski ma'lumot yo'qoladi
- Hech narsa o'zgarmaydi
- Ma'lumot ikkilanadi
- Konteyner tezlashadi
> Shuning uchun productionda baza doim Volume bilan ishlaydi.
@end
