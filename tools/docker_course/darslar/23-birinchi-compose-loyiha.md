---
title: Birinchi Compose loyiha
module: Docker Compose
goal: Web-ilova va ma'lumotlar bazasini bitta docker-compose.yml bilan to'liq ishga tushirish.
---
Nazariyani ko'rdik — endi haqiqiy, ishlaydigan loyihani to'liq yig'amiz: **Python web-ilova + PostgreSQL**, bitta fayl va bitta buyruq bilan.

## Loyiha tuzilmasi

```
loyiha/
├── app/
│   ├── main.py
│   └── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## Dockerfile (web-ilova uchun)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app/requirements.txt .
RUN pip install -r requirements.txt
COPY app/ .
CMD ["python", "main.py"]
```

## docker-compose.yml

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      DB_HOST: database
      DB_NAME: db
      DB_USER: user
      DB_PASS: pass
    depends_on:
      - database

  database:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: db
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - db-data:/var/lib/postgresql/data

volumes:
  db-data:
```

## Ishga tushirish

Loyiha papkasida:

```bash
docker compose up --build
```

Docker quyidagilarni qiladi:

1. `web` uchun image'ni Dockerfile'dan quradi;
2. `postgres:16-alpine` image'ini yuklaydi;
3. ikkisini **bitta tarmoqqa** qo'yadi;
4. `database` so'ng `web` ni ishga tushiradi;
5. `db-data` volume'ni yaratadi.

Brauzerda `http://localhost:8000` — ilova ishlaydi va `database` nomi orqali bazaga ulanadi.

::: info E'tibor: DB_HOST — xizmat nomi
`web` ning `DB_HOST: database` sozlamasida `database` — bu compose'dagi **baza xizmatining nomi**. Compose uni to'g'ri IP'ga aylantiradi. Agar xizmat nomini `postgres_db` deb qo'ysangiz, `DB_HOST` ham `postgres_db` bo'lishi kerak.
:::

## Kundalik ish

```bash
docker compose up -d        # fonda ishga tushirish
docker compose logs -f web  # web loglarini kuzatish
docker compose exec database psql -U user -d db   # bazaga kirish
docker compose down         # to'xtatish (ma'lumot saqlanadi)
```

::: warn Faqat baza Volume bilan
Diqqat qiling: `database` xizmatida `db-data` volume bor, `web`da yo'q. Chunki **baza ma'lumotni saqlaydi**, web-ilova esa holatsiz (stateless) — uni istalgan paytda qayta ko'tarish mumkin. Ma'lumot saqlaydigan xizmatga Volume bering, qolganlariga shart emas.
:::

Keyingi mavzuda real, ko'proq xizmatli loyihani (web + baza + pgAdmin + Redis + Celery) yig'amiz.

@test
? `build: .` web xizmatida nima qiladi?
+ Shu papkadagi Dockerfile'dan web image'ini quradi
- Tayyor image yuklaydi
- Portni ochadi
- Volume yaratadi
> Baza esa tayyor `image: postgres`dan keladi.

? `DB_HOST: database` dagi `database` nima?
+ Compose'dagi baza xizmatining nomi (Compose uni IP'ga aylantiradi)
- Tashqi internet manzili
- Fayl nomi
- Parol
> Xizmat nomini o'zgartirsangiz, DB_HOST ham o'zgaradi.

? `docker compose up --build` nega `--build` bilan?
+ Avval image'ni qayta qurib, so'ng ishga tushirish uchun
- Volume'ni o'chirish uchun
- Portni yopish uchun
- Loglarni ko'rish uchun
> Kod/Dockerfile o'zgargach kerak bo'ladi.

? Nega `database`da Volume bor, `web`da yo'q?
+ Baza ma'lumot saqlaydi; web stateless — qayta ko'tarilsa ham ma'lumoti yo'q
- Tasodifan
- web'ga ruxsat yo'q
- Volume faqat bazada ishlaydi
> Ma'lumot saqlaydigan xizmatga Volume beriladi.

? `docker compose down` (bayroqsiz) ma'lumotga nima qiladi?
+ Saqlaydi — volume'lar o'chmaydi
- Hamma ma'lumotni o'chiradi
- Image'ni o'chiradi
- Hech narsa ishlamaydi
> Ma'lumotni o'chirish uchun `down -v` kerak.

? `docker compose exec database psql -U user -d db` nima qiladi?
+ database konteyneri ichida psql bilan bazaga kiradi
- Yangi baza yaratadi
- Web'ni qayta quradi
- Volume o'chiradi
> `exec` ishlab turgan konteyner ichida buyruq bajaradi.
@end
