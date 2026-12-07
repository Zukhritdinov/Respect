"""92-mavzu: Ishchi jarayonlar — workers (FastAPI hujjati: Server Workers - Uvicorn with Workers).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — Server Workers), Uvicorn hujjati.
`uvicorn --workers 2` chiqishi haqiqatan ishga tushirib olingan (PID'lar har safar boshqacha bo'lgani uchun namuna sifatida); umumiy holat misoli yig'ishda tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 92,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "Ishchi jarayonlar (workers)",
    "emoji": "🧑‍🍳",
    "description": "uvicorn --workers bilan bir nechta jarayon, ishchilar sonini tanlash, lifespan har ishchida alohida ishlashi va umumiy holatni bazada to'g'ri saqlash.",
}

LESSONS = [
    {
        "id": "92.1",
        "title": "uvicorn --workers va umumiy holat",
        "body": [
            ("life", "Bitta oshpaz bir vaqtda bitta yadroni band qiladi. To'rt oshpaz — to'rt yadro: ko'proq buyurtma parallel tayyorlanadi. Ularni bosh oshpaz (ota jarayon) boshqaradi."),
            ("p", "Bitta Uvicorn jarayoni `async` tufayli ko'p so'rovni navbat bilan olib boradi, lekin Python kodini bir vaqtda **bitta** yadroda bajaradi. Server 4 yadroli bo'lsa, uchtasi bekor turadi. `--workers` bir nechta jarayon ochadi:"),
            ("shell", """uvicorn ilova:app --host 127.0.0.1 --port 8131 --workers 2

