---
title: Birinchi konteyner
module: O'rnatish va birinchi konteyner
goal: Docker Hub'dan image olib, birinchi konteynerni ishga tushirish va `docker run` nima qilishini tushunish.
---
Docker o'rnatildi — endi birinchi konteynerni ishga tushiramiz. Buning uchun hamma Docker darsliklarining klassik birinchi qadami: `hello-world`.

## hello-world

Terminalda yozing:

```bash
docker run hello-world
```

Docker quyidagilarni qiladi:

1. `hello-world` image'ini kompyuteringizdan qidiradi — topmaydi (hali yo'q);
2. uni **Docker Hub**dan avtomatik yuklab oladi (`pull`);
3. shu image'dan **konteyner** yaratib ishga tushiradi;
4. konteyner ekranga tabrik matnini chiqaradi va tugaydi.

Agar "Hello from Docker!" degan matnni ko'rsangiz — tabriklaymiz, Docker to'liq ishlayapti.

## Docker Hub nima

**Docker Hub** ([hub.docker.com](https://hub.docker.com/)) — bu tayyor image'lar saqlanadigan ommaviy **registry** (ombor). GitHub kodlar uchun bo'lsa, Docker Hub image'lar uchun. U yerda rasmiy image'lar bor: `python`, `postgres`, `nginx`, `redis`, `node` va boshqalar.

`docker run python` deganingizda Docker kerak bo'lsa image'ni avtomatik Docker Hub'dan oladi.

::: info Image nomi va tegi (tag)
Image nomi `nom:tag` ko'rinishida bo'ladi, masalan `python:3.12` yoki `nginx:latest`. `tag` — bu versiya. Tegsiz yozsangiz (`python`), Docker `:latest` (eng oxirgi) deb qabul qiladi.
:::

## Haqiqiy image'ni sinab ko'rish

Keling, Python image'ini ishga tushirib, ichida Python versiyasini ko'raylik:

```bash
docker run python:3.12 python --version
```

Bu buyruq `python:3.12` image'idan konteyner yaratadi, uning ichida `python --version` buyrug'ini bajaradi (masalan `Python 3.12.x` chiqaradi) va tugaydi. E'tibor bering: kompyuteringizga Python o'rnatmadingiz — u konteyner ichida keldi.

::: warn Konteyner vazifasini bajarib bo'lgach to'xtaydi
`hello-world` va yuqoridagi misol bir marta ishlab, so'ng **to'xtaydi** — chunki ularning vazifasi bitta buyruqni bajarib bo'lishdi. Doim ishlab turadigan konteyner (masalan web-server) esa to'xtamaydi. Buni keyingi mavzularda ko'ramiz.
:::

Keyingi mavzuda Image va Container tushunchalarini chuqurroq ko'rib chiqamiz.

@test
? `docker run hello-world` birinchi marta ishlaganda nima qiladi?
+ Image'ni Docker Hub'dan yuklab oladi, konteyner yaratadi va ishga tushiradi
- Faqat xato beradi
- Internetni o'chiradi
- Yangi image yaratadi va saqlaydi
> Image lokalda topilmasa, Docker uni Hub'dan oladi, so'ng konteyner ishga tushiradi.

? Docker Hub nima?
+ Tayyor image'lar saqlanadigan ommaviy registry (ombor)
- Dasturlash tili
- Kompyuterdagi papka
- Internet brauzeri
> GitHub kod uchun bo'lsa, Docker Hub image'lar uchun.

? `python:3.12` da `3.12` nima?
+ Image tegi (versiya)
- Konteyner nomi
- Port raqami
- Parol
> `nom:tag` — tag odatda versiyani bildiradi.

? Image nomini tegsiz yozsangiz (`python`) Docker qaysi tegni oladi?
+ latest (eng oxirgi)
- 1.0
- Hech qaysisini
- Tasodifiy
> Tegsiz yozilsa `:latest` deb qabul qilinadi.

? `docker run python:3.12 python --version` ishlagach, kompyuteringizga Python o'rnatiladimi?
+ Yo'q — Python konteyner ichida keladi, kompyuterga o'rnatilmaydi
- Ha, tizimga o'rnatiladi
- Faqat Windowsda o'rnatiladi
- Internet orqali o'rnatiladi
> Konteyner izolyatsiya qilingan — ichidagi muhit kompyuteringizga tegmaydi.

? `hello-world` konteyneri nega darhol to'xtaydi?
+ Vazifasi (bitta matnni chiqarish) bajarilib bo'lgani uchun
- Xato bo'lgani uchun
- Internet yo'qligi uchun
- Docker buzilgani uchun
> Konteyner o'z buyrug'ini bajarib bo'lsa to'xtaydi; doimiy xizmatlar esa to'xtamaydi.
@end
