---
title: Dockerfile instruksiyalari
module: Dockerfile
goal: ENV, ARG, EXPOSE, ADD, USER, LABEL, VOLUME instruksiyalarining vazifasini bilish.
---
Birinchi Dockerfile'ni yozdik (FROM, WORKDIR, COPY, RUN, CMD). Endi tez-tez ishlatiladigan qolgan instruksiyalarni ko'rib chiqamiz.

## ENV — muhit o'zgaruvchilari

Image ichida muhit o'zgaruvchisi (environment variable) o'rnatadi:

```dockerfile
ENV NODE_ENV=production
ENV APP_PORT=8000
```

Dastur bu qiymatlarni o'qib ishlaydi (masalan, Python'da `os.environ["APP_PORT"]`).

## ARG — qurilish paytidagi o'zgaruvchi

`ARG` faqat **qurilish paytida** (`docker build`) ishlaydigan o'zgaruvchi:

```dockerfile
ARG VERSION=1.0
```

Qurishda qiymat berish mumkin: `docker build --build-arg VERSION=2.0 -t ilova .`

::: info ENV va ARG farqi
`ARG` — faqat **qurilish paytida** mavjud, tayyor konteynerda yo'q. `ENV` — konteyner **ishlab turganda** ham mavjud. Maxfiy ma'lumot (parol) uchun ikkalasi ham ishonchli emas — buning uchun alohida yo'llar bor (10-mavzu).
:::

## EXPOSE — qaysi port

Konteyner qaysi portda tinglashini **hujjatlaydi**:

```dockerfile
EXPOSE 8000
```

::: warn EXPOSE portni OCHMAYDI
`EXPOSE` faqat "bu konteyner 8000-portda ishlaydi" deb **belgi** qo'yadi — u portni tashqariga ochmaydi. Portni haqiqatan ochish uchun `docker run -p 8000:8000` kerak. `EXPOSE` — hujjatlash va boshqa vositalar uchun ishora, xolos.
:::

## COPY va ADD

Ikkalasi ham fayl nusxalaydi, lekin `ADD` qo'shimcha qila oladi:

- **COPY** — oddiy nusxalash (afzal, chunki aniq va bashoratli);
- **ADD** — nusxalash + tar-arxivni avtomatik ochish + URL'dan yuklash.

Odatda **COPY** ishlating; `ADD` faqat arxivni ochish kerak bo'lganda.

## USER — qaysi foydalanuvchi

Konteyner ichidagi dastur qaysi foydalanuvchi nomidan ishlashini belgilaydi:

```dockerfile
USER app
```

Standart holatda konteyner `root` (to'liq huquq) bilan ishlaydi — bu xavfsizlik uchun yomon. Productionda `root` bo'lmagan foydalanuvchiga o'tish tavsiya etiladi.

## LABEL va VOLUME

- **LABEL** — image'ga meta-ma'lumot (muallif, versiya) qo'shadi:
  ```dockerfile
  LABEL maintainer="Aliyev" version="1.0"
  ```
- **VOLUME** — konteyner ichida ma'lumot saqlanadigan nuqta belgilaydi (7-mavzuda batafsil):
  ```dockerfile
  VOLUME /data
  ```

Keyingi darsda `CMD` va `ENTRYPOINT` farqini — ikkisi tez-tez chalkashadi — aniqlaymiz.

@test
? `ENV` nima qiladi?
+ Image/konteynerga muhit o'zgaruvchisi o'rnatadi (dastur o'qiydi)
- Faqat qurilish paytida ishlaydigan o'zgaruvchi
- Portni ochadi
- Fayl nusxalaydi
> Masalan `ENV APP_PORT=8000`, dastur `os.environ`dan o'qiydi.

? `ARG` va `ENV` farqi nima?
+ ARG faqat qurilish paytida, ENV konteyner ishlaganda ham mavjud
- Ikkalasi bir xil
- ARG ishlaganda, ENV qurilishda
- ARG portni ochadi
> `ARG` tayyor konteynerda yo'q.

? `EXPOSE 8000` nima qiladi?
+ Konteyner 8000-portda ishlashini hujjatlaydi (portni ochmaydi)
- Portni tashqariga ochadi
- Konteynerni ishga tushiradi
- Kutubxona o'rnatadi
> Portni haqiqatan ochish uchun `docker run -p` kerak.

? `COPY` va `ADD` orasida qaysi biri odatda afzal?
+ COPY — aniq va bashoratli; ADD faqat arxiv ochish kerak bo'lganda
- ADD doim afzal
- Ikkalasi bir xil
- Hech biri
> `ADD` tar ochadi va URL'dan yuklaydi, lekin kamroq bashoratli.

? `USER app` nega muhim?
+ Konteynerni root o'rniga oddiy foydalanuvchi bilan ishlatish — xavfsizroq
- Portni ochadi
- Kutubxona o'rnatadi
- Image hajmini kamaytiradi
> Standartda konteyner root bilan ishlaydi — productionda buni almashtirish afzal.

? `LABEL` nima qo'shadi?
+ Image'ga meta-ma'lumot (muallif, versiya)
- Yangi port
- Yangi konteyner
- Kutubxona
> Masalan `LABEL maintainer="Aliyev"`.
@end
