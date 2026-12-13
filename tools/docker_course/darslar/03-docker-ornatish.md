---
title: Docker'ni o'rnatish
module: O'rnatish va birinchi konteyner
goal: Docker Desktop / Engine o'rnatish, uni ishga tushirish va versiyani tekshirishni bilish.
---
Docker bilan ishlashni boshlash uchun avval uni kompyuterga o'rnatamiz. Qaysi operatsion tizimda bo'lsangiz ham, jarayon oson.

## Docker Desktop va Docker Engine

Docker ikki ko'rinishda keladi:

- **Docker Desktop** — Windows va macOS uchun. Grafik interfeys, Docker Engine va `docker compose` — hammasi bitta o'rnatmada. Boshlash uchun eng qulayi.
- **Docker Engine** — Linux serverlar uchun. Faqat buyruq satri (CLI), grafik interfeys yo'q. Productionda ko'pincha shu ishlatiladi.

::: info Windows uchun WSL2 kerak
Windowsda Docker Desktop **WSL2** (Windows Subsystem for Linux) ustida ishlaydi. O'rnatishda Docker Desktop uni avtomatik sozlashni taklif qiladi — rozi bo'lavering. WSL2 — bu Windows ichida yengil Linux muhiti.
:::

## O'rnatish

1. [docker.com](https://www.docker.com/) saytiga kiring va o'z tizimingiz uchun **Docker Desktop**ni yuklab oling (Linuxda — Docker Engine hujjatidagi buyruqlar).
2. O'rnatuvchini ishga tushiring, ko'rsatmalarga amal qiling.
3. O'rnatgandan keyin **Docker Desktop**ni oching — u ishga tushishini (yashil "running" belgisini) kuting.

Docker ishlashi uchun uning fonidagi xizmati (**Docker daemon**) yonib turishi kerak. Desktop oynasi ochiq (yoki trey'da ishlab) turgani — daemon yoqilganini bildiradi.

## Tekshirish

Terminal (Windowsda PowerShell yoki WSL) oching va versiyani tekshiring:

```bash
docker version
```

Agar Docker to'g'ri o'rnatilgan bo'lsa, u klient (Client) va server (Server/Engine) versiyalarini ko'rsatadi. Tizim haqida umumiy ma'lumot:

```bash
docker info
```

Bu buyruq nechta konteyner ishlab turgani, nechta image borligi va boshqa holatni ko'rsatadi.

::: warn "Cannot connect to the Docker daemon"
Agar shunday xato chiqsa — Docker daemon ishlamayapti. Docker Desktop'ni oching (yoki Linuxda `sudo systemctl start docker`) va u to'liq ishga tushishini kuting, so'ng buyruqni qayta yozing.
:::

## Yordam olish

Docker'ning barcha buyruqlarini ko'rish uchun:

```bash
docker --help
```

Bitta buyruq bo'yicha batafsil ma'lumot uchun shu buyruqqa `--help` qo'shing, masalan `docker run --help`.

Keyingi darsda birinchi konteynerni haqiqatda ishga tushiramiz.

@test
? Windows va macOS uchun Docker'ning qaysi ko'rinishi eng qulay?
+ Docker Desktop
- Docker Engine (faqat CLI)
- Docker Hub
- Docker Compose
> Desktop grafik interfeys, Engine va compose'ni bitta o'rnatmada beradi.

? Windowsda Docker Desktop nimaning ustida ishlaydi?
+ WSL2 (Windows ichidagi yengil Linux muhiti)
- Virtual mashina Windows bilan
- Internet brauzeri
- Android emulyatori
> WSL2 — Windows Subsystem for Linux; Docker Desktop uni avtomatik sozlaydi.

? Docker ishlashi uchun fonda nima yonib turishi kerak?
+ Docker daemon (Docker xizmati)
- Internet brauzeri
- Antivirus
- Hech narsa
> Daemon o'chiq bo'lsa, buyruqlar "cannot connect to the Docker daemon" xatosini beradi.

? `docker version` buyrug'i nimani ko'rsatadi?
+ Klient va server (Engine) versiyalarini
- Faqat kompyuter nomini
- Internet tezligini
- Konteynerlar ro'yxatini
> To'g'ri o'rnatilganda ikkala versiya ham ko'rinadi.

? Tizimdagi umumiy holatni (konteynerlar, image'lar soni) qaysi buyruq ko'rsatadi?
+ docker info
- docker version
- docker help
- docker start
> `docker info` tizim bo'yicha umumiy ma'lumotni beradi.

? "Cannot connect to the Docker daemon" xatosi nimani bildiradi?
+ Docker daemon (xizmat) ishlamayapti — Docker'ni ishga tushirish kerak
- Internet yo'qligini
- Noto'g'ri parol kiritilganini
- Image topilmaganini
> Docker Desktop'ni oching yoki Linuxda `systemctl start docker` bilan yoqing.
@end
