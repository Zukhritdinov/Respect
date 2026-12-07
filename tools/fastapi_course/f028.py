"""28-mavzu: JSON'ga moslashtirish — jsonable_encoder (FastAPI hujjati: JSON Compatible Encoder).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — JSON Compatible Encoder), Python json moduli.
Barcha misollar haqiqatan ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 28,
    "group": "4-qism: Xatolar va sozlamalar",
    "title": "JSON'ga moslashtirish (jsonable_encoder)",
    "emoji": "🔄",
    "description": "Nega json.dumps datetime va Pydantic modellarni tushunmaydi, jsonable_encoder ularni qanday JSON'ga mos turlarga aylantiradi va model_dump(mode=\"json\") bilan farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 28.1
    {
        "id": "28.1",
        "title": "jsonable_encoder: Python obyektlarini JSON'ga tayyorlash",
        "body": [
            ("p", "FastAPI javoblarni JSON'ga o'zi aylantiradi. Lekin ba'zan buni **o'zingiz** qilishingiz kerak: ma'lumotni JSON maydonli bazaga, keshga (Redis) yoki faylga yozishda. "
                  "Shunda Python'ning standart `json` moduli bilan muammo chiqadi:"),
            ("code", {
                "code": '''import json
from datetime import datetime

from pydantic import BaseModel


class Buyurtma(BaseModel):
    nom: str
    vaqt: datetime


b = Buyurtma(nom="Choynak", vaqt=datetime(2026, 11, 22, 9, 30))
json.dumps(b.model_dump())''',
                "error": "TypeError: Object of type datetime is not JSON serializable",
                "lines": [(13, "`model_dump()` oddiy lug'at beradi, lekin ichida `datetime` obyekti qoladi — `json` moduli uni matnga aylantirishni bilmaydi.")],
            }),
            ("p", "`jsonable_encoder` — FastAPI'ning o'zi javoblar uchun ishlatadigan funksiya. U istalgan Python obyektini (Pydantic modeli, `datetime`, `UUID`, `set`, `Decimal`...) "
                  "faqat JSON tushunadigan turlardan — lug'at, ro'yxat, matn, son, `bool`, `None` — iborat tuzilmaga aylantiradi:"),
            ("code", {
                "code": '''import json
from datetime import datetime

from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel


class Buyurtma(BaseModel):
    nom: str
    vaqt: datetime


b = Buyurtma(nom="Choynak", vaqt=datetime(2026, 11, 22, 9, 30))
tayyor = jsonable_encoder(b)
print(tayyor)
print(json.dumps(tayyor, ensure_ascii=False))
print(jsonable_encoder({"teglar": {"yangi"}, "juft": (1, 2)}))
print(b.model_dump(mode="json"))''',
                "out": "{'nom': 'Choynak', 'vaqt': '2026-11-22T09:30:00'}\n{\"nom\": \"Choynak\", \"vaqt\": \"2026-11-22T09:30:00\"}\n{'teglar': ['yangi'], 'juft': [1, 2]}\n{'nom': 'Choynak', 'vaqt': '2026-11-22T09:30:00'}",
                "lines": [(4, "`jsonable_encoder` — `fastapi.encoders` modulidan."),
                          (14, "Natija — oddiy Python lug'ati, lekin `datetime` endi ISO matn. Bu hali JSON **matn** emas — JSON'ga **mos** tuzilma."),
                          (16, "Endi `json.dumps` bemalol ishlaydi."),
                          (17, "To'plam (`set`) va kortej ro'yxatga aylanadi — JSON'da ular yo'q."),
                          (18, "Pydantic modeli uchun muqobil: `model_dump(mode=\"json\")` — xuddi shu natija, FastAPI'siz ham ishlaydi.")],
            }),
            ("table", [
                ["Vosita", "Nima qaytaradi", "Qachon"],
                ["`model.model_dump()`", "Lug'at, ichida Python obyektlari (`datetime`)", "Python ichida ishlash"],
                ["`model.model_dump(mode=\"json\")`", "JSON'ga mos lug'at", "Faqat Pydantic modeli bo'lsa"],
                ["`model.model_dump_json()`", "Tayyor JSON **matn**", "Faylga, keshga yozish"],
                ["`jsonable_encoder(obj)`", "JSON'ga mos tuzilma", "Aralash obyektlar (modellar ro'yxati, lug'atlar)"],
            ]),
            ("tip", "29-mavzuda (`PUT`/`PATCH` bilan yangilash) `jsonable_encoder` bazadagi \"saqlangan\" ma'lumotni tayyorlash uchun ishlatiladi. Pydantic modellari bilan ishlaganda esa `model_dump(mode=\"json\")` ko'pincha yetarli."),
            ("summary", [
                "`json.dumps` `datetime`, `UUID`, `Decimal`, modellarni tushunmaydi — `TypeError`.",
                "`jsonable_encoder(obj)` — JSON'ga mos lug'at/ro'yxat (matn emas!).",
                "Pydantic modeli uchun muqobil: `model_dump(mode=\"json\")` yoki tayyor matn — `model_dump_json()`.",
                "Keyingi mavzu: ma'lumotlarni yangilash (`PUT` va `PATCH`).",
            ]),
        ],
        "exercises": [
            ("`jsonable_encoder` qaysi moduldan import qilinadi? (`from ... import jsonable_encoder`)", ["fastapi.encoders"]),
            ("Pydantic modelini JSON'ga mos lug'atga aylantirish uchun `model_dump` ga qanday argument beriladi? (`mode=...`)", ["\"json\"", "json", "'json'", "mode=\"json\"", "mode='json'"]),
            ("Natija nima?\n`from fastapi.encoders import jsonable_encoder`\n`print(jsonable_encoder({\"a\": (1, 2, 3)}))`", ["{'a': [1, 2, 3]}"],
             'from fastapi.encoders import jsonable_encoder\nprint(jsonable_encoder({"a": (1, 2, 3)}))'),
        ],
        "quiz": [
            ("`json.dumps({\"t\": datetime.now()})` natijasi?", ["TypeError", "ISO matn", "Unix vaqt", "None"], "json moduli datetime'ni bilmaydi."),
            ("`jsonable_encoder` nima qaytaradi?", ["JSON'ga mos Python lug'ati/ro'yxati", "JSON matn", "bytes", "Pydantic modeli"], "Hali matn emas."),
            ("`set` jsonable_encoder'dan keyin?", ["Ro'yxat", "To'plam", "Matn", "Xato"], "JSON'da set yo'q."),
            ("Tayyor JSON matn kerak bo'lsa (Pydantic modeli)?", ["`model_dump_json()`", "`model_dump()`", "`jsonable_encoder`", "`str(model)`"], "Matn."),
            ("FastAPI javoblarni qanday JSON'ga aylantiradi?", ["Ichida jsonable_encoder (yoki Pydantic seriyalash) bilan", "json.dumps bilan to'g'ridan-to'g'ri", "str() bilan", "Aylantirmaydi"], "O'sha mexanizm."),
        ],
    },
]

HOMEWORK = [
    "1) Buyurtmalar ro'yxatini (`list[Buyurtma]`, ichida `datetime`, `Decimal`, `UUID`) `jsonable_encoder` bilan JSON faylga yozing va qayta o'qib, `Buyurtma.model_validate` bilan tiklang.",
    "2) Bitta modelda `model_dump()`, `model_dump(mode=\"json\")` va `model_dump_json()` natijalarini solishtiring va turlarini (`type(...)`) chop eting.",
]

EXTRA = [
    ("`jsonable_encoder` qayerdan?", ["fastapi.encoders", "fastapi.json", "pydantic", "json"], "Modul nomi."),
    ("`json.dumps` + `datetime`?", ["TypeError", "Ishlaydi", "Bo'sh matn", "None"], "Seriyalanmaydi."),
    ("`model_dump(mode=\"json\")`?", ["JSON'ga mos lug'at", "JSON matn", "bytes", "Model"], "datetime → matn."),
    ("`model_dump_json()`?", ["JSON matn", "Lug'at", "Ro'yxat", "bytes"], "Tayyor matn."),
    ("Kortej jsonable_encoder'dan keyin?", ["Ro'yxat", "Kortej", "Matn", "Lug'at"], "JSON'da kortej yo'q."),
]
