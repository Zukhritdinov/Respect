---
title: Redis, Celery va Flower
module: Ko'p-konteynerli loyiha
goal: Loyihaga Redis, Celery worker/beat va Flower qo'shib, fon vazifalarni konteynerlarda ishlatishni tushunish.
---
Real loyihada ko'pincha **fon vazifalar** bo'ladi: email yuborish, hisobot tayyorlash, rejalashtirilgan ishlar. Bularni Celery bajaradi, Redis esa navbat vazifasini o'taydi. Hammasini compose'ga qo'shamiz.

## Qismlar nima qiladi

- **Redis** — tez, xotirada ishlaydigan ombor; bu yerda Celery uchun **navbat (broker)** sifatida ishlaydi.
- **Celery worker** — navbatdan vazifani olib **bajaradigan** jarayon.
- **Celery beat** — rejalashtirilgan (masalan har kuni soat 9:00da) vazifalarni navbatga **qo'yadigan** jarayon.
- **Flower** — Celery'ni brauzerda kuzatish paneli (qaysi vazifa bajarildi, qancha vaqt oldi).

## Compose'ga qo'shish

Oldingi loyihaga (web + database + pgadmin) quyidagilarni qo'shamiz:

```yaml
  redis:
    image: redis:alpine
    container_name: redis

  worker:
    build: .
    container_name: worker
    command: celery -A loyiha worker --loglevel=info
    environment:
      DB_HOST: database
      REDIS_URL: redis://redis:6379/0
    depends_on:
      - database
      - redis

  celery-beat:
    build: .
    container_name: celery_beat
    command: celery -A loyiha beat --loglevel=info
    environment:
      REDIS_URL: redis://redis:6379/0
    depends_on:
      - redis
      - worker

  flower:
    build: .
    container_name: flower
    command: celery -A loyiha flower
    ports:
      - "5555:5555"
    depends_on:
      - redis
```

## E'tibor bering

- **worker, beat, flower — hammasi `build: .`** — ya'ni web bilan **bitta image**dan quriladi (bir xil kod kerak), faqat **`command`** har xil. Image bitta, vazifa har xil.
- **`REDIS_URL: redis://redis:6379/0`** — bu yerdagi `redis` — xizmat nomi (20-dars). Celery shu manzil orqali Redis'ga ulanadi.
- **Flower** `5555`-portda ochiladi: `http://localhost:5555`.

::: info Bir image, ko'p rol
Web, worker, beat va flower bitta kod bazasiga tayanadi, shuning uchun bitta image'dan quriladi. Ularni ajratadigan narsa — `command`. Bu Docker'ning kuchli naqshi: bitta image'dan turli vazifali konteynerlar.
:::

## Ishga tushirish va kuzatish

```bash
docker compose up -d --build
docker compose ps                  # web, database, redis, worker, beat, flower
docker compose logs -f worker      # worker vazifalarni qanday bajarayotganini ko'rish
```

::: warn depends_on tartibi
`worker` `database` va `redis` dan keyin, `beat` esa `worker` dan keyin ishga tushadi (`depends_on` orqali). Lekin eslang: `depends_on` faqat **boshlanish** tartibini beradi, xizmat **to'liq tayyor**ligini emas. Buni keyingi darsda `healthcheck` bilan hal qilamiz.
:::

Keyingi darsda env o'zgaruvchilar, healthcheck va restart siyosatini to'g'ri sozlashni ko'ramiz.

@test
? Celery uchun Redis qanday rol o'ynaydi?
+ Navbat (broker) — vazifalar shu orqali uzatiladi
- Ma'lumotlar bazasi
- Web-server
- Image registry
> Redis tez, xotirada ishlaydigan ombor.

? Celery worker va beat farqi nima?
+ worker vazifani bajaradi; beat rejalashtirilganlarni navbatga qo'yadi
- Ikkalasi bir xil
- worker rejalashtiradi, beat bajaradi
- Ikkalasi web-server
> beat "soatchi", worker "ishchi".

? Nega worker, beat, flower hammasi `build: .` (bitta image)?
+ Bir xil kodga tayanadi — faqat `command` har xil
- Tasodifan
- Image majburiy bir xil
- Celery shunday talab qiladi
> Bitta image, turli vazifa — kuchli naqsh.

? `REDIS_URL: redis://redis:6379/0` dagi `redis` nima?
+ Redis xizmatining nomi (compose tarmog'ida)
- Tashqi internet manzili
- Parol
- Fayl yo'li
> Xizmat nomi orqali ulanadi.

? Flower nima qiladi?
+ Celery vazifalarini brauzerda kuzatish paneli
- Vazifalarni bajaradi
- Bazani boshqaradi
- Image quradi
> `localhost:5555` da ochiladi.

? `depends_on` bu loyihada nimani kafolatlaydi?
+ Ishga tushish tartibini — lekin "to'liq tayyor"ligini emas
- Baza so'rovga shayligini
- Vazifa bajarilishini
- Portning ochilishini
> To'liq tayyorlik uchun `healthcheck` (keyingi dars).
@end
