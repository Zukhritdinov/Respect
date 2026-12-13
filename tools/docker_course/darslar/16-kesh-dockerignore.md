---
title: Qatlam keshi va .dockerignore
module: Dockerfile
goal: Qatlam keshi qanday ishlashini, instruksiyalar tartibini va `.dockerignore` bilan image'ni tez va kichik qilishni bilish.
---
Dockerfile'ni yozishni bildik. Endi image'ni **tez quriladigan va kichik** qilishning ikki muhim usulini ko'ramiz: qatlam keshi va `.dockerignore`.

## Qatlam keshi (layer cache)

Har bir Dockerfile instruksiyasi (FROM, COPY, RUN...) alohida **qatlam** hosil qiladi. Docker qurishda har bir qatlamni **keshlaydi**. Keyingi qurishda, agar qatlam va undan oldingilari o'zgarmagan bo'lsa — Docker uni qayta qurmaydi, keshdan oladi.

Muhim qoida: **bir qatlam o'zgarsa, undan keyingi barcha qatlamlar qayta quriladi.**

## Tartib muhim

Shuning uchun **kam o'zgaradigan narsalarni yuqoriga, tez-tez o'zgaradiganlarni pastga** yozish kerak. Yomon tartib:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .                      # kod — tez-tez o'zgaradi
RUN pip install -r requirements.txt
```

Bu yerda kodning har o'zgarishi `COPY . .` qatlamini buzadi va `pip install` **har safar** qaytadan ishlaydi — sekin.

To'g'ri tartib:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .        # kam o'zgaradi
RUN pip install -r requirements.txt   # keshlanadi
COPY . .                       # kod — eng oxirida
```

Endi faqat kod o'zgarsa, `pip install` **keshdan** olinadi — qurish bir necha soniyada tugaydi.

::: info Shuning uchun requirements alohida
13-darsda `COPY requirements.txt` ni `COPY . .` dan oldin yozganimizning sababi shu: kutubxonalar kamroq o'zgaradi, kod ko'proq. Ularni alohida qatlamga ajratsak, kesh ishlaydi.
:::

## .dockerignore

`COPY . .` joriy papkadagi **hamma narsani** nusxalaydi — jumladan keraksiz va og'ir narsalarni ham (`.git`, `node_modules`, `__pycache__`, `.env`). Bu image'ni kattalashtiradi va maxfiy fayllarni (`.env`) image'ga tiqib qo'yishi mumkin.

`.dockerignore` fayli (Dockerfile yonida) nimani nusxalaMASlikni belgilaydi:

```
.git
__pycache__
*.pyc
.env
node_modules
venv
```

Bu `.gitignore`ga o'xshaydi, lekin Docker uchun.

::: warn .env ni albatta qo'shing
Maxfiy ma'lumot (`.env`, parollar) image'ga tushib qolmasligi uchun ularni `.dockerignore`ga yozing. Aks holda image'ni Docker Hub'ga yuklaganda maxfiy ma'lumot ham tarqalib ketadi.
:::

## Yengil asos image

Image kichik bo'lishi uchun **yengil asos** tanlang: `python:3.12-slim` (to'liq `python:3.12`dan ancha kichik) yoki `alpine` asosidagilar. Kichik image tez yuklanadi va kam joy egallaydi.

Shu bilan Dockerfile mavzusini yakunladik. Keyingi mavzuda **Volumes** — ma'lumotni saqlashni boshlaymiz.

@test
? Qatlam keshining asosiy qoidasi nima?
+ Bir qatlam o'zgarsa, undan keyingi barcha qatlamlar qayta quriladi
- Hamma qatlam har safar qayta quriladi
- Kesh umuman ishlamaydi
- Faqat oxirgi qatlam quriladi
> Shuning uchun tartib muhim.

? Dockerfile'da nimani yuqoriga yozish kerak?
+ Kam o'zgaradigan narsalarni (keshdan foydalanish uchun)
- Tez-tez o'zgaradigan kodni
- Tartib ahamiyatsiz
- Faqat CMD ni
> Kam o'zgaradigani yuqorida, kod pastda.

? Nega `COPY requirements.txt` + `RUN pip install` koddan oldin yoziladi?
+ Faqat kod o'zgarganda pip install keshdan olinib, qurish tezlashadi
- Xavfsizlik uchun
- Shart emas
- Internet uchun
> Kutubxonalar alohida qatlamda keshlanadi.

? `.dockerignore` nima qiladi?
+ `COPY` paytida nusxalanmaydigan fayllarni belgilaydi (.git, .env, node_modules)
- Konteynerni o'chiradi
- Portni ochadi
- Image yuklaydi
> `.gitignore` ga o'xshash, lekin Docker uchun.

? Nega `.env` ni `.dockerignore`ga qo'shish kerak?
+ Maxfiy ma'lumot image'ga tushib, Hub orqali tarqalmasligi uchun
- Image tezroq ishlashi uchun
- Port ochilishi uchun
- Kod chiroyli bo'lishi uchun
> Aks holda maxfiy ma'lumot image bilan tarqaladi.

? Image'ni kichik qilish uchun qanday asos tanlanadi?
+ Yengil asos (python:3.12-slim yoki alpine)
- Eng katta image
- latest tegi
- Hech qanaqa
> Kichik image tez yuklanadi va kam joy egallaydi.
@end
