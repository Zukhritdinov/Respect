---
title: Compose fayl va buyruqlari
module: Docker Compose
goal: docker-compose.yml ning asosiy kalitlari va `up/down/build/ps/logs/exec` buyruqlarini bilish.
---
Compose nega kerakligini ko'rdik. Endi `docker-compose.yml`ning asosiy qismlarini va kundalik buyruqlarini batafsil o'rganamiz.

## Fayl tuzilmasi

```yaml
services:              # xizmatlar (konteynerlar)
  web:
    build: .           # shu papkadagi Dockerfile'dan quriladi
    ports:
      - "8000:8000"    # host:container
    environment:       # muhit o'zgaruvchilari
      DB_HOST: database
    depends_on:        # avval nima ishga tushsin
      - database
    volumes:
      - ./app:/app     # bind mount (kod)

  database:
    image: postgres:16 # tayyor image'dan
    environment:
      POSTGRES_PASSWORD: pass
    volumes:
      - db-data:/var/lib/postgresql/data

volumes:               # named volume'lar
  db-data:
```

## Asosiy kalitlar

- **services** — loyihadagi har bir konteyner (xizmat). Har birining nomi (web, database) tarmoq ichida uning manzili bo'ladi.
- **build** — xizmat o'z Dockerfile'idan quriladi (`build: .`).
- **image** — tayyor image ishlatiladi (`image: postgres:16`).
- **ports** — `"host:container"` port mapping.
- **environment** — muhit o'zgaruvchilari.
- **depends_on** — ishga tushish tartibi (avval `database`, keyin `web`).
- **volumes** — ma'lumot saqlash (named volume yoki bind mount).

::: warn depends_on "tayyor" degani emas
`depends_on` faqat ishga tushish **tartibini** kafolatlaydi — ya'ni `database` konteyneri `web`dan oldin **boshlanadi**. Lekin baza **to'liq tayyor** (so'rov qabul qilishga shay) bo'lganini kafolatlamaydi. Baza "tayyor"ligini kutish uchun `healthcheck` ishlatiladi (10-mavzu).
:::

## Asosiy buyruqlar

```bash
docker compose up              # ishga tushiradi (loglar ekranda)
docker compose up -d           # fonda ishga tushiradi
docker compose down            # to'xtatadi va o'chiradi
docker compose down -v         # volume'lar bilan birga o'chiradi (ma'lumot ketadi!)
docker compose build           # image'larni qayta quradi
docker compose ps              # loyihadagi konteynerlar holati
docker compose logs            # barcha xizmatlar loglari
docker compose logs -f web     # faqat web, jonli
docker compose exec web bash   # web konteyneri ichiga kirish
docker compose restart web     # bitta xizmatni qayta yoqish
```

::: info up --build
Kodni yoki Dockerfile'ni o'zgartirsangiz, `docker compose up --build` deng — u avval image'ni qayta quradi, so'ng ishga tushiradi. Oddiy `up` eski image'ni ishlatishi mumkin.
:::

::: warn down -v ehtiyotkorlik
`docker compose down -v` — konteynerlar bilan birga **volume'larni ham** o'chiradi, ya'ni **baza ma'lumoti yo'qoladi**. Oddiy `down` volume'larni saqlaydi. `-v` ni faqat ataylab ma'lumotni tozalamoqchi bo'lganda ishlating.
:::

Keyingi darsda real birinchi compose loyihani (web + baza) to'liq yig'amiz.

@test
? `services` bo'limida nima yoziladi?
+ Loyihadagi har bir konteyner (xizmat) va uning sozlamasi
- Faqat portlar
- Faqat volume'lar
- Python kodi
> Har xizmat nomi tarmoqda uning manzili bo'ladi.

? `build: .` va `image: postgres:16` farqi nima?
+ build — o'z Dockerfile'idan quradi; image — tayyor image ishlatadi
- Ikkalasi bir xil
- build tayyor image, image quradi
- Ikkalasi portni ochadi
> O'z ilovangiz — build; tayyor xizmat (baza) — image.

? `depends_on` nimani kafolatlaydi?
+ Ishga tushish tartibini (xizmat oldin boshlanadi), lekin "to'liq tayyor"ligini emas
- Baza so'rovga shayligini
- Portni ochilishini
- Kodning to'g'riligini
> To'liq tayyorlik uchun `healthcheck` kerak.

? `docker compose down -v` nima qiladi?
+ Konteynerlarni va volume'larni o'chiradi — baza ma'lumoti yo'qoladi
- Faqat to'xtatadi
- Image yuklaydi
- Volume'larni saqlaydi
> Oddiy `down` volume'larni saqlaydi; `-v` ehtiyotkorlik talab qiladi.

? Kodni o'zgartirgach image'ni qayta qurib ishga tushirish uchun?
+ docker compose up --build
- docker compose up
- docker compose ps
- docker compose logs
> Oddiy `up` eski image'ni ishlatishi mumkin.

? Bitta xizmat (web) ichiga kirish buyrug'i?
+ docker compose exec web bash
- docker compose up web
- docker compose build web
- docker compose ps web
> `exec ... bash` (yoki `sh`) konteyner ichiga kiritadi.
@end
