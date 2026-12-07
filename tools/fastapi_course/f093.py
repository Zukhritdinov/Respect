"""93-mavzu: Docker (FastAPI hujjati: FastAPI in Containers - Docker).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — FastAPI in Containers), Docker hujjati.
Docker kurs tayyorlangan kompyuterda yo'q: Dockerfile, Compose va buyruqlar ishga tushirilmagan. Python misollari (kesh modeli, signal) tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 93,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "FastAPI va Docker",
    "emoji": "📦",
    "description": "Imij va konteyner, Dockerfile qadamma-qadam, qatlamlar keshi nega tartibga bog'liq, CMD exec shakli, .dockerignore, maxfiy qiymatlar, healthcheck va Docker Compose.",
}

LESSONS = [
    {
        "id": "93.1",
        "title": "Dockerfile va qatlamlar keshi",
        "body": [
            ("life", "\"Menda ishlaydi-ku!\" — eng mashhur bahona. Konteyner — ilova, Python va kutubxonalar bitta qutida: qayerda ochilsa ham ichi bir xil."),
            ("p", "**Imij** (image) — muhrlangan quti, retsept bo'yicha yig'iladi. **Konteyner** — imijdan ochilgan ishlayotgan nusxa. Retsept — `Dockerfile`:"),
            ("shell", """# Dockerfile
FROM python:3.14-slim
WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

RUN useradd --create-home ilova
USER ilova

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]"""),
            ("table", [
                ["Qator", "Vazifasi"],
                ["`FROM python:3.14-slim`", "Tayyor Python o'rnatilgan asos (slim — kichik)"],
                ["`WORKDIR /code`", "Ichkaridagi ish papkasi"],
                ["`COPY requirements.txt` + `RUN pip install`", "Avval faqat kutubxonalar (kesh uchun — pastda)"],
                ["`COPY app ./app`", "Keyin kod"],
                ["`USER ilova`", "Ilova `root` emas, oddiy foydalanuvchi nomidan ishlasin"],
                ["`CMD [...]`", "Konteyner ochilganda bajariladigan buyruq; `0.0.0.0` shart — aks holda tashqaridan kirib bo'lmaydi"],
            ]),
            ("tip", "Docker kurs tayyorlangan kompyuterda o'rnatilmagan, shuning uchun bu mavzudagi Dockerfile, Compose va `docker` buyruqlari ishga tushirib tekshirilmagan. Python misollari tekshirilgan."),
            ("h3", "Nega avval requirements, keyin kod?"),
            ("p", "Docker har qatorni **qatlam** sifatida keshlaydi. Qatlam o'zgarsa, u va **undan keyingi hammasi** qaytadan bajariladi. Kutubxonalar kam, kod esa tez-tez o'zgaradi. Kesh mantig'ini kichik model bilan ko'ramiz:"),
            ("code", {
                "code": '''import hashlib

KESH: set[str] = set()


def yig(dockerfile: list[tuple[str, str]], fayllar: dict[str, str]) -> list[str]:
    ota, bajarildi = "", []
    for buyruq, fayl in dockerfile:
        kalit = hashlib.sha256(f"{ota}|{buyruq}|{fayllar.get(fayl, '')}".encode()).hexdigest()
        if kalit not in KESH:
            bajarildi.append(buyruq)
            KESH.add(kalit)
        ota = kalit
    return bajarildi


yaxshi = [("COPY requirements.txt", "requirements.txt"), ("RUN pip install", ""), ("COPY app", "app")]
yomon = [("COPY . .", "app"), ("RUN pip install", "")]

for nom, d in [("yaxshi", yaxshi), ("yomon", yomon)]:
    KESH.clear()
    yig(d, {"requirements.txt": "fastapi", "app": "v1"})
    print(nom, "| kod o'zgardi ->", yig(d, {"requirements.txt": "fastapi", "app": "v2"}))
KESH.clear()
yig(yaxshi, {"requirements.txt": "fastapi", "app": "v1"})
print("yaxshi | kutubxona qo'shildi ->", yig(yaxshi, {"requirements.txt": "fastapi httpx", "app": "v1"}))''',
                "out": '''yaxshi | kod o'zgardi -> ['COPY app']
yomon | kod o'zgardi -> ['COPY . .', 'RUN pip install']
yaxshi | kutubxona qo'shildi -> ['COPY requirements.txt', 'RUN pip install', 'COPY app']''',
                "lines": [(9, "Qatlam kaliti: oldingi qatlam + buyruq + nusxalanadigan fayl mazmuni. Biri o'zgarsa — kalit ham o'zgaradi va zanjir davomi ham."),
                          (17, "To'g'ri tartib: kam o'zgaradigan narsa yuqorida."),
                          (18, "Noto'g'ri: kod avval nusxalanadi — bitta harf o'zgarsa ham og'ir `pip install` qaytadan bajariladi.")],
            }),
            ("h3", "Yig'ish va ishga tushirish"),
            ("shell", """docker build -t respect-api .
