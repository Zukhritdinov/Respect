---
title: Konteyner ishga tushirish va port ochish
module: Konteynerlar bilan ishlash
goal: `docker run` ni nom, fon rejimi va port bilan ishlatish; `docker ps` natijasini o'qish.
---
Endi konteynerlar bilan amalda ishlaymiz. Bu darsda doim ishlab turadigan konteynerni (web-server) ishga tushiramiz va unga brauzerdan kiramiz.

## Doim ishlaydigan konteyner: nginx

`nginx` — mashhur web-server. Uni ishga tushiramiz:

```bash
docker run nginx
```

Bu konteyner, `hello-world`dan farqli, **to'xtamaydi** — u doim so'rov kutadi. Terminal band bo'lib qoladi. To'xtatish uchun `Ctrl+C` bosing.

## Fon rejimi: -d

Konteynerni fonda (terminalni band qilmasdan) ishga tushirish uchun `-d` (detached) bayrog'i:

```bash
docker run -d nginx
```

Endi konteyner fonda ishlaydi, terminal bo'sh qoladi. Docker konteyner ID'sini chiqaradi.

## Nom berish: --name

Har bir konteynerga Docker tasodifiy nom beradi (masalan `brave_tesla`). O'zingiz nom bersangiz, keyin unga murojaat qilish oson:

```bash
docker run -d --name mening-web nginx
```

Endi `mening-web` nomi bilan konteynerni to'xtatish, qayta yoqish va o'chirish mumkin.

## Port ochish: -p

Konteyner izolyatsiya qilingan — uning ichidagi nginx `80`-portda ishlayapti, lekin tashqaridan (brauzerdan) unga kira olmaysiz. **Port mapping** shuni hal qiladi: host kompyuter portini konteyner portiga bog'laydi.

```bash
docker run -d --name mening-web -p 8080:80 nginx
```

`-p 8080:80` degani: **host**ning `8080`-portiga kelgan so'rovni **konteyner**ning `80`-portiga uzat. Endi brauzerda `http://localhost:8080` ni oching — nginx sahifasini ko'rasiz.

::: info Tartib: host:container
`-p` da tartib doim `host_port:container_port`. Chapdagi — kompyuteringiz porti, o'ngdagi — konteyner ichidagi port. Ularni adashtirsangiz, sahifaga kira olmaysiz.
:::

## Ishlayotganini ko'rish

```bash
docker ps
```

Ustunlar: **CONTAINER ID** (qisqa identifikator), **IMAGE** (qaysi image'dan), **STATUS** (masalan `Up 2 minutes`), **PORTS** (`0.0.0.0:8080->80/tcp`), **NAMES** (nomi).

Keyingi darsda ishlayotgan konteynerni boshqarish va ichiga kirishni o'rganamiz.

@test
? `-d` bayrog'i nima qiladi?
+ Konteynerni fonda (terminalni band qilmasdan) ishga tushiradi
- Konteynerni o'chiradi
- Portni ochadi
- Image yuklab oladi
> `-d` (detached) — fon rejimi; terminal bo'sh qoladi.

? `--name mening-web` nima uchun kerak?
+ Konteynerga tushunarli nom berib, keyin unga oson murojaat qilish uchun
- Image nomini o'zgartirish uchun
- Port ochish uchun
- Parol qo'yish uchun
> Nom bermaganda Docker tasodifiy nom beradi.

? `-p 8080:80` nimani anglatadi?
+ Host'ning 8080-porti konteynerning 80-portiga bog'lanadi
- Konteynerning 8080-porti host'ning 80-portiga
- 8080 va 80 portlar o'chiriladi
- 8080 ta konteyner ishga tushadi
> Tartib doim host:container.

? `-p` dagi port tartibi qanday?
+ host_port:container_port (chap — kompyuter, o'ng — konteyner)
- container_port:host_port
- Tartib ahamiyatsiz
- Faqat bitta raqam yoziladi
> Adashtirsangiz sahifaga kira olmaysiz.

? Nega `docker run nginx` (bayroqsiz) terminalni band qiladi?
+ nginx doim ishlab turadigan server — u to'xtamaydi, terminalni egallaydi
- Xato bo'lgani uchun
- Internet sekinligidan
- Image buzuqligidan
> Fon uchun `-d` ishlatiladi.

? `docker ps` dagi STATUS "Up 2 minutes" nimani bildiradi?
+ Konteyner 2 daqiqadan beri ishlab turibdi
- Konteyner 2 daqiqa oldin o'chgan
- Image hajmi
- Port raqami
> STATUS konteynerning hozirgi holatini ko'rsatadi.
@end
