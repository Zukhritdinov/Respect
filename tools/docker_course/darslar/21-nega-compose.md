---
title: Nega Docker Compose
module: Docker Compose
goal: Ko'p konteynerni qo'lda boshqarish muammosini va Docker Compose uni qanday yechishini tushunish.
---
Endi hamma bilimni birlashtiramiz. Haqiqiy loyiha bitta konteynerdan iborat emas: web-ilova + ma'lumotlar bazasi + Redis + ... Ularni **qo'lda** boshqarish qiyin — **Docker Compose** shuni hal qiladi.

## Muammo: ko'p konteynerni qo'lda boshqarish

Oddiy web-loyiha uchun kamida ikki konteyner kerak: ilova va baza. Ularni qo'lda ko'tarish shunday ko'rinadi:

```bash
docker network create loyiha-net
docker volume create baza-data
docker run -d --name baza --network loyiha-net -v baza-data:/var/lib/postgresql/data -e POSTGRES_PASSWORD=pass postgres:16
docker run -d --name web --network loyiha-net -p 8000:8000 -e DB_HOST=baza mening-ilova
```

Har safar — to'rtta uzun buyruq, hamma portlar, tarmoqlar, volume'lar va o'zgaruvchilarni eslab. Xizmat ko'paysa (Redis, Celery, Nginx) bu chidab bo'lmas holga keladi. Buyruqni noto'g'ri yozsangiz — xato.

## Yechim: bitta fayl, bitta buyruq

**Docker Compose** butun loyihani — barcha xizmatlar, tarmoqlar, volume'lar, o'zgaruvchilar — bitta **`docker-compose.yml`** faylida tasvirlaydi. So'ng:

```bash
docker compose up
```

— va butun tizim (web + baza + ...) bitta buyruq bilan ishga tushadi. To'xtatish:

```bash
docker compose down
```

## docker-compose.yml nima

Bu **YAML** faylda siz nimani xohlayotganingizni **tasvirlaysiz** (qanday qilishni emas). Yuqoridagi to'rtta buyruq o'rniga:

```yaml
services:
  baza:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: pass
    volumes:
      - baza-data:/var/lib/postgresql/data

  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      DB_HOST: baza
    depends_on:
      - baza

volumes:
  baza-data:
```

::: info Compose o'zi tarmoq yaratadi
Diqqat: tarmoq yozilmagan, lekin `web` bazaga `baza` nomi bilan ulanadi (`DB_HOST: baza`). Chunki Compose barcha xizmatlarni avtomatik **bitta tarmoqqa** qo'yadi va ularni **xizmat nomi** bilan bog'laydi (20-dars). Bu — Compose'ning eng katta qulayligi.
:::

::: warn docker-compose va docker compose
Eski versiyalarda alohida `docker-compose` (chiziqcha bilan) buyrug'i bo'lgan. Yangi Docker'da u `docker compose` (bo'sh joy bilan) — Docker'ning bir qismi. Ikkalasi ham deyarli bir xil ishlaydi; biz yangi `docker compose` ni ishlatamiz.
:::

Keyingi darsda Compose fayl tuzilmasini va buyruqlarini batafsil ko'ramiz.

@test
? Docker Compose qanday muammoni hal qiladi?
+ Ko'p konteynerni qo'lda, uzun buyruqlar bilan boshqarishni
- Internet sekinligini
- Koddagi xatolarni
- Image hajmini
> Butun loyihani bitta fayl + bitta buyruqqa aylantiradi.

? Compose butun loyihani qayerda tasvirlaydi?
+ docker-compose.yml (YAML fayl)
- Dockerfile
- requirements.txt
- .env faqat
> YAML faylda xizmatlar, tarmoq, volume, o'zgaruvchilar.

? Butun tizimni ishga tushirish/to'xtatish buyruqlari qaysi?
+ docker compose up / docker compose down
- docker run / docker stop
- docker build / docker push
- docker ps / docker rm
> `up` ko'taradi, `down` to'xtatib o'chiradi.

? Compose'da xizmatlar bir-birini qanday topadi (tarmoq yozilmagan bo'lsa ham)?
+ Compose avtomatik bitta tarmoq yaratib, xizmat nomi bilan bog'laydi
- Faqat IP bilan
- Topa olmaydi
- Internet orqali
> Shuning uchun `DB_HOST: baza` to'g'ridan ishlaydi.

? `docker-compose` (chiziqcha) va `docker compose` (bo'sh joy) farqi?
+ Yangi Docker'da `docker compose` — Docker'ning bir qismi; deyarli bir xil
- Butunlay boshqa dasturlar
- Biri image, biri konteyner uchun
- Faqat biri YAML o'qiydi
> Biz yangi `docker compose` ni ishlatamiz.

? YAML faylda siz nimani yozasiz?
+ Nima xohlayotganingizni tasvirlaysiz (qanday qilishni emas)
- Har bir docker buyrug'ini qo'lda
- Faqat portlarni
- Python kodini
> Deklarativ: holatni tasvirlaysiz, Compose amalga oshiradi.
@end
