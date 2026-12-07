"""100-mavzu: Kirish va chiqish sxemalari (FastAPI hujjati: Separate OpenAPI Schemas for Input and Output or Not).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Separate OpenAPI Schemas...), Pydantic hujjati (JSON Schema modes).
Barcha natijalar FastAPI 0.162 / Pydantic 2.14 da tekshirilgan. Eski darsdagi "standart qiymatli maydon har doim ikki sxema beradi" degan gap
bu versiyalarda tasdiqlanmadi (shuning uchun eski simulyator ham olinmadi).
"""

STYLE = 2

TOPIC = {
    "id": 100,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Kirish va chiqish sxemalari",
    "emoji": "📮",
    "description": "Bitta model uchun nega ba'zan Kitob-Input va Kitob-Output paydo bo'ladi, qachon bitta qoladi, chiqishda maydonni majburiy qilish va separate_input_output_schemas.",
}

LESSONS = [
    {
        "id": "100.1",
        "title": "Qachon sxema ikkiga ajraladi?",
        "body": [
            ("life", "Anketani to'ldirishda \"izoh\" qatorini bo'sh qoldirsa bo'ladi. Lekin tayyor hujjatda bu qator har doim bor. Kirish va chiqish qoidalari bir xil emas."),
            ("p", "Bitta model kirishda ham (`POST` tanasi), chiqishda ham ishlatilsa, OpenAPI'da unga bitta yoki ikkita sxema yozilishi mumkin: `Kitob-Input` va `Kitob-Output`. FastAPI ikki tomonning **JSON ko'rinishi farq qilsagina** ajratadi. To'rt modelni solishtiramiz:"),
            ("code", {
                "code": '''from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, computed_field


class Standart(BaseModel):
    nom: str
    izoh: str | None = None


class Pul(BaseModel):
    narx: Decimal


class Hisob(BaseModel):
    narx: int
    soni: int

    @computed_field
    @property
    def jami(self) -> int:
        return self.narx * self.soni


class DoimBor(BaseModel):
    model_config = {"json_schema_serialization_defaults_required": True}
    nom: str
    izoh: str | None = None


def sxemalar(model, **sozlama) -> dict:
    app = FastAPI(**sozlama)

    @app.post("/x")
    def x(m: model) -> model:
        return m

    s = app.openapi()["components"]["schemas"]
    return {nom: d["required"] for nom, d in s.items() if nom.startswith(model.__name__)}


for m in [Standart, Pul, Hisob, DoimBor]:
    print(m.__name__, "->", sxemalar(m))''',
                "out": '''Standart -> {'Standart': ['nom']}
Pul -> {'Pul-Input': ['narx'], 'Pul-Output': ['narx']}
Hisob -> {'Hisob-Input': ['narx', 'soni'], 'Hisob-Output': ['narx', 'soni', 'jami']}
DoimBor -> {'DoimBor-Input': ['nom'], 'DoimBor-Output': ['nom', 'izoh']}''',
                "lines": [(7, "Standart qiymatli maydon: kirishda ham, chiqishda ham bir xil yozildi — **bitta** sxema, `izoh` majburiy emas."),
                          (13, "`Decimal`: kirishda son yoki matn, chiqishda faqat matn (14.3) — ko'rinish farq qiladi, sxema **ikkita**."),
                          (20, "`computed_field` — faqat chiqishda bor hisoblangan maydon. Mijoz uni yubormaydi, lekin har doim oladi."),
                          (27, "Pydantic sozlamasi: chiqishda standart qiymatli maydon ham **majburiy** deb yozilsin — server uni har doim yuboradi-ku.")],
            }),
            ("p", "`DoimBor` natijasiga qarang: kirishda faqat `nom` majburiy, chiqishda `izoh` ham. Bu TypeScript mijoziga (81-mavzu) aniq xabar: yuborishda `izoh?: string | null`, o'qishda esa `izoh: string | null` — maydon albatta bor, \"undefined\" tekshiruvi ortiqcha."),
            ("warn", "FastAPI hujjatida va ko'p maqolalarda \"standart qiymatli maydon chiqishda majburiy bo'ladi va sxema ikkiga ajraladi\" deyilgan. Biz tekshirgan versiyalarda (FastAPI 0.162, Pydantic 2.14) bu **o'z-o'zidan bo'lmadi** — `DoimBor` dagi sozlama kerak. O'z loyihangizda doim `/openapi.json` ning o'ziga qarang."),
            ("h3", "Ajratishni o'chirish"),
            ("p", "Eski mijoz generatorlari `Pul-Input` kabi nomlarga tayyor bo'lmasa, ajratishni butun ilova uchun o'chirish mumkin. Lekin u hamma narsani birlashtira olmaydi:"),
            ("code", {
                "code": '''from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, computed_field


class Pul(BaseModel):
    narx: Decimal


class Hisob(BaseModel):
    narx: int

    @computed_field
    @property
    def ikki_baravar(self) -> int:
        return self.narx * 2


def nomlar(model, **sozlama) -> list[str]:
    app = FastAPI(**sozlama)

    @app.post("/x")
    def x(m: model) -> model:
        return m

    return [n for n in app.openapi()["components"]["schemas"] if n.startswith(model.__name__)]


for model in [Pul, Hisob]:
    print(model.__name__, "| standart:", nomlar(model), "| False:", nomlar(model, separate_input_output_schemas=False))''',
                "out": '''Pul | standart: ['Pul-Input', 'Pul-Output'] | False: ['Pul']
Hisob | standart: ['Hisob-Input', 'Hisob-Output'] | False: ['Hisob-Input', 'Hisob-Output']''',
                "lines": [(31, "`separate_input_output_schemas=False` — \"iloji bo'lsa bitta sxema yoz\"."),
                          (30, "`Pul` birlashdi. `Hisob` esa **baribir ikkita**: hisoblangan maydonni kirish sxemasiga qo'shib bo'lmaydi.")],
            }),
            ("tip", "Standart holatni qoldiring: aniqroq hujjat — yaxshiroq mijoz kodi. Agar ikki xil sxema chalkashtirsa, yaxshiroq yechim — 20-mavzudagidek kirish va chiqish uchun **o'zingiz** alohida model yozish (`KitobYarat`, `KitobJavob`)."),
            ("summary", [
                "Sxema ikki tomonning JSON ko'rinishi farq qilsa ajraladi: `Decimal`, `computed_field`, taxalluslar.",
                "Oddiy standart qiymatli maydon — bitta sxema (tekshirilgan versiyalarda).",
                "`json_schema_serialization_defaults_required` — chiqishda maydon majburiy deb yoziladi.",
                "`separate_input_output_schemas=False` — iloji boricha birlashtirish.",
                "Keyingi mavzu: hujjat sahifasini internetsiz ishlatish.",
            ]),
        ],
        "exercises": [
            ("Faqat chiqishda bo'ladigan hisoblangan maydon dekoratori?", ["computed_field", "@computed_field"]),
            ("Sxemalarni ajratishni o'chiradigan `FastAPI(...)` parametri? (`...=False`)", ["separate_input_output_schemas", "separate_input_output_schemas=False"]),
        ],
        "quiz": [
            ("Sxema qachon ikkiga ajraladi?", ["Kirish va chiqish JSON ko'rinishi farq qilsa", "Har doim", "Hech qachon", "Faqat GET'da"], "Farq bo'lsa."),
            ("`Decimal` maydonli model (kirish va chiqishda)?", ["Ikkita sxema", "Bitta", "Sxemasiz", "Xato"], "Chiqishda matn."),
            ("`computed_field` kirish sxemasida?", ["Yo'q", "Ha, majburiy", "Ixtiyoriy", "Xato"], "Faqat chiqish."),
            ("Chiqishda standart qiymatli maydonni majburiy yozish?", ["json_schema_serialization_defaults_required", "Field(required)", "Optional", "exclude_none"], "Pydantic sozlamasi."),
            ("`separate_...=False` va computed_field?", ["Baribir ikkita", "Bitta", "Xato", "Maydon yo'qoladi"], "Birlashtirib bo'lmaydi."),
        ],
    },
]

HOMEWORK = [
    "1) O'z loyihangizning `/openapi.json` ida `-Input`/`-Output` sxemalar bormi? Har biri nega ajralganini aniqlang.",
    "2) `Savat` modeliga `jami` hisoblangan maydonini qo'shing va `POST /savat` javobida u borligini, kirishda yuborilsa e'tiborsiz qolishini tekshiring.",
]

EXTRA = [
    ("Ajralish sababi?", ["JSON ko'rinishi farqi", "Model nomi", "HTTP metodi", "Teg"], "Kirish/chiqish."),
    ("Hisoblangan maydon?", ["computed_field", "Field", "validator", "property yetarli"], "Dekorator."),
    ("O'chirish?", ["separate_input_output_schemas=False", "one_schema=True", "merge=True", "openapi_url=None"], "Ilova."),
    ("Toza yechim?", ["Alohida kirish/chiqish modellari", "Any", "dict", "Optional"], "20-mavzu."),
    ("Haqiqatni qayerdan ko'rish?", ["/openapi.json", "README", "Log", "Baza"], "Sxema."),
]
