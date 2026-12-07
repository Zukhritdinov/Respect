"""23-mavzu: Forma modellari (FastAPI hujjati: Form Models, FastAPI 0.113+).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Form Models). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 23,
    "group": "3-qism: Forma va fayllar",
    "title": "Forma modellari",
    "emoji": "🗂️",
    "description": "Forma maydonlarini bitta Pydantic modeliga yig'ish (Annotated[Model, Form()]), Field qoidalari va extra=\"forbid\" bilan ortiqcha maydonlarni rad etish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 23.1
    {
        "id": "23.1",
        "title": "Formani modelga yig'ish",
        "body": [
            ("p", "Ko'p maydonli formada har bir maydonni alohida `Form()` parametri qilish noqulay. Query, cookie va header'dagi kabi, forma maydonlarini ham bitta modelga yig'ish mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Form
from pydantic import BaseModel, Field

app = FastAPI()


class Royxat(BaseModel):
    login: str = Field(min_length=3, pattern=r"^[a-z0-9_]+$")
    parol: str = Field(min_length=8)
    eslab_qol: bool = False


@app.post("/royxat")
def royxat(f: Annotated[Royxat, Form()]):
    return {"login": f.login, "eslab_qol": f.eslab_qol}''',
                "http": [("POST", "/royxat", {"data": {"login": "aziz_99", "parol": "maxfiy123", "eslab_qol": "on"}}),
                         ("POST", "/royxat", {"data": {"login": "Az", "parol": "123"}})],
                "out": '''→ POST /royxat
  forma: login=aziz_99, parol=maxfiy123, eslab_qol=on
← 200
{"login": "aziz_99", "eslab_qol": true}

→ POST /royxat
  forma: login=Az, parol=123
← 422
{"detail": [{"type": "string_too_short", "loc": ["body", "login"], "msg": "String should have at least 3 characters", "input": "Az", "ctx": {"min_length": 3}}, {"type": "string_too_short", "loc": ["body", "parol"], "msg": "String should have at least 8 characters", "input": "123", "ctx": {"min_length": 8}}]}''',
                "lines": [(10, "Model maydonlari — forma maydonlari nomlari. 11-mavzudagi `Field` qoidalari to'liq ishlaydi."),
                          (12, "Checkbox uchun standart `False` (22.2-dars)."),
                          (16, "Tur — model, belgi — `Form()`. Usiz model JSON body deb kutilardi.")],
            }),
            ("p", "Ikkinchi so'rovni diqqat bilan ko'ring: `Az` ikkita qoidani buzadi (juda qisqa **va** katta harf andozaga mos emas), lekin javobda `login` uchun faqat **bitta** xato bor. "
                  "Pydantic bitta maydonning qoidalarini ketma-ket tekshiradi va birinchi buzilgan qoidada to'xtaydi. Mijoz uzunlikni tuzatib qayta yuborsa, keyingi so'rovda andoza xatosini ko'radi. "
                  "Turli maydonlarning xatolari esa (`login` va `parol`) birga qaytadi."),
            ("summary", [
                "Forma modeli: `f: Annotated[Model, Form()]` (FastAPI 0.113+).",
                "`Field` qoidalari, standart qiymatlar va checkbox qoidasi model ichida ham ishlaydi.",
                "Bitta maydonda faqat birinchi buzilgan qoida ko'rsatiladi; turli maydonlar xatolari birga qaytadi.",
            ]),
        ],
        "exercises": [
            ("Pydantic modeli forma maydonlaridan o'qilishi uchun `Annotated` ichidagi belgi?", ["Form()", "Form"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Form`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class F(BaseModel):`\n`    a: str`\n`    b: str = \"!\"`\n`app = FastAPI()`\n`@app.post(\"/x\")`\n`def f(m: Annotated[F, Form()]): return m.a + m.b`\n`print(TestClient(app).post(\"/x\", data={\"a\": \"salom\"}).json())`", ["salom!"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Form\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass F(BaseModel):\n    a: str\n    b: str = "!"\napp = FastAPI()\n@app.post("/x")\ndef f(m: Annotated[F, Form()]): return m.a + m.b\nprint(TestClient(app).post("/x", data={"a": "salom"}).json())'),
        ],
        "quiz": [
            ("`def f(m: Royxat)` (`Form()` siz) — `m` qayerdan?", ["JSON body", "Forma", "Query", "Cookie"], "Model — JSON body."),
            ("Forma modelida `Field(min_length=3)` ishlaydimi?", ["Ha", "Yo'q", "Faqat JSON da", "Faqat query'da"], "Bir xil Pydantic."),
            ("Bitta maydonda ikki qoida buzilsa (`min_length` va `pattern`)?", ["Faqat birinchi buzilgan qoida xatosi", "Ikkala xato ham", "Faqat oxirgisi", "500"],
             "Pydantic maydon ichida birinchi xatoda to'xtaydi."),
            ("Forma modellari FastAPI'ning qaysi versiyasidan?", ["0.113", "0.50", "1.0", "0.162"], "Nisbatan yangi."),
            ("Forma modelida checkbox maydoni uchun?", ["`bool = False`", "`bool` (standart qiymatsiz)", "`str`", "`int`"], "Belgilanmasa kelmaydi."),
        ],
    },
    # ------------------------------------------------------------------ 23.2
    {
        "id": "23.2",
        "title": "Ortiqcha maydonlarni taqiqlash va mavzu xulosasi",
        "body": [
            ("p", "Formalarda `extra=\"forbid\"` ayniqsa foydali va (cookie va header'dan farqli) xavfsiz: forma tanasida faqat formaning o'z maydonlari bo'ladi, brauzer u yerga hech narsa qo'shmaydi. "
                  "Bu esa hujumchining formaga \"yashirin\" maydon qo'shishiga yo'l qo'ymaydi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Form
from pydantic import BaseModel

app = FastAPI()


class Profil(BaseModel):
    model_config = {"extra": "forbid"}
    ism: str
    shahar: str | None = None


@app.post("/profil")
def profil(p: Annotated[Profil, Form()]):
    return p''',
                "http": [("POST", "/profil", {"data": {"ism": "Aziz", "shahar": "Toshkent"}}), ("POST", "/profil", {"data": {"ism": "Aziz", "admin": "1"}})],
                "out": '''→ POST /profil
  forma: ism=Aziz, shahar=Toshkent
← 200
{"ism": "Aziz", "shahar": "Toshkent"}

→ POST /profil
  forma: ism=Aziz, admin=1
← 422
{"detail": [{"type": "extra_forbidden", "loc": ["body", "admin"], "msg": "Extra inputs are not permitted", "input": "1"}]}''',
                "lines": [(10, "Formada faqat modelda e'lon qilingan maydonlar bo'lishi mumkin."),
                          (16, "`admin=1` qo'shilgan so'rov funksiyaga yetib kelmaydi.")],
            }),
            ("h", "Mavzu xulosasi (22–23-mavzular)"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Bitta forma maydoni", "`login: Annotated[str, Form()]`"],
                ["Checkbox", "`obuna: Annotated[bool, Form()] = False`"],
                ["Ko'p tanlov", "`fanlar: Annotated[list[str], Form()] = []`"],
                ["Forma modeli", "`f: Annotated[Model, Form()]`"],
                ["Ortiqcha maydonni rad etish", "`model_config = {\"extra\": \"forbid\"}` — formalarda tavsiya etiladi"],
            ]),
            ("summary", [
                "Formalarda `extra=\"forbid\"` xavfsiz va foydali — yashirin maydonlarni rad etadi.",
                "Keyingi mavzu: forma orqali **fayl** yuklash.",
            ]),
        ],
        "exercises": [
            ("Formalarda ortiqcha maydonni rad etganda xato turi?", ["extra_forbidden"]),
            ("Forma modelida `forbid` cookie modelidagidan nega xavfsizroq? (bir so'z: brauzer formaga hech narsa ...)", ["qo'shmaydi", "qoshmaydi"]),
        ],
        "quiz": [
            ("Forma modelida `forbid` va `admin=1` qo'shilgan so'rov?", ["422 extra_forbidden", "200", "admin e'tiborsiz", "403"], "Rad etiladi."),
            ("Nega formalarda `forbid` xavfsiz?", ["Brauzer forma tanasiga o'zidan maydon qo'shmaydi", "Formalar shifrlangan", "FastAPI tekshirmaydi", "Majburiy"], "Faqat forma maydonlari."),
            ("Header modelida `forbid` bilan farqi?", ["Header'larni mijoz o'zi qo'shadi, formaga esa yo'q", "Farqi yo'q", "Header'da ishlamaydi", "Formada ishlamaydi"], "18.2-dars."),
            ("`forbid` nimadan himoya qiladi?", ["Yashirin maydonlar orqali huquqni oshirishdan", "DDoS dan", "SQL injection dan", "XSS dan"], "Mass assignment."),
            ("Funksiya 422 holatida chaqiriladimi?", ["Yo'q", "Ha", "Faqat async", "Faqat bir marta"], "Tekshiruv oldin."),
        ],
    },
]

HOMEWORK = [
    "1) `Buyurtma` forma modeli: `ism`, `telefon` (andoza `+998...`), `manzil`, `yetkazish` (checkbox), `mahsulotlar: list[str]`. `extra=\"forbid\"` bilan.",
    "2) Formaga `narx=0` maydonini qo'shib yuboring va natijani izohlang — nega bu xavfsizlik uchun muhim?",
]

EXTRA = [
    ("Forma modeli qanday e'lon qilinadi?", ["`Annotated[Model, Form()]`", "`Form[Model]`", "`Model = Form`", "`@form`"], "Form() belgisi."),
    ("Formalarda forbid?", ["Tavsiya etiladi", "Xavfli", "Ishlamaydi", "Taqiqlangan"], "Yashirin maydonlardan himoya."),
    ("Forma modelida Field ishlaydimi?", ["Ha", "Yo'q", "Faqat str", "Faqat int"], "Pydantic."),
    ("Forma modeli usiz (`Form()` siz) qayerdan o'qiladi?", ["JSON body", "Forma", "Query", "Header"], "Model standart holatda."),
    ("Ortiqcha forma maydoni (forbid'siz)?", ["E'tiborsiz qoldiriladi", "422", "Saqlanadi", "500"], "ignore."),
]
