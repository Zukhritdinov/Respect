"""13-mavzu: So'rov uchun misol ma'lumotlar (FastAPI hujjati: Declare Request Example Data).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Declare Request Example Data), OpenAPI 3.1 va JSON Schema.
Eskirgan joylar: Pydantic v1 dagi `class Config: schema_extra` va `Field(example=...)`; FastAPI'dagi `Body(example=...)`.
Barcha misollar OpenAPI sxemasini haqiqatan o'qib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 13,
    "group": "1-qism: Asoslar",
    "title": "So'rov uchun misol ma'lumotlar",
    "emoji": "📝",
    "description": "/docs uchun misol JSON: model darajasida (json_schema_extra), maydon darajasida (Field examples), endpoint darajasida (Body examples) va Swagger UI ro'yxati uchun openapi_examples.",
}

LESSONS = [
    # ------------------------------------------------------------------ 13.1
    {
        "id": "13.1",
        "title": "Model darajasida misol",
        "body": [
            ("p", "`/docs` sahifasida \"Try it out\" tugmasini bossangiz, body maydoni avtomatik to'ldiriladi. Standart holatda u `\"string\"`, `0` kabi ma'nosiz qiymatlar bilan to'ladi. "
                  "Haqiqiy misol bersangiz, API'dan foydalanuvchi dasturchi nima yuborish kerakligini birinchi qarashdayoq tushunadi va bitta bosish bilan sinab ko'radi."),
            ("p", "Misolni uch darajada berish mumkin: **model**, **maydon** va **endpoint**. Model darajasidan boshlaymiz — misol butun model uchun, u qayerda ishlatilmasin:"),
            ("code", {
                "code": '''import json

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float
    tavsif: str | None = None

    model_config = {
        "json_schema_extra": {
            "examples": [{"nom": "Qizil olma", "narx": 12000, "tavsif": "Namangan, 1-nav"}]
        }
    }


@app.post("/mahsulotlar")
def yarat(m: Mahsulot):
    return m


sxema = TestClient(app).get("/openapi.json").json()["components"]["schemas"]["Mahsulot"]
print(json.dumps(sxema["examples"], ensure_ascii=False))''',
                "out": '[{"narx": 12000, "nom": "Qizil olma", "tavsif": "Namangan, 1-nav"}]',
                "lines": [(15, "`model_config` — 9.2-darsda `extra` uchun ishlatgan sozlamalar lug'atining o'zi."),
                          (16, "`json_schema_extra` — \"modelning JSON sxemasiga shuni qo'shib qo'y\". Ichidagi kalitlar sxemaga o'zgarishsiz qo'shiladi."),
                          (17, "`examples` — JSON Schema standartidagi kalit: misollar **ro'yxati**. Bitta misol bo'lsa ham ro'yxat ichida."),
                          (27, "Sxemadan misolni o'qiymiz — `/docs` aynan shu ma'lumotdan foydalanadi.")],
            }),
            ("p", "Natijada kalitlar tartibi o'zgarganiga e'tibor bering: `narx` endi `nom` dan oldin. Pydantic `json_schema_extra` dagi lug'atlarning kalitlarini sxemada alifbo tartibida saralaydi. "
                  "JSON obyektida kalitlar tartibi ma'noga ta'sir qilmaydi, shuning uchun bu xato emas."),
            ("p", "Maydon darajasidagi misolni 11.2-darsda ko'rgan edik: `Field(examples=[...])`. U har bir maydon uchun alohida; model darajasidagisi esa butun obyekt uchun yaxlit va o'zaro mos misol beradi."),
            ("warn", "Eski kodlarda `class Config: schema_extra = {\"example\": {...}}` ko'rinishini uchratasiz. Bu Pydantic v1 usuli: `class Config` → `model_config`, "
                     "`schema_extra` → `json_schema_extra`, `example` (birlik) → `examples` (ro'yxat). Eski nomlar bilan yozilgan misol hujjatda ko'rinmasligi yoki ogohlantirish berishi mumkin."),
            ("summary", [
                "Model darajasidagi misol: `model_config = {\"json_schema_extra\": {\"examples\": [{...}]}}`.",
                "`examples` — doim ro'yxat.",
                "Misol faqat hujjat uchun; so'rovlarni tekshirishga ta'sir qilmaydi.",
            ]),
        ],
        "exercises": [
            ("Model JSON sxemasiga qo'shimcha ma'lumot qo'shadigan `model_config` kaliti?", ["json_schema_extra"]),
            ("Misollar JSON Schema'da qaysi kalit ostida turadi? (ko'plikda)", ["examples"]),
        ],
        "quiz": [
            ("Model darajasidagi misol qayerda yoziladi?", ["`model_config` ichidagi `json_schema_extra` da", "`Field(examples=...)` da", "Dekoratorda", "`/docs` sahifasida qo'lda"], "Butun model uchun."),
            ("Pydantic v1 dagi `class Config: schema_extra` o'rniga?", ["`model_config = {\"json_schema_extra\": ...}`", "`class Meta`", "`Config.examples`", "O'zgarmagan"], "v2 nomlari."),
            ("`examples` qiymati qanday tuzilmada?", ["Ro'yxat", "Bitta obyekt", "Matn", "Son"], "Bitta misol ham ro'yxatda."),
            ("Misol so'rov tekshiruviga ta'sir qiladimi?", ["Yo'q", "Ha", "Faqat body uchun", "Faqat 422 da"], "Faqat hujjat."),
            ("Misollarning foydasi?", ["/docs da \"Try it out\" ma'noli qiymatlar bilan to'ladi", "Server tezlashadi", "Xatolar yo'qoladi", "Majburiy talab"], "Hujjat sifati."),
        ],
    },
    # ------------------------------------------------------------------ 13.2
    {
        "id": "13.2",
        "title": "Endpoint darajasida misol: Body(examples)",
        "body": [
            ("p", "Bitta model bir nechta endpoint'da ishlatilishi mumkin, va har birida boshqacha misol mantiqliroq bo'ladi. Masalan, `Mahsulot` modeli \"non qo'shish\" va \"meva qo'shish\" endpoint'larida. "
                  "Bunday holatda misol endpoint parametriga `Body(examples=[...])` bilan beriladi:"),
            ("code", {
                "code": '''import json
from typing import Annotated

from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


@app.post("/novvoyxona")
def non_qosh(m: Annotated[Mahsulot, Body(examples=[{"nom": "Patir non", "narx": 6000}])]):
    return m


@app.post("/meva")
def meva_qosh(m: Annotated[Mahsulot, Body(examples=[{"nom": "Anor", "narx": 18000}])]):
    return m


yollar = TestClient(app).get("/openapi.json").json()["paths"]
for yol in ["/novvoyxona", "/meva"]:
    sxema = yollar[yol]["post"]["requestBody"]["content"]["application/json"]["schema"]
    print(yol, json.dumps(sxema, ensure_ascii=False))''',
                "out": '''/novvoyxona {"$ref": "#/components/schemas/Mahsulot", "examples": [{"nom": "Patir non", "narx": 6000}]}
/meva {"$ref": "#/components/schemas/Mahsulot", "examples": [{"nom": "Anor", "narx": 18000}]}''',
                "lines": [(17, "`Body(examples=[...])` — misol faqat shu endpoint uchun. Model o'zgarmagan."),
                          (22, "Xuddi shu model, boshqa misol."),
                          (29, "Sxemada `$ref` — \"`Mahsulot` modeliga qarang\" havolasi, yonida esa shu endpoint'ning o'z misoli.")],
            }),
            ("p", "`$ref` (reference — havola) OpenAPI'da modelni har safar qayta yozmaslik uchun ishlatiladi: model bir marta `components/schemas` da tasvirlanadi, endpoint'lar esa unga havola beradi."),
            ("tip", "`Query()`, `Path()`, `Header()` va `Cookie()` ham `examples=[...]` argumentini qabul qiladi — query va path parametrlari uchun ham misol berish mumkin."),
            ("summary", [
                "Endpoint darajasidagi misol: `Annotated[Model, Body(examples=[{...}])]`.",
                "Bitta model har xil endpoint'da har xil misolga ega bo'lishi mumkin.",
                "`$ref` — OpenAPI'da modelga havola.",
            ]),
        ],
        "exercises": [
            ("Endpoint darajasida body misolini qaysi vosita orqali beramiz? (`...(examples=[...])`)", ["Body"]),
            ("OpenAPI sxemasida modelga havola qaysi kalit bilan yoziladi?", ["$ref"]),
        ],
        "quiz": [
            ("Bitta model ikki endpoint'da turli misol bilan ko'rsatilishi uchun?", ["Har bir endpoint'da `Body(examples=...)`", "Ikki xil model yozish shart", "Mumkin emas", "`model_config` ni ikki marta yozish"],
             "Endpoint darajasi."),
            ("`$ref: \"#/components/schemas/Mahsulot\"` nimani bildiradi?", ["Model ta'rifiga havola", "Xato", "Fayl yo'li", "URL manzil"], "Takrorlamaslik uchun."),
            ("Query parametriga misol berish mumkinmi?", ["Ha, `Query(examples=[...])`", "Yo'q", "Faqat body uchun", "Faqat path uchun"], "Barcha parametr vositalarida bor."),
            ("Eski `Body(example=...)` (birlik) o'rniga?", ["`Body(examples=[...])`", "`Body(sample=...)`", "`Body(demo=...)`", "O'zgarmagan"], "Ko'plik va ro'yxat."),
            ("Endpoint misoli modelni o'zgartiradimi?", ["Yo'q", "Ha", "Faqat nomini", "Faqat turini"], "Model o'sha-o'sha."),
        ],
    },
    # ------------------------------------------------------------------ 13.3
    {
        "id": "13.3",
        "title": "openapi_examples: Swagger UI uchun nomli misollar",
        "body": [
            ("p", "`examples=[...]` da bir nechta misol bersangiz ham, Swagger UI (`/docs`) hozircha faqat birinchisini ko'rsatadi. Bir nechta misoldan **tanlash** imkoniyati kerak bo'lsa — "
                  "`openapi_examples` ishlatiladi. Har bir misolning nomi, qisqa sarlavhasi (`summary`) va tavsifi (`description`) bo'ladi, `/docs` da esa ochiladigan ro'yxat paydo bo'ladi."),
            ("code", {
                "code": '''import json
from typing import Annotated

from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


MISOLLAR = {
    "oddiy": {"summary": "Oddiy mahsulot", "value": {"nom": "Non", "narx": 4000}},
    "xato": {
        "summary": "Noto'g'ri narx",
        "description": "Narx son emas — server 422 qaytaradi",
        "value": {"nom": "Non", "narx": "arzon"},
    },
}


@app.post("/mahsulotlar")
def yarat(m: Annotated[Mahsulot, Body(openapi_examples=MISOLLAR)]):
    return m


kontent = TestClient(app).get("/openapi.json").json()["paths"]["/mahsulotlar"]["post"]["requestBody"]["content"]
for nom, misol in kontent["application/json"]["examples"].items():
    print(nom, "→", misol["summary"], "→", json.dumps(misol["value"], ensure_ascii=False))''',
                "out": '''oddiy → Oddiy mahsulot → {"nom": "Non", "narx": 4000}
xato → Noto'g'ri narx → {"nom": "Non", "narx": "arzon"}''',
                "lines": [(16, "Lug'at: kalit — misolning ichki nomi, qiymat — misol tavsifi."),
                          (17, "`summary` — ro'yxatda ko'rinadigan qisqa nom; `value` — misolning o'zi."),
                          (21, "\"Noto'g'ri\" misol ham berish mumkin: misollar **tekshirilmaydi**. Bu frontend dasturchiga xato javob qanday ko'rinishini sinab ko'rish uchun qulay."),
                          (27, "`openapi_examples` — misollar Swagger UI tushunadigan OpenAPI formatida beriladi.")],
            }),
            ("table", [
                ["Usul", "Qayerda", "/docs da"],
                ["`Field(examples=[...])`", "Model maydoni", "Maydon misoli sxemada"],
                ["`model_config` → `json_schema_extra`", "Butun model", "Namunaviy JSON (birinchi misol)"],
                ["`Body(examples=[...])`", "Endpoint parametri", "Namunaviy JSON (birinchi misol)"],
                ["`Body(openapi_examples={...})`", "Endpoint parametri", "**Ochiladigan ro'yxat**, sarlavha va tavsif bilan"],
            ]),
            ("p", "Nega ikki xil `examples`? Tarixiy sabab: avval JSON Schema'da (`examples` — ro'yxat) va OpenAPI'da (`examples` — nomli lug'at) misollar har xil tuzilgan edi. "
                  "FastAPI ikkalasini ham qo'llab-quvvatlaydi: birinchisi standartga yaqin, ikkinchisi Swagger UI'da qulayroq ko'rinadi."),
            ("summary", [
                "`openapi_examples={nom: {summary, description, value}}` — /docs da tanlanadigan misollar ro'yxati.",
                "Misollar tekshirilmaydi — ataylab noto'g'ri misol berish mumkin.",
                "Oddiy holatlarda `Field(examples=...)` yoki `json_schema_extra` yetarli.",
            ]),
        ],
        "exercises": [
            ("Swagger UI'da tanlanadigan misollar ro'yxati uchun `Body` ning qaysi argumenti ishlatiladi?", ["openapi_examples"]),
            ("`openapi_examples` dagi har bir misolning qiymati qaysi kalitda turadi?", ["value"]),
        ],
        "quiz": [
            ("`/docs` da misollardan birini tanlash imkoniyati uchun?", ["`openapi_examples`", "`examples` ro'yxatida bir nechta misol", "`json_schema_extra`", "`Field(examples=...)`"],
             "Swagger UI ro'yxati."),
            ("Misol ichida noto'g'ri qiymat bo'lsa, FastAPI xato beradimi?", ["Yo'q, misollar tekshirilmaydi", "Ha, ishga tushmaydi", "422 qaytaradi", "Ogohlantirish chiqaradi"], "Faqat hujjat."),
            ("`summary` nima?", ["Misolning ro'yxatda ko'rinadigan qisqa nomi", "Misol qiymati", "Status kodi", "Model nomi"], "Sarlavha."),
            ("Nega ikki xil `examples` bor?", ["JSON Schema va OpenAPI misollarni har xil tuzgani uchun", "Xato tufayli", "Tezlik uchun", "Biri eskirgan, ishlamaydi"], "Tarixiy sabab."),
            ("Swagger UI `examples=[a, b, c]` dan nechtasini ko'rsatadi?", ["Hozircha faqat birinchisini", "Hammasini", "Oxirgisini", "Hech birini"], "Shuning uchun openapi_examples."),
        ],
    },
]

HOMEWORK = [
    "1) 11-mavzudagi `Royxat` (ro'yxatdan o'tish) modeliga `json_schema_extra` bilan yaxlit misol qo'shing va `/docs` da \"Try it out\" ni bosib tekshiring.",
    "2) `POST /buyurtmalar` uchun `openapi_examples` bilan uchta misol yozing: oddiy buyurtma, kuryersiz buyurtma va ataylab xato (manfiy soni). Har biriga `summary` va `description` bering.",
    "3) Xato misolni `/docs` dan yuborib, 422 javobini o'qing.",
]

EXTRA = [
    ("Butun model uchun misol?", ["`json_schema_extra` ichidagi `examples`", "`Body(example=...)`", "`Field(default=...)`", "`@example` dekoratori"], "Model darajasi."),
    ("`examples` (JSON Schema) qanday tuzilma?", ["Ro'yxat", "Lug'at", "Matn", "Son"], "Ro'yxat."),
    ("`openapi_examples` qanday tuzilma?", ["Nomli lug'at (summary, value)", "Ro'yxat", "Matn", "Kortej"], "OpenAPI formati."),
    ("Misollar tekshiriladimi?", ["Yo'q", "Ha", "Faqat body", "Faqat query"], "Faqat hujjat."),
    ("`$ref` nima?", ["OpenAPI'da modelga havola", "Xato kodi", "Parametr nomi", "Server manzili"], "components/schemas ga."),
]
