"""12-mavzu: Ichma-ich modellar (FastAPI hujjati: Body - Nested Models).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Body - Nested Models), Pydantic v2 hujjati (HttpUrl).
Eslatma: `set[str]` elementlari tartibi Python'da kafolatlanmagan, shuning uchun misollarda `sorted()` bilan chiqariladi.
Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 12,
    "group": "1-qism: Asoslar",
    "title": "Ichma-ich modellar",
    "emoji": "🪆",
    "description": "Ro'yxat va to'plam maydonlari, model ichidagi model, modellar ro'yxati, chuqur ichma-ichlik, HttpUrl, sof ro'yxat va lug'at body hamda chuqur xatolarni loc orqali topish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 12.1
    {
        "id": "12.1",
        "title": "Ro'yxat va to'plam maydonlari",
        "body": [
            ("p", "Real ma'lumot kamdan-kam hollarda \"tekis\" bo'ladi. Kitobning bir nechta tegi, buyurtmaning bir nechta mahsuloti, foydalanuvchining bir nechta manzili bor. "
                  "Eng oddiy holatdan boshlaymiz: maydon qiymati — ro'yxat."),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Kitob(BaseModel):
    nom: str
    baholar: list[int] = []
    teglar: set[str] = set()


@app.post("/kitoblar")
def yarat(kitob: Kitob):
    return {"nom": kitob.nom, "baholar": kitob.baholar, "teglar": sorted(kitob.teglar), "teglar_soni": len(kitob.teglar)}''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob", "baholar": [5, "4", 5], "teglar": ["roman", "klassika", "roman"]}}),
                         ("POST", "/kitoblar", {"json": {"nom": "Sarob", "baholar": [5, "a'lo"]}})],
                "out": '''→ POST /kitoblar
  body: {"nom": "Sarob", "baholar": [5, "4", 5], "teglar": ["roman", "klassika", "roman"]}
← 200
{"nom": "Sarob", "baholar": [5, 4, 5], "teglar": ["klassika", "roman"], "teglar_soni": 2}

→ POST /kitoblar
  body: {"nom": "Sarob", "baholar": [5, "a'lo"]}
← 422
{"detail": [{"type": "int_parsing", "loc": ["body", "baholar", 1], "msg": "Input should be a valid integer, unable to parse string as an integer", "input": "a'lo"}]}''',
                "lines": [(9, "`list[int]` — butun sonlar ro'yxati. Har bir element alohida tekshiriladi va o'giriladi: `\"4\"` → `4`."),
                          (10, "`set[str]` — matnlar **to'plami**: takroriy qiymatlar avtomatik olib tashlanadi. Teg ikki marta yuborilsa ham, bitta qoladi."),
                          (15, "To'plam elementlarining tartibi kafolatlanmagan, shuning uchun javobda `sorted()` bilan alifbo tartibida qaytaramiz.")],
            }),
            ("p", "Ikkinchi so'rovdagi xatoning `loc` iga qarang: `[\"body\", \"baholar\", 1]`. Uchinchi element — **indeks**: xato ro'yxatning ikkinchi elementida (sanash 0 dan). "
                  "Frontend xatoli elementni aniq belgilab ko'rsatishi mumkin."),
            ("warn", "Ro'yxat uchun `baholar: list[int] = []` yozish Pydantic'da xavfsiz: har bir model obyekti o'z nusxasini oladi. Oddiy Python funksiyalarida esa o'zgaruvchan standart qiymat "
                     "(`def f(x=[])`) mashhur xato manbai (Python kursi, funksiyalar mavzusi). Bu farqni chalkashtirmang."),
            ("summary", [
                "`list[T]` — ro'yxat; har bir element `T` turiga o'giriladi va tekshiriladi.",
                "`set[T]` — takrorlarsiz to'plam; tartibi kafolatlanmagan.",
                "Ro'yxat ichidagi xato: `loc` da indeks — `[\"body\", \"baholar\", 1]`.",
            ]),
        ],
        "exercises": [
            ("Takroriy qiymatlarni avtomatik olib tashlaydigan tur izohi? (matnlar uchun)", ["set[str]"]),
            ("`loc: [\"body\", \"baholar\", 2]` — xato ro'yxatning nechanchi elementida? (odamcha sanash: 1, 2, 3...)", ["3", "uchinchi"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    t: set[int] = set()`\n`print(len(M(t=[1, 2, 2, 3, 3, 3]).t))`", ["3"],
             'from pydantic import BaseModel\nclass M(BaseModel):\n    t: set[int] = set()\nprint(len(M(t=[1, 2, 2, 3, 3, 3]).t))'),
        ],
        "quiz": [
            ("`list[int]` maydoniga `[1, \"2\"]` yuborilsa?", ["[1, 2]", "422", "[1, \"2\"]", "[1]"], "Har bir element o'giriladi."),
            ("`set[str]` ga `[\"a\", \"a\", \"b\"]`?", ["2 ta element", "3 ta element", "422", "1 ta element"], "Takrorlar olib tashlanadi."),
            ("To'plam elementlari tartibi?", ["Kafolatlanmagan", "Doim alifbo bo'yicha", "Yuborilgan tartibda", "Teskari tartibda"], "Shuning uchun sorted()."),
            ("`loc` dagi son nimani bildiradi?", ["Ro'yxatdagi element indeksini", "Xatolar sonini", "Qator raqamini", "Status kodni"], "0 dan sanaladi."),
            ("Pydantic modelida `x: list[int] = []` xavflimi?", ["Yo'q, har bir obyekt o'z nusxasini oladi", "Ha, hamma obyektlar bitta ro'yxatni ulashadi", "Server ishlamaydi", "422 beradi"],
             "Python funksiyalaridan farqli."),
        ],
    },
    # ------------------------------------------------------------------ 12.2
    {
        "id": "12.2",
        "title": "Model ichidagi model",
        "body": [
            ("p", "Pydantic modelini boshqa modelning maydon turi sifatida ishlatish mumkin. Masalan, kitobning muallifi — o'zining ismi va tug'ilgan yili bor alohida \"narsa\":"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()


class Muallif(BaseModel):
    ism: str
    tugilgan_yil: int = Field(ge=1000, le=2025)


class Kitob(BaseModel):
    nom: str
    muallif: Muallif
    sahifa: HttpUrl | None = None


@app.post("/kitoblar")
def yarat(kitob: Kitob):
    return {"nom": kitob.nom, "muallif": kitob.muallif.ism, "sahifa": kitob.sahifa}''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob", "muallif": {"ism": "Abdulla Qahhor", "tugilgan_yil": 1907}, "sahifa": "https://kitob.uz"}}),
                         ("POST", "/kitoblar", {"json": {"nom": "Sarob", "muallif": {"ism": "Abdulla Qahhor", "tugilgan_yil": 3000}, "sahifa": "kitob.uz"}})],
                "out": '''→ POST /kitoblar
  body: {"nom": "Sarob", "muallif": {"ism": "Abdulla Qahhor", "tugilgan_yil": 1907}, "sahifa": "https://kitob.uz"}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "sahifa": "https://kitob.uz/"}

→ POST /kitoblar
  body: {"nom": "Sarob", "muallif": {"ism": "Abdulla Qahhor", "tugilgan_yil": 3000}, "sahifa": "kitob.uz"}
← 422
{"detail": [{"type": "less_than_equal", "loc": ["body", "muallif", "tugilgan_yil"], "msg": "Input should be less than or equal to 2025", "input": 3000, "ctx": {"le": 2025}}, {"type": "url_parsing", "loc": ["body", "sahifa"], "msg": "Input should be a valid URL, relative URL without a base", "input": "kitob.uz", "ctx": {"error": "relative URL without a base"}}]}''',
                "lines": [(7, "Ichki model — oddiy model. Uni alohida ham ishlatish mumkin."),
                          (14, "Maydon turi — boshqa model. JSON'da bu maydon ichki obyekt bo'lib keladi: `\"muallif\": {\"ism\": ..., \"tugilgan_yil\": ...}`."),
                          (15, "`HttpUrl` — Pydantic'ning tayyor turi: qiymat to'g'ri URL bo'lishini tekshiradi va uni standart ko'rinishga keltiradi."),
                          (20, "Ichki model maydoniga nuqtalar zanjiri orqali murojaat: `kitob.muallif.ism`.")],
            }),
            ("p", "Ikki narsaga e'tibor bering. Birinchisi: `https://kitob.uz` javobda `https://kitob.uz/` bo'lib qaytdi — `HttpUrl` URL'ni **normallashtiradi** (oxiriga `/` qo'shdi). "
                  "Ikkinchisi: xato ichki modelda bo'lsa, `loc` butun yo'lni ko'rsatadi: `[\"body\", \"muallif\", \"tugilgan_yil\"]` — xuddi papkalar ichidagi fayl manzili kabi."),
            ("tip", "`HttpUrl` faqat `http` va `https` sxemalarini qabul qiladi. `kitob.uz` (sxemasiz) — \"relative URL\", ya'ni nisbiy manzil sifatida rad etiladi. "
                    "Pydantic'da boshqa tayyor turlar ham bor: `EmailStr`, `IPvAnyAddress`, `UUID` va boshqalar (14-mavzu)."),
            ("summary", [
                "Model boshqa modelning maydon turi bo'lishi mumkin; JSON'da u ichki obyekt.",
                "Murojaat: `kitob.muallif.ism`.",
                "Ichki xatoning `loc` i to'liq yo'lni ko'rsatadi.",
                "`HttpUrl` — URL tekshiruvi va normallashtirish.",
            ]),
        ],
        "exercises": [
            ("To'g'ri URL bo'lishini tekshiradigan Pydantic turi nomi?", ["HttpUrl"]),
            ("`kitob` ichidagi `muallif` modelining `ism` maydoniga murojaat qanday yoziladi?", ["kitob.muallif.ism"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class Ichki(BaseModel):`\n`    x: int`\n`class Tashqi(BaseModel):`\n`    i: Ichki`\n`t = Tashqi(i={\"x\": \"7\"})`\n`print(t.i.x + 1)`", ["8"],
             'from pydantic import BaseModel\nclass Ichki(BaseModel):\n    x: int\nclass Tashqi(BaseModel):\n    i: Ichki\nt = Tashqi(i={"x": "7"})\nprint(t.i.x + 1)'),
        ],
        "quiz": [
            ("`muallif: Muallif` maydoni JSON'da qanday keladi?", ["Ichki obyekt `{...}`", "Matn", "Ro'yxat", "Son"], "Model — obyekt."),
            ("Ichki modeldagi xato `loc`i?", ["[\"body\", \"muallif\", \"tugilgan_yil\"]", "[\"body\", \"tugilgan_yil\"]", "[\"muallif\"]", "[\"body\"]"], "To'liq yo'l."),
            ("`HttpUrl` ga `\"https://kitob.uz\"` — javobda?", ["\"https://kitob.uz/\"", "\"https://kitob.uz\"", "422", "\"kitob.uz\""], "Normallashtiriladi."),
            ("`HttpUrl` ga `\"kitob.uz\"`?", ["422 url_parsing", "Avtomatik https qo'shiladi", "200", "None"], "Sxemasiz — nisbiy URL."),
            ("Ichki modelni alohida endpoint'da ishlatish mumkinmi?", ["Ha, u oddiy model", "Yo'q", "Faqat ichida", "Faqat GET da"], "Qayta ishlatish."),
        ],
    },
    # ------------------------------------------------------------------ 12.3
    {
        "id": "12.3",
        "title": "Modellar ro'yxati va chuqur ichma-ichlik",
        "body": [
            ("p", "Ro'yxat elementlari ham model bo'lishi mumkin: `list[Rasm]`. Va ichma-ichlik chuqurligi cheklanmagan — model ichida model ro'yxati, uning ichida yana model..."),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl

app = FastAPI()


class Rasm(BaseModel):
    url: HttpUrl
    izoh: str


class Mahsulot(BaseModel):
    nom: str
    rasmlar: list[Rasm] = []


class Toplam(BaseModel):
    nom: str
    mahsulotlar: list[Mahsulot]


@app.post("/toplamlar")
def yarat(t: Toplam):
    rasmlar_soni = sum(len(m.rasmlar) for m in t.mahsulotlar)
    return {"toplam": t.nom, "mahsulotlar": len(t.mahsulotlar), "rasmlar": rasmlar_soni}''',
                "http": [("POST", "/toplamlar", {"json": {"nom": "Yozgi", "mahsulotlar": [
                    {"nom": "Shlyapa", "rasmlar": [{"url": "https://r.uz/1.jpg", "izoh": "old"}, {"url": "https://r.uz/2.jpg", "izoh": "yon"}]},
                    {"nom": "Ko'zoynak"}]}}),
                    ("POST", "/toplamlar", {"json": {"nom": "Yozgi", "mahsulotlar": [{"nom": "Shlyapa"}, {"nom": "Ko'zoynak", "rasmlar": [{"url": "rasm.jpg", "izoh": "old"}]}]}})],
                "out": '''→ POST /toplamlar
  body: {"nom": "Yozgi", "mahsulotlar": [{"nom": "Shlyapa", "rasmlar": [{"url": "https://r.uz/1.jpg", "izoh": "old"}, {"url": "https://r.uz/2.jpg", "izoh": "yon"}]}, {"nom": "Ko'zoynak"}]}
← 200
{"toplam": "Yozgi", "mahsulotlar": 2, "rasmlar": 2}

→ POST /toplamlar
  body: {"nom": "Yozgi", "mahsulotlar": [{"nom": "Shlyapa"}, {"nom": "Ko'zoynak", "rasmlar": [{"url": "rasm.jpg", "izoh": "old"}]}]}
← 422
{"detail": [{"type": "url_parsing", "loc": ["body", "mahsulotlar", 1, "rasmlar", 0, "url"], "msg": "Input should be a valid URL, relative URL without a base", "input": "rasm.jpg", "ctx": {"error": "relative URL without a base"}}]}''',
                "lines": [(14, "Modellar ro'yxati: har bir element `Rasm` modeli sifatida tekshiriladi. Standart qiymat — bo'sh ro'yxat."),
                          (19, "Uch qavatli tuzilma: `Toplam` → `Mahsulot` ro'yxati → `Rasm` ro'yxati."),
                          (24, "Generator ifoda bilan barcha mahsulotlardagi rasmlarni sanaymiz: 2 + 0 = 2.")],
            }),
            ("p", "Xato `loc` ini chapdan o'ngga o'qing: `body` → `mahsulotlar` → `1` (ikkinchi mahsulot) → `rasmlar` → `0` (birinchi rasm) → `url`. "
                  "Uch qavat chuqurlikdagi bitta noto'g'ri qiymat ham aniq topildi."),
            ("table", [
                ["`loc` elementi", "Ma'nosi"],
                ["`\"body\"`", "Manba — so'rov tanasi"],
                ["`\"mahsulotlar\"`", "`Toplam` modelidagi maydon"],
                ["`1`", "Ro'yxatdagi indeks — ikkinchi mahsulot"],
                ["`\"rasmlar\"`", "`Mahsulot` modelidagi maydon"],
                ["`0`", "Birinchi rasm"],
                ["`\"url\"`", "`Rasm` modelidagi maydon — xato aynan shu yerda"],
            ]),
            ("summary", [
                "`list[Model]` — modellar ro'yxati; har bir element to'liq tekshiriladi.",
                "Ichma-ichlik chuqurligi cheklanmagan.",
                "`loc` — xatogacha bo'lgan to'liq yo'l: maydon nomlari va ro'yxat indekslari aralash.",
            ]),
        ],
        "exercises": [
            ("`Rasm` modellari ro'yxati uchun tur izohi?", ["list[Rasm]"]),
            ("`loc: [\"body\", \"mahsulotlar\", 0, \"nom\"]` — xato qaysi mahsulotda? (odamcha sanash)", ["1", "birinchi"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class A(BaseModel):`\n`    n: int`\n`class B(BaseModel):`\n`    a: list[A]`\n`b = B(a=[{\"n\": 1}, {\"n\": 2}, {\"n\": 3}])`\n`print(sum(x.n for x in b.a))`", ["6"],
             'from pydantic import BaseModel\nclass A(BaseModel):\n    n: int\nclass B(BaseModel):\n    a: list[A]\nb = B(a=[{"n": 1}, {"n": 2}, {"n": 3}])\nprint(sum(x.n for x in b.a))'),
        ],
        "quiz": [
            ("`rasmlar: list[Rasm]` — har bir element?", ["`Rasm` modeli sifatida tekshiriladi", "Matn sifatida qabul qilinadi", "Faqat birinchisi tekshiriladi", "Tekshirilmaydi"], "To'liq tekshiruv."),
            ("Ichma-ichlik chuqurligi cheklanganmi?", ["Yo'q", "Ha, 2 qavat", "Ha, 3 qavat", "Ha, 5 qavat"], "Istalgan chuqurlik."),
            ("`[\"body\", \"mahsulotlar\", 1, \"rasmlar\", 0, \"url\"]` — muammo?", ["2-mahsulotning 1-rasmi URL'i", "1-mahsulotning 2-rasmi", "Toplam nomi", "Butun body"], "Indekslar 0 dan."),
            ("`rasmlar: list[Rasm] = []` yuborilmasa?", ["Bo'sh ro'yxat", "422", "None", "Xato"], "Standart qiymat."),
            ("Ichki ro'yxatdagi barcha elementlarni sanashning qulay usuli?", ["`sum(len(m.rasmlar) for m in ...)`", "`len(t)`", "`count()`", "`t.rasmlar`"], "Generator ifoda."),
        ],
    },
    # ------------------------------------------------------------------ 12.4
    {
        "id": "12.4",
        "title": "Sof ro'yxat va lug'at body, mavzu xulosasi",
        "body": [
            ("p", "Body har doim ham obyekt (`{...}`) bo'lishi shart emas. Bir nechta yozuvni birdaniga qo'shishda body'ning o'zi **ro'yxat** bo'ladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Talaba(BaseModel):
    ism: str
    guruh: str


@app.post("/talabalar/toplab")
def toplab(talabalar: list[Talaba]):
    return {"qoshildi": len(talabalar), "ismlar": [t.ism for t in talabalar]}''',
                "http": [("POST", "/talabalar/toplab", {"json": [{"ism": "Aziz", "guruh": "IT-21"}, {"ism": "Malika", "guruh": "IT-22"}]})],
                "out": '''→ POST /talabalar/toplab
  body: [{"ism": "Aziz", "guruh": "IT-21"}, {"ism": "Malika", "guruh": "IT-22"}]
← 200
{"qoshildi": 2, "ismlar": ["Aziz", "Malika"]}''',
                "lines": [(13, "Parametr turi — `list[Talaba]`. Bu yagona body parametri bo'lgani uchun JSON'ning o'zi ro'yxat: `[{...}, {...}]`.")],
            }),
            ("h", "Lug'at body: kalitlari oldindan noma'lum"),
            ("p", "Ba'zan kalitlar oldindan ma'lum emas: masalan, mahsulot id'si → yangi narx. Model yozib bo'lmaydi (maydon nomlari noma'lum), lekin `dict` ishlatish mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI

app = FastAPI()


@app.post("/narxlar")
def narxlar(yangi: dict[int, float]):
    return {"ozgardi": len(yangi), "eng_qimmat_id": max(yangi, key=yangi.get)}''',
                "http": [("POST", "/narxlar", {"json": {"3": 12000, "7": "45000", "12": 8500}}), ("POST", "/narxlar", {"json": {"olma": 12000}})],
                "out": '''→ POST /narxlar
  body: {"3": 12000, "7": "45000", "12": 8500}
← 200
{"ozgardi": 3, "eng_qimmat_id": 7}

→ POST /narxlar
  body: {"olma": 12000}
← 422
{"detail": [{"type": "int_parsing", "loc": ["body", "olma", "[key]"], "msg": "Input should be a valid integer, unable to parse string as an integer", "input": "olma"}]}''',
                "lines": [(7, "`dict[int, float]` — kalitlari butun son, qiymatlari kasr son. JSON'da kalitlar doim matn (`\"3\"`), lekin Pydantic ularni `int` ga o'giradi."),
                          (8, "`max(yangi, key=yangi.get)` — qiymati eng katta bo'lgan kalit. Javobda `7` son bo'lib qaytdi — kalit haqiqatan `int` ga aylangan.")],
            }),
            ("p", "Kalitdagi xatoda `loc` oxirida `\"[key]\"` turadi: \"muammo `olma` qiymatida emas, **kalitning o'zida**\"."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Tuzilma", "Tur izohi", "JSON"],
                ["Oddiy ro'yxat", "`teglar: list[str]`", "`\"teglar\": [\"a\", \"b\"]`"],
                ["Takrorsiz to'plam", "`teglar: set[str]`", "`\"teglar\": [\"a\", \"b\"]`"],
                ["Ichki model", "`muallif: Muallif`", "`\"muallif\": {...}`"],
                ["Modellar ro'yxati", "`rasmlar: list[Rasm]`", "`\"rasmlar\": [{...}, {...}]`"],
                ["Sof ro'yxat body", "`def f(t: list[Talaba])`", "`[{...}, {...}]`"],
                ["Lug'at body", "`def f(d: dict[int, float])`", "`{\"3\": 1.5}`"],
            ]),
            ("summary", [
                "Body ro'yxat bo'lishi mumkin: `def f(t: list[Model])`.",
                "Kalitlari noma'lum ma'lumot uchun `dict[K, V]`; JSON kalitlari matndan `K` turiga o'giriladi.",
                "Kalit xatosida `loc` oxirida `\"[key]\"`.",
                "Keyingi mavzuda `/docs` uchun butun modelga misol ma'lumot berishni o'rganamiz.",
            ]),
        ],
        "exercises": [
            ("Kalitlari son, qiymatlari matn bo'lgan lug'at uchun tur izohi?", ["dict[int, str]"]),
            ("Lug'at kalitidagi xatoda `loc` oxirida qaysi belgi turadi?", ["[key]", "\"[key]\""]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.post(\"/d\")`\n`def f(d: dict[str, int]): return sum(d.values())`\n`print(TestClient(app).post(\"/d\", json={\"a\": 1, \"b\": \"2\"}).json())`", ["3"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.post("/d")\ndef f(d: dict[str, int]): return sum(d.values())\nprint(TestClient(app).post("/d", json={"a": 1, "b": "2"}).json())'),
        ],
        "quiz": [
            ("`def f(t: list[Talaba])` — JSON body?", ["`[{...}, {...}]`", "`{\"t\": [...]}`", "`{...}`", "Matn"], "Yagona body parametri — yalang'och ro'yxat."),
            ("JSON obyektining kalitlari qaysi turda keladi?", ["Doim matn", "Doim son", "Istalgan", "Faqat int"], "JSON qoidasi."),
            ("`dict[int, float]` ga `{\"olma\": 1}`?", ["422, loc oxirida \"[key]\"", "200", "olma=0", "422, loc oxirida \"olma\""], "Kalit int ga o'tmaydi."),
            ("Qachon `dict` ishlatiladi, model emas?", ["Kalitlar oldindan noma'lum bo'lganda", "Doim", "Hech qachon", "Faqat GET da"], "Masalan id → narx."),
            ("Bir nechta yozuvni birdaniga qo'shish uchun qulay body?", ["Modellar ro'yxati", "Bitta matn", "Query parametr", "Header"], "`list[Model]`."),
        ],
    },
]

HOMEWORK = [
    "1) Savat modeli: `Savat` → `qatorlar: list[Qator]` (`Qator`: `mahsulot: Mahsulot`, `soni: int ge=1`), `mijoz: Mijoz`, `promo_kodlar: set[str]`. `POST /savat` jami summani qaytarsin.",
    "2) Ataylab chuqur xato yuboring (masalan uchinchi qatordagi mahsulot narxi manfiy) va `loc` ni element-element tushuntiring.",
    "3) `POST /baholar` body'si `dict[str, list[int]]` (talaba ismi → baholar) bo'lsin; har bir talabaning o'rtacha bahosini qaytaring.",
]

EXTRA = [
    ("`set[str]` nimaga kerak?", ["Takroriy qiymatlarni olib tashlash", "Tartiblash", "Tezlik", "Kalitlar uchun"], "To'plam."),
    ("Ichki model maydoniga murojaat?", ["`kitob.muallif.ism`", "`kitob[\"muallif\"][\"ism\"]`", "`kitob.ism`", "`muallif(kitob)`"], "Nuqtalar zanjiri."),
    ("`loc` dagi son?", ["Ro'yxat indeksi", "Xatolar soni", "Status", "Chuqurlik"], "0 dan sanaladi."),
    ("`HttpUrl` nima qiladi?", ["URL'ni tekshiradi va normallashtiradi", "Saytni ochadi", "URL'ni qisqartiradi", "Faylni yuklaydi"], "Tayyor tur."),
    ("Body sof ro'yxat bo'lishi uchun?", ["Yagona parametr `list[Model]`", "`Body(list=True)`", "Mumkin emas", "Query ishlatish"], "Yagona body parametri."),
]
