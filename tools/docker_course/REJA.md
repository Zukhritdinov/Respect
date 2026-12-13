# Docker kursi — reja

> Holat: karkas tayyor, darslar yozilyapti. Katalogda `status: "soon"` — hamma dars tayyor bo'lgach `"ready"` qilinadi.
> Format: HTML/CSS/aiogram kursi kabi (`darslar/NN-nom.md`, frontmatter `title`/`module`/`goal`, `@test…@end`).
> Docker brauzerda ishlamaydi → **avto-tekshiruv yo'q**: nazariya + buyruq bloklari (```bash/```dockerfile/```yaml) + har darsда 5–10 test savoli.
> Manba: JS Mastery/FAANG cheat-sheet'lar, o'zbekcha tushuncha hujjati va foydalanuvchining real docker-compose fayllari (Django + Postgres + Redis + Celery + Nginx).

## Mavzular va darslar (~11 mavzu, ~30 dars)

| # | Mavzu | Dars | Mazmun |
|---|---|---|---|
| 1 🐳 | Nega Docker? | 01 Nega Docker kerak | "works on my machine", dependency hell, Docker nima |
| | | 02 Docker qanday ishlaydi | VM vs konteyner, kernel ulashish, image/container qisqa, +/− |
| 2 ⚙️ | O'rnatish va birinchi konteyner | 03 Docker o'rnatish | Desktop/Engine, `docker version`, `docker info` |
| | | 04 Birinchi konteyner | `docker run hello-world`, Docker Hub bilan tanishuv |
| 3 📦 | Image va Container | 05 Image nima | read-only shablon, qatlamlar (layers), registry |
| | | 06 Container nima | lifecycle, bitta image → ko'p container |
| 4 🧰 | Konteynerlar bilan ishlash | 07 run, ps, port | `run`, `ps -a`, `--name`, port `-p` |
| | | 08 Boshqarish va kirish | `stop/start/restart`, `logs`, `exec`, `-it` |
| | | 09 O'chirish va tekshirish | `rm`, `kill`, `pause/unpause`, `inspect`, `cp` |
| 5 🏗️ | Image'lar bilan ishlash | 10 pull, images, tag | `pull`, `images`, `tag`, `rmi`, `search` |
| | | 11 Docker Hub | `login`, `push` — o'z image'ini joylash |
| | | 12 Saqlash va tozalash | `inspect`, `history`, `save/load`, `prune` |
| 6 📝 | Dockerfile | 13 Birinchi Dockerfile | `FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD` — image qurish |
| | | 14 Ko'proq instruksiyalar | `ENV`, `ARG`, `EXPOSE`, `ADD` vs `COPY`, `USER`, `LABEL`, `VOLUME` |
| | | 15 CMD vs ENTRYPOINT | farqi, qachon qaysi biri |
| | | 16 Kesh va .dockerignore | qatlam keshi, tartib, `.dockerignore` (+ multi-stage*) |
| 7 💾 | Volumes — ma'lumot saqlash | 17 Nega volume kerak | konteyner o'chsa ma'lumot ketadi; volume tushunchasi |
| | | 18 Volume turlari | named volume vs bind mount, `-v`, `volume` buyruqlari, `cp` |
| 8 🌐 | Network | 19 Docker network asoslari | bridge, port mapping |
| | | 20 Konteynerlar aloqasi | nom orqali gaplashish, `network create/connect/inspect` |
| 9 🧩 | Docker Compose | 21 Nega Compose | muammo, compose fayl tuzilmasi |
| | | 22 Compose buyruqlari | `up/down/build/ps/logs/exec`, `services/ports/environment/depends_on` |
| | | 23 Birinchi compose loyiha | web + db — bir buyruq bilan ishga tushirish |
| 10 🏆 | Ko'p-konteynerli loyiha | 24 Web + Postgres + pgAdmin | real stack asosi |
| | | 25 Redis + Celery + Flower | fon vazifalar, worker/beat qo'shish |
| | | 26 Sozlash | env o'zgaruvchilar, `healthcheck`, `restart`, `depends_on` tartibi |
| 11 🚢 | Productionga chiqarish | 27 Dockerfile.prod + gunicorn | ishlab chiqarish uchun image |
| | | 28 Nginx reverse proxy | 80/443, static/media, sertifikat |
| | | 29 Sozlash va xavfsizlik | postgres tuning, resurs limiti, `env_file` (maxfiy ma'lumot) |
| | | 30 So'nggi va keyingi qadam | `docker init`, `compose watch`; k8s haqida eslatma |

\* Multi-stage build va chuqur security — foydalanuvchi tasdiqlasa qo'shiladi (manbada yo'q).

## Kerak bo'ladigan qo'shimcha material (10–11-mavzu uchun)
- `Dockerfile` va `Dockerfile.prod` matnlari (compose'da nomi bor, fayl yo'q).
- `nginx/` config va `.env.prod` tuzilmasi (maxfiy qiymatlarsiz).

## Yig'ish
```bash
backend/.venv/Scripts/python.exe -X utf8 tools/docker_course/build_docker.py
```
