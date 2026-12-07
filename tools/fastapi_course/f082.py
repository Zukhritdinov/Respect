"""82-mavzu: Ilg'or Python tiplari (FastAPI hujjati: Advanced Python Types; Pydantic: Unions, Generics).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Advanced Python Types), Pydantic hujjati (Unions — discriminated; Generic models), PEP 695.
Barcha misollar ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 82,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "Ilg'or Python tiplari",
    "emoji": "🏷️",
    "description": "Optional \"ixtiyoriy\" degani emas, Union va |, Literal, discriminator bilan aniq xatolar beradigan union va generic modellar (Sahifa[Kitob]).",
}

LESSONS = [
    {
        "id": "82.1",
        "title": "Optional chalkashligi, Union va Literal",
        "body": [
            ("p", "`Optional[str]` nomi chalkash: u \"ixtiyoriy\" emas, \"`None` bo'lishi mumkin\" degani. Parametr ixtiyoriymi-yo'qligini **standart qiymat** belgilaydi, tur emas. FastAPI'da farqni ko'ramiz:"),
            ("code", {
                "code": '''from typing import Literal, Optional

from fastapi import FastAPI

app = FastAPI()


@app.get("/a")
def a(q: Optional[str]):
    return {"q": q}


@app.get("/b")
def b(q: str | None = None):
    return {"q": q}


@app.get("/c")
def c(tartib: Literal["nom", "narx"] = "nom"):
    return {"tartib": tartib}''',
                "http": [("GET", "/a"), ("GET", "/b"), ("GET", "/c?tartib=narx"), ("GET", "/c?tartib=rang")],
                "out": '''→ GET /a
← 422
{"detail": [{"type": "missing", "loc": ["query", "q"], "msg": "Field required", "input": null}]}

→ GET /b
← 200
{"q": null}

→ GET /c?tartib=narx
← 200
{"tartib": "narx"}

→ GET /c?tartib=rang
← 422
{"detail": [{"type": "literal_error", "loc": ["query", "tartib"], "msg": "Input should be 'nom' or 'narx'", "input": "rang", "ctx": {"expected": "'nom' or 'narx'"}}]}''',
                "lines": [(9, "`Optional[str]`, lekin standart qiymat yo'q — parametr **majburiy**, 422."),
                          (14, "`str | None` — `Optional[str]` bilan aynan bir xil tur, lekin ma'nosi ochiq. Ixtiyoriy qilgan narsa — `= None`."),
                          (19, "`Literal` — faqat sanab o'tilgan qiymatlar. Alohida `Enum` klass yozmasdan cheklash; hujjatda ham tanlov ro'yxati bo'lib chiqadi.")],
            }),
            ("table", [
                ["Yozuv", "Ma'nosi"],
                ["`Optional[X]`", "`X` yoki `None` (nomi chalg'itadi)"],
                ["`Union[X, None]`", "Xuddi shu, aniqroq"],
                ["`X | None`", "Xuddi shu, zamonaviy va qisqa (Python 3.10+) — **shuni ishlating**"],
                ["`Literal[\"a\", \"b\"]`", "Faqat `\"a\"` yoki `\"b\"`"],
            ]),
            ("tip", "Parametrni ixtiyoriy qilish uchun doim ikki narsa kerak: tur `X | None` **va** standart qiymat `= None`."),
            ("summary", [
                "`Optional[X]` = `X | None`; ixtiyoriylikni standart qiymat belgilaydi.",
                "`X | None` yozuvini ishlating.",
                "`Literal` — ruxsat etilgan qiymatlar ro'yxati, Enum'siz.",
            ]),
        ],
        "exercises": [
            ("`Optional[str]` ning zamonaviy yozilishi?", ["str | None", "str|None"]),
            ("`def f(q: Optional[str])` endpoint'ida `q` yuborilmasa qaysi status kod?", ["422"]),
            ("Faqat sanab o'tilgan qiymatlarga ruxsat beruvchi typing turi?", ["Literal"]),
        ],
        "quiz": [
            ("Parametrni ixtiyoriy qiladigan narsa?", ["Standart qiymat (= None)", "Optional turi", "| None turi", "Query()"], "Tur emas."),
            ("`Optional[str]` va `str | None`?", ["Bir xil tur", "Farqli", "Optional — ixtiyoriy", "| xato"], "Faqat yozuv."),
            ("`Literal[\"nom\", \"narx\"]` va `?tartib=rang`?", ["422", "200", "None", "404"], "literal_error."),
            ("`Literal` ning Enum'dan afzalligi?", ["Alohida klass yozish shart emas", "Tezroq", "Xavfsizroq", "Ko'proq metod"], "Qisqa."),
            ("`q: str | None` (standart qiymatsiz)?", ["Majburiy", "Ixtiyoriy", "Xato", "Har doim None"], "Standart yo'q."),
        ],
    },
    {
        "id": "82.2",
        "title": "Discriminated union va generic modellar",
        "body": [
            ("p", "To'lov karta yoki naqd bo'lishi mumkin, har birining maydonlari boshqa. Oddiy `Karta | Naqd` ishlaydi, lekin xato bo'lganda Pydantic **hamma** variantning xatolarini qaytaradi — mijoz qaysi birini tuzatishni bilmaydi. "
                  "`discriminator` qaysi maydonga qarab variant tanlanishini aytadi:"),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class Karta(BaseModel):
    tur: Literal["karta"]
    raqam: str


class Naqd(BaseModel):
    tur: Literal["naqd"]
    qaytim: int = 0


class Oddiy(BaseModel):
    tolov: Karta | Naqd


class Aniq(BaseModel):
    tolov: Annotated[Karta | Naqd, Field(discriminator="tur")]


app = FastAPI()


@app.post("/oddiy")
def oddiy(b: Oddiy):
    return type(b.tolov).__name__


@app.post("/aniq")
def aniq(b: Aniq):
    return type(b.tolov).__name__


mijoz = TestClient(app)
print(mijoz.post("/aniq", json={"tolov": {"tur": "naqd"}}).json())
for yol, tolov in [("/oddiy", {"tur": "karta"}), ("/aniq", {"tur": "karta"}), ("/aniq", {"tur": "crypto"})]:
    xatolar = mijoz.post(yol, json={"tolov": tolov}).json()["detail"]
    print(yol, tolov, "->", [(x["type"], x["loc"]) for x in xatolar])''',
                "out": '''Naqd
/oddiy {'tur': 'karta'} -> [('missing', ['body', 'tolov', 'Karta', 'raqam']), ('literal_error', ['body', 'tolov', 'Naqd', 'tur'])]
/aniq {'tur': 'karta'} -> [('missing', ['body', 'tolov', 'karta', 'raqam'])]
/aniq {'tur': 'crypto'} -> [('union_tag_invalid', ['body', 'tolov'])]''',
                "lines": [(9, "Har variantda bir xil nomli maydon, lekin boshqa `Literal` qiymat — \"yorliq\"."),
                          (19, "Oddiy union: Pydantic mos variantni izlab hammasini sinaydi."),
                          (23, "`discriminator=\"tur\"` — avval yorliqqa qaraladi va faqat **bitta** mos variant tekshiriladi."),
                          (43, "Oddiy union'da keraksiz ikkinchi xato ham chiqdi (`Naqd` varianti haqida). Discriminator bilan — faqat kerakli xato; noma'lum yorliqqa esa alohida `union_tag_invalid`.")],
            }),
            ("h3", "Generic modellar: bitta qolip, turli ichki tur"),
            ("p", "Sahifalangan javob har ro'yxatda bir xil: jami soni va elementlar. Har tur uchun alohida `KitoblarSahifasi`, `MualliflarSahifasi` yozmaslik uchun **generic** model — ichki turi keyin beriladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Sahifa[T](BaseModel):
    jami: int
    elementlar: list[T]


class Kitob(BaseModel):
    nom: str


class Muallif(BaseModel):
    ism: str


@app.get("/kitoblar")
def kitoblar() -> Sahifa[Kitob]:
    return {"jami": 1, "elementlar": [{"nom": "Sarob", "tannarx": 42000}]}


@app.get("/mualliflar")
def mualliflar() -> Sahifa[Muallif]:
    return Sahifa[Muallif](jami=1, elementlar=[Muallif(ism="Abdulla Qahhor")])


mijoz = TestClient(app)
print(mijoz.get("/kitoblar").json())
print(mijoz.get("/mualliflar").json())
print(sorted(n for n in mijoz.get("/openapi.json").json()["components"]["schemas"] if n.startswith("Sahifa")))''',
                "out": '''{'jami': 1, 'elementlar': [{'nom': 'Sarob'}]}
{'jami': 1, 'elementlar': [{'ism': 'Abdulla Qahhor'}]}
['Sahifa_Kitob_', 'Sahifa_Muallif_']''',
                "lines": [(8, "`class Sahifa[T]` — Python 3.12+ yozuvi. Eski versiyalarda: `T = TypeVar(\"T\")` va `class Sahifa(BaseModel, Generic[T])`."),
                          (10, "`T` o'rniga keyin aniq tur qo'yiladi."),
                          (22, "`Sahifa[Kitob]` — ichki elementlar ham tekshiriladi va filtrlanadi: `tannarx` javobga chiqmadi (19-mavzu)."),
                          (34, "Hujjatda har bir aniq variant alohida sxema bo'ladi.")],
            }),
            ("summary", [
                "`Annotated[A | B, Field(discriminator=\"maydon\")]` — bitta variant tekshiriladi, xatolar aniq.",
                "Yorliq maydoni har variantda boshqa `Literal` bo'lsin.",
                "Generic model: `class Sahifa[T](BaseModel)` → `Sahifa[Kitob]`.",
                "Keyingi mavzu: JSON ichida baytlar (Base64).",
            ]),
        ],
        "exercises": [
            ("Union variantini qaysi maydonga qarab tanlashni belgilovchi `Field` argumenti?", ["discriminator"]),
            ("Python 3.12+ da generic model e'loni: `class Sahifa...(BaseModel)` — nuqtalar o'rnida?", ["[T]"]),
        ],
        "quiz": [
            ("Discriminator'siz union xatosi?", ["Barcha variantlarning xatolari", "Faqat kerakli xato", "Xato yo'q", "500"], "Chalkash."),
            ("Noma'lum yorliq (discriminator bilan)?", ["union_tag_invalid", "missing", "literal_error", "200"], "Aniq xabar."),
            ("Yorliq maydoni turi?", ["Literal", "str", "int", "Enum majburiy"], "Har variantda boshqa."),
            ("`Sahifa[Kitob]` elementlari filtrlanadimi?", ["Ha, Kitob bo'yicha", "Yo'q", "Faqat jami", "Faqat hujjatda"], "response_model."),
            ("Generic model foydasi?", ["Bitta qolip, turli ichki tur", "Tezlik", "Xavfsizlik", "Kesh"], "Takrorlanmaslik."),
        ],
    },
]

HOMEWORK = [
    "1) `Bildirishnoma` union'ini yozing: `email` (manzil), `sms` (telefon), `push` (qurilma_id) — `tur` discriminator'i bilan; har biriga noto'g'ri so'rov yuborib, xatolarni solishtiring.",
    "2) `Javob[T]` generic modelini yozing (`muvaffaqiyat: bool`, `malumot: T | None`, `xabar: str | None`) va uch endpoint'da ishlating.",
]

EXTRA = [
    ("`Optional[X]`?", ["X | None", "Ixtiyoriy parametr", "X", "None"], "Nom chalg'itadi."),
    ("Ixtiyoriylik?", ["Standart qiymat", "Tur", "Dekorator", "Nom"], "= None."),
    ("Aniq union xatolari?", ["discriminator", "Optional", "Any", "extra"], "Yorliq."),
    ("Cheklangan qiymatlar?", ["Literal", "Union", "Any", "Generic"], "Ro'yxat."),
    ("Generic model?", ["class Sahifa[T](BaseModel)", "class Sahifa(T)", "Sahifa = T", "def Sahifa(T)"], "3.12+."),
]
