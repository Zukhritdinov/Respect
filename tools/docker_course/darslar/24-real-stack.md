---
title: Web + Postgres + pgAdmin
module: Ko'p-konteynerli loyiha
goal: Real loyiha asosini — web-ilova, PostgreSQL va pgAdmin — bitta compose faylida yig'ish.
---
Endi haqiqiy loyihani qadam-baqadam yig'amiz. Bu mavzuda web-ilova (Django/FastAPI), ma'lumotlar bazasi va uni boshqarish uchun **pgAdmin** ni birlashtiramiz.

## pgAdmin nima

**pgAdmin** — PostgreSQL uchun brauzerda ishlaydigan grafik boshqaruv vositasi. Uni alohida konteyner sifatida ko'tarib, bazani qulay ko'rish, so'rov yozish, jadvallarni tekshirishda ishlatamiz.

## docker-compose.yml

```yaml
services:
  web:
    build: .
    container_name: web_app
    ports:
      - "8000:8000"
    volumes:
      - ./app:/app
    environment:
      DB_HOST: database
      DB_NAME: db
      DB_USER: user
      DB_PASS: pass
    command: sh -c "python manage.py runserver 0.0.0.0:8000"
    depends_on:
      - database

  database:
    container_name: database
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: db
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - db-data:/var/lib/postgresql/data
    restart: unless-stopped

  pgadmin:
    container_name: pgadmin
    image: dpage/pgadmin4:latest
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@admin.com
      PGADMIN_DEFAULT_PASSWORD: pass
    ports:
      - "5050:80"
    depends_on:
      - database

volumes:
  db-data:
```

## Qismlarni tushunamiz

- **web** — `build: .` orqali o'z Dockerfile'idan quriladi; `command` ilovani ishga tushiradi; `./app:/app` bind mount — kodni tahrirlasangiz konteynerda ham yangilanadi (development uchun qulay).
- **database** — tayyor `postgres` image; ma'lumot `db-data` volume'da saqlanadi; `restart: unless-stopped` — konteyner yiqilsa avtomatik qayta ko'tariladi.
- **pgadmin** — brauzerda `http://localhost:5050` da ochiladi; bazaga `database` nomi (xizmat nomi) orqali ulanadi.

::: info pgAdmin'dan bazaga ulanish
pgAdmin ochilganda yangi server qo'shasiz: **Host** = `database` (xizmat nomi, chunki bir tarmoqda), **Port** = `5432`, **User/Password** = compose'dagi `POSTGRES_USER`/`POSTGRES_PASSWORD`. `localhost` emas — `database`, chunki pgAdmin konteyner ichidan bazaga ulanadi.
:::

## Ishga tushirish

```bash
docker compose up -d --build
docker compose ps        # uchala xizmat Up bo'lishi kerak
docker compose logs -f web
```

::: warn container_name — ixtiyoriy
`container_name` konteynerga aniq nom beradi. Ammo u bo'lsa, bitta xizmatni bir nechta nusxada (scale) ishga tushirib bo'lmaydi — chunki nom bitta bo'lishi kerak. Oddiy loyihada qulay, lekin masshtablashda olib tashlanadi.
:::

Keyingi darsda bu loyihaga **Redis** va **Celery** (fon vazifalar) qo'shamiz.

@test
? pgAdmin nima uchun ishlatiladi?
+ PostgreSQL'ni brauzerda grafik ko'rish va boshqarish uchun
- Kodni ishga tushirish uchun
- Image qurish uchun
- Fayl saqlash uchun
> Alohida konteyner; `localhost:5050` da ochiladi.

? pgAdmin'dan bazaga ulanganda Host maydoniga nima yoziladi?
+ database (xizmat nomi) — localhost emas
- localhost
- 127.0.0.1
- internet manzili
> pgAdmin konteyner ichidan ulangani uchun xizmat nomini ishlatadi.

? `restart: unless-stopped` nima qiladi?
+ Konteyner yiqilsa avtomatik qayta ko'taradi (qo'lda to'xtatilmasa)
- Konteynerni o'chiradi
- Portni yopadi
- Volume yaratadi
> Baza kabi muhim xizmatlar uchun foydali.

? `./app:/app` bind mount nega development'da qulay?
+ Kodni tahrirlasangiz konteynerda ham darhol yangilanadi
- Image hajmini kamaytiradi
- Internetni tezlashtiradi
- Portni ochadi
> Qayta qurmasdan o'zgarish ko'rinadi.

? `web`dagi `DB_HOST: database` nega `database`?
+ `database` — compose'dagi baza xizmatining nomi (bir tarmoqda)
- Tasodifiy nom
- Tashqi server
- Fayl nomi
> Compose xizmat nomini IP'ga aylantiradi.

? `container_name` ishlatishning kamchiligi nima?
+ Bitta xizmatni bir nechta nusxada (scale) ishga tushirib bo'lmaydi
- Konteyner sekinlashadi
- Image kattalashadi
- Internet uziladi
> Nom bitta bo'lishi kerak; masshtablashda olib tashlanadi.
@end
