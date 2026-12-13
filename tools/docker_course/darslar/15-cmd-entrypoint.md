---
title: CMD va ENTRYPOINT
module: Dockerfile
goal: CMD va ENTRYPOINT farqini, qachon qaysi birini ishlatishni va ularning birga ishlashini tushunish.
---
`CMD` va `ENTRYPOINT` — ikkalasi ham konteyner ishga tushganda nima bajarilishini belgilaydi. Ular tez-tez chalkashtiriladi, shuning uchun farqini aniq ko'rib chiqamiz.

## CMD — standart buyruq (o'zgartirsa bo'ladi)

`CMD` — konteyner ishga tushganda bajariladigan **standart** buyruq. Lekin uni `docker run` da osongina **almashtirish** mumkin:

```dockerfile
CMD ["python", "app.py"]
```

```bash
docker run mening-ilova              # python app.py ishlaydi
docker run mening-ilova python test.py   # CMD almashtirildi: python test.py
```

## ENTRYPOINT — doimiy buyruq

`ENTRYPOINT` — konteynerning **asosiy, o'zgarmas** buyrug'i. `docker run` da yozilgan narsa uni almashtirmaydi, balki unga **argument** bo'lib qo'shiladi:

```dockerfile
ENTRYPOINT ["python", "app.py"]
```

```bash
docker run mening-ilova --port 8000   # python app.py --port 8000 bo'ladi
```

## Birga ishlatish

Eng kuchli naqsh — `ENTRYPOINT` asosiy buyruqni, `CMD` esa standart argumentni beradi:

```dockerfile
ENTRYPOINT ["python", "app.py"]
CMD ["--port", "8000"]
```

- `docker run ilova` → `python app.py --port 8000` (standart);
- `docker run ilova --port 9000` → `python app.py --port 9000` (CMD almashdi, ENTRYPOINT qoldi).

::: info Qachon qaysi biri?
- Konteyner **bitta aniq dastur** sifatida ishlasin (har doim shu dastur) → **ENTRYPOINT**.
- Standart buyruq kerak, lekin uni oson almashtirish imkoni bo'lsin → **CMD**.
- Ko'p hollarda oddiy `CMD` yetarli. ENTRYPOINT konteynerni "bitta buyruq kabi" qilib qo'yadi.
:::

## exec va shell shakllari

Ikkala instruksiyani ham ikki ko'rinishda yozish mumkin:

```dockerfile
CMD ["python", "app.py"]    # exec shakli (JSON massiv) — TAVSIYA ETILADI
CMD python app.py           # shell shakli
```

**exec shakli** (JSON massiv) afzal: u signal (masalan `Ctrl+C`, to'xtatish) larni dasturga to'g'ri yetkazadi. Shell shaklida dastur `sh` ichida ishlaydi va signallar yaxshi yetmasligi mumkin.

Keyingi darsda qatlam keshi va `.dockerignore` — image'ni tez va kichik qilishni ko'ramiz.

@test
? `CMD` haqida qaysi gap to'g'ri?
+ Standart buyruq; `docker run` da osongina almashtirish mumkin
- Umuman almashtirilmaydi
- Faqat qurilishda ishlaydi
- Portni ochadi
> `docker run ilova boshqa-buyruq` CMD'ni almashtiradi.

? `ENTRYPOINT` haqida qaysi gap to'g'ri?
+ Asosiy o'zgarmas buyruq; run'dagi so'zlar unga argument bo'lib qo'shiladi
- run'da osongina almashtiriladi
- Faqat qurilishda ishlaydi
- Image yaratadi
> ENTRYPOINT konteynerni "bitta buyruq kabi" qiladi.

? `ENTRYPOINT ["python","app.py"]` + `CMD ["--port","8000"]` birga nima beradi?
+ Standart: python app.py --port 8000; run'da CMD qismini almashtirsa bo'ladi
- Ikkita alohida konteyner
- Faqat python app.py
- Xato beradi
> ENTRYPOINT doimiy, CMD standart argument.

? Konteyner har doim bitta aniq dastur bo'lib ishlashi kerak bo'lsa, qaysi biri?
+ ENTRYPOINT
- CMD
- RUN
- COPY
> ENTRYPOINT asosiy buyruqni qat'iy belgilaydi.

? exec shakli (`CMD ["python","app.py"]`) nega afzal?
+ Signal (to'xtatish) larni dasturga to'g'ri yetkazadi
- Kodni qisqartiradi
- Internetni tezlashtiradi
- Image hajmini oshiradi
> Shell shaklida dastur `sh` ichida ishlaydi, signallar yaxshi yetmaydi.

? `CMD` va `ENTRYPOINT` qachon ishlaydi?
+ Konteyner ishga tushganda (run paytida)
- Image qurilganda (build paytida)
- Faqat o'chirilganda
- Hech qachon
> Qurilishda ishlaydigani — `RUN`.
@end
