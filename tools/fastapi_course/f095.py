"""95-mavzu: Pydantic v1 dan v2 ga o'tish (FastAPI hujjati: Migrate from Pydantic v1 to Pydantic v2).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Migrate from Pydantic v1 to Pydantic v2), Pydantic Migration Guide.
v2 misollari ishga tushirib tekshiriladi; versiyalar tarixi hujjatdan.
"""

STYLE = 2

TOPIC = {
    "id": 95,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Pydantic v1 dan v2 ga o'tish",
    "emoji": "🔌",
    "description": "Eski kodni tanish, v1 va v2 nomlari jadvali, jimgina o'zgargan xatti-harakatlar (Optional, matn va son), eskirgan metodlarni topish va FastAPI versiyalari.",
}

LESSONS = [
    {
        "id": "95.1",
        "title": "Nomlar, xatti-harakat va tartib",
        "body": [
            ("p", "Internetdagi ko'p FastAPI maqolalari Pydantic **v1** davrida yozilgan. Hozirgi FastAPI faqat **v2** bilan ishlaydi. v1 modelini berib ko'rsak:"),
            ("code", {
                "code": '''import warnings

warnings.simplefilter("ignore")
from fastapi import FastAPI
from pydantic.v1 import BaseModel


class Kitob(BaseModel):
    nom: str


app = FastAPI()


@app.post("/kitoblar")
def yarat(kitob: Kitob):
    return kitob''',
                "error": "PydanticV1NotSupportedError: pydantic.v1 models are no longer supported by FastAPI.",
                "lines": [(5, "`pydantic.v1` — v2 ichida qolgan eski nusxa. Uning o'zi hali import bo'ladi (Python 3.14 da ogohlantirish bilan)."),
                          (15, "Endpoint e'lon qilinishi bilan xato: ilova umuman ishga tushmaydi.")],
            }),
            ("h3", "Nomlar jadvali"),
            ("table", [
                ["v1 (eski)", "v2 (hozirgi)"],
                ["`m.dict()`", "`m.model_dump()`"],
                ["`m.json()`", "`m.model_dump_json()`"],
                ["`M.parse_obj(d)`", "`M.model_validate(d)`"],
                ["`M.parse_raw(s)`", "`M.model_validate_json(s)`"],
                ["`m.copy(update=...)`", "`m.model_copy(update=...)`"],
                ["`class Config:`", "`model_config = {...}`"],
                ["`orm_mode = True`", "`from_attributes = True`"],
                ["`@validator`", "`@field_validator`"],
                ["`@root_validator`", "`@model_validator`"],
                ["`Field(regex=...)`", "`Field(pattern=...)`"],
                ["`BaseSettings` (pydantic)", "`BaseSettings` (pydantic-settings)"],
            ]),
            ("h3", "Xavfliroq qism: xatti-harakat o'zgargan"),
            ("p", "Nom o'zgargan bo'lsa, xato darhol chiqadi. Lekin ba'zi narsalar bir xil yozilib, **boshqacha ishlaydi**:"),
            ("code", {
                "code": '''from typing import Optional

from pydantic import BaseModel, ValidationError


class A(BaseModel):
    izoh: Optional[str]


class B(BaseModel):
    matn: str


class C(BaseModel):
    son: int


for model, malumot in [(A, {}), (B, {"matn": 5}), (C, {"son": "5"}), (C, {"son": 5.0}), (C, {"son": 5.5})]:
    try:
        print(model.__name__, malumot, "->", model(**malumot))
    except ValidationError as e:
        print(model.__name__, malumot, "-> XATO", e.errors()[0]["type"])''',
                "out": '''A {} -> XATO missing
B {'matn': 5} -> XATO string_type
C {'son': '5'} -> son=5
C {'son': 5.0} -> son=5
C {'son': 5.5} -> XATO int_from_float''',
                "lines": [(7, "v1 da `Optional[str]` avtomatik `None` standart olardi. v2 da maydon **majburiy** (82.1). To'g'risi: `izoh: str | None = None`."),
                          (11, "v1 sonni jimgina matnga aylantirardi (`\"5\"`). v2 — xato."),
                          (15, "Matndagi son hali ham qabul qilinadi, kasr qismi nol bo'lsa `5.0` ham. `5.5` esa endi kesilmaydi — xato (v1 da `5` bo'lardi).")],
            }),
            ("p", "Eskirgan metodlar v2 da hali **ishlaydi**, faqat ogohlantiradi. Ularni topish uchun ogohlantirishlarni yig'amiz (88-mavzudagi usul):"),
            ("code", {
                "code": '''import warnings

from pydantic import BaseModel


class Kitob(BaseModel):
    nom: str


k = Kitob(nom="Sarob")
with warnings.catch_warnings(record=True) as topilgan:
    warnings.simplefilter("always")
    k.dict()
    k.json()
    Kitob.parse_obj({"nom": "Ufq"})

for w in topilgan:
    print(str(w.message).split(";")[0])
    print("   ", str(w.message).split(";")[1].split(".")[0].strip())''',
                "out": '''The `dict` method is deprecated
    use `model_dump` instead
The `json` method is deprecated
    use `model_dump_json` instead
The `parse_obj` method is deprecated
    use `model_validate` instead''',
                "lines": [(13, "Ishlaydi — lekin Pydantic v3 da o'chiriladi."),
                          (19, "Xabarning o'zi yangi nomni aytadi.")],
            }),
            ("h3", "Ko'chish tartibi"),
            ("steps", [
                "Testlar yozing (50-mavzu) va git'da alohida tarmoq oching.",
                "`pip install bump-pydantic` va `bump-pydantic papka_nomi` — nomlarning ko'pini avtomatik almashtiradi (Pydantic jamoasining vositasi).",
                "Testlarni `pytest -W error::DeprecationWarning` bilan yurgizing.",
                "Xatti-harakat o'zgarishlarini qo'lda tekshiring: `Optional`, matn/son, `5.5`.",
            ]),
            ("table", [
                ["FastAPI", "Pydantic"],
                ["0.100 dan", "v1 yoki v2"],
                ["0.126 dan", "faqat v2 (`pydantic.v1` modellari vaqtincha)"],
                ["0.128 dan", "faqat v2, `pydantic.v1` modellari ham yo'q"],
            ]),
            ("tip", "Versiyalar jadvali FastAPI hujjatidan; `bump-pydantic` bu yerda ishga tushirilmagan. Yuqoridagi barcha kod natijalari FastAPI 0.162 va Pydantic 2.14 da tekshirilgan."),
            ("summary", [
                "Hozirgi FastAPI v1 modellarini qabul qilmaydi (`PydanticV1NotSupportedError`).",
                "Nomlar: `dict` → `model_dump`, `validator` → `field_validator`, `Config` → `model_config`...",
                "Jimgina o'zgargan: `Optional` majburiy, son → matn xato, `5.5` → int xato.",
                "Eskirgan metodlarni ogohlantirishlar orqali toping.",
                "Keyingi mavzu: GraphQL.",
            ]),
        ],
        "exercises": [
            ("v1 dagi `.dict()` ning v2 nomi?", ["model_dump", "model_dump()", ".model_dump()"]),
            ("v1 dagi `orm_mode` ning v2 nomi?", ["from_attributes"]),
            ("Kodni v2 ga avtomatik o'tkazishga yordam beradigan vosita?", ["bump-pydantic"]),
        ],
        "quiz": [
            ("FastAPI 0.162 ga v1 model berilsa?", ["Ilova ishga tushmaydi (xato)", "Ishlaydi", "Ogohlantirish", "422"], "Qo'llanmaydi."),
            ("v2 da `izoh: Optional[str]` (standartsiz)?", ["Majburiy", "Ixtiyoriy", "None", "Xato kod"], "v1 dan farqi."),
            ("v2: `matn: str` ga `5` berilsa?", ["string_type xatosi", "\"5\"", "None", "5"], "Aylantirmaydi."),
            ("v2: `son: int` ga `5.5`?", ["Xato", "5", "6", "5.5"], "int_from_float."),
            ("`@validator` o'rniga?", ["@field_validator", "@check", "@validate", "@model_dump"], "v2."),
            ("`.dict()` v2 da?", ["Ishlaydi, ogohlantiradi", "Xato", "O'chirilgan", "Tavsiya etiladi"], "v3 da o'chadi."),
        ],
    },
]

HOMEWORK = [
    "1) Internetdan eski (v1) FastAPI misolini toping va v2 ga qo'lda o'tkazing; nechta joy o'zgardi?",
    "2) v1 uslubidagi `@validator` li modelni `@field_validator` ga o'giring (`@classmethod` ham kerakligiga e'tibor bering) va test yozing.",
]

EXTRA = [
    (".json() →", ["model_dump_json()", "to_json()", "dumps()", "json_dump()"], "v2."),
    ("parse_obj →", ["model_validate", "validate_obj", "from_dict", "load"], "v2."),
    ("class Config →", ["model_config", "Meta", "settings", "ConfigDict majburiy"], "Lug'at."),
    ("Optional v2 da?", ["Majburiy bo'lishi mumkin", "Har doim ixtiyoriy", "O'chirilgan", "Xato"], "Standart qiymat hal qiladi."),
    ("BaseSettings qayerda?", ["pydantic-settings", "pydantic", "fastapi", "starlette"], "Alohida paket."),
]
