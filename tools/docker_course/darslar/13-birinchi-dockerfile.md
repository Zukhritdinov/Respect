---
title: Birinchi Dockerfile
module: Dockerfile
goal: Dockerfile nima ekanini tushunib, FROM/WORKDIR/COPY/RUN/CMD bilan o'z image'ingizni qurish.
---
Hozirgacha tayyor image'lardan (nginx, postgres) foydalandik. Endi **o'z dasturingiz** uchun image qurishni o'rganamiz — buning uchun **Dockerfile** yoziladi.

## Dockerfile nima

**Dockerfile** — bu image qanday qurilishini ko'rsatadigan **buyruqlar ro'yxati** (skript). Unda: qaysi asosdan boshlash, qaysi fayllarni nusxalash, nimani o'rnatish va dastur qanday ishga tushishi yoziladi.

`docker build` buyrug'i Dockerfile'ni o'qib, undan image yasaydi.

## Oddiy Python ilovasi uchun Dockerfile

Faraz qilaylik, bizda `app.py` va `requirements.txt` bor. Dockerfile shunday bo'ladi:

```dockerfile
# 1. Asosiy image — Python o'rnatilgan
FROM python:3.12-slim

# 2. Konteyner ichidagi ishchi papka
WORKDIR /app

# 3. Avval faqat requirements — kesh uchun (14-dars)
COPY requirements.txt .

# 4. Kutubxonalarni o'rnatish
RUN pip install -r requirements.txt

# 5. Qolgan kodni nusxalash
COPY . .

# 6. Konteyner ishga tushganda bajariladigan buyruq
CMD ["python", "app.py"]
```

## Asosiy instruksiyalar

- **FROM** — asos image. Hamma Dockerfile shundan boshlanadi. `python:3.12-slim` — Python o'rnatilgan yengil Linux.
- **WORKDIR** — konteyner ichidagi ishchi papka. Keyingi buyruqlar shu papkada bajariladi (`cd` kabi).
- **COPY** — host (kompyuteringiz) dan konteynerga fayl nusxalaydi. `COPY . .` — joriy papkadagi hamma narsani `WORKDIR`ga.
- **RUN** — image **qurilish paytida** buyruq bajaradi (masalan kutubxona o'rnatadi). Natija image qatlamiga yoziladi.
- **CMD** — konteyner **ishga tushganda** bajariladigan standart buyruq.

::: info RUN va CMD farqi
`RUN` — image **qurilganda** (bir marta, `docker build` paytida) ishlaydi. `CMD` — konteyner **ishga tushganda** (`docker run` paytida, har safar) ishlaydi. Masalan `RUN pip install` — qurishda kutubxona o'rnatadi; `CMD python app.py` — konteyner yonganda dasturni ishga tushiradi.
:::

## Image'ni qurish: build

Dockerfile turgan papkada:

```bash
docker build -t mening-ilova:v1 .
```

- `-t mening-ilova:v1` — image'ga nom va teg beradi;
- oxiridagi `.` — **build konteksti**, ya'ni Dockerfile va fayllar qayerda (joriy papka).

Qurilgandan keyin ishga tushiramiz:

```bash
docker run -d -p 8000:8000 mening-ilova:v1
```

::: warn Oxiridagi nuqtani unutmang
`docker build -t nom .` — oxiridagi `.` **shart**. U Docker'ga "kerakli fayllar shu papkada" deb aytadi. Usiz build ishlamaydi.
:::

Keyingi darsda Dockerfile'ning qolgan muhim instruksiyalarini ko'ramiz.

@test
? Dockerfile nima?
+ Image qanday qurilishini ko'rsatadigan buyruqlar ro'yxati
- Ishlab turgan konteyner
- Docker Hub'dagi akkaunt
- Ma'lumotlar bazasi
> `docker build` uni o'qib image yasaydi.

? Har bir Dockerfile qaysi instruksiyadan boshlanadi?
+ FROM (asos image)
- CMD
- COPY
- RUN
> FROM qaysi asosdan qurishni belgilaydi.

? `RUN` va `CMD` farqi nima?
+ RUN qurilish paytida, CMD konteyner ishga tushganda ishlaydi
- Ikkalasi bir xil
- RUN ishga tushganda, CMD qurilishda
- Ikkalasi faqat portni ochadi
> `RUN pip install` — qurishda; `CMD python app.py` — yonganda.

? `docker build -t mening-ilova:v1 .` dagi oxirgi `.` nima?
+ Build konteksti — Dockerfile va fayllar qayerda (joriy papka)
- Konteyner nomi
- Port raqami
- Internet manzili
> Usiz build ishlamaydi.

? `WORKDIR /app` nima qiladi?
+ Konteyner ichidagi ishchi papkani belgilaydi (keyingi buyruqlar shu yerda)
- Host'da papka yaratadi
- Portni ochadi
- Kutubxona o'rnatadi
> `cd /app` kabi — keyingi buyruqlar shu papkada bajariladi.

? Nega `COPY requirements.txt` odatda `COPY . .` dan oldin yoziladi?
+ Kesh uchun — kutubxonalar koddan alohida qatlamda bo'lsa, qayta qurish tez bo'ladi
- Shart emas, tartib ahamiyatsiz
- Xavfsizlik uchun
- Internet uchun
> Faqat kod o'zgarsa, kutubxonalar qatlami keshdan olinadi (16-dars).
@end
