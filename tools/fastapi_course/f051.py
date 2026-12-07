"""51-mavzu: Xatolarni topish — debugging (FastAPI hujjati: Debugging).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Debugging), Python hujjati (__name__, breakpoint, logging).
"""

STYLE = 2

TOPIC = {
    "id": 51,
    "group": "9-qism: Hujjat, frontend va sinov",
    "title": "Xatolarni topish (debugging)",
    "emoji": "🐞",
    "description": "Ilovani python fayl.py bilan ishga tushirish (if __name__ == \"__main__\" va uvicorn.run), muharrirda to'xtash nuqtalari, breakpoint() va print o'rniga logging.",
}

LESSONS = [
    # ------------------------------------------------------------------ 51.1
    {
        "id": "51.1",
        "title": "uvicorn.run, __name__ va to'xtash nuqtalari",
        "body": [
            ("p", "Muharrirda (VS Code, PyCharm) dasturni **qadamma-qadam** bajarib, o'zgaruvchilarni ko'rish — xatoni topishning eng tez yo'li. "
                  "Buning uchun ilovani oddiy Python fayli kabi ishga tushirish qulay: `python main.py`. Faylning oxiriga shunday blok qo'shiladi:"),
            ("code", {
                "code": '''import uvicorn
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def bosh():
    natija = {"salom": "dunyo"}
    return natija


print("modul nomi:", __name__)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)''',
                "http": [("GET", "/")],
                "out": '''modul nomi: misol
→ GET /
← 200
{"salom": "dunyo"}''',
                "lines": [(13, "`__name__` — joriy modul nomi. Fayl to'g'ridan-to'g'ri ishga tushirilsa — `\"__main__\"`, boshqa joydan import qilinsa — fayl nomi."),
                          (15, "Faqat `python main.py` bilan ishga tushirilganda server yonadi. `fastapi dev`, `uvicorn main:app` yoki testlar faylni **import** qiladi — bu blok ishlamaydi."),
                          (16, "`uvicorn.run(app, ...)` — serverni kod ichidan ishga tushirish. Muharrirning debug rejimi aynan shu yo'l bilan ilovani boshqaradi.")],
            }),
            ("p", "Natijada `modul nomi: misol` chiqdi — kurs yig'uvchisi faylni modul sifatida **import** qildi (xuddi testlar kabi), shuning uchun `uvicorn.run` ishlamadi va so'rov oddiy bajarildi. "
                  "Shu blok tufayli bitta fayl ham serverni yoqish, ham test qilish uchun yaraydi."),
            ("h3", "To'xtash nuqtalari"),
            ("list", [
                "**Muharrirda**: qator raqami yonini bosib qizil nuqta (breakpoint) qo'ying va faylni Debug rejimida ishga tushiring. So'rov kelganda dastur shu qatorda to'xtaydi, o'zgaruvchilarni ko'rish mumkin.",
                "**Kodda**: `breakpoint()` qatorini yozing — terminalda `pdb` ochiladi: `p natija` (qiymatni ko'rish), `n` (keyingi qator), `c` (davom etish).",
                "Ish tugagach `breakpoint()` ni olib tashlang — aks holda server so'rovda to'xtab qoladi.",
            ]),
            ("h3", "print o'rniga logging"),
            ("p", "`print` tez, lekin serverda uni o'chirib-yoqish, darajaga ajratish yoki faylga yozish qiyin. `logging` moduli buning uchun:"),
            ("code", {
                "code": '''import logging
import sys

from fastapi import FastAPI

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout, force=True)
log = logging.getLogger("dokon")
logging.getLogger("httpx").setLevel(logging.WARNING)

app = FastAPI()


@app.get("/kitob/{kid}")
def kitob(kid: int):
    log.debug("bu ko'rinmaydi — daraja INFO dan past")
    log.info("kitob so'raldi: %s", kid)
    if kid > 100:
        log.warning("katta raqam: %s", kid)
    return {"kid": kid}''',
                "http": [("GET", "/kitob/5"), ("GET", "/kitob/500")],
                "out": '''INFO dokon: kitob so'raldi: 5
INFO dokon: kitob so'raldi: 500
WARNING dokon: katta raqam: 500
→ GET /kitob/5
← 200
{"kid": 5}

→ GET /kitob/500
← 200
{"kid": 500}''',
                "lines": [(6, "Umumiy sozlama: qaysi darajadan boshlab, qanday formatda va qayerga (`stream`) chiqarish. Standart holatda log `stderr` ga yoziladi; misolda natijada ko'rinishi uchun `stdout`. Serverda darajani `WARNING` ga ko'tarib, ortiqcha xabarlarni o'chirish mumkin."),
                          (7, "Har modul o'z nomli logger'iga ega — log'da xabar qayerdan kelgani ko'rinadi."),
                          (8, "Kutubxonalar ham o'z logger'iga yozadi. `TestClient` ishlatadigan `httpx` har so'rovni INFO darajasida yozadi — uning darajasini ko'tarib, shovqinni o'chiramiz."),
                          (15, "`debug` — eng past daraja; `INFO` sozlamasida ko'rinmaydi."),
                          (16, "Qiymatni `%s` bilan bering (f-string emas) — daraja o'chiq bo'lsa, matn umuman yasalmaydi.")],
            }),
            ("summary", [
                "`if __name__ == \"__main__\": uvicorn.run(app)` — `python main.py` va muharrir debug rejimi uchun; import qilinganda ishlamaydi.",
                "To'xtash nuqtasi: muharrirda qizil nuqta yoki kodda `breakpoint()`.",
                "`print` o'rniga `logging`: darajalar (DEBUG, INFO, WARNING, ERROR), nomli logger'lar.",
                "Keyingi mavzu: ilg'or qo'llanmaga kirish.",
            ]),
        ],
        "exercises": [
            ("Fayl to'g'ridan-to'g'ri ishga tushirilganda `__name__` qiymati?", ["__main__", "\"__main__\""]),
            ("Kodda dasturni to'xtatib, pdb ochadigan o'rnatilgan funksiya?", ["breakpoint", "breakpoint()"]),
            ("`logging` da `INFO` dan yuqori, ogohlantirish darajasi?", ["WARNING", "warning"]),
        ],
        "quiz": [
            ("`uvicorn main:app` bilan ishga tushirilganda `if __name__ == \"__main__\":` bloki?", ["Ishlamaydi — fayl import qilinadi", "Ishlaydi", "Ikki marta ishlaydi", "Xato beradi"], "Import."),
            ("`breakpoint()` qoldirilsa serverda?", ["So'rov shu yerda to'xtab qoladi", "Hech narsa", "Faqat log", "Server qayta yonadi"], "Olib tashlang."),
            ("`log.debug` (`level=INFO`)?", ["Ko'rinmaydi", "Ko'rinadi", "Xato", "Faylga yoziladi"], "Daraja past."),
            ("Nega `log.info(\"%s\", x)` f-string'dan yaxshi?", ["Daraja o'chiq bo'lsa matn yasalmaydi", "Chiroyliroq", "Majburiy", "Tezroq yoziladi"], "Kechiktirilgan formatlash."),
            ("pdb'da qiymatni ko'rish buyrug'i?", ["p o'zgaruvchi", "show", "echo", "print!"], "p."),
        ],
    },
]

HOMEWORK = [
    "1) O'z ilovangizga `if __name__ == \"__main__\":` blokini qo'shing va VS Code'da to'xtash nuqtasi bilan bitta endpoint'ni qadamma-qadam bajaring.",
    "2) Barcha `print` larni `logging` ga almashtiring; ishlab chiqishda `DEBUG`, serverda `WARNING` darajasi muhit o'zgaruvchisidan o'qilsin.",
]

EXTRA = [
    ("To'g'ridan-to'g'ri ishga tushirilgan fayl `__name__`?", ["__main__", "main", "fayl nomi", "None"], "Maxsus nom."),
    ("Kod ichidan server?", ["uvicorn.run(app)", "app.run()", "fastapi.start()", "serve(app)"], "uvicorn."),
    ("Kodda to'xtash nuqtasi?", ["breakpoint()", "stop()", "debug()", "pause()"], "pdb."),
    ("print o'rniga?", ["logging", "sys.stdout", "warnings", "input"], "Darajalar."),
    ("Eng past log darajasi?", ["DEBUG", "INFO", "WARNING", "ERROR"], "Tafsilot."),
]