docker run -d --name respect -p 8000:8000 --env-file .env --restart unless-stopped respect-api
docker logs -f respect"""),
            ("table", [
                ["Qism", "Ma'nosi"],
                ["`-t respect-api`", "Imij nomi"],
                ["`-p 8000:8000`", "Kompyuter porti : konteyner porti"],
                ["`--env-file .env`", "Sozlamalar tashqaridan beriladi, imij ichida emas"],
                ["`--restart unless-stopped`", "Yiqilsa va kompyuter yonsa — qayta ko'tarish (91)"],
            ]),
            ("summary", [
                "Imij — quti, konteyner — ishlayotgan nusxa.",
                "Avval `requirements.txt` + `pip install`, keyin kod — kesh uchun.",
                "`--host 0.0.0.0`, `USER` oddiy foydalanuvchi.",
                "Sozlamalar `--env-file` bilan tashqaridan.",
            ]),
        ],
        "exercises": [
            ("Imij retsepti yoziladigan fayl nomi?", ["Dockerfile"]),
            ("Dockerfile'da qaysi biri yuqorida turishi kerak: `COPY app` yoki `RUN pip install`?", ["RUN pip install", "pip install"]),
            ("Konteyner ichida Uvicorn qaysi host'da tinglashi kerak?", ["0.0.0.0"]),
        ],
        "quiz": [
            ("Imij va konteyner?", ["Imij — retseptdan yig'ilgan quti, konteyner — ishlayotgan nusxa", "Bir xil", "Konteyner — fayl", "Imij — server"], "Nusxa."),
            ("Faqat kod o'zgarsa (to'g'ri tartib)?", ["Faqat COPY app qatlami qaytadan", "Hammasi", "Hech narsa", "Faqat pip install"], "Kesh."),
            ("Nega `--host 0.0.0.0`?", ["127.0.0.1 da tashqaridan kirib bo'lmaydi", "Tezlik", "Xavfsizlik", "Majburiy emas"], "Konteyner tarmog'i."),
            ("`-p 8080:8000`?", ["Kompyuterning 8080 → konteynerning 8000", "Teskari", "Ikkalasi 8080", "Xato"], "tashqi:ichki."),
            ("`.env` imij ichiga qo'yilsa?", ["Sirlar imij bilan tarqaladi", "Xavfsiz", "Tezroq", "Majburiy"], "--env-file."),
        ],
    },
    {
        "id": "93.2",
        "title": "CMD shakli, .dockerignore, Compose va mavzu xulosasi",
        "body": [
            ("p", "`CMD` ni ikki xil yozish mumkin va farqi muhim. **Exec** shaklida (`CMD [\"uvicorn\", ...]`) konteynerning birinchi jarayoni — Uvicorn'ning o'zi. **Shell** shaklida (`CMD uvicorn ...`) birinchi jarayon — qobiq (`sh`), Uvicorn esa uning bolasi. "
                  "`docker stop` signalni birinchi jarayonga yuboradi; qobiq uni uzatmasa, Uvicorn to'g'ri to'xtamaydi: lifespan yopilmaydi, so'rovlar uziladi va 10 soniyadan keyin jarayon majburan o'ldiriladi."),
            ("table", [
                ["", "Exec: `CMD [\"uvicorn\", \"app.main:app\"]`", "Shell: `CMD uvicorn app.main:app`"],
                ["Birinchi jarayon", "Uvicorn", "`sh`"],
                ["`docker stop` signali", "Uvicorn oladi", "Uvicorn'ga yetmasligi mumkin"],
                ["Lifespan yopilishi", "Ha", "Yo'q bo'lishi mumkin"],
            ]),
            ("h3", ".dockerignore"),
            ("p", "`COPY` keraksiz va maxfiy fayllarni ham olib ketmasin. `.dockerignore` `.gitignore` kabi ishlaydi:"),
            ("shell", """# .dockerignore
