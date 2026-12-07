"""96-mavzu: GraphQL (FastAPI hujjati: GraphQL).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — GraphQL), Strawberry hujjati.
Strawberry misoli alohida muhitda (FastAPI 0.162, strawberry-graphql 0.341.3) ishga tushirilgan: paket loyiha muhitiga o'rnatilmagan (run=False).
"""

STYLE = 2

TOPIC = {
    "id": 96,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "GraphQL",
    "emoji": "🍽️",
    "description": "GraphQL va REST farqi, g'oyani o'zimiz yozgan kichik bajaruvchi bilan tushunish, Strawberry'ni FastAPI'ga ulash va GraphQL'ning narxi (N+1, 200 xato, chegaralash).",
}

LESSONS = [
    {
        "id": "96.1",
        "title": "Mijoz maydonlarni o'zi tanlaydi",
        "body": [
            ("life", "REST — tayyor kombo: kerak bo'lmasa ham salat keladi. GraphQL — \"menga faqat kartoshka va kola\" deb aniq so'rash."),
            ("p", "REST'da javob shaklini **server** belgilaydi. Mobil ilovaga faqat kitob nomi kerak bo'lsa ham, 20 ta maydon keladi. GraphQL'da bitta manzil (`/graphql`) bo'ladi va mijoz so'rovda kerakli **maydonlarni** yozadi. G'oyaning o'zagini FastAPI'da yigirma qatorda yozish mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
MUALLIFLAR = {1: {"ism": "Abdulla Qahhor", "tugilgan": 1907}}
KITOBLAR = [{"nom": "Sarob", "narx": 70000, "muallif_id": 1}, {"nom": "O'g'ri", "narx": 20000, "muallif_id": 1}]
bazaga_murojaat = {"soni": 0}


class Sorov(BaseModel):
    maydonlar: dict[str, dict | None]


def muallif_top(kitob: dict) -> dict:
    bazaga_murojaat["soni"] += 1
    return MUALLIFLAR[kitob["muallif_id"]]


HISOBLANADIGAN = {"muallif": muallif_top}


def tanla(obyekt: dict, maydonlar: dict) -> dict:
    natija = {}
    for nom, ichki in maydonlar.items():
        if nom in HISOBLANADIGAN:
            natija[nom] = tanla(HISOBLANADIGAN[nom](obyekt), ichki or {})
        elif nom in obyekt:
            natija[nom] = obyekt[nom]
        else:
            raise HTTPException(status_code=422, detail=f"'{nom}' maydoni yo'q")
    return natija


@app.post("/mini-graphql")
def mini(s: Sorov):
    bazaga_murojaat["soni"] = 0
    javob = [tanla(k, s.maydonlar) for k in KITOBLAR]
    return {"data": javob, "muallif_sorovlari": bazaga_murojaat["soni"]}''',
                "http": [("POST", "/mini-graphql", {"json": {"maydonlar": {"nom": None}}}),
                         ("POST", "/mini-graphql", {"json": {"maydonlar": {"nom": None, "muallif": {"ism": None}}}}),
                         ("POST", "/mini-graphql", {"json": {"maydonlar": {"parol": None}}})],
                "out": '''→ POST /mini-graphql
  body: {"maydonlar": {"nom": null}}
← 200
{"data": [{"nom": "Sarob"}, {"nom": "O'g'ri"}], "muallif_sorovlari": 0}

→ POST /mini-graphql
  body: {"maydonlar": {"nom": null, "muallif": {"ism": null}}}
← 200
{"data": [{"nom": "Sarob", "muallif": {"ism": "Abdulla Qahhor"}}, {"nom": "O'g'ri", "muallif": {"ism": "Abdulla Qahhor"}}], "muallif_sorovlari": 2}

→ POST /mini-graphql
  body: {"maydonlar": {"parol": null}}
← 422
{"detail": "'parol' maydoni yo'q"}''',
                "lines": [(11, "So'rov — maydonlar daraxti. Haqiqiy GraphQL'da buning uchun alohida til bor: `{ kitoblar { nom muallif { ism } } }`."),
                          (26, "Bog'langan obyekt faqat **so'ralganda** hisoblanadi."),
                          (37, "Faqat nom so'ralganda muallif bazasiga murojaat yo'q — GraphQL foydasi."),
                          (15, "Muallif so'ralganda esa **har kitob uchun alohida** murojaat — mashhur **N+1 muammosi**: 100 kitob — 100 so'rov.")],
            }),
            ("h3", "Haqiqiy GraphQL: Strawberry"),
            ("p", "FastAPI hujjati tavsiya qiladigan kutubxona — **Strawberry** (`pip install strawberry-graphql`): u ham tur izohlariga tayanadi, shuning uchun uslubi FastAPI'ga o'xshash:"),
            ("code", {
                "run": False,
                "code": '''import strawberry
from fastapi import FastAPI
from fastapi.testclient import TestClient
from strawberry.fastapi import GraphQLRouter


@strawberry.type
class Kitob:
    nom: str
    narx: int


BAZA = [Kitob(nom="Sarob", narx=70000), Kitob(nom="Ufq", narx=55000)]


@strawberry.type
class Query:
    @strawberry.field
    def kitoblar(self, eng_kop_narx: int | None = None) -> list[Kitob]:
        return [k for k in BAZA if eng_kop_narx is None or k.narx <= eng_kop_narx]


app = FastAPI()
app.include_router(GraphQLRouter(strawberry.Schema(query=Query)), prefix="/graphql")

mijoz = TestClient(app)
for sorov in ["{ kitoblar { nom } }", "{ kitoblar(engKopNarx: 60000) { nom narx } }", "{ kitoblar { muallif } }"]:
    r = mijoz.post("/graphql", json={"query": sorov})
    j = r.json()
    print(r.status_code, j["data"], [e["message"] for e in j.get("errors", [])])''',
                "out": '''200 {'kitoblar': [{'nom': 'Sarob'}, {'nom': 'Ufq'}]} []
200 {'kitoblar': [{'nom': 'Ufq', 'narx': 55000}]} []
200 None ["Cannot query field 'muallif' on type 'Kitob'."]''',
                "lines": [(7, "`@strawberry.type` — GraphQL turi, dataclass kabi."),
                          (17, "`Query` — so'rovlar boshlanadigan joy; har `@strawberry.field` — bitta kirish nuqtasi."),
                          (18, "Python'dagi `eng_kop_narx` GraphQL'da `engKopNarx` bo'ldi — nomlar avtomatik o'giriladi."),
                          (24, "`GraphQLRouter` — oddiy router (43-mavzu), yonida REST endpoint'lar ham ishlayveradi."),
                          (30, "Diqqat: xato so'rovda ham HTTP status **200**! Xato `errors` ichida. Monitoring va mijozlar buni hisobga olishi kerak.")],
            }),
            ("tip", "Strawberry misoli alohida muhitda ishga tushirilgan (strawberry-graphql 0.341.3), loyiha muhitida paket yo'q — har yig'ishda qayta tekshirilmaydi. Birinchi misol esa tekshiriladi."),
            ("table", [
                ["", "REST", "GraphQL"],
                ["Javob shakli", "Server belgilaydi", "Mijoz tanlaydi"],
                ["Manzillar", "Ko'p", "Bitta (`/graphql`)"],
                ["Xato", "Status kod (404, 422...)", "200 va `errors`"],
                ["Keshlash (HTTP)", "Oson (`GET`)", "Murakkab (`POST`)"],
                ["Bazaga yuklama", "Bashoratli", "N+1 xavfi, chuqur so'rovlar — chegara kerak"],
                ["Qachon", "Ko'p loyihalar", "Ko'p xil mijoz, har biriga turli maydonlar"],
            ]),
            ("warn", "GraphQL'da mijoz juda chuqur so'rov yozib, serverni band qilishi mumkin. Chuqurlik va murakkablik chegarasini qo'ying. Avval o'ylab ko'ring: oddiy REST va bir nechta javob modeli (20) yetmaydimi?"),
            ("summary", [
                "GraphQL — bitta manzil, maydonlarni mijoz tanlaydi.",
                "Strawberry: `@strawberry.type`, `GraphQLRouter` → `include_router`.",
                "Narxi: N+1, 200 statusli xatolar, murakkab kesh, so'rov chegaralari.",
                "Keyingi mavzu: o'z `Request` va `APIRoute` klassingiz.",
            ]),
        ],
        "exercises": [
            ("FastAPI hujjati tavsiya qiladigan GraphQL kutubxonasi?", ["Strawberry", "strawberry"]),
            ("100 kitob uchun muallifni 100 ta alohida so'rov bilan olish muammosi nomi?", ["N+1"]),
            ("Strawberry'da xato so'rovning HTTP statusi (misoldagi)?", ["200"]),
        ],
        "quiz": [
            ("GraphQL'da javob maydonlarini kim tanlaydi?", ["Mijoz", "Server", "Baza", "Brauzer"], "So'rovda yozadi."),
            ("GraphQL xatolari qayerda?", ["200 javob ichidagi errors", "404", "Header'da", "Log'da faqat"], "Status 200."),
            ("N+1 muammosi?", ["Har element uchun alohida baza so'rovi", "Xotira", "Port", "JSON xatosi"], "100 → 100."),
            ("`eng_kop_narx` GraphQL'da?", ["engKopNarx", "eng_kop_narx", "EngKopNarx", "ENG_KOP_NARX"], "camelCase."),
            ("REST bilan birga ishlaydimi?", ["Ha, oddiy router", "Yo'q", "Faqat alohida portda", "Faqat Docker'da"], "include_router."),
            ("GraphQL qachon foydali?", ["Ko'p xil mijozga turli maydonlar kerak bo'lsa", "Har doim", "Fayl yuklashda", "Statik saytda"], "Moslashuvchan."),
        ],
    },
]

HOMEWORK = [
    "1) Mini-graphql'ga chuqurlik chegarasi qo'shing: 3 darajadan chuqur so'rovga 422.",
    "2) N+1 ni yeching: barcha kerakli `muallif_id` larni yig'ib, bazaga **bitta** murojaat qiling va `muallif_sorovlari` 1 bo'lishini tekshiring.",
]

EXTRA = [
    ("GraphQL manzillari?", ["Bitta", "Har resursga bittadan", "Ikkita", "Yo'q"], "/graphql."),
    ("Tavsiya etilgan kutubxona?", ["Strawberry", "Flask", "Jinja2", "Celery"], "Tur izohlari."),
    ("Xato statusi?", ["200", "404", "500", "422"], "errors ichida."),
    ("Asosiy xavf?", ["N+1 va chuqur so'rovlar", "CORS", "Cookie", "Port"], "Chegara qo'ying."),
    ("FastAPI'ga ulash?", ["include_router(GraphQLRouter)", "mount faqat", "middleware", "Depends"], "Router."),
]
