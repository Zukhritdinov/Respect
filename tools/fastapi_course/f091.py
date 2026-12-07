"""91-mavzu: Joylashtirish tushunchalari (FastAPI hujjati: Deployments Concepts).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — Deployments Concepts). Misollar haqiqiy alohida jarayonlar bilan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 91,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "Joylashtirish tushunchalari",
    "emoji": "🏪",
    "description": "Olti tushuncha: HTTPS, avtomatik ishga tushish, qayta ishga tushirish, replikatsiya, xotira va oldingi qadamlar; jarayonlar xotirasi alohida ekani va oddiy nazoratchi.",
}

LESSONS = [
    {
        "id": "91.1",
        "title": "Olti savol: kim hal qiladi?",
        "body": [
            ("life", "Do'kon ochish: eshik qulfi (HTTPS), ertalab o'zi ochiladigan eshik (avtomatik ishga tushish), chiroq o'chsa qayta yoqish (restart), bir nechta kassa (replikatsiya), har kassaga stol (xotira), ochishdan oldin tozalash (oldingi qadamlar)."),
            ("p", "Qaysi platformani tanlamang, oltita savolga javob bo'lishi kerak. Javob dasturingizda, vositada yoki bulut xizmatida bo'lishi mumkin — muhimi, **bo'lsin**:"),
            ("table", [
                ["Savol", "Nega", "Kim hal qiladi (misol)"],
                ["HTTPS", "Xavfsizlik", "Caddy, Traefik, bulut (90)"],
                ["Kompyuter yonganda o'zi ishga tushish", "Svet o'chdi-yondi — sayt ishlasin", "systemd, Docker, bulut"],
                ["Yiqilsa qayta ko'tarish", "Xotira tugashi, kutilmagan to'xtash", "systemd, Docker `--restart`"],
                ["Replikatsiya", "Ko'p yadro va ko'p so'rov", "`--workers` (92), bir nechta konteyner"],
                ["Xotira", "Nusxalar ko'paysa, xotira ham ko'payadi", "Hisob-kitob va chegara"],
                ["Oldingi qadamlar (migratsiya)", "Yangi kod eski jadval bilan ishlamaydi", "Alohida buyruq, **bir marta**"],
            ]),
            ("h3", "Replikatsiya va xotira: har jarayon alohida"),
            ("p", "**Jarayon** — dasturning ishlab turgan nusxasi. Ikki nusxa bitta kodni bajarsa ham, o'zgaruvchilari **bo'lishilmaydi**. Ikki haqiqiy jarayon bilan ko'ramiz:"),
            ("code", {
                "files": {"ishchi.py": "import os\n\nsoni = 0\nfor _ in range(3):\n    soni += 1\nprint(soni, os.getpid())\n"},
                "code": '''import subprocess
import sys

natijalar = []
for _ in range(2):
    p = subprocess.run([sys.executable, "ishchi.py"], capture_output=True, text=True)
    natijalar.append(p.stdout.split())

print("hisoblagichlar:", [int(n[0]) for n in natijalar])
print("jarayonlar har xil:", natijalar[0][1] != natijalar[1][1])

model_gb, ishchilar = 1.5, 4
print(f"{ishchilar} ishchi x {model_gb} GB model = {ishchilar * model_gb} GB xotira")''',
                "out": '''hisoblagichlar: [3, 3]
jarayonlar har xil: True
4 ishchi x 1.5 GB model = 6.0 GB xotira''',
                "lines": [(6, "Har chaqiruv — yangi jarayon: o'z xotirasi, o'z PID raqami."),
                          (9, "Ikkalasi 3 gacha sanadi. Bitta umumiy hisoblagich bo'lganda 6 bo'lardi."),
                          (13, "Katta model yuklaydigan ilovada xotira ishchilar soniga ko'payadi — serverni shunga qarab tanlang.")],
            }),
            ("warn", "Shuning uchun global o'zgaruvchidagi kesh, hisoblagich, WebSocket ro'yxati (71.2) yoki so'rovlar chegarasi bir nechta jarayonda **noto'g'ri** ishlaydi. Umumiy holat — bazada yoki Redis'da (92)."),
            ("h3", "Qayta ishga tushirish: nazoratchi"),
            ("p", "Endpoint'dagi oddiy xato jarayonni yiqitmaydi — FastAPI 500 qaytaradi va davom etadi. Lekin xotira tugasa yoki `sys.exit` bo'lsa, **butun jarayon** to'xtaydi va uni tashqaridan kimdir ko'tarishi kerak. Docker va systemd shu ishni qiladi; g'oyasi — oddiy sikl:"),
            ("code", {
                "files": {"beqaror.py": "from pathlib import Path\n\nf = Path('urinish.txt')\nn = int(f.read_text()) + 1 if f.exists() else 1\nf.write_text(str(n))\nraise SystemExit(0 if n == 3 else 1)\n"},
                "code": '''import subprocess
import sys


def nazoratchi(buyruq: list[str], eng_kop: int) -> str:
    for urinish in range(1, eng_kop + 1):
        kod = subprocess.run(buyruq).returncode
        print(f"{urinish}-ishga tushirish, chiqish kodi {kod}")
        if kod == 0:
            return "oddiy tugadi"
    return "juda ko'p yiqildi — to'xtatildi"


print(nazoratchi([sys.executable, "beqaror.py"], eng_kop=5))
print(nazoratchi([sys.executable, "-c", "raise SystemExit(1)"], eng_kop=2))''',
                "out": '''1-ishga tushirish, chiqish kodi 1
2-ishga tushirish, chiqish kodi 1
3-ishga tushirish, chiqish kodi 0
oddiy tugadi
1-ishga tushirish, chiqish kodi 1
2-ishga tushirish, chiqish kodi 1
juda ko'p yiqildi — to'xtatildi''',
                "lines": [(7, "Jarayon tugaguncha kutiladi. `0` — oddiy tugash, boshqa son — yiqilish."),
                          (6, "Chegara muhim: darhol yiqiladigan dasturni cheksiz qayta ko'tarish faqat resursni yeydi va xatoni yashiradi.")],
            }),
            ("h3", "Oldingi qadamlar"),
            ("p", "Baza migratsiyasi (`alembic upgrade head`) ilova ishga tushishidan **oldin** va **bitta** jarayonda bajarilishi kerak. Uni `lifespan` ga qo'ysangiz, 4 ishchi bir vaqtda to'rt marta bajaradi. To'g'risi — joylashtirish skriptida alohida buyruq:"),
            ("shell", """alembic upgrade head && uvicorn app.main:app --workers 4"""),
            ("tip", "Xotira va protsessor uchun taxminiy mo'ljal: 50–90% band. Doim 10% — pulni isrof qilyapsiz; doim 95% — birinchi katta oqimda yiqiladi."),
            ("summary", [
                "Olti savol: HTTPS, avtomatik start, restart, replikatsiya, xotira, oldingi qadamlar.",
                "Har jarayonning xotirasi alohida; umumiy holat — baza yoki Redis.",
                "Nazoratchi yiqilgan jarayonni qayta ko'taradi, lekin chegara bilan.",
                "Migratsiya — ilovadan oldin, bir marta.",
                "Keyingi mavzu: ishchi jarayonlar (workers).",
            ]),
        ],
        "exercises": [
            ("Bir xil kodning ishlab turgan nusxasi nima deyiladi?", ["jarayon", "process"]),
            ("1 GB model va 4 ishchi — modellar jami necha GB xotira oladi?", ["4"]),
            ("Alembic migratsiyasini bajaradigan buyruq?", ["alembic upgrade head"]),
        ],
        "quiz": [
            ("Global o'zgaruvchi 4 ishchida?", ["Har birida alohida", "Umumiy", "Bazada saqlanadi", "Xato beradi"], "Xotira alohida."),
            ("Endpoint'dagi oddiy istisno jarayonni yiqitadimi?", ["Yo'q — 500 qaytadi", "Ha", "Faqat async", "Faqat POST"], "Davom etadi."),
            ("Restartga nega chegara kerak?", ["Darhol yiqiladigan dastur cheksiz aylanmasin", "Tezlik", "Xavfsizlik", "Kerak emas"], "Xatoni yashiradi."),
            ("Migratsiyani lifespan'ga qo'ysak (4 ishchi)?", ["4 marta bajariladi", "1 marta", "Bajarilmaydi", "Xavfsiz"], "Bir marta bo'lishi kerak."),
            ("Kompyuter qayta yonganda ilovani kim ko'taradi?", ["systemd / Docker", "FastAPI", "Brauzer", "Git"], "Tashqi vosita."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihangiz uchun olti savolli jadvalni to'ldiring: har biriga \"kim hal qiladi?\".",
    "2) Nazoratchiga kutish qo'shing: har yiqilishdan keyin 1, 2, 4, 8 soniya (exponential backoff).",
]

EXTRA = [
    ("Jarayonlar xotirasi?", ["Alohida", "Umumiy", "Bazada", "Faylda"], "PID har xil."),
    ("Yiqilganni ko'tarish?", ["systemd, Docker", "Pydantic", "Alembic", "CORS"], "Nazoratchi."),
    ("Migratsiya qachon?", ["Ilovadan oldin, bir marta", "Har so'rovda", "Har ishchida", "To'xtaganda"], "Oldingi qadam."),
    ("Umumiy holat?", ["Baza/Redis", "Global o'zgaruvchi", "Cookie", "Log"], "Jarayonlararo."),
    ("Chiqish kodi 0?", ["Oddiy tugash", "Yiqilish", "Timeout", "Xotira tugadi"], "Muvaffaqiyat."),
]
