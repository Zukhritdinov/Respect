---
title: Konteynerni boshqarish va ichiga kirish
module: Konteynerlar bilan ishlash
goal: `stop/start/restart`, `logs` va `exec` bilan konteynerni boshqarish va ichiga kirishni o'rganish.
---
Konteyner ishga tushdi. Endi uni boshqarishni — to'xtatish, qayta yoqish, loglarini ko'rish va ichiga kirishni — o'rganamiz.

## stop, start, restart

```bash
docker stop mening-web      # to'xtatadi
docker start mening-web     # qayta ishga tushiradi
docker restart mening-web   # to'xtatib, qayta yoqadi
```

Konteynerga nomi yoki ID'si bilan murojaat qilish mumkin. ID'ni to'liq yozish shart emas — boshqalardan farq qiladigan dastlabki bir necha belgi yetarli (masalan `docker stop a1b2`).

## Loglarni ko'rish: logs

Konteyner ichidagi dastur ekranga nima yozganini ko'rish uchun:

```bash
docker logs mening-web
```

Loglarni jonli kuzatish (yangi yozuvlar chiqib turishi) uchun `-f` (follow):

```bash
docker logs -f mening-web
```

To'xtatish uchun `Ctrl+C` (bu konteynerni emas, faqat kuzatuvni to'xtatadi).

::: info Loglar — xatolikni topishning birinchi joyi
Konteyner "ishlamayapti" deganda birinchi qiladigan ishingiz — `docker logs`. Dastur qanday xato berganini aksariyat hollarda shu yerda ko'rasiz.
:::

## Ichiga kirish: exec

Ko'pincha ishlab turgan konteyner **ichiga kirib**, buyruq bajarish kerak bo'ladi (masalan, fayllarni tekshirish yoki bazaga ulanish). Buning uchun `exec` ishlatiladi.

Bitta buyruqni konteyner ichida bajarish:

```bash
docker exec mening-web ls /usr/share/nginx/html
```

Konteyner ichida **interaktiv terminal** (shell) ochish — eng ko'p ishlatiladigan usul:

```bash
docker exec -it mening-web bash
```

`-it` — bu `-i` (interaktiv) va `-t` (terminal) birgalikda. Endi siz konteyner ichidagi Linux terminalidasiz: `ls`, `cat`, `cd` kabi buyruqlarni yozsangiz bo'ladi. Chiqish uchun `exit`.

::: warn bash topilmasa — sh
Ba'zi yengil image'larda (masalan `alpine` asosidagilar) `bash` yo'q. U holda `sh` ishlating: `docker exec -it konteyner sh`.
:::

## run -it bilan farqi

`docker run -it image bash` — **yangi** konteyner yaratib, uning ichiga kiradi. `docker exec -it konteyner bash` — **allaqachon ishlab turgan** konteyner ichiga kiradi. Odatda ishlayotgan xizmatni tekshirish uchun `exec` kerak bo'ladi.

Keyingi darsda konteynerni o'chirish va uning ichini tekshirishni ko'ramiz.

@test
? Ishlab turgan konteyner ichida interaktiv terminal ochish uchun qaysi buyruq?
+ docker exec -it konteyner bash
- docker logs konteyner
- docker stop konteyner
- docker images
> `exec -it ... bash` (yoki `sh`) konteyner ichidagi terminalga kiritadi.

? `docker logs -f` dagi `-f` nima qiladi?
+ Loglarni jonli kuzatadi (follow) — yangi yozuvlar chiqib turadi
- Loglarni o'chiradi
- Konteynerni to'xtatadi
- Faylga saqlaydi
> `-f` follow; to'xtatish uchun Ctrl+C (konteyner emas, kuzatuv to'xtaydi).

? Konteyner "ishlamayapti" deganda birinchi qayerga qaraysiz?
+ `docker logs` — xato ko'pincha shu yerda ko'rinadi
- `docker images`
- Internet tezligi
- Antivirus
> Loglar — nosozlikni topishning birinchi manbai.

? `-it` nimani anglatadi?
+ -i (interaktiv) va -t (terminal) birga
- Image va teg
- Internet va tarmoq
- Ikkita konteyner
> `-it` konteyner ichida to'liq ishlaydigan terminal beradi.

? `docker run -it image bash` va `docker exec -it konteyner bash` farqi?
+ run yangi konteyner yaratadi, exec ishlab turganiga kiradi
- Ikkalasi bir xil
- exec yangi konteyner yaratadi
- run konteynerni o'chiradi
> Ishlayotgan xizmatni tekshirish uchun odatda `exec`.

? Image'da `bash` bo'lmasa (masalan alpine) nima ishlatiladi?
+ sh
- cmd
- powershell
- python
> Yengil image'larda `docker exec -it konteyner sh`.
@end
