---
title: Konteynerlarni nom orqali bog'lash
module: Network
goal: User-defined bridge tarmoq yaratib, konteynerlarni nom orqali bir-biriga ulashni o'rganish.
---
O'tgan darsda standart `bridge` tarmog'ida konteynerlar nom bilan topisha olmasligini ko'rdik. Endi **o'z tarmog'imizni** yaratib, konteynerlarni nom orqali bog'laymiz — bu amaliyotda eng muhim mahorat.

## O'z tarmog'ingizni yaratish

```bash
docker network create mening-tarmoq
```

Bu **user-defined bridge** tarmoqni yaratadi. Uning asosiy afzalligi: shu tarmoqdagi konteynerlar bir-birini **nom bilan** topadi.

## Konteynerlarni tarmoqqa ulash

Tarmoqni `--network` bilan beramiz:

```bash
# baza
docker run -d --name baza --network mening-tarmoq \
  -e POSTGRES_PASSWORD=pass postgres:16

# web-ilova — shu tarmoqda
docker run -d --name web --network mening-tarmoq -p 8000:8000 mening-ilova
```

Endi `web` konteyneri bazaga **`baza`** degan nom bilan ulanadi — IP kerak emas! Masalan ilova sozlamasida:

```
DB_HOST=baza
DB_PORT=5432
```

Docker `baza` nomini avtomatik to'g'ri IP'ga aylantiradi (ichki DNS). IP o'zgarsa ham, nom ishlayveradi.

::: info Shuning uchun compose oson
Keyingi mavzudagi **Docker Compose** har bir xizmatni avtomatik bitta tarmoqqa qo'yadi va ularni **xizmat nomi** bilan bog'laydi. Ya'ni `docker-compose.yml`da `DB_HOST: database` yozsangiz, `database` — shu compose'dagi boshqa xizmatning nomi. Qo'lda tarmoq yaratish shart bo'lmaydi.
:::

## Tarmoq buyruqlari

```bash
docker network create mening-tarmoq     # yaratish
docker network ls                        # ro'yxat
docker network inspect mening-tarmoq     # batafsil (qaysi konteynerlar ulangan)
docker network connect mening-tarmoq web # mavjud konteynerni ulash
docker network disconnect mening-tarmoq web  # uzish
docker network rm mening-tarmoq          # o'chirish
```

`docker network inspect` — qaysi konteynerlar tarmoqda ekanini va ularning IP'larini ko'rsatadi; nosozlikni topishda foydali.

::: warn Bir tarmoqda bo'lishi shart
Ikki konteyner bir-birini nom bilan ko'rishi uchun ular **bitta user-defined tarmoqda** bo'lishi kerak. Har xil tarmoqdagi konteynerlar bir-birini topa olmaydi.
:::

Shu bilan Network mavzusini yakunladik. Endi hamma bilimni birlashtiramiz: keyingi mavzuda **Docker Compose** bilan ko'p konteynerli loyihani bitta fayl va bitta buyruq bilan boshqaramiz.

@test
? User-defined bridge tarmoqning asosiy afzalligi nima?
+ Konteynerlar bir-birini nom bilan topadi (IP kerak emas)
- Tezroq internet
- Kamroq joy egallaydi
- Portni avtomatik ochadi
> Standart bridge'da faqat IP bilan; o'zimiznikida nom bilan.

? Konteynerni tarmoqqa qanday ulaysiz (ishga tushirishda)?
+ `--network mening-tarmoq`
- `-p 8000:8000`
- `-v data:/app`
- `-e KEY=val`
> `--network` konteynerni berilgan tarmoqqa qo'yadi.

? `web` konteyneri `baza`ga qanday ulanadi (bir tarmoqda bo'lsa)?
+ `baza` nomi bilan (DB_HOST=baza) — Docker uni to'g'ri IP'ga aylantiradi
- Faqat IP manzil bilan
- Ulanib bo'lmaydi
- Faqat port bilan
> Docker'ning ichki DNS'i nomni IP'ga aylantiradi.

? Ikki konteyner bir-birini nom bilan ko'rishi uchun sharti nima?
+ Bitta user-defined tarmoqda bo'lishi
- Bir xil image'dan bo'lishi
- Bir xil portda bo'lishi
- Internet tez bo'lishi
> Har xil tarmoqdagi konteynerlar bir-birini topmaydi.

? `docker network inspect` nima ko'rsatadi?
+ Tarmoqdagi konteynerlar va ularning IP'larini (batafsil)
- Image ro'yxatini
- Loglarni
- Volume'larni
> Nosozlikni topishda foydali.

? Docker Compose tarmoq bilan nima qiladi?
+ Xizmatlarni avtomatik bitta tarmoqqa qo'yib, nom bilan bog'laydi
- Tarmoqni o'chiradi
- Faqat portni ochadi
- Hech narsa, qo'lda yaratish kerak
> Shuning uchun compose'da `DB_HOST: database` to'g'ridan ishlaydi.
@end
