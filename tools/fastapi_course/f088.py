"""88-mavzu: FastAPI versiyalari (FastAPI hujjati: About FastAPI versions).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — About FastAPI versions), PEP 440 (versiya cheklovlari). Misollar `packaging` bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 88,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "FastAPI versiyalarini boshqarish",
    "emoji": "🔧",
    "description": "Nega versiyani qotirish kerak, 0.x versiyalarda MINOR va PATCH ma'nosi, requirements.txt cheklovlari (==, >=, <, ~=), xavfsiz yangilash tartibi va eskirgan imkoniyatlarni oldindan topish.",
}

LESSONS = [
    {
        "id": "88.1",
        "title": "Versiyani qotirish va xavfsiz yangilash",
        "body": [
            ("p", "`requirements.txt` da shunchaki `fastapi` yozilsa, bugun o'rnatilgan versiya bilan uch oydan keyin serverga o'rnatilgani har xil bo'ladi. Kompyuteringizda ishlagan kod serverda buzilishi mumkin — siz esa hech narsani o'zgartirmagansiz. Shuning uchun versiya **qotiriladi** (pin)."),
            ("p", "Versiya `0.162.3` uch qismdan iborat. FastAPI hali `1.0` ga yetmagan, va bunday loyihalarda qoida qat'iyroq:"),
            ("table", [
                ["Qism", "O'zgarsa", "Xavf (0.x da)"],
                ["PATCH (`0.162.`**`3`**)", "Xatolar tuzatilgan", "Past — odatda buzmaydi"],
                ["MINOR (`0.`**`162`**`.3`)", "Yangi imkoniyat **va buzuvchi o'zgarish** bo'lishi mumkin", "Tekshirib yangilang"],
                ["MAJOR (**`0`**`.162.3`)", "Hali `0`", "—"],
            ]),
            ("p", "Cheklovlar `pip` uchun qanday ma'no berishini tekshiramiz:"),
            ("code", {
                "code": '''from packaging.specifiers import SpecifierSet

versiyalar = ["0.161.9", "0.162.0", "0.162.5", "0.163.0", "1.0.0"]
for cheklov in ["==0.162.0", "~=0.162.0", ">=0.162.0,<0.163.0", ">=0.115", ""]:
    mos = [v for v in versiyalar if SpecifierSet(cheklov).contains(v)]
    print(f"fastapi{cheklov:<20} -> {mos}")''',
                "out": '''fastapi==0.162.0            -> ['0.162.0']
fastapi~=0.162.0            -> ['0.162.0', '0.162.5']
fastapi>=0.162.0,<0.163.0   -> ['0.162.0', '0.162.5']
fastapi>=0.115              -> ['0.161.9', '0.162.0', '0.162.5', '0.163.0', '1.0.0']
fastapi                     -> ['0.161.9', '0.162.0', '0.162.5', '0.163.0', '1.0.0']''',
                "lines": [(4, "Beshta yozuv: aniq versiya, \"mos relizlar\", qo'lda diapazon, faqat pastki chegara va umuman cheklovsiz."),
                          (5, "`SpecifierSet` — `pip` ham ishlatadigan qoidalar (PEP 440).")],
            }),
            ("list", [
                "`==0.162.0` — eng qat'iy: hamma joyda aynan bir xil. Server uchun eng ishonchli.",
                "`~=0.162.0` — `>=0.162.0,<0.163.0` bilan bir xil: xato tuzatishlarini oladi, buzuvchi o'zgarishlarni emas.",
                "`>=0.115` — pastki chegara bor, yuqorisi **yo'q**: kelajakdagi buzuvchi versiyalar ham o'rnatilaveradi.",
            ]),
            ("tip", "Faqat FastAPI'ni qotirish yetmaydi: uning bog'liqliklari (Starlette, Pydantic) ham o'zgaradi. To'liq qotirish uchun qulf-fayl ishlating: `pip freeze > requirements.lock`, yoki `uv` / Poetry'ning o'z qulf-fayli. Starlette versiyasini alohida yozmang — mos versiyani FastAPI o'zi tanlaydi."),
            ("h3", "Xavfsiz yangilash tartibi"),
            ("steps", [
                "Testlaringiz bor va o'tyapti (50–77). Testsiz yangilash — ko'r-ko'rona.",
                "Yangi versiyaning release notes sahifasida **Breaking Changes** bo'limini o'qing.",
                "Alohida tarmoqda (git branch) yangilang va testlarni ogohlantirishlarni xatoga aylantirib ishga tushiring: `pytest -W error::DeprecationWarning`.",
                "Tuzating, yangi versiyani qotiring, serverga chiqaring.",
            ]),
            ("p", "Uchinchi qadam nega muhim: eskirgan imkoniyat bugun faqat ogohlantiradi, ertaga esa o'chiriladi. Ogohlantirishni xatoga aylantirsangiz, uni oldindan topasiz:"),
            ("code", {
                "code": '''import warnings

from fastapi import FastAPI

app = FastAPI()

with warnings.catch_warnings():
    warnings.simplefilter("error")
    try:
        @app.on_event("startup")
        def boshlanish():
            pass
    except DeprecationWarning as e:
        print("topildi:", str(e).strip().splitlines()[0])''',
                "out": '''topildi: on_event is deprecated, use lifespan event handlers instead.''',
                "lines": [(8, "`simplefilter(\"error\")` — ogohlantirishlar istisno bo'lib ko'tariladi. `pytest -W error` aynan shuni qiladi."),
                          (10, "Eskirgan `on_event` (72-mavzu) — oddiy holatda jimgina ishlaydi, ogohlantirish ko'pincha e'tiborsiz qoladi.")],
            }),
            ("summary", [
                "0.x da MINOR o'zgarish buzishi mumkin — versiyani qotiring.",
                "`==` — aniq; `~=0.162.0` — faqat PATCH; `>=` yolg'iz — xavfli.",
                "Bog'liqliklar uchun qulf-fayl; Starlette'ni alohida qotirmang.",
                "Yangilash: testlar → release notes → `-W error` bilan sinash → qotirish.",
                "Keyingi mavzu: serverni qo'lda ishga tushirish.",
            ]),
        ],
        "exercises": [
            ("`>=0.162.0,<0.163.0` ning qisqa yozilishi?", ["~=0.162.0"]),
            ("0.x versiyalarda buzuvchi o'zgarish qaysi qism oshganda bo'lishi mumkin? (MAJOR/MINOR/PATCH)", ["MINOR", "minor"]),
        ],
        "quiz": [
            ("`~=0.162.0` qaysi versiyaga ruxsat beradi?", ["0.162.5", "0.163.0", "1.0.0", "0.161.9"], "Faqat PATCH."),
            ("`fastapi>=0.115` kamchiligi?", ["Yuqori chegara yo'q", "Juda qat'iy", "Ishlamaydi", "Kamchilik yo'q"], "Buzuvchi versiya ham."),
            ("Starlette'ni alohida qotirish?", ["Kerak emas — FastAPI o'zi tanlaydi", "Majburiy", "Tavsiya etiladi", "Mumkin emas"], "Ziddiyat chiqadi."),
            ("Yangilashdan oldin nima bo'lishi shart?", ["Testlar", "Docker", "VPS", "Kubernetes"], "Aks holda ko'r-ko'rona."),
            ("`pytest -W error::DeprecationWarning`?", ["Eskirgan imkoniyatlarni xatoga aylantiradi", "Testlarni o'chiradi", "Tezlashtiradi", "Log yozadi"], "Oldindan topish."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihangizning `requirements.txt` ini ko'ring: qaysi paketlarda yuqori chegara yo'q? `pip freeze` yordamida hozirgi versiyalarni qotiring.",
    "2) `pytest -W error::DeprecationWarning` bilan testlarni ishga tushirib, chiqqan birinchi ogohlantirishni tuzating.",
]

EXTRA = [
    ("Aniq versiya?", ["==", ">=", "~=", "!="], "Bir xil."),
    ("Faqat PATCH?", ["~=0.162.0", ">=0.162", "==0.*", "<1.0"], "Mos reliz."),
    ("0.x da buzuvchi o'zgarish?", ["MINOR", "PATCH", "Faqat MAJOR", "Hech qachon"], "Qoida."),
    ("Qulf-fayl?", ["Barcha bog'liqliklar aniq versiyasi", "Faqat FastAPI", "Parollar", "Log"], "pip freeze."),
    ("Buzuvchi o'zgarishlar qayerda yoziladi?", ["Release notes", "README", "requirements.txt", "/docs"], "Breaking Changes."),
]
