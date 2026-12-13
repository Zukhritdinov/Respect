---
title: So'nggi qulayliklar va keyingi qadam
module: Productionga chiqarish
goal: `docker init`, `docker compose watch` kabi yangi qulayliklarni bilish va keyingi o'rganish yo'nalishini belgilash.
---
Kursning yakuniy darsiga keldik. Docker'ning yangi qulayliklarini va bundan keyin nimani o'rganish kerakligini ko'ramiz.

## docker init — avtomatik boshlash

Yangi loyihada Dockerfile va compose faylni qo'lda yozish o'rniga Docker o'zi yordam beradi:

```bash
docker init
```

U loyihangizni ko'rib (Python, Node, Go...), savollar beradi va siz uchun `Dockerfile`, `.dockerignore` va `compose.yaml` ning boshlang'ich variantini yaratadi. Keyin uni o'z ehtiyojingizga moslaysiz. Yangi loyihani tez boshlash uchun qulay.

## docker compose watch — avtomatik yangilash

Development'da kodni o'zgartir ganda konteynerni qo'lda qayta ko'tarish zerikarli. `watch` buni avtomatlashtiradi:

```bash
docker compose watch
```

U fayllarni kuzatadi va o'zgarishda konteynerni avtomatik yangilaydi (yoki qayta quradi). `compose.yaml`da qaysi fayllar kuzatilishini belgilaysiz. Bu bind mount'ga o'xshash, lekin aniqroq boshqariladi.

## Qisqa takrorlash — nimani o'rgandik

- **Nega Docker** — "works on my machine" muammosi, konteyner vs VM;
- **Image va Container** — chizma va jonli nusxa, qatlamlar;
- **Buyruqlar** — run, ps, exec, logs, images, pull/push, prune;
- **Dockerfile** — o'z image'ingizni qurish, kesh, `.dockerignore`;
- **Volumes** — ma'lumotni saqlash;
- **Network** — konteynerlarni nom orqali bog'lash;
- **Compose** — butun loyihani bitta fayl va bitta buyruq bilan;
- **Production** — gunicorn, Nginx, maxfiylik, healthcheck.

## Keyingi qadam

Docker bitta serverda ajoyib. Lekin loyiha o'ssa va **ko'p serverda** ishlashi, avtomatik masshtablanishi kerak bo'lsa — **orkestratsiya** vositalari kiradi:

- **Docker Swarm** — Docker'ning o'z, oddiyroq orkestratori;
- **Kubernetes (k8s)** — sanoat standarti; ko'p serverda yuzlab konteynerni boshqaradi, avtomatik tiklaydi va masshtablaydi.

Bular — keyingi bosqich. Ammo ularga o'tishdan oldin Docker'ni mustahkam bilish shart — bu kursda aynan shuni qildingiz.

::: info Mashq qiling
Eng yaxshi o'rganish — amaliyot. O'z loyihangiz (masalan FastAPI yoki Django) uchun Dockerfile va `docker-compose.yml` yozib, uni to'liq ishga tushiring: web + baza + Redis. Keyin uni serverga chiqaring. Shundagina bilim mustahkamlanadi.
:::

Tabriklaymiz — Docker kursini yakunladingiz! Endi "mening kompyuterimda ishlayotgandi" muammosi siz uchun tarixda qoldi. 🐳

@test
? `docker init` nima qiladi?
+ Loyihani ko'rib, Dockerfile/.dockerignore/compose ning boshlang'ich variantini yaratadi
- Konteynerni o'chiradi
- Docker'ni o'rnatadi
- Image yuklaydi
> Yangi loyihani tez boshlash uchun qulay.

? `docker compose watch` nima qiladi?
+ Fayllar o'zgarishini kuzatib, konteynerni avtomatik yangilaydi
- Loglarni ko'rsatadi
- Volume o'chiradi
- Portni ochadi
> Development'da qo'lda qayta ko'tarishni avtomatlashtiradi.

? Loyiha ko'p serverda ishlashi va avtomatik masshtablanishi kerak bo'lsa, nima kiradi?
+ Orkestratsiya (Docker Swarm yoki Kubernetes)
- Yangi Dockerfile
- Katta volume
- Faqat Nginx
> Docker bitta serverda; ko'p server uchun orkestratsiya.

? Kubernetes (k8s) nima?
+ Ko'p serverda yuzlab konteynerni boshqaradigan sanoat standarti orkestrator
- Ma'lumotlar bazasi
- Dasturlash tili
- Image registry
> Avtomatik tiklaydi va masshtablaydi.

? Docker'ni o'rgangach, orkestratsiyaga o'tishdan oldin nima muhim?
+ Docker asoslarini mustahkam bilish
- Darhol k8s'ga o'tish
- Docker'ni unutish
- Faqat Swarm ishlatish
> Mustahkam asos — keyingi bosqichning poydevori.

? Bilimni mustahkamlashning eng yaxshi yo'li qaysi?
+ O'z loyihangiz uchun Dockerfile + compose yozib, to'liq ishga tushirish
- Faqat nazariyani o'qish
- Videolarni ko'rish
- Hech narsa qilmaslik
> Amaliyot — eng yaxshi o'rganish.
@end
