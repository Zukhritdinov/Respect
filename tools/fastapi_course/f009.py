"""9-mavzu: Query parametr modellari (FastAPI hujjati: Query Parameter Models, FastAPI 0.115+).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Query Parameter Models), Pydantic v2 hujjati
(model_config extra="forbid", Literal). Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 9,
    "group": "1-qism: Asoslar",
    "title": "Query parametr modellari",
    "emoji": "🧩",
    "description": "Ko'p query parametrlarini bitta Pydantic modeliga yig'ish, Literal bilan ruxsat etilgan qiymatlar, ortiqcha parametrlarni taqiqlash va modelni bir nechta endpoint'da qayta ishlatish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 9.1
    {
        "id": "9.1",
        "title": "Query parametrlarini modelga yig'ish",
        "body": [
            ("p", "Do'konning ro'yxat endpoint'larini tasavvur qiling: `/kitoblar`, `/mualliflar`, `/sharhlar`. Har birida bir xil parametrlar — `limit`, `offset`, `tartib`, `teglar` — "
                  "va har birida bir xil chegaralar. Ularni har bir funksiyada qayta yozish — takror kod; bitta joyda chegarani o'zgartirib, boshqasida unutish oson."),
            ("p", "FastAPI 0.115 dan boshlab query parametrlarini ham body kabi **Pydantic modeliga** yig'ish mumkin. Faqat parametrni `Query()` bilan belgilash kerak — "
                  "aks holda FastAPI modelni body deb tushunadi (6-mavzu qoidasi)."),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()


class Filtr(BaseModel):
    limit: int = Field(10, gt=0, le=100)
    offset: int = Field(0, ge=0)
    tartib: Literal["narx", "nom"] = "nom"
    teglar: list[str] = []


@app.get("/kitoblar")
def kitoblar(filtr: Annotated[Filtr, Query()]):
    return filtr''',
                "http": [("GET", "/kitoblar"), ("GET", "/kitoblar?limit=5&tartib=narx&teglar=roman&teglar=tarix"), ("GET", "/kitoblar?tartib=sana"), ("GET", "/kitoblar?limit=0")],
                "out": '''→ GET /kitoblar
← 200
{"limit": 10, "offset": 0, "tartib": "nom", "teglar": []}

→ GET /kitoblar?limit=5&tartib=narx&teglar=roman&teglar=tarix
← 200
{"limit": 5, "offset": 0, "tartib": "narx", "teglar": ["roman", "tarix"]}

→ GET /kitoblar?tartib=sana
← 422
{"detail": [{"type": "literal_error", "loc": ["query", "tartib"], "msg": "Input should be 'narx' or 'nom'", "input": "sana", "ctx": {"expected": "'narx' or 'nom'"}}]}

→ GET /kitoblar?limit=0
← 422
{"detail": [{"type": "greater_than", "loc": ["query", "limit"], "msg": "Input should be greater than 0", "input": "0", "ctx": {"gt": 0}}]}''',
                "lines": [(10, "`Field(10, gt=0, le=100)` — model maydoni uchun `Query()` ning o'rinbosari: birinchi argument standart qiymat, keyin chegaralar. `Field` ni 11-mavzuda batafsil o'rganamiz."),
                          (12, "`Literal[\"narx\", \"nom\"]` — \"faqat shu ikki qiymatdan biri\". Bir-ikki qiymat uchun alohida Enum klassi yozishdan qisqaroq (4.3-dars)."),
                          (13, "Model ichida ro'yxat uchun alohida `Query()` kerak emas — butun model allaqachon query'dan o'qiladi."),
                          (17, "Asosiy qator: tur — model, belgi — `Query()`. FastAPI modelning har bir maydonini alohida query parametri sifatida o'qiydi."),
                          (18, "Funksiya ichida `filtr.limit`, `filtr.tartib` kabi murojaat qilinadi; modelni qaytarsak — JSON bo'ladi.")],
            }),
            ("p", "Natija avvalgi darslardagi bilan bir xil: standart qiymatlar, ro'yxat, chegaralar, 422 xatolari va `loc: [\"query\", ...]`. "
                  "`/docs` da ham to'rtta alohida query parametri ko'rinadi — mijoz uchun hech narsa o'zgarmadi, o'zgargani faqat sizning kodingiz tartibi."),
            ("tip", "`Literal` va Enum'dan qaysi birini tanlash kerak? Qiymatlar faqat bitta joyda ishlatilsa — `Literal` qulay. Ular ko'p joyda kerak bo'lsa yoki kodda "
                    "`Tartib.narx` kabi murojaat qilmoqchi bo'lsangiz — Enum."),
            ("summary", [
                "Query parametrlarini modelga yig'ish: `filtr: Annotated[Filtr, Query()]`.",
                "`Query()` shart — usiz model body deb tushuniladi.",
                "Model maydonlarida chegaralar `Field(standart, gt=..., le=...)` bilan yoziladi.",
                "`Literal[\"a\", \"b\"]` — ruxsat etilgan qiymatlarning qisqa yozuvi.",
            ]),
        ],
        "exercises": [
            ("Pydantic modeli query parametri sifatida o'qilishi uchun `Annotated` ichida nima yoziladi?", ["Query()", "Query"]),
            ("Faqat `\"a\"` yoki `\"b\"` qiymatini qabul qiladigan tur izohi? (`typing` dan)", ["Literal[\"a\", \"b\"]", "Literal['a', 'b']", "Literal"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class F(BaseModel):`\n`    a: int = 1`\n`    b: int = 2`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(p: Annotated[F, Query()]): return p.a * p.b`\n`print(TestClient(app).get(\"/x?b=7\").json())`", ["7"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass F(BaseModel):\n    a: int = 1\n    b: int = 2\napp = FastAPI()\n@app.get("/x")\ndef f(p: Annotated[F, Query()]): return p.a * p.b\nprint(TestClient(app).get("/x?b=7").json())'),
        ],
        "quiz": [
            ("`def f(filtr: Filtr)` (`Query()` siz, `Filtr` — BaseModel) — `filtr` qayerdan o'qiladi?", ["Body'dan", "Query'dan", "Path'dan", "Header'dan"], "Model — body, agar boshqacha belgilanmasa."),
            ("Query modelining asosiy foydasi?", ["Bir xil parametrlar va chegaralar bitta joyda, qayta ishlatiladi", "Tezroq ishlaydi", "Body'ni almashtiradi", "422 ni o'chiradi"],
             "Takror kodsiz."),
            ("`tartib: Literal[\"narx\", \"nom\"]` va `?tartib=sana`?", ["422 literal_error", "200", "422 missing", "tartib=None"], "Ruxsat etilmagan qiymat."),
            ("Query modeli `/docs` da qanday ko'rinadi?", ["Har bir maydon alohida query parametri bo'lib", "Bitta JSON maydoni bo'lib", "Request body bo'limida", "Ko'rinmaydi"],
             "Mijoz uchun hech narsa o'zgarmaydi."),
            ("Model maydoniga chegara qo'yish vositasi?", ["`Field(...)`", "`Query(...)`", "`Path(...)`", "`Limit(...)`"], "Model ichida — Field."),
        ],
    },
    # ------------------------------------------------------------------ 9.2
    {
        "id": "9.2",
        "title": "Ortiqcha parametrlarni taqiqlash",
        "body": [
            ("p", "5.3-darsdagi muammoni eslang: mijoz parametr nomini xato yozsa (`?ortach=true`), FastAPI uni jimgina e'tiborsiz qoldiradi va mijoz nima uchun filtr ishlamayotganini tushunmaydi. "
                  "Query modeli bilan buni bitta qator bilan tuzatish mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI()


class Qidiruv(BaseModel):
    model_config = {"extra": "forbid"}

    soz: str | None = None
    ortacha: bool = False


@app.get("/baholar")
def baholar(q: Annotated[Qidiruv, Query()]):
    return q''',
                "http": [("GET", "/baholar?soz=aziz&ortacha=true"), ("GET", "/baholar?soz=aziz&ortach=true")],
                "out": '''→ GET /baholar?soz=aziz&ortacha=true
← 200
{"soz": "aziz", "ortacha": true}

→ GET /baholar?soz=aziz&ortach=true
← 422
{"detail": [{"type": "extra_forbidden", "loc": ["query", "ortach"], "msg": "Extra inputs are not permitted", "input": "true"}]}''',
                "lines": [(10, "`model_config` — Pydantic modelining sozlamalari. `\"extra\": \"forbid\"` — \"modelda yo'q maydonlarni taqiqla\"."),
                          (13, "Bu maydon nomi `ortacha`. Mijoz `ortach` deb yozsa, endi u e'tiborsiz qolmaydi."),
                          (17, "Endpoint o'zgarmadi — qat'iylik butunlay modelda sozlangan.")],
            }),
            ("p", "Ikkinchi so'rov endi 422 qaytaradi va `loc` aynan xato yozilgan nomni ko'rsatadi: `ortach`. Mijoz o'z xatosini darhol ko'radi. "
                  "`/docs` ham bu sozlamani biladi: OpenAPI sxemasida \"qo'shimcha parametrlarga ruxsat yo'q\" deb belgilanadi."),
            ("table", [
                ["`extra` qiymati", "Modelda yo'q parametr kelsa"],
                ["`\"ignore\"` (standart)", "Jimgina tashlab yuboriladi"],
                ["`\"forbid\"`", "422 `extra_forbidden`"],
                ["`\"allow\"`", "Qabul qilinadi va modelda saqlanadi"],
            ]),
            ("warn", "Qat'iy rejimni ommaviy API'da ehtiyotkorlik bilan yoqing. Ba'zi vositalar (analitika, reklama tizimlari) URL'ga o'z parametrlarini qo'shadi, masalan `utm_source`. "
                     "`forbid` bilan bunday so'rovlar 422 oladi. Ichki API va admin panellari uchun esa `forbid` — juda foydali himoya."),
            ("tip", "Xuddi shu `model_config = {\"extra\": \"forbid\"}` body modellarida ham ishlaydi: 6.1-darsda jimgina tashlab yuborilgan `rang` maydoni endi 422 beradi."),
            ("summary", [
                "Standart holatda noma'lum parametrlar e'tiborsiz qoldiriladi (`extra=\"ignore\"`).",
                "`model_config = {\"extra\": \"forbid\"}` — noma'lum parametr uchun 422 `extra_forbidden`.",
                "Bu nomdagi xatolarni ushlaydi, lekin tashqi vositalar qo'shadigan parametrlarni ham rad etadi.",
            ]),
        ],
        "exercises": [
            ("Modelda yo'q parametrlarni taqiqlash uchun `model_config` ga qaysi juftlik yoziladi? (`\"extra\": ...`)", ["\"forbid\"", "forbid", "'forbid'"]),
            ("Taqiqlangan ortiqcha parametr uchun xato turi (`type`)?", ["extra_forbidden"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class F(BaseModel):`\n`    model_config = {\"extra\": \"forbid\"}`\n`    a: int = 1`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(p: Annotated[F, Query()]): return p.a`\n`print(TestClient(app).get(\"/x?a=2&b=3\").status_code)`", ["422"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass F(BaseModel):\n    model_config = {"extra": "forbid"}\n    a: int = 1\napp = FastAPI()\n@app.get("/x")\ndef f(p: Annotated[F, Query()]): return p.a\nprint(TestClient(app).get("/x?a=2&b=3").status_code)'),
        ],
        "quiz": [
            ("Standart holatda (`extra` sozlanmagan) noma'lum query parametri?", ["E'tiborsiz qoldiriladi", "422", "Modelga qo'shiladi", "500"], "`ignore` — standart."),
            ("`extra=\"forbid\"` ning foydasi?", ["Parametr nomidagi xatolar darhol ko'rinadi", "Tezlik", "Hujjatni yashiradi", "Parametrlarni ixtiyoriy qiladi"], "Jim xato yo'qoladi."),
            ("`forbid` ning xavfi?", ["Tashqi vositalar qo'shgan parametrli so'rovlar (masalan utm_source) rad etiladi", "Server sekinlashadi", "Hujjat buziladi", "Xavfi yo'q"],
             "Ommaviy API'da ehtiyot bo'ling."),
            ("`extra` sozlamasi qayerda yoziladi?", ["Modelning `model_config` ida", "`Query(extra=...)` da", "`FastAPI(extra=...)` da", "Dekoratorda"], "Model sozlamasi."),
            ("`forbid` body modellarida ishlaydimi?", ["Ha", "Yo'q, faqat query", "Faqat GET da", "Faqat Enum bilan"], "Pydantic sozlamasi — manbadan qat'i nazar."),
        ],
    },
    # ------------------------------------------------------------------ 9.3
    {
        "id": "9.3",
        "title": "Modelni qayta ishlatish va mavzu xulosasi",
        "body": [
            ("p", "Query modelining asl kuchi — **qayta ishlatish**. Sahifalash parametrlarini bitta asosiy modelda yozib, har bir ro'yxat uchun undan meros olgan modelga o'z filtrlarini qo'shamiz "
                  "(meros — Python kursi, OOP mavzusi):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()

KITOBLAR = [("Sarob", "Qahhor"), ("O'tkan kunlar", "Qodiriy"), ("Mehrobdan chayon", "Qodiriy")]


class Sahifa(BaseModel):
    model_config = {"extra": "forbid"}
    skip: int = Field(0, ge=0)
    limit: int = Field(2, ge=1, le=100)


class KitobFiltr(Sahifa):
    muallif: str | None = None


@app.get("/kitoblar")
def kitoblar(f: Annotated[KitobFiltr, Query()]):
    royxat = [nom for nom, m in KITOBLAR if f.muallif is None or m == f.muallif]
    return royxat[f.skip : f.skip + f.limit]


@app.get("/mualliflar")
def mualliflar(f: Annotated[Sahifa, Query()]):
    nomlar = sorted({m for _, m in KITOBLAR})
    return nomlar[f.skip : f.skip + f.limit]''',
                "http": [("GET", "/kitoblar?muallif=Qodiriy"), ("GET", "/kitoblar?skip=1&limit=5"), ("GET", "/mualliflar"), ("GET", "/mualliflar?muallif=Qodiriy")],
                "out": '''→ GET /kitoblar?muallif=Qodiriy
← 200
["O'tkan kunlar", "Mehrobdan chayon"]

→ GET /kitoblar?skip=1&limit=5
← 200
["O'tkan kunlar", "Mehrobdan chayon"]

→ GET /mualliflar
← 200
["Qahhor", "Qodiriy"]

→ GET /mualliflar?muallif=Qodiriy
← 422
{"detail": [{"type": "extra_forbidden", "loc": ["query", "muallif"], "msg": "Extra inputs are not permitted", "input": "Qodiriy"}]}''',
                "lines": [(11, "Asosiy model — faqat sahifalash. Chegaralar va qat'iylik **bitta joyda** yozilgan."),
                          (17, "`KitobFiltr(Sahifa)` — meros: `skip`, `limit` va `model_config` avtomatik o'tadi, ustiga `muallif` qo'shiladi."),
                          (23, "Muallif berilmagan bo'lsa — hamma kitoblar; berilgan bo'lsa — faqat uning kitoblari."),
                          (28, "Mualliflar ro'yxatida filtr yo'q — asosiy `Sahifa` modelining o'zi yetarli."),
                          (29, "To'plam (`{...}`) takrorlarni olib tashlaydi, `sorted` alifbo tartibiga keltiradi.")],
            }),
            ("p", "Oxirgi so'rov: `/mualliflar` da `muallif` filtri yo'q, va `forbid` meros orqali shu modelga ham o'tgani uchun mijoz buni darhol bilib oladi. "
                  "Endi `limit` ning yuqori chegarasini 100 dan 50 ga tushirmoqchi bo'lsangiz — faqat `Sahifa` ni o'zgartirasiz, ikkala endpoint ham yangilanadi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Query modeli", "`def f(p: Annotated[Model, Query()])`"],
                ["Maydon chegarasi", "`limit: int = Field(10, ge=1, le=100)`"],
                ["Ruxsat etilgan qiymatlar", "`tartib: Literal[\"narx\", \"nom\"] = \"nom\"`"],
                ["Ortiqchasini taqiqlash", "`model_config = {\"extra\": \"forbid\"}`"],
                ["Qayta ishlatish", "`class KitobFiltr(Sahifa): ...`"],
            ]),
            ("summary", [
                "Umumiy parametrlar asosiy modelda, maxsus filtrlar meros olgan modelda.",
                "`model_config` ham meros bo'lib o'tadi.",
                "Xuddi shu usul header va cookie parametrlari uchun ham bor (17–18-mavzular).",
            ]),
        ],
        "exercises": [
            ("`class B(A)` yozuvida `B` modeli `A` ning maydonlarini oladimi? (ha/yo'q)", ["ha"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class A(BaseModel):`\n`    x: int = 1`\n`class B(A):`\n`    y: int = 2`\n`app = FastAPI()`\n`@app.get(\"/b\")`\n`def f(p: Annotated[B, Query()]): return p.x + p.y`\n`print(TestClient(app).get(\"/b?x=10\").json())`", ["12"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass A(BaseModel):\n    x: int = 1\nclass B(A):\n    y: int = 2\napp = FastAPI()\n@app.get("/b")\ndef f(p: Annotated[B, Query()]): return p.x + p.y\nprint(TestClient(app).get("/b?x=10").json())'),
        ],
        "quiz": [
            ("Sahifalash parametrlarini qayerda yozish to'g'ri?", ["Bitta asosiy modelda, boshqalari undan meros oladi", "Har bir endpoint'da alohida", "Global o'zgaruvchida", "Header'da"],
             "Bitta joyda o'zgartirish."),
            ("Meros olgan modelga `model_config` o'tadimi?", ["Ha", "Yo'q", "Faqat qayta yozilsa", "Faqat body uchun"], "Sozlamalar meros bo'ladi."),
            ("`Sahifa` modelida `limit` chegarasini o'zgartirsak?", ["Undan foydalanadigan barcha endpoint'lar yangilanadi", "Faqat birinchisi", "Hech biri", "Server qayta yozilishi kerak"],
             "Qayta ishlatishning foydasi."),
            ("`/mualliflar?muallif=X` (`Sahifa` da `muallif` yo'q, `forbid` yoqilgan)?", ["422 extra_forbidden", "200", "404", "Hamma mualliflar"], "Ortiqcha parametr."),
            ("Header'lar uchun ham model usuli bormi?", ["Ha (18-mavzu)", "Yo'q", "Faqat cookie uchun", "Faqat body uchun"], "Header va cookie modellari ham bor."),
        ],
    },
]

HOMEWORK = [
    "1) `Sahifa` (skip, limit 1–50, `forbid`) modelini yozing va undan `TaomFiltr` (`turi: Literal[\"taom\", \"ichimlik\"] | None`, `max_narx`) ni meros qilib oling. `GET /taomlar` va `GET /restoranlar` endpoint'larida ishlating.",
    "2) `?max_nar=30000` (xato nom) so'rovini `forbid` bilan va usiz yuboring, natijalarni solishtiring.",
    "3) `/docs` da `TaomFiltr` parametrlari qanday ko'rinishini tekshiring va `turi` uchun ochiladigan ro'yxat borligiga e'tibor bering.",
]

EXTRA = [
    ("Query modeli qanday e'lon qilinadi?", ["`Annotated[Model, Query()]`", "`Model = Query`", "`Query[Model]`", "`@query_model`"], "Query() belgisi bilan."),
    ("`Literal[\"a\", \"b\"]` nima?", ["Faqat \"a\" yoki \"b\" qiymati", "Ixtiyoriy matn", "Ro'yxat", "Lug'at"], "Ruxsat etilgan qiymatlar."),
    ("`extra=\"forbid\"` bilan noma'lum parametr?", ["422", "200", "E'tiborsiz", "500"], "extra_forbidden."),
    ("`extra` ning standart qiymati?", ["\"ignore\"", "\"forbid\"", "\"allow\"", "None"], "Jimgina tashlab yuboriladi."),
    ("Query modellari FastAPI'ning qaysi versiyasidan beri bor?", ["0.115", "0.50", "1.0", "0.162"], "Nisbatan yangi imkoniyat."),
]
