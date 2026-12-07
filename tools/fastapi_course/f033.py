"""33-mavzu: Dekoratordagi bog'liqliklar (FastAPI hujjati: Dependencies in path operation decorators).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Dependencies in path operation decorators). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 33,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Dekoratordagi bog'liqliklar",
    "emoji": "🎀",
    "description": "Qiymati kerak bo'lmagan tekshiruvlarni dekoratorga ko'chirish: @app.get(..., dependencies=[Depends(...)]), qaytgan qiymat tashlab yuboriladi, xatolar esa ishlaydi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 33.1
    {
        "id": "33.1",
        "title": "dependencies=[...]: faqat tekshiruv uchun",
        "body": [
            ("p", "Ba'zi bog'liqliklar hech qanday foydali qiymat qaytarmaydi — ular faqat **tekshiradi**: kalit to'g'rimi, so'rovlar chegarasi oshmadimi. "
                  "Bunday bog'liqlikni endpoint parametri qilsangiz, ishlatilmaydigan parametr paydo bo'ladi va muharrir \"o'zgaruvchi ishlatilmadi\" deb ogohlantiradi. "
                  "Buning o'rniga bog'liqlikni dekoratorning `dependencies` ro'yxatiga yozish mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()


def kalit_tekshir(x_kalit: Annotated[str, Header()]):
    if x_kalit != "maxfiy-kalit":
        raise HTTPException(status_code=403, detail="Kalit noto'g'ri")
    return "bu qiymat hech qayerga bormaydi"


def versiya_tekshir(x_versiya: Annotated[int, Header()] = 1):
    if x_versiya < 2:
        raise HTTPException(status_code=426, detail="Ilovani yangilang")


@app.get("/hisobot", dependencies=[Depends(kalit_tekshir), Depends(versiya_tekshir)])
def hisobot():
    return {"daromad": 1250000}''',
                "http": [("GET", "/hisobot", {"headers": {"X-Kalit": "maxfiy-kalit", "X-Versiya": "2"}}),
                         ("GET", "/hisobot", {"headers": {"X-Kalit": "maxfiy-kalit"}}),
                         ("GET", "/hisobot", {"headers": {"X-Kalit": "boshqa", "X-Versiya": "3"}}),
                         ("GET", "/hisobot", {"headers": {"X-Versiya": "3"}})],
                "out": '''→ GET /hisobot
  X-Kalit: maxfiy-kalit
  X-Versiya: 2
← 200
{"daromad": 1250000}

→ GET /hisobot
  X-Kalit: maxfiy-kalit
← 426
{"detail": "Ilovani yangilang"}

→ GET /hisobot
  X-Kalit: boshqa
  X-Versiya: 3
← 403
{"detail": "Kalit noto'g'ri"}

→ GET /hisobot
  X-Versiya: 3
← 422
{"detail": [{"type": "missing", "loc": ["header", "x-kalit"], "msg": "Field required", "input": null}]}''',
                "lines": [(11, "Qaytgan qiymat dekoratordagi bog'liqlikda **tashlab yuboriladi** — endpoint uni olmaydi. Shuning uchun bunday funksiyalar odatda hech narsa qaytarmaydi."),
                          (14, "Ikkinchi tekshiruv — o'z header'i va standart qiymati bilan. Parametrlar oddiy bog'liqlikdagidek o'qiladi va tekshiriladi."),
                          (19, "`dependencies` — `Depends(...)` lar ro'yxati. Ular ro'yxatdagi tartibda bajariladi va endpoint'dan oldin ishlaydi."),
                          (20, "Endpoint parametrlarsiz va toza: tekshiruv uning imzosida ko'rinmaydi.")],
            }),
            ("p", "Natijalar bo'yicha: bog'liqliklarning `HTTPException` lari, header tekshiruvi (422) — hammasi oddiy bog'liqlikdagidek ishlaydi. Yagona farq — qaytgan qiymat endpoint'ga berilmaydi. "
                  "Bunday bog'liqliklar ham ichma-ich zanjirga ega bo'lishi va `/docs` hujjatida o'z parametrlarini (bu yerda `x-kalit`, `x-versiya`) ko'rsatishi mumkin."),
            ("table", [
                ["Qaerda", "Qiymat endpoint'ga keladimi", "Qachon ishlatiladi"],
                ["Parametrda: `u: Annotated[T, Depends(f)]`", "Ha", "Natija kerak (foydalanuvchi, sessiya)"],
                ["Dekoratorda: `dependencies=[Depends(f)]`", "Yo'q", "Faqat tekshiruv (kalit, chegara)"],
                ["Ilova/router'da: `FastAPI(dependencies=[...])`", "Yo'q", "Barcha endpoint'lar uchun (34-mavzu)"],
            ]),
            ("summary", [
                "`dependencies=[Depends(f), ...]` — natijasi kerak bo'lmagan tekshiruvlar uchun.",
                "Qaytgan qiymat tashlab yuboriladi; xatolar va tekshiruvlar odatdagidek ishlaydi.",
                "Bog'liqliklar ro'yxat tartibida, endpoint'dan oldin bajariladi.",
                "Keyingi mavzu: bog'liqlikni butun ilovaga qo'llash.",
            ]),
        ],
        "exercises": [
            ("Dekoratorda bog'liqliklar ro'yxati beriladigan parametr nomi?", ["dependencies"]),
            ("Dekoratordagi bog'liqlik qaytargan qiymat endpoint'ga keladimi? (ha/yo'q)", ["yo'q", "yoq", "Yo'q", "Yoq"]),
        ],
        "quiz": [
            ("Dekoratordagi bog'liqlik `HTTPException` ko'tarsa?", ["Endpoint chaqirilmaydi, xato qaytadi", "E'tiborsiz qoldiriladi", "Endpoint baribir ishlaydi", "500"], "Xatolar ishlaydi."),
            ("Dekoratordagi bog'liqlik qachon mos?", ["Faqat tekshiruv kerak, natija emas", "Natija kerak bo'lsa", "Har doim", "Hech qachon"], "Masalan kalit tekshiruvi."),
            ("`dependencies=[...]` ichidagi bog'liqliklar tartibi?", ["Ro'yxat tartibida", "Tasodifiy", "Teskari", "Alifbo bo'yicha"], "Ketma-ket."),
            ("Dekoratordagi bog'liqlik parametrlari /docs da?", ["Ko'rinadi", "Ko'rinmaydi", "Faqat tags bilan", "Faqat summary bilan"], "OpenAPI'ga tushadi."),
            ("Majburiy header'li dekorator bog'liqligi, header yo'q?", ["422", "403", "200", "404"], "Tekshiruv xatosi."),
        ],
    },
]

HOMEWORK = [
    "1) `ish_vaqti_tekshir` bog'liqligini yozing: soat 9:00–18:00 oralig'ida bo'lmasa 503 qaytarsin (vaqtni `X-Soat` header'idan oling, test qilish oson bo'lishi uchun). Uni dekoratorga qo'shing.",
    "2) Bitta endpoint'ga uchta dekorator bog'liqligi qo'shing va har birida `print` bilan qaysi tartibda bajarilishini tekshiring.",
]

EXTRA = [
    ("Dekoratordagi bog'liqliklar parametri?", ["dependencies", "depends", "checks", "guards"], "Ro'yxat."),
    ("Qaytgan qiymat?", ["Tashlab yuboriladi", "Endpoint'ga beriladi", "Javobga qo'shiladi", "Xato"], "Faqat tekshiruv."),
    ("Xato ko'tarilsa?", ["Endpoint chaqirilmaydi", "Davom etadi", "E'tiborsiz", "Takrorlanadi"], "Odatdagidek."),
    ("Qachon ishlatiladi?", ["Natija kerak bo'lmaganda", "Har doim", "Faqat POST", "Faqat async"], "Tekshiruvlar."),
    ("Barcha endpoint'larga qo'llash?", ["FastAPI(dependencies=[...])", "Har biriga yozish", "Mumkin emas", "@app.all"], "34-mavzu."),
]
