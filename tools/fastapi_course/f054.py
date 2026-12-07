"""54-mavzu: Endpoint'ning ilg'or sozlamalari (FastAPI hujjati: Path Operation Advanced Configuration).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Path Operation Advanced Configuration; How To — Generate Clients).
Barcha misollar OpenAPI sxemasini haqiqatan o'qib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 54,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Endpoint'ning ilg'or sozlamalari",
    "emoji": "⚙️",
    "description": "OpenAPI'dagi operationId va uni boshqarish (operation_id, generate_unique_id_function), docstring'ni \\f bilan kesish va openapi_extra bilan sxemani qo'lda kengaytirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 54.1
    {
        "id": "54.1",
        "title": "operationId: endpoint'ning hujjatdagi noyob nomi",
        "body": [
            ("p", "OpenAPI sxemasida har bir endpoint `operationId` — noyob nomga ega. Uni odam kam ko'radi, lekin **kod generatorlari** (frontend uchun TypeScript mijoz yasaydigan vositalar, 81-mavzu) "
                  "funksiya nomini aynan shundan oladi. FastAPI uni o'zi yasaydi — va natija unchalik chiroyli emas:"),
            ("code", {
                "code": '''from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
kitoblar = APIRouter(prefix="/kitoblar", tags=["kitoblar"])


@kitoblar.get("/{kid}")
def kitob_olish(kid: int):
    return {"kid": kid}


@app.get("/salomatlik", operation_id="salomatlikni_tekshirish")
def salomatlik():
    return {"holat": "ok"}


app.include_router(kitoblar)

sxema = TestClient(app).get("/openapi.json").json()
for yol, metodlar in sxema["paths"].items():
    print(yol, "->", metodlar["get"]["operationId"])''',
                "out": '''/salomatlik -> salomatlikni_tekshirish
/kitoblar/{kid} -> kitob_olish_kitoblar__kid__get''',
                "lines": [(9, "Standart `operationId` funksiya nomi + yo'l + metoddan yasaladi — uzun va takrorlanuvchi bo'ladi."),
                          (13, "`operation_id=...` — nomni qo'lda berish. U butun ilovada noyob bo'lishi shart.")],
            }),
            ("p", "Har bir endpoint'ga qo'lda nom yozish o'rniga, butun ilova uchun **nom yasash qoidasini** berish mumkin. Ko'p tarqalgan qoida — `teg-funksiya_nomi`:"),
            ("code", {
                "code": '''from fastapi import APIRouter, FastAPI
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient


def noyob_nom(route: APIRoute) -> str:
    teg = route.tags[0] if route.tags else "umumiy"
    return f"{teg}-{route.name}"


app = FastAPI(generate_unique_id_function=noyob_nom)
kitoblar = APIRouter(prefix="/kitoblar", tags=["kitoblar"])


@kitoblar.get("/{kid}")
def olish(kid: int):
    return {}


@kitoblar.post("/")
def yaratish():
    return {}


@app.get("/salomatlik")
def salomatlik():
    return {}


app.include_router(kitoblar)

sxema = TestClient(app).get("/openapi.json").json()
for yol, metodlar in sxema["paths"].items():
    for metod, op in metodlar.items():
        print(metod.upper(), yol, "->", op["operationId"])''',
                "out": '''GET /salomatlik -> umumiy-salomatlik
GET /kitoblar/{kid} -> kitoblar-olish
POST /kitoblar/ -> kitoblar-yaratish''',
                "lines": [(6, "Qoida funksiyasi `APIRoute` obyektini oladi: unda `name` (funksiya nomi), `tags`, `path`, `methods` bor."),
                          (11, "`generate_unique_id_function` — butun ilova uchun. `APIRouter` yoki alohida endpoint'ga ham berish mumkin."),
                          (16, "Endi funksiya nomlari qisqa (`olish`, `yaratish`) bo'lsa ham, `operationId` teg bilan noyob bo'ladi.")],
            }),
            ("summary", [
                "`operationId` — endpoint'ning OpenAPI'dagi noyob nomi; kod generatorlari uchun muhim.",
                "`operation_id=\"...\"` — bitta endpoint uchun qo'lda.",
                "`generate_unique_id_function=f` — butun ilova (yoki router) uchun qoida.",
            ]),
        ],
        "exercises": [
            ("Endpoint'ning OpenAPI'dagi noyob nomi qanday ataladi?", ["operationId", "operation_id"]),
            ("Butun ilova uchun operationId qoidasini beruvchi `FastAPI(...)` parametri?", ["generate_unique_id_function"]),
        ],
        "quiz": [
            ("operationId kimga kerak?", ["Kod generatorlariga (mijoz SDK)", "Faqat brauzerga", "Bazaga", "Middleware'ga"], "Funksiya nomlari."),
            ("operationId noyob bo'lishi shartmi?", ["Ha, butun ilovada", "Yo'q", "Faqat router ichida", "Faqat GET larda"], "OpenAPI talabi."),
            ("Qoida funksiyasi nima oladi?", ["APIRoute obyektini", "Request", "Response", "Model"], "name, tags, path."),
            ("`route.name` nima?", ["Endpoint funksiyasining nomi", "URL", "Teg", "Metod"], "Python nomi."),
            ("Standart operationId qanday?", ["Funksiya nomi + yo'l + metod", "Faqat funksiya nomi", "Tasodifiy", "Teg nomi"], "Uzun."),
        ],
    },
    # ------------------------------------------------------------------ 54.2
    {
        "id": "54.2",
        "title": "Docstring'ni kesish va openapi_extra, mavzu xulosasi",
        "body": [
            ("p", "27-mavzuda docstring hujjatdagi tavsifga aylanishini ko'rdik. Lekin docstring'da ko'pincha faqat dasturchilar uchun yozilgan qism bo'ladi (parametrlar, ichki eslatmalar). "
                  "`\\f` (form feed) belgisidan keyingi hammasi hujjatga tushmaydi. `openapi_extra` esa endpoint sxemasiga istalgan qo'shimcha ma'lumotni qo'shadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.post(
    "/tolov",
    openapi_extra={"x-narx-darajasi": "premium", "x-cheklov": {"daqiqada": 10}},
)
def tolov():
    """To'lovni amalga oshiradi.

    Bir daqiqada 10 tadan ko'p so'rov qabul qilinmaydi.
    \\f
    Ichki eslatma: provayder javob bermasa, 3 marta qayta urinadi.
    """
    return {"ok": True}


op = TestClient(app).get("/openapi.json").json()["paths"]["/tolov"]["post"]
print(repr(op["description"]))
print(op["x-narx-darajasi"], op["x-cheklov"])''',
                "out": '"To\'lovni amalga oshiradi.\\n\\nBir daqiqada 10 tadan ko\'p so\'rov qabul qilinmaydi."\npremium {\'daqiqada\': 10}',
                "lines": [(9, "`openapi_extra` lug'ati endpoint sxemasiga to'g'ridan-to'g'ri qo'shiladi. Standartda yo'q maydonlar `x-` bilan boshlanadi (OpenAPI kengaytmalari)."),
                          (15, "`\\f` — shu yerdan keyingi matn hujjatga tushmaydi, lekin kodda dasturchi uchun qoladi."),
                          (22, "Tavsifda faqat `\\f` gacha bo'lgan qism.")],
            }),
            ("p", "`openapi_extra` bilan hatto so'rov tanasi sxemasini ham qo'lda yozish mumkin — masalan, endpoint tanani o'zi o'qiganda (`await request.body()`, 65-mavzu) "
                  "va FastAPI uning tuzilishini bilmaganda. Lekin bu kamdan-kam kerak: odatda Pydantic modeli sxemani o'zi yasaydi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Sozlama", "Vazifasi"],
                ["`operation_id=\"...\"`", "Endpoint'ning noyob OpenAPI nomi"],
                ["`generate_unique_id_function=f`", "Nom yasash qoidasi (ilova/router)"],
                ["docstring'da `\\f`", "Undan keyingi qism hujjatga tushmaydi"],
                ["`openapi_extra={...}`", "Sxemaga qo'shimcha maydonlar (`x-...`)"],
                ["`include_in_schema=False`", "Hujjatdan yashirish (27-mavzu)"],
            ]),
            ("summary", [
                "Docstring'dagi `\\f` dan keyingi matn hujjatga chiqmaydi.",
                "`openapi_extra` — endpoint sxemasiga qo'lda qo'shimcha; kengaytmalar `x-` bilan.",
                "Keyingi mavzu: bitta endpoint'dan turli status kodlar qaytarish.",
            ]),
        ],
        "exercises": [
            ("Docstring'ning hujjatga tushmaydigan qismini ajratuvchi belgi?", ["\\f"]),
            ("OpenAPI kengaytma maydonlari qaysi prefiks bilan boshlanadi?", ["x-"]),
        ],
        "quiz": [
            ("`\\f` dan keyingi docstring qismi?", ["Hujjatga tushmaydi", "Qalin bo'ladi", "Xato beradi", "summary bo'ladi"], "Kesiladi."),
            ("`openapi_extra` ishlashga ta'sir qiladimi?", ["Yo'q, faqat sxema", "Ha", "Faqat POST", "Tekshiruv qo'shadi"], "Hujjat."),
            ("Standartda yo'q OpenAPI maydon nomi?", ["x- bilan boshlanadi", "_ bilan", "custom- bilan", "Istalgan"], "Kengaytma."),
            ("Tana sxemasini qo'lda yozish qachon kerak?", ["Tana Pydantic'siz o'qilganda", "Har doim", "Hech qachon", "Faqat GET'da"], "request.body()."),
            ("Ichki eslatmani hujjatdan yashirish?", ["\\f dan keyin yozish", "include_in_schema", "deprecated", "tags"], "Docstring."),
        ],
    },
]

HOMEWORK = [
    "1) O'z ilovangizga `generate_unique_id_function` qo'shing va `/openapi.json` dagi barcha `operationId` lar noyob va tushunarli ekanini tekshiring.",
    "2) Uchta endpoint docstring'iga `\\f` bilan ajratilgan ichki eslatmalar yozing va `/docs` da ular ko'rinmasligini tekshiring.",
]

EXTRA = [
    ("Endpoint OpenAPI nomi?", ["operationId", "summary", "name", "tag"], "Noyob."),
    ("Ilova bo'yicha nom qoidasi?", ["generate_unique_id_function", "operation_rule", "id_maker", "naming"], "APIRoute oladi."),
    ("Docstring kesish belgisi?", ["\\f", "\\n", "---", "#"], "Form feed."),
    ("Sxemaga qo'shimcha?", ["openapi_extra", "extra", "schema_extra", "openapi_more"], "x- maydonlar."),
    ("operationId kerak?", ["Kod generatorlari uchun", "Tezlik uchun", "Xavfsizlik uchun", "Kesh uchun"], "SDK."),
]
