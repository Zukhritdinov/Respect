"""11-mavzu: Model maydonlari — Field (FastAPI hujjati: Body - Fields).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Body - Fields), Pydantic v2 hujjati (Field, JSON Schema).
Eskirgan joy: Pydantic v1 dagi `Field(example=...)` / `regex=` o'rniga `examples=[...]` / `pattern=`.
Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 11,
    "group": "1-qism: Asoslar",
    "title": "Model maydonlari: Field",
    "emoji": "🏷️",
    "description": "Pydantic Field bilan model maydonlariga chegaralar, standart qiymat, tavsif va misollar qo'shish; Field, Query, Path va Body o'rtasidagi bog'liqlik.",
}

LESSONS = [
    # ------------------------------------------------------------------ 11.1
    {
        "id": "11.1",
        "title": "Field: model maydonlariga qoidalar",
        "body": [
            ("p", "7–8-mavzularda query va path parametrlariga `Query()` va `Path()` bilan qoidalar qo'ydik. Body modelining maydonlari uchun ularning o'rnini Pydantic'ning **`Field()`** i bosadi. "
                  "Argumentlar deyarli bir xil: `min_length`, `max_length`, `pattern`, `gt`, `ge`, `lt`, `le`."),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str = Field(min_length=2, max_length=50)
    narx: float = Field(gt=0)
    chegirma: Annotated[int, Field(ge=0, le=90)] = 0
    tavsif: str | None = Field(default=None, max_length=300)


@app.post("/mahsulotlar")
def yarat(mahsulot: Mahsulot):
    return mahsulot''',
                "http": [("POST", "/mahsulotlar", {"json": {"nom": "Olma", "narx": 12000}}),
                         ("POST", "/mahsulotlar", {"json": {"nom": "O", "narx": -5, "chegirma": 95}})],
                "out": '''→ POST /mahsulotlar
  body: {"nom": "Olma", "narx": 12000}
← 200
{"nom": "Olma", "narx": 12000.0, "chegirma": 0, "tavsif": null}

→ POST /mahsulotlar
  body: {"nom": "O", "narx": -5, "chegirma": 95}
← 422
{"detail": [{"type": "string_too_short", "loc": ["body", "nom"], "msg": "String should have at least 2 characters", "input": "O", "ctx": {"min_length": 2}}, {"type": "greater_than", "loc": ["body", "narx"], "msg": "Input should be greater than 0", "input": -5, "ctx": {"gt": 0.0}}, {"type": "less_than_equal", "loc": ["body", "chegirma"], "msg": "Input should be less than or equal to 90", "input": 95, "ctx": {"le": 90}}]}''',
                "lines": [(4, "`Field` FastAPI'dan emas, **Pydantic**'dan import qilinadi — u model maydonlari uchun."),
                          (10, "Standart qiymatsiz `Field(...)` — maydon majburiy bo'lib qoladi, faqat qoidalar qo'shiladi."),
                          (12, "Ikkinchi yozuv usuli: qoidalar `Annotated` ichida, standart qiymat odatdagidek `=` dan keyin (7.1-darsdagi `Query` kabi). Ikkalasi bir xil ishlaydi."),
                          (13, "`default=None` — maydonni ixtiyoriy qiladi; qiymat berilsa, 300 belgidan oshmasligi kerak.")],
            }),
            ("p", "Ikkinchi so'rovda uchta maydon xato — va javobda uchala xato **birdaniga** keldi, har biri o'z `loc` i bilan. "
                  "Frontend formadagi uchala maydon ostiga darhol qizil yozuv chiqarishi mumkin: \"kamida 2 harf\", \"0 dan katta\", \"90 dan oshmasin\"."),
            ("table", [
                ["Qayerda", "Vosita", "Qayerdan import"],
                ["Path parametri", "`Path()`", "`fastapi`"],
                ["Query parametri", "`Query()`", "`fastapi`"],
                ["Body'dagi yakka qiymat", "`Body()`", "`fastapi`"],
                ["Model maydoni", "`Field()`", "`pydantic`"],
            ]),
            ("tip", "Aslida `Query`, `Path` va `Body` Pydantic'ning `FieldInfo` klassidan kelib chiqqan — shuning uchun argumentlari bir xil. Bitta qoidani o'rgansangiz, to'rttasida ham ishlatasiz."),
            ("summary", [
                "Model maydonlariga qoidalar — `Field()` (Pydantic'dan).",
                "Ikki yozuv: `nom: str = Field(min_length=2)` yoki `nom: Annotated[str, Field(min_length=2)]`.",
                "`Field(default=None, ...)` — ixtiyoriy maydon; standart qiymatsiz `Field()` — majburiy.",
                "Barcha maydon xatolari bitta 422 javobida qaytadi.",
            ]),
        ],
        "exercises": [
            ("Model maydonlariga qoidalar qo'yadigan vosita qaysi kutubxonadan import qilinadi?", ["pydantic"]),
            ("`Field` bilan maydonni ixtiyoriy qilish uchun qaysi argument beriladi? (`...=None`)", ["default", "default=None"]),
            ("Natija nima?\n`from pydantic import BaseModel, Field, ValidationError`\n`class M(BaseModel):`\n`    a: int = Field(gt=0)`\n`    b: str = Field(min_length=3)`\n`try:`\n`    M(a=0, b=\"x\")`\n`except ValidationError as e:`\n`    print(e.error_count())`", ["2"],
             'from pydantic import BaseModel, Field, ValidationError\nclass M(BaseModel):\n    a: int = Field(gt=0)\n    b: str = Field(min_length=3)\ntry:\n    M(a=0, b="x")\nexcept ValidationError as e:\n    print(e.error_count())'),
        ],
        "quiz": [
            ("Body modeli maydoni uchun chegara qo'yish vositasi?", ["`Field()`", "`Query()`", "`Path()`", "`Body()`"], "Model ichida — Field."),
            ("`Field` qayerdan import qilinadi?", ["pydantic", "fastapi", "typing", "starlette"], "Pydantic vositasi."),
            ("`narx: float = Field(gt=0)` — maydon majburiymi?", ["Ha, standart qiymat yo'q", "Yo'q", "Faqat 0 bo'lsa", "Faqat POST da"], "Field qoidalar qo'shadi, standart qiymat emas."),
            ("Uch maydon xato bo'lsa, 422 javobida nechta xato?", ["3", "1", "0", "Faqat birinchisi"], "Hammasi birdaniga."),
            ("`Query` va `Field` argumentlari nega o'xshash?", ["Ikkalasi ham Pydantic `FieldInfo` asosida", "Tasodif", "Biri ikkinchisining nusxasi emas", "Faqat nomi o'xshash"], "Umumiy asos."),
            ("JSON body'dagi `-5` 422 `input` da qanday ko'rinadi?", ["-5 (son)", "\"-5\"", "null", "5"], "JSON turni saqlaydi."),
        ],
    },
    # ------------------------------------------------------------------ 11.2
    {
        "id": "11.2",
        "title": "Hujjat uchun: description, examples, title",
        "body": [
            ("p", "`Field` ham `Query` kabi hujjat ma'lumotlarini oladi. Ular tekshiruvga ta'sir qilmaydi, lekin `/docs` dagi **Schemas** bo'limida va namunaviy JSON'da paydo bo'ladi. "
                  "Frontend dasturchi har bir maydon nimani anglatishini, qanday chegaralari borligini va qanday qiymat yozish kerakligini o'sha yerdan ko'radi."),
            ("code", {
                "code": '''import json

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str = Field(min_length=2, description="Mahsulotning do'kondagi nomi", examples=["Qizil olma"])
    narx: float = Field(gt=0, title="Narx (so'm)", examples=[12000])
    chegirma: int = Field(0, ge=0, le=90, description="Foizda")


@app.post("/mahsulotlar")
def yarat(mahsulot: Mahsulot):
    return mahsulot


sxema = TestClient(app).get("/openapi.json").json()["components"]["schemas"]["Mahsulot"]
for nom, xususiyat in sxema["properties"].items():
    print(nom, json.dumps(xususiyat, ensure_ascii=False))
print("majburiy:", sxema["required"])''',
                "out": '''nom {"type": "string", "minLength": 2, "title": "Nom", "description": "Mahsulotning do'kondagi nomi", "examples": ["Qizil olma"]}
narx {"type": "number", "exclusiveMinimum": 0.0, "title": "Narx (so'm)", "examples": [12000]}
chegirma {"type": "integer", "maximum": 90.0, "minimum": 0.0, "title": "Chegirma", "description": "Foizda", "default": 0}
majburiy: ['nom', 'narx']''',
                "lines": [(11, "`description` — maydon tavsifi; `examples` — namunaviy qiymatlar **ro'yxati**. `/docs` dagi \"Try it out\" tugmasi aynan shu misollar bilan to'ldiriladi."),
                          (12, "`title` — sarlavha. Berilmasa, Pydantic maydon nomidan yasaydi (`chegirma` → `Chegirma`)."),
                          (13, "Birinchi pozitsion argument — standart qiymat: `Field(0, ...)` va `Field(default=0, ...)` bir xil."),
                          (20, "OpenAPI sxemasidagi `Mahsulot` modelini o'qiymiz — `/docs` ko'rsatadigan ma'lumotning aynan o'zi."),
                          (23, "Majburiy maydonlar ro'yxati: standart qiymati borlari (`chegirma`) unga kirmaydi.")],
            }),
            ("p", "Chiqishga qarang: bizning qoidalarimiz JSON Schema tiliga o'girilgan. `gt=0` → `exclusiveMinimum: 0`, `ge=0` → `minimum: 0`, `min_length=2` → `minLength: 2`. "
                  "Frontend'dagi forma kutubxonalari ham, kod generatorlari ham (81-mavzu) shu sxemani o'qib, xuddi shu qoidalarni o'zida takrorlay oladi."),
            ("warn", "Eski darsliklarda `Field(example=\"...\")` (birlik, ro'yxatsiz) yoki `class Config: schema_extra = {...}` uchraydi. Bular Pydantic v1 usullari. "
                     "Hozirgi to'g'ri yozuv — `Field(examples=[...])` (ko'plik, ro'yxat) va `model_config = {\"json_schema_extra\": {...}}`. Butun model uchun misol berishni 13-mavzuda ko'ramiz."),
            ("summary", [
                "`description`, `title`, `examples=[...]` — faqat hujjat uchun, tekshiruvga ta'sir qilmaydi.",
                "Qoidalar JSON Schema'ga o'giriladi: `gt` → `exclusiveMinimum`, `ge` → `minimum`, `min_length` → `minLength`.",
                "`Field(0, ...)` — birinchi argument standart qiymat.",
                "Eski `example=` va `class Config` o'rniga `examples=[...]` va `model_config`.",
            ]),
        ],
        "exercises": [
            ("Maydon uchun namunaviy qiymatlar `Field` ning qaysi argumentiga ro'yxat bo'lib beriladi?", ["examples"]),
            ("`ge=0` JSON Schema'da qaysi kalitga aylanadi?", ["minimum"]),
            ("Natija nima?\n`from pydantic import BaseModel, Field`\n`class M(BaseModel):`\n`    x: int = Field(5, le=10)`\n`print(M().x)`", ["5"],
             'from pydantic import BaseModel, Field\nclass M(BaseModel):\n    x: int = Field(5, le=10)\nprint(M().x)'),
        ],
        "quiz": [
            ("`description` tekshiruvga ta'sir qiladimi?", ["Yo'q", "Ha", "Faqat matnlar uchun", "Faqat body'da"], "Hujjat uchun."),
            ("`gt=0` JSON Schema'da?", ["exclusiveMinimum: 0", "minimum: 0", "maximum: 0", "minLength: 0"], "Qat'iy katta."),
            ("Pydantic v2 da misol berishning to'g'ri usuli?", ["`Field(examples=[...])`", "`Field(example=...)`", "`class Config: schema_extra`", "`Field(sample=...)`"], "Ko'plik va ro'yxat."),
            ("`title` berilmasa?", ["Maydon nomidan yasaladi", "Bo'sh qoladi", "Xato beradi", "Model nomi qo'yiladi"], "chegirma → Chegirma."),
            ("Standart qiymatli maydon `required` ro'yxatiga kiradimi?", ["Yo'q", "Ha", "Faqat int bo'lsa", "Faqat Field bilan"], "Majburiy emas."),
        ],
    },
    # ------------------------------------------------------------------ 11.3
    {
        "id": "11.3",
        "title": "Amaliyot: ro'yxatdan o'tish modeli va mavzu xulosasi",
        "body": [
            ("p", "Ro'yxatdan o'tish formasi uchun model yozamiz. Bu — barcha qoidalar birga ishlaydigan klassik misol: login ko'rinishi, parol uzunligi, yosh chegarasi."),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Royxat(BaseModel):
    model_config = {"extra": "forbid"}

    login: str = Field(min_length=3, max_length=20, pattern=r"^[a-z0-9_]+$", description="Kichik lotin harflari, raqam va _")
    parol: str = Field(min_length=8, description="Kamida 8 belgi")
    yosh: Annotated[int, Field(ge=12, le=100)]
    telefon: str | None = Field(default=None, pattern=r"^\\+998\\d{9}$", examples=["+998901234567"])


@app.post("/royxatdan-otish")
def royxat(f: Royxat):
    return {"login": f.login, "yosh": f.yosh, "telefon_bor": f.telefon is not None}''',
                "http": [("POST", "/royxatdan-otish", {"json": {"login": "aziz_99", "parol": "maxfiy123", "yosh": 19, "telefon": "+998901234567"}}),
                         ("POST", "/royxatdan-otish", {"json": {"login": "Aziz", "parol": "123", "yosh": 19, "admin": True}})],
                "out": '''→ POST /royxatdan-otish
  body: {"login": "aziz_99", "parol": "maxfiy123", "yosh": 19, "telefon": "+998901234567"}
← 200
{"login": "aziz_99", "yosh": 19, "telefon_bor": true}

→ POST /royxatdan-otish
  body: {"login": "Aziz", "parol": "123", "yosh": 19, "admin": true}
← 422
{"detail": [{"type": "string_pattern_mismatch", "loc": ["body", "login"], "msg": "String should match pattern '^[a-z0-9_]+$'", "input": "Aziz", "ctx": {"pattern": "^[a-z0-9_]+$"}}, {"type": "string_too_short", "loc": ["body", "parol"], "msg": "String should have at least 8 characters", "input": "123", "ctx": {"min_length": 8}}, {"type": "extra_forbidden", "loc": ["body", "admin"], "msg": "Extra inputs are not permitted", "input": true}]}''',
                "lines": [(10, "`extra: forbid` — xavfsizlik uchun muhim: mijoz `\"admin\": true` kabi ortiqcha maydonni \"yashirincha\" qo'sha olmaydi (9.2-dars)."),
                          (12, "Login: 3–20 belgi va faqat ruxsat etilgan belgilar. Katta harf (`Aziz`) andozaga mos kelmaydi."),
                          (13, "Parol uchun faqat uzunlik. Parolni xavfsiz saqlash (xeshlash) xavfsizlik mavzularida (36–39) ko'riladi."),
                          (15, "Telefon ixtiyoriy, lekin berilsa — `+998` va 9 ta raqam. `examples` `/docs` dagi namunani to'ldiradi."),
                          (20, "Javobda parol **qaytarilmaydi** — maxfiy ma'lumotni hech qachon javobga qo'shmang. Buni 19-mavzuda `response_model` bilan avtomatlashtiramiz.")],
            }),
            ("tip", "Email manzil uchun Pydantic'da tayyor `EmailStr` turi bor, lekin u alohida paket talab qiladi: `pip install \"pydantic[email]\"`. "
                    "Bu sayt backend'ida u o'rnatilmagani uchun misolni bu yerda ishga tushirmadik; o'z loyihangizda o'rnatib sinab ko'ring."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Majburiy + qoida", "`nom: str = Field(min_length=2)`"],
                ["Ixtiyoriy + qoida", "`tavsif: str | None = Field(default=None, max_length=300)`"],
                ["Standart qiymat + qoida", "`chegirma: int = Field(0, ge=0, le=90)`"],
                ["Annotated uslubi", "`yosh: Annotated[int, Field(ge=12)]`"],
                ["Hujjat", "`Field(description=..., title=..., examples=[...])`"],
            ]),
            ("summary", [
                "Forma modellarida `extra: forbid` — ortiqcha maydonlar orqali hujumdan himoya.",
                "Maxfiy maydonlar (parol) javobga qaytarilmaydi.",
                "Keyingi mavzuda modellarni bir-birining ichiga joylashni o'rganamiz.",
            ]),
        ],
        "exercises": [
            ("Parol uzunligi kamida 8 bo'lishi uchun `Field` argumenti? (`...=8`)", ["min_length", "min_length=8"]),
            ("Natija nima?\n`from pydantic import BaseModel, Field, ValidationError`\n`class R(BaseModel):`\n`    login: str = Field(pattern=r\"^[a-z]+$\")`\n`try:`\n`    R(login=\"Ali\")`\n`    print(\"ok\")`\n`except ValidationError as e:`\n`    print(e.errors()[0][\"type\"])`", ["string_pattern_mismatch"],
             'from pydantic import BaseModel, Field, ValidationError\nclass R(BaseModel):\n    login: str = Field(pattern=r"^[a-z]+$")\ntry:\n    R(login="Ali")\n    print("ok")\nexcept ValidationError as e:\n    print(e.errors()[0]["type"])'),
        ],
        "quiz": [
            ("Ro'yxatdan o'tish modelida `extra: forbid` nega muhim?", ["Mijoz `admin: true` kabi ortiqcha maydon qo'sha olmasligi uchun", "Tezlik uchun", "Hujjat uchun", "Majburiy emas, farqi yo'q"],
             "Xavfsizlik."),
            ("Javobda parolni qaytarish kerakmi?", ["Hech qachon", "Ha, tekshirish uchun", "Faqat xeshlangan holda doim", "Faqat 200 da"], "Maxfiy ma'lumot."),
            ("`EmailStr` ishlashi uchun nima kerak?", ["`pydantic[email]` paketi", "Hech narsa", "FastAPI 1.0", "SQLModel"], "Alohida paket."),
            ("`login: \"Aziz\"`, andoza `^[a-z0-9_]+$` — natija?", ["422 string_pattern_mismatch", "200", "Avtomatik kichik harfga o'giriladi", "422 missing"], "Katta harf ruxsat etilmagan."),
            ("`telefon: str | None = Field(default=None, pattern=...)` yuborilmasa?", ["None, andoza tekshirilmaydi", "422", "Bo'sh matn", "Andoza xatosi"], "Ixtiyoriy maydon."),
        ],
    },
]

HOMEWORK = [
    "1) `Kurs` modeli: `nom` (3–80), `narx` (`ge=0` — bepul kurs ham bo'lishi mumkin), `davomiylik_oy` (1–24), `daraja` (`Literal[\"boshlang'ich\", \"o'rta\", \"yuqori\"]`), `tavsif` (ixtiyoriy, 500 gacha). Har bir maydonga `description` va `examples` qo'shing.",
    "2) `/docs` dagi Schemas bo'limini oching va qoidalaringiz JSON Schema'da qanday nomlar bilan ko'rinishini yozib chiqing.",
    "3) Ataylab to'rtta maydoni xato bo'lgan so'rov yuboring va 422 javobidagi xatolar sonini sanang.",
]

EXTRA = [
    ("Model maydoniga qoida qo'yish?", ["`Field()`", "`Query()`", "`Rule()`", "`Check()`"], "Pydantic Field."),
    ("`Field(0, le=90)` dagi `0`?", ["Standart qiymat", "Minimal qiymat", "Maksimal qiymat", "Indeks"], "Birinchi pozitsion argument."),
    ("`examples` nima uchun?", ["/docs dagi namunaviy qiymatlar", "Tekshiruv", "Standart qiymat", "Xato xabari"], "Hujjat."),
    ("Pydantic v1 dagi `class Config: schema_extra` o'rniga?", ["`model_config = {\"json_schema_extra\": ...}`", "`class Meta`", "`Field(config=...)`", "O'zgarmagan"], "v2 nomi."),
    ("`min_length` JSON Schema'da?", ["minLength", "minimum", "min", "length"], "Matn uzunligi."),
]