INFO:     Uvicorn running on http://127.0.0.1:8131 (Press CTRL+C to quit)
INFO:     Started parent process [4688]
INFO:     Started server process [16576]
lifespan boshlandi pid=16576
INFO:     Application startup complete.
INFO:     Started server process [11800]
lifespan boshlandi pid=11800
INFO:     Application startup complete."""),
            ("p", "Bu — haqiqiy chiqish: bitta **ota** jarayon va ikkita ishchi. Diqqat qiling, `lifespan` **ikki marta** ishladi — har ishchida o'zi. Shu serverga 30 ta so'rov yuborilganda ular 16 va 14 ta bo'lib taqsimlandi (taqsimot har safar har xil)."),
            ("table", [
                ["Vaziyat", "Ishchilar soni"],
                ["Boshlang'ich mo'ljal", "CPU yadrolari soni"],
                ["Ko'p kutish (baza, tashqi API) va `async` kod", "Kamroq ham yetadi"],
                ["Katta model xotirada", "Xotiraga qarab (91)"],
                ["Docker + Kubernetes", "Har konteynerda **1**, konteynerlar sonini ko'paytiring (93)"],
            ]),
            ("warn", "`--workers` va `--reload` birga ishlatilmaydi. `fastapi run --workers 4` ham xuddi shunday ishlaydi (85-mavzu)."),
            ("h3", "Umumiy holat: global o'zgaruvchi emas, baza"),
            ("p", "Har ishchining xotirasi alohida (91). Masalan, \"jami nechta so'rov keldi\" hisoblagichi. Quyida uch haqiqiy jarayon bir vaqtda 200 tadan sanaydi: biri xotirada, biri bazada **atomar** (bitta SQL amali), biri bazada \"o'qib, qo'shib, yozib\":"),
            ("code", {
                "files": {"ishchi.py": '''import sqlite3
import time

db = sqlite3.connect("hisob.db", timeout=60, isolation_level=None)
xotira = 0
for _ in range(200):
    xotira += 1
    db.execute("UPDATE h SET atomar = atomar + 1")
    qiymat = db.execute("SELECT sodda FROM h").fetchone()[0]
    time.sleep(0.001)
    db.execute("UPDATE h SET sodda = ?", (qiymat + 1,))
print(xotira)
'''},
                "code": '''import sqlite3
import subprocess
import sys
from contextlib import closing

with closing(sqlite3.connect("hisob.db", isolation_level=None)) as db:
    db.execute("CREATE TABLE h (atomar INTEGER, sodda INTEGER)")
    db.execute("INSERT INTO h VALUES (0, 0)")

jarayonlar = [subprocess.Popen([sys.executable, "ishchi.py"], stdout=subprocess.PIPE, text=True) for _ in range(3)]
xotira = [int(p.communicate()[0]) for p in jarayonlar]

with closing(sqlite3.connect("hisob.db")) as db:
    atomar, sodda = db.execute("SELECT atomar, sodda FROM h").fetchone()
print("kutilgan:", 600)
print("xotirada:", xotira)
print("bazada, atomar:", atomar)
print("bazada, o'qib-yozib to'g'ri chiqdimi:", sodda == 600)''',
                "out": '''kutilgan: 600
xotirada: [200, 200, 200]
bazada, atomar: 600
bazada, o'qib-yozib to'g'ri chiqdimi: False''',
                "lines": [(10, "Uch jarayon **bir vaqtda** ishlaydi — uch ishchi kabi."),
                          (16, "Xotirada har biri faqat o'zinikini biladi."),
                          (17, "`UPDATE ... SET x = x + 1` — baza bitta bo'linmas amalda bajaradi, hech narsa yo'qolmaydi."),
                          (18, "\"O'qi → qo'sh → yoz\" orasiga boshqa ishchi kirib, uning yozuvi yo'qoldi (race condition). Bazada saqlash yetmaydi — amal **atomar** bo'lishi kerak.")],
            }),
            ("table", [
                ["Nima", "Bitta ishchida", "Bir nechta ishchida"],
                ["Global hisoblagich, kesh", "Ishlaydi", "Har ishchida boshqa — Redis/baza"],
                ["WebSocket ulanishlar ro'yxati (71.2)", "Ishlaydi", "Redis Pub/Sub"],
                ["So'rovlar chegarasi (rate limit)", "Ishlaydi", "Redis, aks holda chegara N baravar yumshaydi"],
                ["Davriy vazifa lifespan'da", "Bir marta", "Har ishchida bir martadan — alohida jarayonga chiqaring"],
            ]),
            ("summary", [
                "`uvicorn app:app --workers N` — ota jarayon va N ishchi.",
                "`lifespan` va global o'zgaruvchilar har ishchida alohida.",
                "Boshlang'ich son — CPU yadrolari; Kubernetes'da konteynerga bitta.",
                "Umumiy holat — baza/Redis va **atomar** amallar.",
                "Keyingi mavzu: Docker.",
            ]),
        ],
        "exercises": [
            ("Uvicorn'da ishchilar sonini beruvchi parametr?", ["--workers", "workers"]),
            ("4 ishchida `lifespan` ishga tushish qismi necha marta bajariladi?", ["4", "to'rt"]),
        ],
        "quiz": [
            ("`--workers 4` da lifespan?", ["Har ishchida — 4 marta", "1 marta", "0 marta", "Faqat otada"], "Alohida jarayon."),
            ("Ishchilar soni uchun boshlang'ich mo'ljal?", ["CPU yadrolari soni", "100", "1 har doim", "RAM GB soni"], "Yadro."),
            ("`UPDATE h SET x = x + 1` nega xavfsiz?", ["Atomar — bitta bo'linmas amal", "Tez", "SQLite faqat", "Xavfsiz emas"], "Yo'qolmaydi."),
            ("\"O'qib, qo'shib, yozish\" muammosi?", ["Race condition — yozuv yo'qoladi", "Sekin", "Xato beradi", "Muammo yo'q"], "Orasiga kiradi."),
            ("Kubernetes'da odatda?", ["Konteynerga 1 ishchi, konteynerlar ko'p", "Bitta konteyner, 100 ishchi", "Workers majburiy", "Reload yoqiladi"], "93-mavzu."),
            ("Xotiradagi rate limit (daqiqada 10) 4 ishchida?", ["Amalda 40 gacha o'tadi", "10", "2.5", "0"], "Har biri alohida sanaydi."),
        ],
    },
]

HOMEWORK = [
    "1) Ilovangizni `--workers 2` bilan yoqing, endpoint `os.getpid()` qaytarsin; bir necha so'rovda ikki xil PID kelishini kuzating.",
    "2) 92.1-darsdagi \"o'qib-yozib\" variantini tranzaksiya (`BEGIN IMMEDIATE`) bilan to'g'rilang va 600 chiqishini tekshiring.",
]

EXTRA = [
    ("Ko'p jarayon?", ["--workers", "--reload", "--host", "--threads"], "Uvicorn."),
    ("Global o'zgaruvchi?", ["Har ishchida alohida", "Umumiy", "Redis'da", "Faylda"], "Xotira."),
    ("To'g'ri hisoblagich?", ["Atomar UPDATE", "Global int", "O'qib-yozish", "Cookie"], "Race yo'q."),
    ("--workers va --reload?", ["Birga ishlatilmaydi", "Majburiy birga", "Farqi yo'q", "Reload ustun"], "Alohida maqsad."),
    ("Rate limit qayerda?", ["Redis", "Global lug'at", "Frontend", "Cookie"], "Umumiy."),
]
