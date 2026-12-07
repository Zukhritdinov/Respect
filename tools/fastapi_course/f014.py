"""14-mavzu: Qo'shimcha ma'lumot turlari (FastAPI hujjati: Extra Data Types).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Extra Data Types), Pydantic v2 hujjati
(datetime, Decimal seriyalash), ISO 8601 standarti. Tekshirilgan nozik joylar: timedelta javobda soniyalar soni bo'lib chiqadi;
Decimal model ichida matn, alohida qaytarilganda esa float bo'lib seriyalanadi. Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 14,
    "group": "1-qism: Asoslar",
    "title": "Qo'shimcha ma'lumot turlari",
    "emoji": "🗓️",
    "description": "UUID, datetime, date, time, timedelta, vaqt mintaqalari, pul uchun Decimal, frozenset va bytes: JSON'da qanday yuboriladi, qanday o'giriladi va qaytariladi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 14.1
    {
        "id": "14.1",
        "title": "UUID va sana-vaqt turlari",
        "body": [
            ("p", "JSON'da faqat bir necha tur bor: matn, son, `true/false`, `null`, ro'yxat va obyekt. Sana, vaqt yoki noyob identifikator uchun alohida tur yo'q — "
                  "ular **matn** bo'lib yuboriladi. FastAPI (Pydantic orqali) bu matnlarni haqiqiy Python obyektlariga o'giradi va javobda yana matnga aylantiradi."),
            ("table", [
                ["Python turi", "JSON'da yuborilishi (ISO 8601)", "Misol"],
                ["`uuid.UUID`", "Matn", "`\"3fa85f64-5717-4562-b3fc-2c963f66afa6\"`"],
                ["`datetime`", "Matn: sana`T`vaqt", "`\"2026-11-21T09:00:00\"`"],
                ["`date`", "Matn: yil-oy-kun", "`\"2026-11-21\"`"],
                ["`time`", "Matn: soat:daqiqa[:soniya]", "`\"08:45\"`"],
                ["`timedelta`", "Matn (`PT1H30M`) yoki soniyalar soni", "`\"PT1H30M\"` yoki `5400`"],
            ]),
            ("code", {
                "code": '''from datetime import date, datetime, time, timedelta
from typing import Annotated
from uuid import UUID

from fastapi import Body, FastAPI

app = FastAPI()


@app.put("/tadbirlar/{tadbir_id}")
def tadbir(
    tadbir_id: UUID,
    boshlanish: Annotated[datetime, Body()],
    davomiylik: Annotated[timedelta, Body()],
    sana: Annotated[date, Body()],
    eslatma: Annotated[time, Body()],
):
    return {
        "id": tadbir_id,
        "tugash": boshlanish + davomiylik,
        "daqiqa": davomiylik.total_seconds() / 60,
        "hafta_kuni": sana.isoweekday(),
        "eslatma": eslatma,
        "davomiylik": davomiylik,
    }''',
                "http": [("PUT", "/tadbirlar/3fa85f64-5717-4562-b3fc-2c963f66afa6",
                          {"json": {"boshlanish": "2026-11-21T09:00:00", "davomiylik": "PT1H30M", "sana": "2026-11-21", "eslatma": "08:45"}}),
                         ("PUT", "/tadbirlar/123", {"json": {"boshlanish": "kecha", "davomiylik": 5400, "sana": "2026-13-01", "eslatma": "08:45"}})],
                "out": '''→ PUT /tadbirlar/3fa85f64-5717-4562-b3fc-2c963f66afa6
  body: {"boshlanish": "2026-11-21T09:00:00", "davomiylik": "PT1H30M", "sana": "2026-11-21", "eslatma": "08:45"}
← 200
{"id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "tugash": "2026-11-21T10:30:00", "daqiqa": 90.0, "hafta_kuni": 6, "eslatma": "08:45:00", "davomiylik": 5400.0}

→ PUT /tadbirlar/123
  body: {"boshlanish": "kecha", "davomiylik": 5400, "sana": "2026-13-01", "eslatma": "08:45"}
← 422
{"detail": [{"type": "uuid_parsing", "loc": ["path", "tadbir_id"], "msg": "Input should be a valid UUID, invalid length: found 3", "input": "123", "ctx": {"error": "invalid length: found 3"}}, {"type": "datetime_from_date_parsing", "loc": ["body", "boshlanish"], "msg": "Input should be a valid datetime or date, input is too short", "input": "kecha", "ctx": {"error": "input is too short"}}, {"type": "date_from_datetime_parsing", "loc": ["body", "sana"], "msg": "Input should be a valid date or datetime, month value is outside expected range of 1-12", "input": "2026-13-01", "ctx": {"error": "month value is outside expected range of 1-12"}}]}''',
                "lines": [(12, "`UUID` — 32 ta o'n oltilik raqamdan iborat noyob identifikator. Path parametri ham bo'la oladi; noto'g'ri formatdagi qiymat rad etiladi."),
                          (14, "`timedelta` — vaqt **oralig'i**. ISO 8601 ko'rinishida (`PT1H30M` — 1 soat 30 daqiqa) yoki soniyalar soni bilan yuborish mumkin."),
                          (20, "Funksiya ichida bular haqiqiy Python obyektlari: `datetime + timedelta` — yangi `datetime` (9:00 + 1:30 = 10:30)."),
                          (22, "`isoweekday()` — hafta kuni raqami: 1 — dushanba, 7 — yakshanba. 2026-yil 21-noyabr — shanba (6)."),
                          (24, "`time` javobda to'liq ko'rinishda qaytadi — soniyalari bilan: `08:45:00`."),
                          (25, "Diqqat: `timedelta` javobda `\"PT1H30M\"` emas, **soniyalar soni** — `5400.0` bo'lib chiqadi. Frontend bu formatni bilishi kerak.")],
            }),
            ("p", "Ikkinchi so'rovda uchta xato: UUID uzunligi noto'g'ri, `kecha` sana emas, 13-oy mavjud emas. `davomiylik: 5400` esa xato emas — son soniyalar sifatida qabul qilindi. "
                  "Pydantic xato xabarlari ancha batafsil: masalan, \"month value is outside expected range of 1-12\" — oy 1 dan 12 gacha bo'lishi kerak."),
            ("tip", "UUID nega kerak, oddiy `1, 2, 3` id'lar yetmaydimi? Ketma-ket id'lar ma'lumot sizdiradi (`/buyurtmalar/1042` dan do'konda nechta buyurtma borligini taxmin qilish mumkin) "
                    "va boshqa id'larni terib ko'rishni osonlashtiradi. UUID'ni taxmin qilib bo'lmaydi va uni turli serverlarda bir-biridan mustaqil yaratish mumkin."),
            ("summary", [
                "Sana, vaqt va UUID JSON'da ISO 8601 matni bo'lib yuboriladi; funksiyaga Python obyekti bo'lib keladi.",
                "`datetime + timedelta` kabi amallar funksiya ichida ishlaydi.",
                "Javobda `timedelta` soniyalar soni (`5400.0`), `time` esa soniyalari bilan qaytadi.",
                "Noto'g'ri sana yoki UUID — 422, batafsil xabar bilan.",
            ]),
        ],
        "exercises": [
            ("Vaqt oralig'ini (masalan 1 soat 30 daqiqa) ifodalaydigan Python turi?", ["timedelta"]),
            ("`timedelta` FastAPI javobida qanday ko'rinishda qaytadi? (bir so'z: ... soni)", ["soniyalar", "soniyalar soni", "soniya"]),
            ("Natija nima?\n`from datetime import date`\n`print(date(2026, 11, 21).isoweekday())`", ["6"], 'from datetime import date\nprint(date(2026, 11, 21).isoweekday())'),
        ],
        "quiz": [
            ("JSON'da sana qanday yuboriladi?", ["ISO 8601 matni (\"2026-11-21\")", "Maxsus sana turi", "Faqat son", "Ro'yxat [2026, 11, 21]"], "JSON'da sana turi yo'q."),
            ("`davomiylik: timedelta` ga `5400` yuborilsa?", ["1,5 soat sifatida qabul qilinadi", "422", "5400 kun", "5400 daqiqa"], "Soniyalar."),
            ("`time` turidagi `\"08:45\"` javobda?", ["\"08:45:00\"", "\"08:45\"", "525", "422"], "Soniyalar qo'shiladi."),
            ("UUID'ning ketma-ket id'ga nisbatan afzalligi?", ["Taxmin qilib bo'lmaydi va ma'lumot sizdirmaydi", "Qisqaroq", "Tezroq", "Odam uchun o'qishga qulay"], "Xavfsizlik."),
            ("`\"2026-13-01\"` sana sifatida?", ["422 — 13-oy yo'q", "2027-01-01 ga aylanadi", "200", "None"], "Oy 1–12."),
            ("Funksiya ichida `datetime` qiymati qaysi turda?", ["Python `datetime` obyekti", "Matn", "Son", "Lug'at"], "Pydantic o'giradi."),
        ],
    },
    # ------------------------------------------------------------------ 14.2
    {
        "id": "14.2",
        "title": "Vaqt mintaqasi: naive va aware",
        "body": [
            ("p", "\"Soat 14:00 da\" — Toshkentdami yoki Londondami? Bu farq 5 soat. Python'da mintaqasiz `datetime` **naive** (sodda), mintaqali esa **aware** (mintaqani biladigan) deyiladi. "
                  "Ular bilan ishlash qoidalari har xil, va API'da bu ko'p xatolar manbai."),
            ("code", {
                "code": '''from datetime import datetime, timezone
from typing import Annotated

from fastapi import Body, FastAPI

app = FastAPI()


@app.post("/vaqt")
def vaqt(v: Annotated[datetime, Body(embed=True)]):
    utc = v.astimezone(timezone.utc) if v.tzinfo else None
    return {"qabul": v, "mintaqa": str(v.tzinfo), "utc": utc}''',
                "http": [("POST", "/vaqt", {"json": {"v": "2026-11-21T14:00:00+05:00"}}), ("POST", "/vaqt", {"json": {"v": "2026-11-21T09:00:00Z"}}),
                         ("POST", "/vaqt", {"json": {"v": "2026-11-21T14:00:00"}}), ("POST", "/vaqt", {"json": {"v": 1763700000}})],
                "out": '''→ POST /vaqt
  body: {"v": "2026-11-21T14:00:00+05:00"}
← 200
{"qabul": "2026-11-21T14:00:00+05:00", "mintaqa": "+05:00", "utc": "2026-11-21T09:00:00+00:00"}

→ POST /vaqt
  body: {"v": "2026-11-21T09:00:00Z"}
← 200
{"qabul": "2026-11-21T09:00:00+00:00", "mintaqa": "UTC", "utc": "2026-11-21T09:00:00+00:00"}

→ POST /vaqt
  body: {"v": "2026-11-21T14:00:00"}
← 200
{"qabul": "2026-11-21T14:00:00", "mintaqa": "None", "utc": null}

→ POST /vaqt
  body: {"v": 1763700000}
← 200
{"qabul": "2025-11-21T04:40:00+00:00", "mintaqa": "UTC", "utc": "2025-11-21T04:40:00+00:00"}''',
                "lines": [(10, "`embed=True` — JSON `{\"v\": ...}` ko'rinishida bo'lishi uchun (10.3-dars)."),
                          (11, "Mintaqa ma'lum bo'lsa, vaqtni UTC'ga o'tkazamiz. Naive vaqtni o'tkazib bo'lmaydi — u qaysi mintaqada ekani noma'lum."),
                          (12, "`tzinfo` — vaqt mintaqasi ma'lumoti; naive vaqtda u `None`.")],
            }),
            ("table", [
                ["Yuborilgan", "Turi", "Ma'nosi"],
                ["`...T14:00:00+05:00`", "aware", "Toshkent vaqti bilan 14:00 = UTC 09:00"],
                ["`...T09:00:00Z`", "aware", "`Z` — \"Zulu\", ya'ni UTC"],
                ["`...T14:00:00`", "**naive**", "Qaysi mintaqa — noma'lum!"],
                ["`1763700000`", "aware (UTC)", "Unix vaqti — 1970-yildan beri o'tgan soniyalar"],
            ]),
            ("warn", "Naive vaqt eng xavflisi: server uni o'z mintaqasida deb tushunishi mumkin, frontend esa foydalanuvchi mintaqasida yuborgan bo'ladi. Natijada bron yoki uchrashuv bir necha soatga siljiydi. "
                     "Amaliy qoida: **bazada va API'da vaqtni UTC'da saqlang**, faqat foydalanuvchiga ko'rsatishda uning mintaqasiga o'tkazing."),
            ("tip", "Naive vaqtlarni umuman rad etish uchun Pydantic'da tayyor tur bor: `from pydantic import AwareDatetime`. U `\"2026-11-21T14:00:00\"` kabi mintaqasiz qiymatga 422 qaytaradi."),
            ("summary", [
                "Naive — mintaqasiz, aware — mintaqali (`+05:00`, `Z`).",
                "Unix vaqti (son) UTC'dagi aware `datetime` ga o'giriladi.",
                "Vaqtni UTC'da saqlang; naive vaqtni rad etish uchun `AwareDatetime`.",
            ]),
        ],
        "exercises": [
            ("ISO 8601 da UTC vaqtini bildiruvchi qisqa harf?", ["Z"]),
            ("Mintaqasiz `datetime` qanday ataladi? (inglizcha)", ["naive"]),
            ("Natija nima?\n`from datetime import datetime`\n`v = datetime.fromisoformat(\"2026-11-21T14:00:00+05:00\")`\n`print(v.utcoffset().total_seconds() / 3600)`", ["5.0"],
             'from datetime import datetime\nv = datetime.fromisoformat("2026-11-21T14:00:00+05:00")\nprint(v.utcoffset().total_seconds() / 3600)'),
        ],
        "quiz": [
            ("`\"2026-11-21T14:00:00+05:00\"` UTC bo'yicha soat nechi?", ["09:00", "14:00", "19:00", "05:00"], "14 − 5 = 9."),
            ("`\"...T14:00:00\"` (mintaqasiz) qanday datetime?", ["naive", "aware", "UTC", "Xato"], "tzinfo = None."),
            ("Vaqtni bazada qaysi mintaqada saqlash tavsiya etiladi?", ["UTC", "Server mintaqasida", "Foydalanuvchi mintaqasida", "Farqi yo'q"], "Yagona standart."),
            ("Naive vaqtlarni rad etadigan Pydantic turi?", ["AwareDatetime", "NaiveDatetime", "UTCDatetime", "StrictDatetime"], "Mintaqa majburiy."),
            ("JSON'dagi `1763700000` soni `datetime` maydonida?", ["Unix vaqti sifatida UTC sana-vaqtga o'giriladi", "422", "Yil 1763700000", "Matn bo'lib qoladi"], "1970-yildan soniyalar."),
        ],
    },
    # ------------------------------------------------------------------ 14.3
    {
        "id": "14.3",
        "title": "Pul uchun Decimal, frozenset va bytes",
        "body": [
            ("p", "Kompyuter `float` sonlarini ikkilik sanoq tizimida saqlaydi va `0.1` kabi oddiy kasrlarni aniq ifodalay olmaydi. Kundalik hisoblarda bu sezilmaydi, lekin pul bilan ishlaganda — sezilarli:"),
            ("code", {
                "code": '''from decimal import Decimal

print(0.1 + 0.2)
print(Decimal("0.1") + Decimal("0.2"))
jami = 0.0
for _ in range(10):
    jami += 0.1
print(jami, jami == 1.0)''',
                "out": "0.30000000000000004\n0.3\n0.9999999999999999 False",
                "lines": [(3, "`float`: kutilgan 0.3 o'rniga juda kichik xatolik bilan son. Million tranzaksiyada bunday xatoliklar yig'ilib boradi."),
                          (4, "`Decimal` o'nlik kasrlarni aniq saqlaydi. Uni **matndan** yaratish muhim: `Decimal(0.1)` float xatoligini ham o'zi bilan olib keladi."),
                          (8, "0.1 ni o'n marta qo'shsak, `float` da 1.0 chiqmaydi! (Eslatma: Python 3.12+ da `sum()` aniqroq qo'shadi, shuning uchun bu yerda oddiy sikl ishlatildi.)")],
            }),
            ("p", "FastAPI'da `Decimal` ishlatish oson, lekin javobga qanday chiqishini bilish kerak — bu yerda haqiqatan tekshirilgan nozik joy bor:"),
            ("code", {
                "code": '''from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Tolov(BaseModel):
    summa: Decimal
    teglar: frozenset[str] = frozenset()


@app.post("/tolovlar")
def tolov(t: Tolov):
    return {"model": t, "alohida": t.summa * 3, "matn": str(t.summa * 3), "turi": type(t.summa).__name__}''',
                "http": [("POST", "/tolovlar", {"json": {"summa": "0.10"}})],
                "out": '''→ POST /tolovlar
  body: {"summa": "0.10"}
← 200
{"model": {"summa": "0.10", "teglar": []}, "alohida": 0.3, "matn": "0.30", "turi": "Decimal"}''',
                "lines": [(10, "`Decimal` — pul summalari uchun. JSON'da matn (`\"0.10\"`) bo'lib yuborish eng xavfsiz: son bo'lib yuborilsa, frontend'da allaqachon float xatoligi bo'lishi mumkin."),
                          (11, "`frozenset` — o'zgarmas to'plam (`set` ning o'zgarmas varianti). JSON'da ro'yxat bo'lib keladi va ketadi."),
                          (16, "Uch xil chiqish usuli bir qatorda — natijada ular qanday farq qilishini ko'ramiz.")],
            }),
            ("table", [
                ["Qanday qaytarildi", "JSON'da", "Izoh"],
                ["Model ichida (`\"model\"`)", "`\"0.10\"` — matn", "Pydantic aniqlikni saqlaydi, hatto oxiridagi `0` ni ham"],
                ["Alohida `Decimal` (`\"alohida\"`)", "`0.3` — son", "FastAPI uni `float` ga aylantirdi — aniqlik yo'qolishi mumkin"],
                ["`str(...)` (`\"matn\"`)", "`\"0.30\"` — matn", "Aniq, chunki o'zimiz matnga aylantirdik"],
            ]),
            ("warn", "Pul summasini javobda doim **model ichida** yoki `str()` bilan qaytaring. Lug'atga yalang'och `Decimal` qo'ysangiz, FastAPI uni `float` ga aylantiradi va siz qochmoqchi bo'lgan muammo qaytib keladi. "
                     "19-mavzudagi `response_model` buni avtomatik hal qiladi."),
            ("p", "`bytes` turi ham bor: JSON'da u oddiy matn bo'lib keladi va UTF-8 baytlariga aylantiriladi. Haqiqiy fayllar (rasm, PDF) uchun esa JSON emas, maxsus usul ishlatiladi — 24-mavzu (Request Files)."),
            ("summary", [
                "Pul uchun `float` emas, `Decimal`; uni matndan yarating va JSON'da matn bo'lib yuboring.",
                "Model ichidagi `Decimal` matn bo'lib, alohida qaytarilgan `Decimal` esa float bo'lib seriyalanadi.",
                "`frozenset` — o'zgarmas to'plam; `bytes` — matn ko'rinishidagi baytlar; fayllar uchun boshqa usul.",
            ]),
        ],
        "exercises": [
            ("Pul summalari uchun qaysi Python turi ishlatiladi?", ["Decimal"]),
            ("Natija nima?\n`from decimal import Decimal`\n`print(Decimal(\"1.10\") * 2)`", ["2.20"], 'from decimal import Decimal\nprint(Decimal("1.10") * 2)'),
            ("O'zgarmas to'plam turi nomi?", ["frozenset"]),
        ],
        "quiz": [
            ("`0.1 + 0.2 == 0.3` (float) — natija?", ["False", "True", "Xato", "None"], "Ikkilik kasr xatoligi."),
            ("`Decimal` qanday yaratilishi kerak?", ["Matndan: `Decimal(\"0.1\")`", "Float'dan: `Decimal(0.1)`", "Farqi yo'q", "Faqat butun sondan"], "Float xatoligini olib kelmaslik uchun."),
            ("Model ichidagi `Decimal(\"0.10\")` JSON javobda?", ["\"0.10\" (matn)", "0.1 (son)", "0.10 (son)", "Xato"], "Aniqlik saqlanadi."),
            ("Lug'atda yalang'och `Decimal` qaytarilsa?", ["float ga aylanadi", "Matn bo'ladi", "Xato beradi", "O'chiriladi"], "Aniqlik yo'qolishi mumkin."),
            ("Rasm faylini yuklash uchun?", ["Maxsus fayl yuklash usuli (24-mavzu)", "`bytes` maydonli JSON", "Query parametr", "Header"], "JSON fayllar uchun emas."),
        ],
    },
    # ------------------------------------------------------------------ 14.4
    {
        "id": "14.4",
        "title": "Amaliyot: mehmonxona broni va mavzu xulosasi",
        "body": [
            ("p", "O'rganilgan turlarni bitta real vazifada birlashtiramiz: mehmonxona xonasini bron qilish. Bu yerda yangi narsa ham bor — **ikki maydonni bir-biri bilan solishtiradigan** tekshiruv: "
                  "chiqish sanasi kirishdan keyin bo'lishi shart. Bitta maydonga qo'yiladigan `Field` qoidalari bunga yetmaydi, shuning uchun Pydantic'ning `model_validator` i ishlatiladi."),
            ("code", {
                "code": '''from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator

app = FastAPI()


class Bron(BaseModel):
    xona: int = Field(ge=1)
    kirish: date
    chiqish: date
    tun_narxi: Decimal = Field(gt=0, decimal_places=2)

    @model_validator(mode="after")
    def sanalarni_tekshir(self):
        if self.chiqish <= self.kirish:
            raise ValueError("Chiqish sanasi kirishdan keyin bo'lishi kerak")
        return self


@app.post("/bronlar")
def bron(b: Bron):
    tunlar = (b.chiqish - b.kirish).days
    return {"xona": b.xona, "tunlar": tunlar, "jami": str(b.tun_narxi * tunlar)}''',
                "http": [("POST", "/bronlar", {"json": {"xona": 12, "kirish": "2026-12-28", "chiqish": "2027-01-02", "tun_narxi": "450000.00"}}),
                         ("POST", "/bronlar", {"json": {"xona": 12, "kirish": "2027-01-02", "chiqish": "2026-12-28", "tun_narxi": "450000.00"}}),
                         ("POST", "/bronlar", {"json": {"xona": 12, "kirish": "2026-12-28", "chiqish": "2027-01-02", "tun_narxi": "450000.555"}})],
                "out": '''→ POST /bronlar
  body: {"xona": 12, "kirish": "2026-12-28", "chiqish": "2027-01-02", "tun_narxi": "450000.00"}
← 200
{"xona": 12, "tunlar": 5, "jami": "2250000.00"}

→ POST /bronlar
  body: {"xona": 12, "kirish": "2027-01-02", "chiqish": "2026-12-28", "tun_narxi": "450000.00"}
← 422
{"detail": [{"type": "value_error", "loc": ["body"], "msg": "Value error, Chiqish sanasi kirishdan keyin bo'lishi kerak", "input": {"xona": 12, "kirish": "2027-01-02", "chiqish": "2026-12-28", "tun_narxi": "450000.00"}, "ctx": {"error": {}}}]}

→ POST /bronlar
  body: {"xona": 12, "kirish": "2026-12-28", "chiqish": "2027-01-02", "tun_narxi": "450000.555"}
← 422
{"detail": [{"type": "decimal_max_places", "loc": ["body", "tun_narxi"], "msg": "Decimal input should have no more than 2 decimal places", "input": "450000.555", "ctx": {"decimal_places": 2}}]}''',
                "lines": [(14, "`decimal_places=2` — kasr qismida ko'pi bilan 2 xona (tiyinlar). `450000.555` rad etiladi."),
                          (16, "`model_validator(mode=\"after\")` — barcha maydonlar alohida tekshirilib bo'lgandan **keyin** chaqiriladi. Shuning uchun `self.kirish` va `self.chiqish` allaqachon `date` obyektlari."),
                          (18, "Ikki sanani solishtiramiz. Xato bo'lsa `ValueError` — 422 javobiga aylanadi."),
                          (20, "Hammasi to'g'ri bo'lsa, modelning o'zini qaytarish shart."),
                          (25, "Ikki `date` ning ayirmasi — `timedelta`; `.days` — kunlar (tunlar) soni. 28-dekabrdan 2-yanvargacha — 5 tun."),
                          (26, "Jami summa `str()` bilan — 14.3-darsdagi qoida: pul aniqligi saqlanadi.")],
            }),
            ("p", "Ikkinchi xatoning `loc` i — faqat `[\"body\"]`: muammo bitta maydonda emas, **maydonlar o'rtasidagi munosabatda**. `input` da esa butun body ko'rsatilgan."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Tur", "JSON'da", "Javobda", "Eslatma"],
                ["`UUID`", "`\"3fa8...\"`", "matn", "Taxmin qilib bo'lmaydigan id"],
                ["`datetime`", "`\"2026-11-21T09:00:00+05:00\"`", "ISO matn", "Mintaqani unutmang; UTC'da saqlang"],
                ["`date`, `time`", "`\"2026-11-21\"`, `\"08:45\"`", "ISO matn", "`time` soniyalari bilan qaytadi"],
                ["`timedelta`", "`\"PT1H30M\"` yoki soniyalar", "soniyalar (`5400.0`)", "Frontend bilan kelishing"],
                ["`Decimal`", "`\"0.10\"` (matn tavsiya)", "model ichida matn", "Yalang'och holda float bo'ladi"],
                ["`frozenset`", "ro'yxat", "ro'yxat", "O'zgarmas to'plam"],
            ]),
            ("summary", [
                "Bir nechta maydonni birga tekshirish — `@model_validator(mode=\"after\")`; xatoda `loc: [\"body\"]`.",
                "`Field(decimal_places=2)` — pul summasidagi kasr xonalarini cheklash.",
                "`date - date` → `timedelta`, `.days` — kunlar soni.",
            ]),
        ],
        "exercises": [
            ("Bir nechta maydonni birga tekshirish uchun Pydantic dekoratori? (`@...`)", ["model_validator", "@model_validator"]),
            ("Kasr qismidagi xonalar sonini cheklaydigan `Field` argumenti?", ["decimal_places"]),
            ("Natija nima?\n`from datetime import date`\n`print((date(2027, 1, 2) - date(2026, 12, 28)).days)`", ["5"], 'from datetime import date\nprint((date(2027, 1, 2) - date(2026, 12, 28)).days)'),
        ],
        "quiz": [
            ("`model_validator(mode=\"after\")` qachon chaqiriladi?", ["Barcha maydonlar tekshirilgandan keyin", "Har bir maydondan oldin", "Javob qaytgandan keyin", "Server ishga tushganda"], "Maydonlar tayyor bo'lganda."),
            ("Maydonlararo xatoning `loc` i?", ["[\"body\"]", "[\"body\", \"chiqish\"]", "[\"chiqish\"]", "[]"], "Butun model darajasida."),
            ("`decimal_places=2` va `\"10.555\"`?", ["422 decimal_max_places", "10.56 ga yaxlitlanadi", "200", "10.55"], "Yaxlitlamaydi, rad etadi."),
            ("`date - date` natijasi qaysi tur?", ["timedelta", "int", "date", "float"], "Oraliq."),
            ("Model validatori oxirida nima qaytarilishi kerak?", ["`self`", "`True`", "`None`", "Lug'at"], "Model o'zi."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /uchrashuvlar`: `id: UUID` (path), `boshlanish: AwareDatetime`, `davomiylik: timedelta` (body). Javobda tugash vaqtini UTC'da qaytaring. Mintaqasiz vaqt yuborib, 422 ni tekshiring.",
    "2) `POST /chegirma`: `narx: Decimal` (`decimal_places=2`), `foiz: int` (0–90). Chegirmali narxni `str()` bilan va yalang'och `Decimal` bilan qaytarib, farqni yozing.",
    "3) Bron modeliga `mehmonlar: int` (1–4) qo'shing va `model_validator` da \"xona 1–5 bo'lsa ko'pi bilan 2 mehmon\" qoidasini tekshiring.",
]

EXTRA = [
    ("JSON'da `datetime` qanday yuboriladi?", ["ISO 8601 matni", "Maxsus tur", "Ro'yxat", "Lug'at"], "Matn."),
    ("`timedelta` javobda?", ["Soniyalar soni", "\"PT1H\"", "Daqiqalar", "Matn \"1:30\""], "5400.0 kabi."),
    ("Pul uchun tur?", ["Decimal", "float", "int", "str"], "Aniq o'nlik kasr."),
    ("Mintaqasiz datetime?", ["naive", "aware", "UTC", "local"], "tzinfo yo'q."),
    ("Ikki maydonni solishtirib tekshirish?", ["`model_validator`", "`Field(compare=...)`", "`Query`", "`AfterValidator` har bir maydonda"], "Model darajasi."),
]
