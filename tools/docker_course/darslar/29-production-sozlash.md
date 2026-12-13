---
title: Production sozlash va xavfsizlik
module: Productionga chiqarish
goal: env_file bilan maxfiylik, baza sozlamalari, resurs limiti va production'ning muhim qoidalarini bilish.
---
Image va Nginx tayyor. Endi loyihani productionda **xavfsiz va barqaror** tutadigan sozlamalarni yakunlaymiz.

## Maxfiylik: env_file

Productionda parollar, maxfiy kalitlar hech qachon kodda yoki compose faylida ochiq turmaydi. Ularni alohida `.env.prod` fayliga yig'ib, `env_file` orqali beramiz:

```yaml
  web:
    env_file:
      - ./.env.prod
  database:
    env_file:
      - ./.env.prod.db
```

`.env.prod` (misol, qiymatlarsiz):
```
SECRET_KEY=...
DEBUG=0
DB_HOST=database
DB_NAME=...
DB_USER=...
DB_PASS=...
```

::: warn .env.prod ni hech qachon Git'ga tushirmang
`.env.prod` va `.env.prod.db` ni albatta `.gitignore` va `.dockerignore`ga qo'shing. Ular productionda faqat serverda turadi. Maxfiy kalit Git tarixiga bir marta tushsa — uni "o'chirib" bo'lmaydi, almashtirishga to'g'ri keladi.
:::

## DEBUG o'chiq bo'lsin

Productionda `DEBUG=0` (o'chiq) bo'lishi shart. Debug yoniq bo'lsa, xatolik sahifalarida maxfiy ma'lumot (sozlamalar, yo'llar) foydalanuvchiga ko'rinadi.

## Baza sozlamalari (tuning)

Yuklama katta bo'lsa, PostgreSQL'ni sozlash mumkin — `command` orqali parametrlar beriladi:

```yaml
  database:
    image: postgres:16-alpine
    command:
      - "postgres"
      - "-c"
      - "max_connections=100"
      - "-c"
      - "shared_buffers=1GB"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d db"]
      interval: 10s
      timeout: 5s
      retries: 5
```

Bu ilg'or mavzu — boshida standart sozlama yetarli; yuklama oshganida kerak bo'ladi.

## Resurs limiti

Bitta konteyner butun server resursini yeb qo'ymasin:

```yaml
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 2G
```

## Production tekshiruv ro'yxati

- [ ] `DEBUG=0`;
- [ ] maxfiy ma'lumot `.env.prod`da, Git'da emas;
- [ ] gunicorn/uvicorn (runserver emas);
- [ ] Nginx oldinda, `web` faqat `expose`;
- [ ] baza **named volume**da (ma'lumot yo'qolmasin);
- [ ] `restart: unless-stopped` muhim xizmatlarda;
- [ ] baza uchun `healthcheck`;
- [ ] HTTPS (443, sertifikat).

Keyingi, yakuniy darsda Docker'ning so'nggi qulayliklarini (docker init, compose watch) va keyingi o'rganish yo'lini ko'ramiz.

@test
? Productionda maxfiy ma'lumot qayerda turadi?
+ Alohida `.env.prod` faylida (Git'da emas), `env_file` orqali beriladi
- Compose faylida ochiq
- Kod ichida
- Image'da
> `.env.prod` ni `.gitignore`/`.dockerignore`ga qo'shiladi.

? Productionda `DEBUG` qanday bo'lishi kerak?
+ 0 (o'chiq) — aks holda xato sahifalarida maxfiy ma'lumot ko'rinadi
- 1 (yoniq)
- Farqi yo'q
- Faqat Nginxda
> Debug yoniq bo'lsa xavfsizlik xavfi.

? Maxfiy kalit bir marta Git'ga tushsa nima qilish kerak?
+ Uni almashtirish — tarixdan "o'chirib" bo'lmaydi
- Hech narsa
- Faqat .gitignore qo'shish
- Qayta commit qilish
> Shuning uchun boshidan Git'ga tushirmaslik muhim.

? PostgreSQL parametrlarini compose'da qanday beriladi?
+ `command` orqali (`-c max_connections=100` ...)
- `ports` orqali
- `volumes` orqali
- Berib bo'lmaydi
> Ilg'or mavzu; boshida standart yetarli.

? Resurs limiti (`deploy.resources.limits`) nega?
+ Bitta konteyner butun server resursini yeb qo'ymasligi uchun
- Tezlik uchun
- Image kichraysin uchun
- Port uchun
> Serverni barqaror tutadi.

? Quyidagilardan qaysi biri production tekshiruviga KIRMAYDI?
+ DEBUG=1 yoqilgan bo'lsin
- Baza named volume'da
- gunicorn ishlatilgan
- Maxfiy ma'lumot Git'da emas
> Productionda DEBUG aksincha — **o'chiq** (0) bo'lishi kerak.
@end
