"""44-mavzu: JSON Lines oqimi (FastAPI hujjati: Stream JSON Lines).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Stream JSON Lines), JSON Lines formati (jsonlines.org). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 44,
    "group": "8-qism: Oqimlar va fon vazifalari",
    "title": "JSON Lines oqimi",
    "emoji": "🚿",
    "description": "Javobni bitta katta JSON emas, qatorma-qator oqim sifatida yuborish: yield qiladigan endpoint, Iterable[Model] tur izohi, application/jsonl, har bir element tekshiruvi va mijozda qatorlab o'qish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 44.1
    {
        "id": "44.1",
        "title": "yield qiluvchi endpoint: application/jsonl",
        "body": [
            ("p", "Oddiy endpoint butun javobni tayyorlab, keyin bir martada yuboradi. 100 000 ta yozuvli eksport yoki sekin hisoblanadigan natijalarda bu yomon: "
                  "mijoz hamma narsa tayyor bo'lguncha kutadi, server esa butun ro'yxatni xotirada ushlaydi. **JSON Lines** formatida har bir element alohida qatorda yuboriladi va mijoz "
                  "ularni kelishi bilan o'qiy boshlaydi. FastAPI'da buning uchun endpoint `return` o'rniga `yield` qiladi:"),
            ("code", {
                "code": '''from collections.abc import Iterable

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Buyurtma(BaseModel):
    id: int
    summa: int


def bazadan_oqish():
    for i in range(1, 4):
        print(f"bazadan {i}-yozuv o'qildi")
        yield {"id": i, "summa": i * 15000}


@app.get("/eksport")
def eksport() -> Iterable[Buyurtma]:
    for yozuv in bazadan_oqish():
        yield Buyurtma(**yozuv)''',
                "http": [("GET", "/eksport", {"show_headers": ["content-type"]})],
                "out": '''bazadan 1-yozuv o'qildi
bazadan 2-yozuv o'qildi
bazadan 3-yozuv o'qildi
→ GET /eksport
← 200
  content-type: application/jsonl
{"id":1,"summa":15000}
{"id":2,"summa":30000}
{"id":3,"summa":45000}''',
                "lines": [(14, "Ma'lumot manbai ham generator: yozuvlar bittadan o'qiladi, hammasi birdaniga xotiraga yuklanmaydi."),
                          (21, "Tur izohi `Iterable[Buyurtma]` — FastAPI har bir elementni `Buyurtma` sifatida tekshiradi va hujjatga yozadi. Asinxron manba bo'lsa: `async def` + `AsyncIterable[...]`."),
                          (23, "`yield` — element tayyor bo'lishi bilan mijozga ketadi. Javob `application/jsonl` turida, har element — bitta qator JSON.")],
            }),
            ("p", "Javob tanasi — uchta mustaqil JSON qatori, umumiy `[...]` qavssiz. Shuning uchun mijoz oxirini kutmasdan har qatorni alohida `json.loads` qila oladi. "
                  "Har element tur izohi bo'yicha tekshiriladi: modelga mos kelmaydigan qiymat `yield` qilinsa, oqim server xatosi bilan uziladi (19-mavzudagi `ResponseValidationError` kabi)."),
            ("h3", "Mijoz tomonida: qatorlab o'qish"),
            ("p", "`httpx` (va `TestClient`) bilan oqimni `stream` + `iter_lines` orqali o'qish mumkin — har qator kelishi bilan qayta ishlanadi:"),
            ("code", {
                "code": '''import json
from collections.abc import Iterable

from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/sonlar")
def sonlar() -> Iterable[int]:
    for i in range(3):
        yield i * i


with TestClient(app).stream("GET", "/sonlar") as javob:
    for qator in javob.iter_lines():
        print("keldi:", json.loads(qator))''',
                "out": '''keldi: 0
keldi: 1
keldi: 4''',
                "lines": [(16, "`stream(...)` — javobni to'liq kutmasdan, oqim sifatida ochadi."),
                          (17, "`iter_lines()` — har bir qatorni kelishi bilan beradi; har biri — alohida JSON.")],
            }),
            ("table", [
                ["", "Oddiy JSON", "JSON Lines"],
                ["Endpoint", "`return royxat`", "`yield element`"],
                ["Content-Type", "`application/json`", "`application/jsonl`"],
                ["Tana", "`[{...}, {...}]`", "`{...}\\n{...}\\n`"],
                ["Mijoz", "hammasini kutadi", "har qatorni darhol o'qiydi"],
                ["Server xotirasi", "butun ro'yxat", "bitta element"],
            ]),
            ("summary", [
                "`yield` qiluvchi endpoint javobni JSON Lines oqimi sifatida yuboradi (`application/jsonl`).",
                "Tur izohi `Iterable[Model]` (yoki `AsyncIterable[Model]`) — har element tekshiriladi.",
                "Mijoz: `stream(...)` + `iter_lines()`.",
                "Keyingi mavzu: brauzer uchun oqim — Server-Sent Events.",
            ]),
        ],
        "exercises": [
            ("JSON Lines oqimining Content-Type qiymati?", ["application/jsonl"]),
            ("Oqim endpoint'ida har bir element qaysi kalit so'z bilan yuboriladi?", ["yield"]),
            ("Javobni qatorlab o'qiydigan httpx metodi? (`javob....()`)", ["iter_lines"]),
        ],
        "quiz": [
            ("JSON Lines tanasi qanday?", ["Har qatorda alohida JSON", "Bitta katta ro'yxat", "CSV", "XML"], "Qatorma-qator."),
            ("`Iterable[Buyurtma]` tur izohi nima beradi?", ["Har element tekshiriladi va hujjatlanadi", "Hech narsa", "Javob ro'yxatga aylanadi", "Kesh"], "Element sxemasi."),
            ("Oqimning asosiy foydasi?", ["Mijoz kutmaydi, server xotirasi tejaladi", "Xavfsizlik", "Siqish", "Shifrlash"], "Katta eksport."),
            ("Asinxron manba uchun tur izohi?", ["AsyncIterable[Model]", "list[Model]", "Iterable", "Awaitable"], "async def + yield."),
            ("Modelga mos kelmaydigan element yield qilinsa?", ["Oqim server xatosi bilan uziladi", "E'tiborsiz qoldiriladi", "422", "Matnga aylanadi"], "Har element tekshiriladi."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi kitoblar bazasidan barcha yozuvlarni `select(Kitob)` natijasini aylanib `yield` qiladigan `/kitoblar/eksport` oqimini yozing.",
    "2) Mijoz skriptini yozing: oqimni o'qib, har qatordagi summani qo'shib boradi va oxirida jami summani chiqaradi.",
]

EXTRA = [
    ("JSON Lines Content-Type?", ["application/jsonl", "application/json", "text/csv", "text/event-stream"], "jsonl."),
    ("Oqim endpoint'i?", ["yield qiladi", "return list", "print", "await"], "Generator."),
    ("Element tur izohi?", ["Iterable[Model]", "list[Model]", "dict", "str"], "Har element."),
    ("Mijozda qatorlab o'qish?", ["iter_lines", "json()", "text", "read_all"], "Oqim."),
    ("JSON Lines'da umumiy `[...]` bormi?", ["Yo'q", "Ha", "Faqat boshida", "Faqat oxirida"], "Mustaqil qatorlar."),
]
