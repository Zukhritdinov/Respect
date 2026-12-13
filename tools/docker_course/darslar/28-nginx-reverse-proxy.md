---
title: Nginx reverse proxy
module: Productionga chiqarish
goal: Nginx'ni oldinga qo'yib, so'rovlarni ilovaga yo'naltirish, static/media fayllar va 80/443 portlarini tushunish.
---
Productionda ilova to'g'ridan-to'g'ri foydalanuvchiga ochilmaydi — oldiga **Nginx** qo'yiladi. Nega va qanday qilishني ko'ramiz.

## Nginx nega kerak

**Nginx** — tez va ishonchli web-server. Productionda u **reverse proxy** bo'lib ishlaydi: foydalanuvchidan so'rovni qabul qiladi va orqadagi ilovaga (gunicorn) uzatadi. Uning foydasi:

- **static/media fayllar** (rasm, CSS, JS) ni gunicorn'dan ko'ra ancha tez beradi;
- **HTTPS** (443-port, SSL sertifikat) ni boshqaradi;
- bir nechta ilova nusxasiga **yukni taqsimlaydi** (load balancing);
- orqadagi ilovani to'g'ridan-to'g'ri internetga ochmaydi — xavfsizroq.

## Oqim

```
Foydalanuvchi  →  Nginx (80/443)  →  gunicorn (web, 8000)
                     ↓
              static/media fayllar (to'g'ridan)
```

## Compose'da Nginx

```yaml
  web:
    build:
      context: .
      dockerfile: Dockerfile.prod
    command: gunicorn loyiha.wsgi:application --bind 0.0.0.0:8000
    expose:
      - 8000                       # faqat ichki tarmoqqa
    volumes:
      - static_volume:/app/staticfiles
      - media_volume:/app/mediafiles
    env_file:
      - ./.env.prod
    depends_on:
      - database

  nginx:
    build: ./nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - static_volume:/app/staticfiles
      - media_volume:/app/mediafiles
    depends_on:
      - web

volumes:
  static_volume:
  media_volume:
```

## expose va ports farqi

- **ports** (`"80:80"`) — portni **tashqariga** (internetga) ochadi. Nginx shunday.
- **expose** (`8000`) — portni faqat **ichki tarmoqqa** ko'rsatadi, tashqariga emas. `web` shunday: unga faqat Nginx kirsin, foydalanuvchi to'g'ridan emas.

::: info Umumiy volume orqali static
`web` static fayllarni `static_volume`ga yozadi, Nginx esa **shu volume**ni o'qiydi. Ya'ni ikki konteyner bitta volume orqali fayl bo'lishadi: ilova fayllarni tayyorlaydi, Nginx ularni tez tarqatadi.
:::

::: warn HTTPS uchun sertifikat
443-port (HTTPS) uchun SSL sertifikat kerak. Uni odatda **Let's Encrypt** (bepul) orqali olinadi va Nginx konteyneriga volume bilan ulanadi. Sertifikatni ham `.gitignore`ga qo'shing — u maxfiy.
:::

Bu darsda Nginx konfiguratsiyasining o'zi (`nginx.conf`) ko'rsatilmadi — u loyihaga qarab farq qiladi. Keyingi darsda production sozlamalarini (baza, maxfiylik, resurs) yakunlaymiz.

@test
? Nginx production'da qanday rol o'ynaydi?
+ Reverse proxy — so'rovni qabul qilib orqadagi ilovaga uzatadi
- Ma'lumotlar bazasi
- Celery navbati
- Image registry
> Static beradi, HTTPS boshqaradi, ilovani to'g'ridan ochmaydi.

? `ports: "80:80"` va `expose: 8000` farqi nima?
+ ports tashqariga ochadi; expose faqat ichki tarmoqqa ko'rsatadi
- Ikkalasi bir xil
- expose tashqariga, ports ichki
- Ikkalasi volume
> `web` expose bilan — faqat Nginx kirsin.

? Static fayllar web va Nginx orasida qanday bo'linadi?
+ Umumiy volume orqali — web yozadi, Nginx o'qiydi
- Internet orqali
- Har safar nusxalanadi
- Bo'linmaydi
> `static_volume` ikkala konteynerga ulanadi.

? Nega `web` ni to'g'ridan-to'g'ri internetga ochmaymiz?
+ Xavfsizroq — faqat Nginx u bilan gaplashadi
- web sekin
- web Linuxda ishlamaydi
- Majburiy emas
> Reverse proxy orqali kirish xavfsizroq.

? 443-port nima uchun?
+ HTTPS (SSL sertifikat bilan xavfsiz ulanish)
- Ma'lumotlar bazasi
- Celery
- Static fayllar
> Sertifikat odatda Let's Encrypt'dan.

? Nginx static fayllarni gunicorn'dan ko'ra nega tez beradi?
+ Nginx aynan fayl tarqatishga mo'ljallangan tez web-server
- gunicorn fayl bera olmaydi
- Internet tezroq bo'ladi
- Static fayllar kichik
> Shuning uchun static'ni Nginx uzatadi.
@end
