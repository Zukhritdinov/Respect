"""18-mavzu: Header modellari (FastAPI hujjati: Header Parameter Models, FastAPI 0.115+).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Header Parameter Models).
Tekshirilgan nozik joy: header modelida extra="forbid" har bir mijoz o'zi qo'shadigan host, accept, user-agent kabi
sarlavhalarni ham rad etadi. Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 18,
    "group": "1-qism: Asoslar",
    "title": "Header modellari",
    "emoji": "🧾",
    "description": "Bir nechta sarlavhani Pydantic modeliga yig'ish, nomlarning avtomatik o'girilishi, takroriy sarlavhalar, convert_underscores va extra=\"forbid\" nega bu yerda deyarli ishlamaydi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 18.1
    {
        "id": "18.1",
        "title": "Sarlavhalarni modelga yig'ish",
        "body": [
            ("p", "Header modeli — cookie va query modellarining aynan o'zi, faqat manba boshqa. 16-mavzudagi barcha qoidalar model maydonlariga ham taalluqli: "
                  "`_` → `-` o'girilishi, katta-kichik harf farqsizligi, ro'yxat turi bilan takroriy sarlavhalar."),
            ("code", {
                "code": '''import json
from typing import Annotated

from fastapi import FastAPI, Header
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()


class Umumiy(BaseModel):
    user_agent: str | None = None
    x_til: str = "uz"
    x_teg: list[str] = []
    x_api_kalit: str = Field(min_length=5)


@app.get("/malumot")
def malumot(h: Annotated[Umumiy, Header()]):
    return h


mijoz = TestClient(app)
print(mijoz.get("/malumot", headers=[("X-Api-Kalit", "k-12345"), ("X-Teg", "a"), ("X-Teg", "b")]).json())
print(mijoz.get("/malumot", headers={"X-Api-Kalit": "k1"}).json()["detail"][0]["loc"])
parametrlar = mijoz.get("/openapi.json").json()["paths"]["/malumot"]["get"]["parameters"]
print(json.dumps([(p["name"], p["in"]) for p in parametrlar]))''',
                "out": '''{'user_agent': 'testclient', 'x_til': 'uz', 'x_teg': ['a', 'b'], 'x_api_kalit': 'k-12345'}
['header', 'x-api-kalit']
[["user-agent", "header"], ["x-til", "header"], ["x-teg", "header"], ["x-api-kalit", "header"]]''',
                "lines": [(12, "`user_agent` maydoni `User-Agent` sarlavhasidan o'qiladi — nom o'girilishi model ichida ham ishlaydi."),
                          (14, "Ro'yxat maydoni takroriy sarlavhaning barcha qiymatlarini oladi; model ichida alohida `Header()` kerak emas."),
                          (15, "Maydon qoidalari: kalit kamida 5 belgi."),
                          (20, "Tur — model, belgi — `Header()`."),
                          (26, "OpenAPI'da model maydonlari alohida sarlavha parametrlari bo'lib, chiziqchali nomlar bilan ko'rinadi.")],
            }),
            ("p", "Bu misolda HTTP so'rovlarini yuborib, natijani o'zimiz chop etdik. Javob lug'at bo'lib (Python ko'rinishida) chiqdi. `/docs` uchun esa model to'rtta alohida sarlavha parametriga aylandi."),
            ("p", "`convert_underscores=False` ham modelga qo'llanadi: `Annotated[Model, Header(convert_underscores=False)]` — shunda barcha maydonlar nomdagi pastki chiziq bilan qidiriladi "
                  "(16.2-darsdagi ogohlantirish bu yerda ham amal qiladi)."),
            ("summary", [
                "Header modeli: `h: Annotated[Model, Header()]`.",
                "Maydon nomlari sarlavhalarga `_` → `-` qoidasi bilan bog'lanadi.",
                "Ro'yxat maydoni — takroriy sarlavha; `Field` qoidalari ishlaydi.",
            ]),
        ],
        "exercises": [
            ("Header modelidagi `x_request_id` maydoni qaysi sarlavhaga mos keladi? (kichik harflar)", ["x-request-id"]),
            ("Header modeli uchun `Annotated` ichidagi belgi?", ["Header()", "Header"]),
        ],
        "quiz": [
            ("Header modelida `user_agent` maydoni?", ["User-Agent sarlavhasidan o'qiladi", "user_agent sarlavhasidan", "Query'dan", "Body'dan"], "Nom o'girilishi."),
            ("Takroriy sarlavha uchun model maydoni?", ["`x_teg: list[str] = []`", "`x_teg: str`", "`x_teg: set`", "Mumkin emas"], "Ro'yxat."),
            ("OpenAPI'da header modeli qanday ko'rinadi?", ["Har bir maydon alohida header parametri", "Bitta JSON", "Body", "Ko'rinmaydi"], "Mijoz uchun o'zgarish yo'q."),
            ("`Header(convert_underscores=False)` modelga qo'llansa?", ["Barcha maydonlar pastki chiziqli nom bilan qidiriladi", "Faqat birinchisi", "Xato beradi", "Ta'siri yo'q"], "Butun model uchun."),
            ("`x_api_kalit: str = Field(min_length=5)` va `k1`?", ["422, loc: [\"header\", \"x-api-kalit\"]", "200", "401", "403"], "Qisqa qiymat."),
        ],
    },
    # ------------------------------------------------------------------ 18.2
    {
        "id": "18.2",
        "title": "extra=\"forbid\" sarlavhalarda va mavzu xulosasi",
        "body": [
            ("p", "FastAPI hujjatida header modellari uchun ham `extra=\"forbid\"` ko'rsatilgan. Lekin uni amalda sinab ko'rsak, kutilmagan natija chiqadi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Header
from pydantic import BaseModel

app = FastAPI()


class Qattiq(BaseModel):
    model_config = {"extra": "forbid"}
    x_til: str | None = None


@app.get("/salom")
def salom(h: Annotated[Qattiq, Header()]):
    return h''',
                "http": [("GET", "/salom", {"headers": {"X-Til": "en"}})],
                "out": '''→ GET /salom
  X-Til: en
← 422
{"detail": [{"type": "extra_forbidden", "loc": ["header", "host"], "msg": "Extra inputs are not permitted", "input": "testserver"}, {"type": "extra_forbidden", "loc": ["header", "accept"], "msg": "Extra inputs are not permitted", "input": "*/*"}, {"type": "extra_forbidden", "loc": ["header", "accept-encoding"], "msg": "Extra inputs are not permitted", "input": "gzip, deflate"}, {"type": "extra_forbidden", "loc": ["header", "connection"], "msg": "Extra inputs are not permitted", "input": "keep-alive"}, {"type": "extra_forbidden", "loc": ["header", "user-agent"], "msg": "Extra inputs are not permitted", "input": "testclient"}]}''',
                "lines": [(10, "Modelda faqat `x_til` bor, qolgan barcha sarlavhalar taqiqlangan."),
                          (15, "Biz faqat `X-Til` yubordik, lekin funksiya chaqirilmadi — so'rov 422 bilan qaytdi.")],
            }),
            ("p", "Nima bo'ldi? Har bir HTTP mijoz so'rovga o'zi bir nechta sarlavha qo'shadi: `Host` (qaysi serverga), `Accept` (qanday javob kutadi), `Accept-Encoding` (siqish), "
                  "`Connection`, `User-Agent`. Brauzer bundan ham ko'proq qo'shadi (`Accept-Language`, `Cookie`, `Referer`...). Ularning hammasi \"ortiqcha\" deb topildi."),
            ("warn", "Header modelida `extra=\"forbid\"` ni faqat **barcha** kutiladigan sarlavhalarni (shu jumladan `host`, `accept`, `user-agent` va proksi qo'shadiganlarini) modelga yozsangiz ishlatish mumkin. "
                     "Amalda bu juda mo'rt: yangi brauzer, proksi yoki CDN yangi sarlavha qo'shsa — API buziladi. Header modellarini standart (`ignore`) rejimda qoldirish tavsiya etiladi."),
            ("h", "Mavzu xulosasi (15–18-mavzular)"),
            ("table", [
                ["Manba", "Yakka parametr", "Model", "`forbid` amalda"],
                ["Query", "`Query()`", "`Annotated[M, Query()]`", "Foydali (nomdagi xatolarni ushlaydi)"],
                ["Cookie", "`Cookie()`", "`Annotated[M, Cookie()]`", "Xavfli (analitika cookie'lari)"],
                ["Header", "`Header()`", "`Annotated[M, Header()]`", "Deyarli ishlatib bo'lmaydi"],
            ]),
            ("summary", [
                "Header modelida `forbid` mijoz o'zi qo'shadigan standart sarlavhalarni ham rad etadi.",
                "Header modellarini standart rejimda qoldiring; kerakli sarlavhalarni maydon sifatida yozing.",
                "Keyingi mavzuda so'rovdan javobga o'tamiz: `response_model` bilan javob shaklini boshqarish.",
            ]),
        ],
        "exercises": [
            ("HTTP mijoz qaysi serverga murojaat qilayotganini bildiruvchi, har doim yuboriladigan sarlavha nomi?", ["Host", "host"]),
            ("Header modellari uchun tavsiya etilgan `extra` rejimi? (standart)", ["ignore"]),
        ],
        "quiz": [
            ("Header modelida `forbid` bilan faqat `X-Til` yuborilsa?", ["422 — host, accept va boshqalar ortiqcha deb topiladi", "200", "401", "Faqat ogohlantirish"], "Mijoz sarlavhalari."),
            ("Nega header modelida `forbid` mo'rt?", ["Yangi brauzer/proksi yangi sarlavha qo'shsa API buziladi", "Sekin ishlaydi", "Hujjat buziladi", "FastAPI ruxsat bermaydi"], "Nazoratsiz sarlavhalar."),
            ("Query modelida `forbid`?", ["Foydali — nomdagi xatolarni ushlaydi", "Ishlamaydi", "Xavfli", "Mumkin emas"], "9.2-dars."),
            ("Qaysi sarlavhani TestClient o'zi qo'shadi?", ["host", "x-til", "authorization", "cookie"], "Har bir mijoz qo'shadi."),
            ("Header modeli `forbid` siz noma'lum sarlavhalarni?", ["E'tiborsiz qoldiradi", "Rad etadi", "Modelga qo'shadi", "Logga yozadi"], "ignore rejimi."),
        ],
    },
]

HOMEWORK = [
    "1) `Kuzatuv` header modeli: `x_request_id` (ixtiyoriy), `x_mijoz_versiya` (andoza `^\\d+\\.\\d+\\.\\d+$`), `accept_language` (standart `uz`). Uni ikki endpoint'da ishlating.",
    "2) Modelga `extra=\"forbid\"` qo'shib, brauzerda (`/docs` orqali) so'rov yuboring va qaysi sarlavhalar \"ortiqcha\" bo'lib chiqqanini yozing.",
]

EXTRA = [
    ("Header modeli qanday e'lon qilinadi?", ["`Annotated[Model, Header()]`", "`Header[Model]`", "`@headers`", "`Model = Header`"], "Header() belgisi."),
    ("Header modelida `forbid` amalda?", ["Deyarli ishlatib bo'lmaydi", "Juda foydali", "Majburiy", "Faqat POST da"], "Standart sarlavhalar."),
    ("Model maydoni `x_til` qaysi sarlavha?", ["x-til", "x_til", "Til", "X_TIL"], "_ → -."),
    ("Mijoz o'zi qo'shadigan sarlavha?", ["accept", "x-api-kalit", "x-til", "x-teg"], "Standart."),
    ("Query modelida forbid?", ["Foydali", "Xavfli", "Ishlamaydi", "Taqiqlangan"], "Nom xatolarini ushlaydi."),
]
