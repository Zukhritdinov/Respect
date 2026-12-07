"""17-mavzu: Cookie modellari (FastAPI hujjati: Cookie Parameter Models, FastAPI 0.115+).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Cookie Parameter Models).
Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 17,
    "group": "1-qism: Asoslar",
    "title": "Cookie modellari",
    "emoji": "🥠",
    "description": "Bir nechta cookie'ni bitta Pydantic modeliga yig'ish, Literal va Field bilan tekshirish, extra=\"forbid\" ning cookie'lardagi foydasi va xavfi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 17.1
    {
        "id": "17.1",
        "title": "Cookie'larni modelga yig'ish",
        "body": [
            ("p", "9-mavzuda query parametrlarini modelga yig'gan edik. Cookie'lar uchun ham xuddi shu usul ishlaydi (FastAPI 0.115+): bir nechta cookie bitta modelda tasvirlanadi, "
                  "parametr esa `Cookie()` bilan belgilanadi. Bu ayniqsa bir xil cookie'lar to'plami ko'p endpoint'larda kerak bo'lganda qulay."),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import Cookie, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Sozlamalar(BaseModel):
    sessiya: str
    til: Literal["uz", "ru", "en"] = "uz"
    tema: str | None = None


@app.get("/sahifa")
def sahifa(c: Annotated[Sozlamalar, Cookie()]):
    return c''',
                "http": [("GET", "/sahifa", {"headers": {"Cookie": "sessiya=abc; til=ru"}}), ("GET", "/sahifa", {"headers": {"Cookie": "til=de"}})],
                "out": '''→ GET /sahifa
  Cookie: sessiya=abc; til=ru
← 200
{"sessiya": "abc", "til": "ru", "tema": null}

→ GET /sahifa
  Cookie: til=de
← 422
{"detail": [{"type": "missing", "loc": ["cookie", "sessiya"], "msg": "Field required", "input": {"til": "de"}}, {"type": "literal_error", "loc": ["cookie", "til"], "msg": "Input should be 'uz', 'ru' or 'en'", "input": "de", "ctx": {"expected": "'uz', 'ru' or 'en'"}}]}''',
                "lines": [(10, "Model maydonlari — cookie nomlari. Qoidalar avvalgidek: standart qiymatsiz — majburiy, `Literal` — ruxsat etilgan qiymatlar."),
                          (16, "Tur — model, belgi — `Cookie()`. Usiz model body deb tushunilardi."),
                          (17, "Funksiya ichida `c.sessiya`, `c.til` kabi murojaat qilinadi.")],
            }),
            ("p", "Xato javobida `missing` xatosining `input` iga qarang: u yerda **kelgan barcha cookie'lar** lug'at ko'rinishida — `{\"til\": \"de\"}`. "
                  "Model darajasidagi xatolarda Pydantic butun kirish ma'lumotini ko'rsatadi."),
            ("summary", [
                "Cookie modeli: `c: Annotated[Model, Cookie()]`.",
                "Maydon nomlari — cookie nomlari; `Field`, `Literal` qoidalari ishlaydi.",
                "Xatolarda `loc: [\"cookie\", nom]`.",
            ]),
        ],
        "exercises": [
            ("Pydantic modeli cookie'lardan o'qilishi uchun `Annotated` ichida qaysi belgi yoziladi?", ["Cookie()", "Cookie"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import Cookie, FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class C(BaseModel):`\n`    a: int = 1`\n`    b: int = 1`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(c: Annotated[C, Cookie()]): return c.a + c.b`\n`print(TestClient(app).get(\"/x\", headers={\"Cookie\": \"b=9\"}).json())`", ["10"],
             'from typing import Annotated\nfrom fastapi import Cookie, FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass C(BaseModel):\n    a: int = 1\n    b: int = 1\napp = FastAPI()\n@app.get("/x")\ndef f(c: Annotated[C, Cookie()]): return c.a + c.b\nprint(TestClient(app).get("/x", headers={"Cookie": "b=9"}).json())'),
        ],
        "quiz": [
            ("`def f(c: Sozlamalar)` (`Cookie()` siz) — `c` qayerdan o'qiladi?", ["Body", "Cookie", "Query", "Header"], "Model standart holatda body."),
            ("Cookie modelida `til: Literal[\"uz\", \"ru\"]` va cookie `til=de`?", ["422 literal_error", "til=\"uz\"", "200", "til=None"], "Ruxsat etilmagan qiymat."),
            ("Cookie modelining asosiy foydasi?", ["Bir xil cookie'lar to'plami ko'p endpoint'da qayta ishlatiladi", "Tezlik", "Xavfsizlik avtomatik oshadi", "Swagger'da ishlaydi"], "Takror kodsiz."),
            ("Majburiy cookie yo'q bo'lsa, `missing` xatosining `input` ida nima bo'ladi?", ["Kelgan barcha cookie'lar lug'ati", "null", "Faqat nom", "Bo'sh matn"], "Model darajasidagi ma'lumot."),
            ("Cookie modellari qaysi versiyadan bor?", ["FastAPI 0.115", "0.50", "1.0", "Har doim bo'lgan"], "Query modellari bilan birga kelgan."),
        ],
    },
    # ------------------------------------------------------------------ 17.2
    {
        "id": "17.2",
        "title": "extra=\"forbid\" va boshqa cookie'lar, mavzu xulosasi",
        "body": [
            ("p", "9.2-darsdagi `extra=\"forbid\"` cookie modellarida ham ishlaydi: modelda yo'q cookie kelsa — 422. Lekin cookie'lar bilan bu yerda bitta muhim farq bor:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Cookie, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Sessiya(BaseModel):
    model_config = {"extra": "forbid"}
    sessiya: str


@app.get("/kabinet")
def kabinet(c: Annotated[Sessiya, Cookie()]):
    return {"sessiya": c.sessiya}''',
                "http": [("GET", "/kabinet", {"headers": {"Cookie": "sessiya=abc"}}), ("GET", "/kabinet", {"headers": {"Cookie": "sessiya=abc; _ga=GA1.1.123"}})],
                "out": '''→ GET /kabinet
  Cookie: sessiya=abc
← 200
{"sessiya": "abc"}

→ GET /kabinet
  Cookie: sessiya=abc; _ga=GA1.1.123
← 422
{"detail": [{"type": "extra_forbidden", "loc": ["cookie", "_ga"], "msg": "Extra inputs are not permitted", "input": "GA1.1.123"}]}''',
                "lines": [(10, "Modelda faqat `sessiya` bor va boshqa cookie'lar taqiqlangan."),
                          (15, "Funksiya ikkinchi so'rovda umuman chaqirilmaydi.")],
            }),
            ("warn", "Brauzer saytga **o'sha domen uchun saqlangan barcha cookie'larni** yuboradi — faqat sizning API'ingizniki emas. Google Analytics (`_ga`), reklama, chat vidjetlari va boshqa "
                     "skriptlar o'z cookie'larini qo'yadi. `extra=\"forbid\"` bilan bunday foydalanuvchilar to'satdan 422 oladi. Cookie modellarida `forbid` ni faqat API alohida domenda ishlasa "
                     "va boshqa cookie'lar bo'lmasligiga ishonchingiz komil bo'lsa ishlating."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Cookie modeli", "`c: Annotated[Model, Cookie()]`"],
                ["Majburiy cookie", "`sessiya: str` (standart qiymatsiz)"],
                ["Ruxsat etilgan qiymatlar", "`til: Literal[\"uz\", \"ru\"] = \"uz\"`"],
                ["Ortiqcha cookie'larni taqiqlash", "`model_config = {\"extra\": \"forbid\"}` — ehtiyotkorlik bilan"],
            ]),
            ("summary", [
                "Cookie modellari query modellari bilan bir xil ishlaydi.",
                "`forbid` cookie'larda xavfli: brauzer domenning boshqa cookie'larini ham yuboradi.",
                "Cookie qiymatlariga baribir ishonib bo'lmaydi (15.3-dars) — model faqat formatni tekshiradi.",
            ]),
        ],
        "exercises": [
            ("Modelda yo'q cookie'ni taqiqlaganda xato turi?", ["extra_forbidden"]),
            ("Google Analytics qo'yadigan cookie nomi qaysi belgi bilan boshlanadi? (`_ga` dagi birinchi belgi)", ["_"]),
        ],
        "quiz": [
            ("Brauzer saytga qaysi cookie'larni yuboradi?", ["O'sha domen uchun saqlangan barchasini", "Faqat API kutganlarini", "Faqat HttpOnly'larni", "Hech birini"], "Analitika cookie'lari ham."),
            ("Cookie modelida `forbid` ning xavfi?", ["Analitika/reklama cookie'lari bor foydalanuvchilar 422 oladi", "Sekinlik", "Xavfi yo'q", "Hujjat buziladi"], "_ga kabi cookie'lar."),
            ("Cookie modeli qiymatlarning to'g'riligini kafolatlaydimi (masalan sessiya haqiqiyligini)?", ["Yo'q, faqat formatni tekshiradi", "Ha", "Faqat forbid bilan", "Faqat HTTPS da"], "Haqiqiylik — server tekshiruvi."),
            ("`extra=\"forbid\"` qachon xavfsizroq?", ["API alohida domenda, boshqa cookie'lar yo'q bo'lganda", "Doim", "Hech qachon", "Faqat GET da"], "Nazorat qilinadigan muhit."),
            ("Funksiya 422 holatida chaqiriladimi?", ["Yo'q", "Ha", "Yarim", "Faqat bir marta"], "Tekshiruv oldinroq."),
        ],
    },
]

HOMEWORK = [
    "1) `Afzalliklar` cookie modeli: `til` (`Literal`), `valyuta` (`Literal[\"UZS\", \"USD\"]`), `sahifa_hajmi` (`int`, 10–100). Uni ikki endpoint'da ishlating.",
    "2) Modelga `extra=\"forbid\"` qo'shing va `_ga=...` cookie'si bilan so'rov yuborib, natijani izohlang.",
]

EXTRA = [
    ("Cookie modeli qanday e'lon qilinadi?", ["`Annotated[Model, Cookie()]`", "`Cookie[Model]`", "`Model = Cookie`", "`@cookie_model`"], "Cookie() belgisi."),
    ("Cookie modelida maydon nomi nimaga mos keladi?", ["Cookie nomiga", "Header nomiga", "Query nomiga", "Path'ga"], "Nom bo'yicha."),
    ("Cookie modelida forbid xavfli, chunki?", ["Brauzer boshqa cookie'larni ham yuboradi", "Cookie'lar shifrlangan", "FastAPI qo'llab-quvvatlamaydi", "Sekin"], "_ga va boshqalar."),
    ("Cookie xatosidagi `loc` birinchi elementi?", ["cookie", "body", "header", "query"], "Manba."),
    ("Cookie modeli query modelidan farq qiladimi?", ["Faqat manba bilan", "Butunlay boshqacha", "Field ishlamaydi", "Literal ishlamaydi"], "Bir xil usul."),
]
