---
title: Docker network asoslari
module: Network
goal: Docker tarmog'i, port mapping va bridge tarmoq tushunchalarini bilish.
---
Ko'pincha bitta emas, bir nechta konteyner birga ishlaydi: web-ilova + baza + Redis. Ular bir-biri bilan **gaplashishi** kerak. Buni **network** (tarmoq) hal qiladi.

## Konteynerlar izolyatsiya qilingan

Har bir konteyner o'z tarmoq muhitida ishlaydi — o'zining ichki IP manzili bilan. Standartda ular tashqaridan ko'rinmaydi va bir-birini avtomatik topa olmaydi. Docker tarmoq orqali ularni bog'laydi.

## Ikki xil aloqa

1. **Tashqi dunyo ↔ konteyner** — brauzer yoki foydalanuvchi konteynerga kirishi. Buni **port mapping** (`-p`) hal qiladi (7-darsda ko'rdik).
2. **Konteyner ↔ konteyner** — web-ilova bazaga ulanishi. Buni **tarmoq (network)** hal qiladi.

## Port mapping (eslatma)

```bash
docker run -d -p 8080:80 nginx
```

`-p host:container` — host portini konteyner portiga bog'laydi, shunda tashqaridan kirish mumkin bo'ladi. Bu konteynerni **tashqariga** ochadi.

## Tarmoq turlari

Docker'da bir necha tarmoq turi bor, lekin asosiylari:

- **bridge** — standart tur. Bitta hostdagi konteynerlarni o'zaro bog'laydi. Ko'p hollarda shu ishlatiladi.
- **host** — konteyner to'g'ridan-to'g'ri host tarmog'ini ishlatadi (izolyatsiyasiz).
- **none** — tarmoqsiz.

Tarmoqlar ro'yxati:

```bash
docker network ls
```

Standartda `bridge`, `host`, `none` tarmoqlari ko'rinadi.

::: info Standart bridge'ning kamchiligi
Docker avtomatik beradigan standart `bridge` tarmog'ida konteynerlar bir-birini **nom bilan** topa olmaydi — faqat IP bilan. IP esa har safar o'zgarishi mumkin. Shuning uchun amaliyotda **o'zimiz yaratgan (user-defined) bridge** tarmoqni ishlatamiz — unda nom bilan aloqa ishlaydi. Buni keyingi darsda ko'ramiz.
:::

Keyingi darsda o'z tarmog'imizni yaratib, konteynerlarni nom orqali bog'laymiz.

@test
? Konteyner ↔ konteyner aloqasini nima hal qiladi?
+ Network (tarmoq)
- Port mapping (-p)
- Volume
- Image
> `-p` tashqariga ochadi; konteynerlararo aloqa — tarmoq.

? Port mapping (`-p`) nimani hal qiladi?
+ Tashqi dunyo ↔ konteyner aloqasini (brauzerdan kirish)
- Konteyner ↔ konteyner aloqasini
- Ma'lumot saqlashni
- Image qurishni
> `-p host:container` konteynerni tashqariga ochadi.

? Docker'da eng ko'p ishlatiladigan standart tarmoq turi qaysi?
+ bridge
- host
- none
- internet
> bridge bitta hostdagi konteynerlarni bog'laydi.

? Standart (avtomatik) `bridge` tarmog'ining kamchiligi nima?
+ Konteynerlar bir-birini nom bilan topa olmaydi (faqat IP bilan)
- Umuman ishlamaydi
- Juda sekin
- Faqat Windowsda ishlaydi
> Shuning uchun user-defined bridge ishlatiladi.

? Barcha tarmoqlar ro'yxatini qaysi buyruq ko'rsatadi?
+ docker network ls
- docker ps
- docker volume ls
- docker images
> Standartda bridge, host, none ko'rinadi.

? Konteynerlar standartda tashqaridan ko'rinadimi?
+ Yo'q — izolyatsiya qilingan, ochish uchun port mapping kerak
- Ha, hamma ko'radi
- Faqat IP bilan
- Faqat kechqurun
> Har konteyner o'z tarmoq muhitida ishlaydi.
@end
