---
title: env, healthcheck va restart
module: Ko'p-konteynerli loyiha
goal: Muhit o'zgaruvchilarni .env orqali berish, healthcheck va restart siyosati bilan loyihani barqaror qilish.
---
Loyihamiz ishlaydi, lekin uni **barqaror va xavfsiz** qilish kerak: maxfiy ma'lumotni ajratish, baza tayyorligini kutish va yiqilgan konteynerni avtomatik ko'tarish. Shu uch narsani ko'ramiz.

## .env fayli — maxfiy ma'lumotni ajratish

Hozirgacha parollarni to'g'ridan-to'g'ri compose faylida yozdik. Bu yomon: fayl Git'ga tushsa, parollar oshkor bo'ladi. Yechim — **`.env`** fayli:

`.env`:
```
DB_NAME=db
DB_USER=user
DB_PASS=juda-maxfiy-parol
```

`docker-compose.yml`da ularni o'zgaruvchi bilan ishlatamiz:

```yaml
  database:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASS}
```

Compose `.env` ni avtomatik o'qiydi va `${DB_NAME}` o'rniga qiymatni qo'yadi. **`.env` ni `.gitignore` va `.dockerignore`ga qo'shing** — u hech qachon Git yoki image'ga tushmasin.

::: info env_file: butun faylni berish
Bitta xizmatga `.env`dagi barcha o'zgaruvchilarni birdaniga berish uchun `env_file` ishlatiladi:
```yaml
  web:
    env_file:
      - ./.env
```
Bu har bir o'zgaruvchini alohida yozishdan qulayroq.
:::

## healthcheck — xizmat tayyorligini kutish

`depends_on` faqat boshlanish tartibini beradi, lekin baza **so'rovga shay**ligini kafolatlamaydi. `healthcheck` — xizmat "sog'lom"ligini muntazam tekshiradi:

```yaml
  database:
    image: postgres:16-alpine
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d db"]
      interval: 10s
      timeout: 5s
      retries: 5
```

`pg_isready` — PostgreSQL tayyormi deb tekshiradigan buyruq. Endi web xizmatni baza **tayyor bo'lguncha** kuttirish mumkin:

```yaml
  web:
    depends_on:
      database:
        condition: service_healthy
```

Endi `web` baza **haqiqatan tayyor** bo'lgandagina ishga tushadi — "baza hali tayyor emas" xatolari yo'qoladi.

## restart — avtomatik qayta ko'tarish

Konteyner yiqilsa, uni avtomatik qayta ishga tushirish:

```yaml
    restart: unless-stopped
```

Variantlar:
- **no** (standart) — qayta ko'tarilmaydi;
- **unless-stopped** — yiqilsa ko'tariladi, lekin qo'lda to'xtatsangiz — yo'q (ko'p ishlatiladi);
- **always** — har doim ko'tariladi;
- **on-failure** — faqat xato bilan yiqilganda.

::: warn Resurs limiti
Katta loyihada bitta konteyner butun server xotirasini yeb qo'ymasligi uchun limit qo'yish mumkin:
```yaml
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 2G
```
Bu baza yoki og'ir xizmatni cheklab, serverni barqaror tutadi.
:::

Keyingi mavzuda loyihani **productionga** chiqaramiz: gunicorn, Nginx va xavfsiz sozlamalar.

@test
? Nega parollarni compose fayliga to'g'ridan-to'g'ri yozmaslik kerak?
+ Fayl Git'ga tushsa parollar oshkor bo'ladi — `.env`da ajratish kerak
- Compose o'qiy olmaydi
- Juda uzun bo'ladi
- Docker ruxsat bermaydi
> `.env` ni `.gitignore`/`.dockerignore`ga qo'shiladi.

? Compose `${DB_PASS}` o'rniga qiymatni qayerdan oladi?
+ `.env` faylidan (avtomatik o'qiydi)
- Internetdan
- Dockerfile'dan
- Image'dan
> Compose `.env` ni avtomatik o'qiydi.

? `healthcheck` nima uchun kerak?
+ Xizmat (masalan baza) so'rovga tayyorligini tekshirish uchun
- Portni ochish uchun
- Image hajmini kamaytirish uchun
- Loglarni ko'rish uchun
> `depends_on` faqat boshlanish tartibini beradi, tayyorlikni emas.

? `condition: service_healthy` nima qiladi?
+ Web'ni baza healthcheck'i "sog'lom" deb tasdiqlaguncha kuttiradi
- Web'ni darhol ishga tushiradi
- Bazani o'chiradi
- Portni ochadi
> "Baza hali tayyor emas" xatolari yo'qoladi.

? `restart: unless-stopped` nima qiladi?
+ Konteyner yiqilsa ko'taradi, lekin qo'lda to'xtatsangiz — yo'q
- Har doim, hatto qo'lda to'xtatsangiz ham ko'taradi
- Hech qachon ko'tarmaydi
- Konteynerni o'chiradi
> `always` esa qo'lda to'xtatganda ham ko'taradi.

? `deploy.resources.limits` nima uchun?
+ Konteyner xotira/CPU'ni cheklab, serverni barqaror tutish uchun
- Portni ochish uchun
- Image yuklash uchun
- Parol saqlash uchun
> Bitta konteyner butun resursni yeb qo'ymaydi.
@end