.venv
.git
.env
__pycache__
*.db
tests"""),
            ("h3", "Ishchilar va klaster"),
            ("list", [
                "**Bitta server, Docker Compose**: konteyner ichida `--workers 4` mumkin.",
                "**Kubernetes va shunga o'xshash klaster**: har konteynerda **bitta** jarayon; nusxalar sonini klaster boshqaradi, xotira chegarasi ham aniq bo'ladi.",
                "Eski `tiangolo/uvicorn-gunicorn-fastapi` tayyor imiji **eskirgan** — o'z Dockerfile'ingizni yozing.",
            ]),
            ("h3", "Compose: ilova, baza, migratsiya birga"),
            ("shell", """# compose.yaml
services:
  baza:
    image: postgres:17
    environment:
      POSTGRES_PASSWORD: ${BAZA_PAROL}
    volumes: [baza_malumot:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10

  migratsiya:
    build: .
    command: ["alembic", "upgrade", "head"]
    env_file: .env
    depends_on:
      baza: {condition: service_healthy}

  api:
    build: .
    env_file: .env
    ports: ["127.0.0.1:8000:8000"]
    restart: unless-stopped
    depends_on:
      migratsiya: {condition: service_completed_successfully}

volumes:
  baza_malumot:"""),
            ("p", "Bu yerda 91-mavzudagi savollar javob topgan: migratsiya **bir marta**, baza tayyor bo'lgach va ilovadan oldin; `restart` — qayta ko'tarish; `volumes` — konteyner o'chsa ham baza ma'lumoti qoladi; `127.0.0.1:8000` — ilova faqat proksi (90) uchun ochiq."),
            ("p", "Konteyner salomatligini tekshirish buyrug'i 87-mavzudagi `/tirik` endpoint'iga so'rov yuboradi va natijani **chiqish kodi** bilan bildiradi. Uni imijga qo'shimcha dastur o'rnatmasdan, Python'ning o'zi bilan yozish mumkin:"),
            ("code", {
                "files": {"tekshir.py": '''import sys
import urllib.request

try:
    with urllib.request.urlopen(sys.argv[1], timeout=2) as r:
        sys.exit(0 if r.status == 200 else 1)
except OSError:
    sys.exit(1)
'''},
                "code": '''import subprocess
import sys
import threading
import time

import uvicorn
from fastapi import FastAPI

app = FastAPI()


@app.get("/tirik")
def tirik():
    return {"holat": "ok"}


server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=0, log_level="critical"))
oqim = threading.Thread(target=server.run)
oqim.start()
while not server.started:
    time.sleep(0.01)
manzil = f"http://127.0.0.1:{server.servers[0].sockets[0].getsockname()[1]}"


def tekshir(yol: str) -> int:
    return subprocess.run([sys.executable, "tekshir.py", manzil + yol]).returncode


print("ishlayapti:", tekshir("/tirik"), "| yo'q yo'l:", tekshir("/yoq"))
server.should_exit = True
oqim.join()
print("server o'chgan:", tekshir("/tirik"))''',
                "out": '''ishlayapti: 0 | yo'q yo'l: 1
server o'chgan: 1''',
                "lines": [(26, "Dockerfile'da: `HEALTHCHECK CMD [\"python\", \"tekshir.py\", \"http://127.0.0.1:8000/tirik\"]`. Chiqish kodi 0 — sog'lom, 1 — nosog'lom."),
                          (29, "404 ham, o'chgan server ham 1 qaytardi (`HTTPError` — `OSError` avlodi).")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Qoida", "Sabab"],
                ["Avval kutubxona, keyin kod", "Kesh"],
                ["`CMD` exec shaklida", "To'g'ri to'xtash"],
                ["`.dockerignore` da `.env`, `.git`, `.venv`", "Sirlar va hajm"],
                ["`USER` — root emas", "Xavfsizlik"],
                ["Migratsiya alohida xizmat", "Bir marta"],
                ["`volumes`", "Ma'lumot yo'qolmasin"],
            ]),
            ("summary", [
                "`CMD [\"...\"]` (exec) — signal Uvicorn'ga yetadi, lifespan yopiladi.",
                "`.dockerignore` — sirlar va keraksiz fayllar imijga tushmasin.",
                "Compose: baza → migratsiya → ilova tartibi `depends_on` bilan.",
                "Klasterda konteynerga bitta jarayon.",
                "Keyingi bo'lim: amaliy retseptlar (How-To).",
            ]),
        ],
        "exercises": [
            ("Keraksiz fayllarni imijdan chiqarib qo'yadigan fayl nomi?", [".dockerignore", "dockerignore"]),
            ("`CMD [\"uvicorn\", ...]` qanday shakl deyiladi?", ["exec"]),
            ("Sog'lom konteyner tekshiruvining chiqish kodi?", ["0"]),
        ],
        "quiz": [
            ("Shell shaklidagi CMD muammosi?", ["To'xtatish signali Uvicorn'ga yetmasligi mumkin", "Sekin", "Ishlamaydi", "Muammo yo'q"], "sh birinchi jarayon."),
            ("`volumes` nima uchun?", ["Konteyner o'chsa ham ma'lumot qolsin", "Tezlik", "Tarmoq", "Log"], "Doimiy saqlash."),
            ("Migratsiya qaysi tartibda?", ["Baza tayyor → migratsiya → ilova", "Ilova → migratsiya", "Bir vaqtda", "Faqat qo'lda"], "depends_on."),
            ("`ports: [\"127.0.0.1:8000:8000\"]`?", ["Faqat shu kompyuterdan (proksi uchun)", "Hammaga ochiq", "Yopiq", "HTTPS"], "Chetlab o'tilmasin."),
            ("`.env` ni `.dockerignore` ga qo'shish?", ["Ha — sirlar imijga tushmasin", "Yo'q", "Farqi yo'q", "Faqat testda"], "Xavfsizlik."),
        ],
    },
]

HOMEWORK = [
    "1) Docker o'rnating va 43.2-darsdagi ilova uchun Dockerfile yozing; kodni o'zgartirib ikki marta yig'ing va `CACHED` qatorlarni kuzating.",
    "2) 93.2-darsdagi Compose faylini o'z loyihangizga moslang; `docker compose down` va `up` dan keyin baza ma'lumoti saqlanib qolganini tekshiring.",
]

EXTRA = [
    ("Retsept fayli?", ["Dockerfile", "compose.yaml", ".env", "requirements.txt"], "Imij."),
    ("Kesh uchun avval?", ["requirements + pip install", "Butun kod", "CMD", "USER"], "Kam o'zgaradi."),
    ("CMD shakli?", ["exec [\"...\"]", "shell", "Farqi yo'q", "ikkalasi"], "Signal."),
    ("Ma'lumot saqlash?", ["volumes", "ports", "env_file", "build"], "Doimiy."),
    ("Klasterda konteynerga?", ["1 jarayon", "4 ishchi", "100 ishchi", "0"], "Nusxalar ko'p."),
]
