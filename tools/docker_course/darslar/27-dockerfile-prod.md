---
title: Production uchun image (gunicorn)
module: Productionga chiqarish
goal: Development va production farqini, gunicorn'li Dockerfile.prod va multi-stage build g'oyasini tushunish.
---
Shu paytgacha loyihani **development** (ishlab chiqish) rejimida ishlatdik. Productionda (haqiqiy serverda) sozlamalar boshqacha bo'lishi kerak: tezroq, xavfsizroq, barqarorroq.

## Development va production farqi

| | Development | Production |
|---|---|---|
| Server | `runserver` / `python main.py` | gunicorn / uvicorn |
| Kod | bind mount (`./app:/app`) | image ichida (COPY) |
| Debug | yoqiq | o'chiq |
| Qayta yuklash | avtomatik | yo'q |
| Fayllar | to'g'ridan | Nginx orqali |

Development serveri (`runserver`) bitta so'rovni bir vaqtda yomon uddalaydi va xavfsizlik uchun mo'ljallanmagan. Productionda **gunicorn** (yoki uvicorn) kabi haqiqiy server ishlatiladi.

## Dockerfile.prod

Production uchun alohida Dockerfile (odatda `Dockerfile.prod`) yoziladi:

```dockerfile
FROM python:3.12-slim

# gunicorn uchun muhit
ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# root emas — xavfsizlik uchun oddiy foydalanuvchi
RUN useradd -m app && chown -R app /app
USER app

EXPOSE 8000
CMD ["gunicorn", "loyiha.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Farqlar: kod **COPY** bilan image ichiga olinadi (bind mount yo'q), `gunicorn` ishlatiladi, `USER app` bilan root'dan chiqiladi, `--no-cache-dir` bilan image kichraytiriladi.

## Multi-stage build (image'ni kichraytirish)

Ba'zan image'ni qurishda qo'shimcha vositalar (compiler) kerak, lekin ular **tayyor** image'da keraksiz. **Multi-stage build** — bir bosqichda quramiz, ikkinchisiga faqat natijani olamiz:

```dockerfile
# 1-bosqich: qurish
FROM python:3.12 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# 2-bosqich: yakuniy (yengil) image
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .
CMD ["gunicorn", "loyiha.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Natijada yakuniy image'da faqat kerakli narsa qoladi — hajmi ancha kichik.

::: info prod compose'da alohida Dockerfile
Production compose faylida qaysi Dockerfile ishlatilishini ko'rsatish mumkin:
```yaml
  web:
    build:
      context: .
      dockerfile: Dockerfile.prod
    command: gunicorn loyiha.wsgi:application --bind 0.0.0.0:8000
```
:::

Keyingi darsda **Nginx** ni oldinga qo'yib, static fayllar va HTTPS'ni sozlaymiz.

@test
? Productionda nega `runserver` o'rniga gunicorn ishlatiladi?
+ runserver sekin va xavfsiz emas; gunicorn haqiqiy, barqaror server
- gunicorn kodni qisqartiradi
- runserver Linuxda ishlamaydi
- Farqi yo'q
> Development serveri production uchun mo'ljallanmagan.

? Production image'da kod qanday joylashadi?
+ COPY bilan image ichiga olinadi (bind mount emas)
- Doim bind mount bilan
- Internetdan yuklanadi
- Umuman olinmaydi
> Development'da bind mount, productionda COPY.

? `USER app` (root emas) nega kerak?
+ Xavfsizlik — konteyner to'liq huquqli root bilan ishlamasin
- Tezlik uchun
- Image kattalashsin uchun
- Port ochish uchun
> Root bilan ishlash xavfli.

? Multi-stage build nima beradi?
+ Qurish vositalarini ajratib, yakuniy image'ni kichik qiladi
- Ikkita konteyner yaratadi
- Internetni tezlashtiradi
- Portni ikkilantiradi
> Bir bosqichda quramiz, ikkinchisiga faqat natija olinadi.

? Compose'da aniq Dockerfile'ni qanday ko'rsatasiz?
+ `build: { context: ., dockerfile: Dockerfile.prod }`
- `image: Dockerfile.prod`
- `command: Dockerfile.prod`
- Ko'rsatib bo'lmaydi
> Shunda prod uchun alohida Dockerfile ishlatiladi.

? `pip install --no-cache-dir` nega?
+ Keshni saqlamay, image hajmini kichraytirish uchun
- Tezroq o'rnatish uchun
- Internet uchun
- Xavfsizlik uchun
> Yakuniy image'da keshni saqlash shart emas.
@end
