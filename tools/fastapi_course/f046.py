"""46-mavzu: Fon vazifalari (FastAPI hujjati: Background Tasks).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Background Tasks). Barcha misollar TestClient bilan; bajarilish tartibi print orqali ko'rsatiladi.
"""

STYLE = 2

TOPIC = {
    "id": 46,
    "group": "8-qism: Oqimlar va fon vazifalari",
    "title": "Fon vazifalari (BackgroundTasks)",
    "emoji": "⏳",
    "description": "Javob yuborilgandan keyin bajariladigan ishlar: BackgroundTasks parametri, add_task, bog'liqlik ichidan vazifa qo'shish, bajarilish tartibi va qachon Celery kabi navbat tizimi kerakligi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 46.1
    {
        "id": "46.1",
        "title": "BackgroundTasks: javobdan keyin bajariladigan ishlar",
        "body": [
            ("p", "Foydalanuvchi ro'yxatdan o'tdi — unga xush kelibsiz xati yuborish kerak. Xat yuborish 2–3 soniya olishi mumkin, lekin foydalanuvchi buni kutishi shart emas: "
                  "\"ro'yxatdan o'tdingiz\" javobi darhol ketsin, xat esa keyin yuborilsin. FastAPI'da buning uchun `BackgroundTasks` parametri bor:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import BackgroundTasks, Depends, FastAPI

app = FastAPI()


def xat_yubor(email: str, mavzu: str):
    print(f"[fon] {email} ga xat yuborildi: {mavzu}")


def jurnalga_yoz(xabar: str):
    print(f"[fon] jurnal: {xabar}")


def sorov_jurnali(fon: BackgroundTasks, x_kim: str | None = None):
    fon.add_task(jurnalga_yoz, f"so'rov: {x_kim or 'mehmon'}")


@app.post("/royxat")
def royxat(email: str, fon: BackgroundTasks, _: Annotated[None, Depends(sorov_jurnali)]):
    fon.add_task(xat_yubor, email, mavzu="Xush kelibsiz!")
    print("endpoint: javob qaytaryapti")
    return {"xabar": "Ro'yxatdan o'tdingiz, xat yuboriladi"}''',
                "http": [("POST", "/royxat?email=aziz@misol.uz")],
                "out": '''endpoint: javob qaytaryapti
[fon] jurnal: so'rov: mehmon
[fon] aziz@misol.uz ga xat yuborildi: Xush kelibsiz!
→ POST /royxat?email=aziz@misol.uz
← 200
{"xabar": "Ro'yxatdan o'tdingiz, xat yuboriladi"}''',
                "lines": [(8, "Fon vazifasi — oddiy funksiya (`def` yoki `async def`). U endpoint'dan alohida, javobdan keyin chaqiriladi."),
                          (16, "Bog'liqlik ham `BackgroundTasks` olishi mumkin — FastAPI endpoint va bog'liqliklarga **bitta** umumiy obyektni beradi."),
                          (21, "Parametr turi `BackgroundTasks` — FastAPI uni o'zi yaratib beradi (`Depends` shart emas)."),
                          (22, "`add_task(funksiya, *argumentlar, **kalitli)` — funksiyani navbatga qo'yadi. Hozir chaqirilmaydi!"),
                          (24, "Endpoint javobni qaytaradi; navbatdagi vazifalar faqat shundan keyin, qo'shilgan tartibda bajariladi.")],
            }),
            ("p", "Chop etilgan tartibni ko'ring: avval endpoint javob qaytardi, keyin bog'liqlik qo'shgan jurnal vazifasi, oxirida xat. Vazifalar qo'shilish tartibida bajarildi — "
                  "bog'liqlik endpoint'dan oldin ishlagani uchun uning vazifasi birinchi."),
            ("h3", "Qachon BackgroundTasks yetmaydi?"),
            ("p", "Fon vazifalari **o'sha server jarayonida** bajariladi. Bu kichik ishlar uchun qulay, lekin cheklovlari bor:"),
            ("table", [
                ["Vaziyat", "BackgroundTasks", "Navbat tizimi (Celery, RQ, arq)"],
                ["Xat, bildirishnoma, log", "Mos", "Ortiqcha"],
                ["Bir necha daqiqalik og'ir hisob", "Server resursini band qiladi", "Mos — alohida ishchilarda"],
                ["Server qayta ishga tushsa", "Bajarilmagan vazifalar yo'qoladi", "Navbatda saqlanadi"],
                ["Xatoda qayta urinish", "Yo'q (o'zingiz yozasiz)", "Bor"],
                ["Natijani keyin so'rash", "Yo'q", "Bor (vazifa holati)"],
            ]),
            ("warn", "Fon vazifasiga so'rovdagi baza sessiyasini (`SessiyaDep`) uzatmang: vazifa ishlaganda sessiya allaqachon yopilgan bo'lishi mumkin. Vazifa ichida yangi sessiya oching: `with Session(engine) as s: ...`."),
            ("summary", [
                "`fon: BackgroundTasks` parametri + `fon.add_task(f, *args, **kwargs)`.",
                "Vazifalar javob yuborilgandan keyin, qo'shilgan tartibda bajariladi.",
                "Bog'liqliklar ham xuddi shu obyektga vazifa qo'sha oladi.",
                "Og'ir, uzoq yoki ishonchli bajarilishi shart bo'lgan ishlar — navbat tizimi (Celery va h.k.).",
                "Keyingi mavzu: API hujjatini sozlash (metama'lumotlar va hujjat manzillari).",
            ]),
        ],
        "exercises": [
            ("Fon vazifasini navbatga qo'yadigan metod? (`fon....(funksiya, ...)`)", ["add_task"]),
            ("Fon vazifalari javob yuborilishidan oldin bajariladimi yoki keyinmi?", ["keyin", "Keyin"]),
        ],
        "quiz": [
            ("`add_task` chaqirilganda funksiya?", ["Navbatga qo'yiladi, javobdan keyin bajariladi", "Darhol bajariladi", "Hech qachon", "Alohida serverda"], "Keyin."),
            ("Bir nechta vazifa qaysi tartibda?", ["Qo'shilgan tartibda", "Teskari", "Parallel tasodifiy", "Alifbo bo'yicha"], "Navbat."),
            ("Bog'liqlik va endpoint'dagi BackgroundTasks?", ["Bitta umumiy obyekt", "Ikki xil obyekt", "Bog'liqlikda ishlamaydi", "Xato"], "Umumiy."),
            ("Server qayta ishga tushsa bajarilmagan fon vazifalari?", ["Yo'qoladi", "Saqlanadi", "Qayta bajariladi", "Bazaga yoziladi"], "Jarayon ichida."),
            ("10 daqiqalik video qayta ishlash uchun?", ["Navbat tizimi (Celery)", "BackgroundTasks", "Middleware", "Endpoint ichida"], "Og'ir ish."),
            ("Fon vazifasiga so'rov sessiyasini uzatish?", ["Yo'q — vazifada yangi sessiya oching", "Ha, tavsiya etiladi", "Majburiy", "Farqi yo'q"], "Yopilgan bo'lishi mumkin."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /buyurtma` yozing: buyurtmani saqlab, darhol javob qaytarsin; fon vazifasi esa `buyurtmalar.log` fayliga yozsin va \"SMS yuborildi\" deb chop etsin.",
    "2) Fon vazifasida baza bilan ishlang: vazifa ichida `with Session(engine) as s:` ochib, buyurtma holatini `\"yuborildi\"` ga o'zgartirsin.",
]

EXTRA = [
    ("Fon vazifalari parametri turi?", ["BackgroundTasks", "Depends", "Request", "Thread"], "FastAPI beradi."),
    ("Vazifa qo'shish?", ["add_task", "run", "submit", "schedule"], "Navbat."),
    ("Qachon bajariladi?", ["Javobdan keyin", "Javobdan oldin", "Ilova yuklanganda", "Har daqiqada"], "Keyin."),
    ("Og'ir ishlar uchun?", ["Celery kabi navbat tizimi", "BackgroundTasks", "Middleware", "CORS"], "Alohida ishchilar."),
    ("Vazifa funksiyasi?", ["def yoki async def", "Faqat async", "Faqat klass", "Faqat lambda"], "Ikkalasi."),
]
