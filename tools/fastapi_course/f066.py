"""66-mavzu: Dataclass'lardan foydalanish (FastAPI hujjati: Using Dataclasses).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Using Dataclasses), Pydantic hujjati (dataclasses). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 66,
    "group": "11-qism: Ilg'or qo'llanma — bog'liqliklar va xavfsizlik",
    "title": "Dataclass'lardan foydalanish",
    "emoji": "🧾",
    "description": "Standart dataclasses.dataclass ni so'rov tanasi va javob turi sifatida ishlatish, ichma-ich dataclass'lar, Field cheklovlari uchun pydantic.dataclasses va BaseModel bilan farqlari.",
}

LESSONS = [
    # ------------------------------------------------------------------ 66.1
    {
        "id": "66.1",
        "title": "@dataclass so'rov tanasi va javob sifatida",
        "body": [
            ("p", "Loyihada allaqachon Python'ning standart `@dataclass` klasslari bo'lsa (masalan, boshqa kutubxonadan), ularni Pydantic modellariga qayta yozish shart emas. "
                  "FastAPI dataclass'ni ham tushunadi: Pydantic uni ichkarida tekshiruv uchun o'raydi, shuning uchun turlar tekshiriladi, JSON'ga aylantiriladi va hujjatga yoziladi:"),
            ("code", {
                "code": '''from dataclasses import dataclass, field

from fastapi import FastAPI

app = FastAPI()


@dataclass
class Muallif:
    ism: str
    tugilgan: int


@dataclass
class Kitob:
    nom: str
    narx: int
    muallif: Muallif
    teglar: list[str] = field(default_factory=list)
    izoh: str | None = None


@app.post("/kitoblar")
def yarat(kitob: Kitob) -> Kitob:
    print(type(kitob).__name__, type(kitob.muallif).__name__)
    kitob.teglar.append("yangi")
    return kitob''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob", "narx": "70000", "muallif": {"ism": "Abdulla Qahhor", "tugilgan": 1907}}}),
                         ("POST", "/kitoblar", {"json": {"nom": "Sarob", "narx": "qimmat", "muallif": {"ism": "A. Qahhor"}}})],
                "out": '''Kitob Muallif
→ POST /kitoblar
  body: {"nom": "Sarob", "narx": "70000", "muallif": {"ism": "Abdulla Qahhor", "tugilgan": 1907}}
← 200
{"nom": "Sarob", "narx": 70000, "muallif": {"ism": "Abdulla Qahhor", "tugilgan": 1907}, "teglar": ["yangi"], "izoh": null}

→ POST /kitoblar
  body: {"nom": "Sarob", "narx": "qimmat", "muallif": {"ism": "A. Qahhor"}}
← 422
{"detail": [{"type": "int_parsing", "loc": ["body", "narx"], "msg": "Input should be a valid integer, unable to parse string as an integer", "input": "qimmat"}, {"type": "missing", "loc": ["body", "muallif", "tugilgan"], "msg": "Field required", "input": {"ism": "A. Qahhor"}}]}''',
                "lines": [(8, "Oddiy standart `@dataclass` — Pydantic import qilinmagan."),
                          (18, "Ichma-ich dataclass ham ishlaydi (12-mavzudagi ichma-ich modellar kabi)."),
                          (19, "O'zgaruvchan standart qiymat (`list`) uchun `field(default_factory=list)` — dataclass qoidasi."),
                          (25, "Endpoint'ga haqiqiy `Kitob` dataclass obyekti keladi; matn `\"70000\"` songa aylantirilgan."),
                          (27, "Return turi `Kitob` — javob ham dataclass bo'yicha JSON'ga aylantiriladi va hujjatlanadi.")],
            }),
            ("p", "Ikkinchi so'rov odatdagi 422 xatolarini berdi: `narx` son emas, `muallif.tugilgan` yo'q. Ya'ni tekshiruv Pydantic modellaridagidek ishlaydi."),
            ("h3", "Cheklovlar kerak bo'lsa: pydantic.dataclasses"),
            ("p", "Standart dataclass'da `Field(gt=0)` kabi qoidalarni yozib bo'lmaydi. Buning uchun Pydantic'ning o'z dataclass dekoratori bor — yozilishi bir xil, lekin `Field` qo'llab-quvvatlanadi:"),
            ("code", {
                "code": '''from pydantic import Field, ValidationError
from pydantic.dataclasses import dataclass


@dataclass
class Narx:
    summa: int = Field(gt=0)
    valyuta: str = Field(default="UZS", pattern=r"^[A-Z]{3}$")


print(Narx(summa=15000))
try:
    Narx(summa=-5, valyuta="sum")
except ValidationError as e:
    print([x["type"] for x in e.errors()])''',
                "out": '''Narx(summa=15000, valyuta='UZS')
['greater_than', 'string_pattern_mismatch']''',
                "lines": [(2, "`pydantic.dataclasses.dataclass` — standart dataclass o'rniga."),
                          (7, "`Field` qoidalari ishlaydi; obyekt yaratilganda tekshiriladi."),
                          (15, "Ikkala maydon xatosi birga qaytdi.")],
            }),
            ("table", [
                ["", "`@dataclass` (standart)", "`pydantic.dataclasses.dataclass`", "`BaseModel`"],
                ["FastAPI'da tana/javob", "Ha", "Ha", "Ha"],
                ["`Field` cheklovlari", "Yo'q", "Ha", "Ha"],
                ["`model_dump`, `model_validate` metodlari", "Yo'q", "Yo'q", "Ha"],
                ["Qachon", "Tayyor dataclass'lar bor", "Dataclass uslubi + tekshiruv", "Yangi kod uchun standart tanlov"],
            ]),
            ("summary", [
                "Standart `@dataclass` so'rov tanasi va javob turi sifatida ishlaydi — tekshiruv va hujjat bilan.",
                "Ichma-ich dataclass'lar ham qo'llab-quvvatlanadi.",
                "Cheklovlar kerak bo'lsa — `pydantic.dataclasses.dataclass` + `Field`.",
                "Yangi kodda `BaseModel` qulayroq: `model_dump`, `model_validate`, `model_config`.",
                "Keyingi mavzu: ilg'or middleware'lar.",
            ]),
        ],
        "exercises": [
            ("Dataclass'da ro'yxat turidagi standart qiymat uchun nima ishlatiladi? (`field(...=list)`)", ["default_factory", "default_factory=list"]),
            ("`Field` cheklovlari bilan dataclass uchun modul? (`from ... import dataclass`)", ["pydantic.dataclasses"]),
        ],
        "quiz": [
            ("Standart `@dataclass` FastAPI tanasida tekshiriladimi?", ["Ha, Pydantic o'raydi", "Yo'q", "Faqat str", "Faqat javobda"], "Ichkarida Pydantic."),
            ("Standart dataclass'da `Field(gt=0)`?", ["Ishlamaydi — pydantic.dataclasses kerak", "Ishlaydi", "Xato", "Faqat int"], "Cheklov."),
            ("`model_dump` dataclass'da bormi?", ["Yo'q", "Ha", "Faqat pydantic.dataclasses'da", "Faqat FastAPI'da"], "BaseModel metodi."),
            ("Yangi kod uchun standart tanlov?", ["BaseModel", "dataclass", "dict", "NamedTuple"], "Qulayroq."),
            ("Ichma-ich dataclass?", ["Ishlaydi", "Ishlamaydi", "Faqat bir daraja", "Xato"], "Qo'llab-quvvatlanadi."),
        ],
    },
]

HOMEWORK = [
    "1) Mavjud uchta Pydantic modelingizdan birini standart `@dataclass` ga o'giring va endpoint ishlashi, `/docs` dagi sxema o'zgarmaganini tekshiring.",
    "2) `pydantic.dataclasses` bilan `Manzil` (shahar, ko'cha, pochta indeksi — 6 raqam andozasi) yozing va noto'g'ri indeksda xatoni ko'ring.",
]

EXTRA = [
    ("Dataclass tanasi?", ["Ishlaydi", "Ishlamaydi", "Faqat GET", "Faqat javob"], "Pydantic o'raydi."),
    ("Cheklovli dataclass?", ["pydantic.dataclasses", "dataclasses", "typing", "attrs"], "Field bilan."),
    ("Ro'yxat standart qiymati?", ["field(default_factory=list)", "= []", "list()", "None"], "Dataclass qoidasi."),
    ("BaseModel afzalligi?", ["model_dump va boshqa metodlar", "Tezroq har doim", "Kamroq kod", "Tekshiruvsiz"], "Qulaylik."),
    ("Dataclass javob turi?", ["-> Kitob ishlaydi", "Mumkin emas", "Faqat dict", "Faqat response_class"], "Hujjatlanadi."),
]
