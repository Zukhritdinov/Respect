---
title: Container nima
module: Image va Container
goal: Container — Image'ning jonli nusxasi, uning hayot sikli (lifecycle) va holatlarini tushunish.
---
Image — chizma edi. Endi shu chizmadan quriladigan **Container** bilan tanishamiz.

## Container — Image'ning jonli nusxasi

**Docker Container** — bu Image'ning **ishlab turgan, jonli nusxasi**. Image retsept bo'lsa, Container — shu retsept asosida tayyorlangan ovqat. Image o'zgarmas, Container esa ishlaydi, holati o'zgaradi, to'xtaydi.

Eng muhim xususiyat: **bitta Image'dan xohlagancha Container** yaratish mumkin. Masalan, bitta `postgres` image'idan uchta alohida ma'lumotlar bazasi konteynerini (har biri alohida loyiha uchun) ko'tarishingiz mumkin — ular bir-biridan izolyatsiya qilingan.

## Container hayot sikli (lifecycle)

Konteyner bir necha holatda bo'ladi:

1. **created** — yaratilgan, lekin hali ishlamayapti;
2. **running** — ishlab turibdi;
3. **paused** — vaqtincha to'xtatib turilgan;
4. **stopped/exited** — to'xtagan (lekin hali o'chirilmagan);
5. **removed** — butunlay o'chirilgan.

Asosiy o'tishlar:

```bash
docker run image_nomi      # yaratadi va ishga tushiradi (created -> running)
docker stop konteyner      # to'xtatadi (running -> exited)
docker start konteyner     # qayta ishga tushiradi (exited -> running)
docker rm konteyner        # butunlay o'chiradi (exited -> removed)
```

::: info stop va rm farqi
`stop` — konteynerni **to'xtatadi**, lekin u saqlanib qoladi: `docker start` bilan qayta yoqsa bo'ladi, ichidagi holati turadi. `rm` esa konteynerni **butunlay o'chiradi** — qaytarib bo'lmaydi. To'xtagan konteynerni o'chirishdan oldin hech narsa yo'qotmasligingizga ishonch hosil qiling.
:::

## Ishlab turgan konteynerlarni ko'rish

```bash
docker ps
```

Bu faqat **ishlab turgan** konteynerlarni ko'rsatadi. To'xtaganlarini ham ko'rish uchun `-a` (all) qo'shing:

```bash
docker ps -a
```

Ro'yxatda har bir konteynerning ID'si, qaysi image'dan ekani, holati (STATUS) va nomi (NAMES) ko'rinadi.

::: warn Image va Container'ni adashtirmang
`docker images` — **image**lar ro'yxati (chizmalar). `docker ps` — **konteyner**lar ro'yxati (jonli nusxalar). Ikkisi ikki xil narsa.
:::

Keyingi mavzuda konteynerlar bilan amalda ishlashni — ularni nomlash, port ochish, ichiga kirishni — batafsil o'rganamiz.

@test
? Docker Container nima?
+ Image'ning ishlab turgan, jonli nusxasi
- Dasturning o'zgarmas chizmasi
- Internet registry'si
- Kodning bir qatori
> Image retsept bo'lsa, Container — tayyorlangan, ishlayotgan nusxa.

? Bitta Image'dan nechta Container yaratish mumkin?
+ Xohlagancha ko'p, bir-biridan izolyatsiya qilingan
- Faqat bitta
- Faqat Linuxda ko'p
- Hech qanaqa
> Masalan bitta postgres image'idan ko'p alohida baza konteyneri ko'tariladi.

? `docker stop` va `docker rm` orasidagi farq nima?
+ stop to'xtatadi (saqlanadi), rm butunlay o'chiradi (qaytmaydi)
- Ikkalasi bir xil
- stop o'chiradi, rm to'xtatadi
- Ikkalasi image'ni o'chiradi
> To'xtagan konteynerni `start` bilan qayta yoqsa bo'ladi; `rm` dan keyin esa yo'q.

? `docker ps` (bayroqsiz) nimani ko'rsatadi?
+ Faqat ishlab turgan konteynerlarni
- Barcha konteynerlarni
- Image'larni
- Tarmoqlarni
> To'xtaganlarni ham ko'rish uchun `-a` qo'shiladi.

? To'xtagan konteynerlarni ham ko'rish uchun qaysi bayroq ishlatiladi?
+ -a (all)
- -p
- -d
- -it
> `docker ps -a` barcha (ishlab turgan va to'xtagan) konteynerlarni ko'rsatadi.

? `docker images` va `docker ps` farqi nima?
+ images — image'lar (chizmalar), ps — konteynerlar (jonli nusxalar) ro'yxati
- Ikkalasi bir xil
- images konteynerlarni, ps image'larni ko'rsatadi
- Ikkalasi tarmoqlarni ko'rsatadi
> Image va Container — ikki xil tushuncha, ro'yxatlari ham alohida.
@end
