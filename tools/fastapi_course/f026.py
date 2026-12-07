"""26-mavzu: Xatolarni boshqarish (FastAPI hujjati: Handling Errors).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Handling Errors). Oldingi darslardagi ochiq qolgan
"topilmadi" holatlari (4.4, 5.3) shu yerda HTTPException bilan to'g'ri hal qilinadi. Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 26,
    "group": "4-qism: Xatolar va sozlamalar",
    "title": "Xatolarni boshqarish",
    "emoji": "🚨",
    "description": "HTTPException bilan 404, 403, 409 kabi xatolarni qaytarish, detail va headers, o'z xato klasslaringiz uchun exception_handler va 422 javob formatini o'zgartirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 26.1
    {
        "id": "26.1",
        "title": "HTTPException: to'g'ri xato kodi",
        "body": [
            ("p", "4.4-darsda kitob topilmaganda `{\"nom\": \"topilmadi\"}` qaytargan edik — va status **200 OK** edi. Bu yolg'on: \"muvaffaqiyat\" deb, aslida hech narsa topilmadi. "
                  "Frontend 200 ni ko'rib, \"topilmadi\" degan kitobni ekranga chiqarib qo'yadi. To'g'ri javob — **404**. Buning uchun `HTTPException` **ko'tariladi** (`raise`):"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException, status

app = FastAPI()

KITOBLAR = {1: "O'tkan kunlar", 2: "Sarob"}


@app.get("/kitoblar/{kid}")
def kitob(kid: int):
    if kid not in KITOBLAR:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Kitob topilmadi")
    return {"id": kid, "nom": KITOBLAR[kid]}''',
                "http": [("GET", "/kitoblar/2"), ("GET", "/kitoblar/9")],
                "out": '''→ GET /kitoblar/2
← 200
{"id": 2, "nom": "Sarob"}

→ GET /kitoblar/9
← 404
{"detail": "Kitob topilmadi"}''',
                "lines": [(10, "Avval \"yomon\" holatni tekshiramiz — bu \"erta chiqish\" (guard clause) uslubi: asosiy kod pastda chalkashmasdan qoladi."),
                          (11, "`raise` — `return` emas! Istisno funksiyani shu zahoti to'xtatadi, FastAPI uni ushlab, ko'rsatilgan status kodi va `{\"detail\": ...}` javobiga aylantiradi."),
                          (12, "Bu qatorga faqat kitob topilganda yetib kelinadi.")],
            }),
            ("p", "Nega `return` emas, `raise`? Chunki xato chuqur ichki funksiyada chiqishi mumkin (masalan, bazadan o'qiydigan yordamchi funksiyada). `raise` qilingan istisno barcha chaqiruvlar "
                  "zanjiri bo'ylab yuqoriga ko'tariladi va FastAPI'gacha yetib boradi — har bir qavatda \"xato bo'ldimi?\" deb tekshirish shart emas."),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException

app = FastAPI()

KITOBLAR = {1: "O'tkan kunlar"}


def kitobni_ol(kid: int) -> str:
    if kid not in KITOBLAR:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    return KITOBLAR[kid]


@app.post("/kitoblar/{kid}/sharh")
def sharh(kid: int, matn: str):
    nom = kitobni_ol(kid)
    return {"kitob": nom, "sharh": matn}''',
                "http": [("POST", "/kitoblar/1/sharh?matn=ajoyib"), ("POST", "/kitoblar/7/sharh?matn=ajoyib")],
                "out": '''→ POST /kitoblar/1/sharh?matn=ajoyib
← 200
{"kitob": "O'tkan kunlar", "sharh": "ajoyib"}

→ POST /kitoblar/7/sharh?matn=ajoyib
← 404
{"detail": "Kitob topilmadi"}''',
                "lines": [(8, "Yordamchi funksiya — endpoint emas, oddiy Python funksiyasi."),
                          (10, "Xato shu yerda ko'tariladi va `sharh` funksiyasini ham to'xtatadi."),
                          (16, "Endpoint'da hech qanday tekshiruv yo'q — kod toza qoladi.")],
            }),
            ("summary", [
                "Xato holatida `raise HTTPException(status_code=..., detail=...)`.",
                "Javob: tegishli status kodi va `{\"detail\": ...}`.",
                "`raise` ichki funksiyalardan ham ishlaydi — endpoint toza qoladi.",
                "\"Topilmadi\" uchun 200 qaytarish — xato amaliyot.",
            ]),
        ],
        "exercises": [
            ("Xato javobini qaytarish uchun FastAPI istisno klassi nomi?", ["HTTPException"]),
            ("HTTPException qanday qo'llanadi: `return` yoki `raise`?", ["raise"]),
            ("Natija nima? (status kod)\n`from fastapi import FastAPI, HTTPException`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(): raise HTTPException(status_code=403, detail=\"Yo'q\")`\n`print(TestClient(app).get(\"/x\").status_code)`", ["403"],
             'from fastapi import FastAPI, HTTPException\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(): raise HTTPException(status_code=403, detail="Yo\'q")\nprint(TestClient(app).get("/x").status_code)'),
        ],
        "quiz": [
            ("Topilmagan resurs uchun `{\"xato\": \"yo'q\"}` va 200 qaytarish to'g'rimi?", ["Yo'q, 404 qaytarish kerak", "Ha", "Faqat GET da", "Farqi yo'q"], "Status kod — natija haqida signal."),
            ("`HTTPException(404, detail=\"X\")` javob tanasi?", ["{\"detail\": \"X\"}", "\"X\"", "{\"error\": \"X\"}", "Bo'sh"], "detail kaliti."),
            ("Nega `raise`, `return` emas?", ["Ichki funksiyalardan ham yuqoriga ko'tariladi", "Tezroq", "Majburiy sintaksis", "Farqi yo'q"], "Istisno zanjiri."),
            ("`raise` dan keyingi qatorlar bajariladimi?", ["Yo'q", "Ha", "Faqat return", "Faqat async"], "Funksiya to'xtaydi."),
            ("Guard clause nima?", ["Yomon holatni boshida tekshirib chiqib ketish", "Xavfsizlik devori", "Dekorator", "Middleware"], "Erta chiqish."),
        ],
    },
    # ------------------------------------------------------------------ 26.2
    {
        "id": "26.2",
        "title": "detail va headers: boyroq xato javoblari",
        "body": [
            ("p", "`detail` faqat matn bo'lishi shart emas — JSON'ga aylanadigan istalgan narsa: lug'at, ro'yxat. Frontend uchun mashina o'qiy oladigan **xato kodi** qo'shish foydali. "
                  "`headers` bilan esa javobga sarlavha ham qo'shiladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException, status

app = FastAPI()

LOGINLAR = {"aziz", "malika"}


@app.post("/royxat")
def royxat(login: str):
    if login in LOGINLAR:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"kod": "LOGIN_BAND", "xabar": f"'{login}' logini band", "taklif": f"{login}_2026"},
        )
    LOGINLAR.add(login)
    return {"login": login}


@app.get("/maxfiy")
def maxfiy(token: str | None = None):
    if token != "s3cr3t":
        raise HTTPException(status_code=401, detail="Kirish talab qilinadi", headers={"WWW-Authenticate": "Bearer"})
    return {"sir": 42}''',
                "http": [("POST", "/royxat?login=aziz"), ("POST", "/royxat?login=bobur"), ("GET", "/maxfiy", {"show_headers": ["www-authenticate"]})],
                "out": '''→ POST /royxat?login=aziz
← 409
{"detail": {"kod": "LOGIN_BAND", "xabar": "'aziz' logini band", "taklif": "aziz_2026"}}

→ POST /royxat?login=bobur
← 200
{"login": "bobur"}

→ GET /maxfiy
← 401
  www-authenticate: Bearer
{"detail": "Kirish talab qilinadi"}''',
                "lines": [(12, "409 Conflict — \"so'rov joriy holat bilan to'qnashdi\" (21.2-dars)."),
                          (13, "`detail` — lug'at: `kod` frontend dasturi uchun (tarjima, shartlar), `xabar` odam uchun, `taklif` — qo'shimcha yordam."),
                          (22, "401 javobida `WWW-Authenticate` sarlavhasi HTTP standarti bo'yicha talab qilinadi: u qaysi usulda kirish kerakligini aytadi (36-mavzuda ko'ramiz).")],
            }),
            ("tip", "Xato kodlarini (`LOGIN_BAND`, `KITOB_TOPILMADI`) bir joyda konstanta yoki Enum sifatida saqlang va frontend bilan kelishib oling. Matnli xabar o'zgarishi mumkin, kod esa barqaror bo'lishi kerak."),
            ("warn", "`detail` ga ichki ma'lumotni (SQL so'rov, fayl yo'li, stack trace, parol) yozmang — u to'g'ridan-to'g'ri mijozga ketadi va hujumchiga tizim haqida ma'lumot beradi."),
            ("summary", [
                "`detail` — matn, lug'at yoki ro'yxat; mashina uchun `kod` qo'shish foydali.",
                "`headers={...}` — xato javobiga sarlavha (masalan, 401 uchun `WWW-Authenticate`).",
                "`detail` da ichki tafsilotlar bo'lmasin.",
            ]),
        ],
        "exercises": [
            ("\"Login band\" holati uchun status kodi?", ["409"]),
            ("HTTPException'ga sarlavha qo'shadigan argument nomi?", ["headers"]),
        ],
        "quiz": [
            ("`detail` lug'at bo'lishi mumkinmi?", ["Ha, JSON'ga aylanadigan istalgan narsa", "Yo'q, faqat matn", "Faqat ro'yxat", "Faqat son"], "jsonable."),
            ("401 javobida standart bo'yicha qaysi sarlavha bo'lishi kerak?", ["WWW-Authenticate", "Authorization", "Set-Cookie", "Location"], "Kirish usuli."),
            ("Mashina uchun barqaror xato kodi nega kerak?", ["Matn o'zgarsa ham frontend mantig'i buzilmasin", "Chiroyli", "Majburiy", "Tezlik"], "Barqarorlik."),
            ("`detail` ga SQL xato matnini yozish?", ["Yo'q — ichki ma'lumot sizadi", "Ha, debugging uchun", "Faqat 500 da", "Faqat admin uchun"], "Xavfsizlik."),
            ("`raise HTTPException(409, ...)` dan keyin `LOGINLAR.add(login)` bajariladimi?", ["Yo'q", "Ha", "Ba'zan", "Faqat async"], "Funksiya to'xtadi."),
        ],
    },
    # ------------------------------------------------------------------ 26.3
    {
        "id": "26.3",
        "title": "exception_handler va 422 formatini o'zgartirish, mavzu xulosasi",
        "body": [
            ("p", "Katta ilovada xatolar biznes mantiqda paydo bo'ladi: \"mahsulot tugagan\", \"balans yetarli emas\". Har birida `HTTPException` yozish o'rniga, o'z istisno klassingizni yaratib, "
                  "uni **bir marta** HTTP javobiga aylantirish qoidasini yozish mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


class TugaganXato(Exception):
    def __init__(self, mahsulot: str):
        self.mahsulot = mahsulot


@app.exception_handler(TugaganXato)
async def tugagan_handler(request: Request, exc: TugaganXato):
    return JSONResponse(status_code=409, content={"kod": "TUGAGAN", "xabar": f"{exc.mahsulot} omborda qolmagan"})


OMBOR = {"olma": 5, "anor": 0}


@app.post("/savat/{nom}")
def savatga(nom: str):
    if OMBOR.get(nom, 0) == 0:
        raise TugaganXato(nom)
    return {"qoshildi": nom}''',
                "http": [("POST", "/savat/olma"), ("POST", "/savat/anor")],
                "out": '''→ POST /savat/olma
← 200
{"qoshildi": "olma"}

→ POST /savat/anor
← 409
{"kod": "TUGAGAN", "xabar": "anor omborda qolmagan"}''',
                "lines": [(7, "O'z istisno klassimiz — oddiy Python `Exception` dan meros. U HTTP haqida hech narsa bilmaydi: biznes qatlamda bemalol ishlatiladi."),
                          (12, "`@app.exception_handler(Klass)` — \"shu turdagi istisno ko'tarilsa, bu funksiya javob yasasin\"."),
                          (14, "`JSONResponse` — javobni to'liq o'zimiz yasaymiz: status kodi va tana. Bu yerda `detail` kaliti yo'q — format bizning qo'limizda."),
                          (23, "Endpoint faqat biznes istisnosini ko'taradi; HTTP'ga aylantirish — handler'ning ishi.")],
            }),
            ("h", "422 formatini o'zgartirish"),
            ("p", "FastAPI'ning standart 422 javobi batafsil, lekin ba'zan frontend boshqa format kutadi. Tekshiruv xatosi — `RequestValidationError` istisnosi, unga ham handler yozish mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def tekshiruv_handler(request: Request, exc: RequestValidationError):
    maydonlar = [".".join(str(q) for q in xato["loc"][1:]) for xato in exc.errors()]
    return JSONResponse(status_code=422, content={"xato": "Ma'lumot noto'g'ri", "maydonlar": maydonlar})


@app.get("/kitoblar/{kid}")
def kitob(kid: int, sahifa: int = 1):
    return {"kid": kid, "sahifa": sahifa}''',
                "http": [("GET", "/kitoblar/abc?sahifa=x")],
                "out": '''→ GET /kitoblar/abc?sahifa=x
← 422
{"xato": "Ma'lumot noto'g'ri", "maydonlar": ["kid", "sahifa"]}''',
                "lines": [(10, "`exc.errors()` — standart xatolar ro'yxati (`type`, `loc`, `msg`...). `loc[1:]` — manbani (`path`, `query`) tashlab, maydon yo'lini nuqta bilan birlashtiramiz."),
                          (11, "Yangi, soddalashtirilgan format. U butun ilovadagi barcha endpoint'larga ta'sir qiladi.")],
            }),
            ("warn", "422 formatini o'zgartirishdan oldin o'ylab ko'ring: standart format FastAPI hujjatida va `/docs` da tasvirlangan, ko'plab vositalar uni tushunadi. "
                     "O'zgartirsangiz, frontend bilan kelishib oling va yangi formatni hujjatlang."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Vazifa", "Yechim"],
                ["Endpoint'dan xato qaytarish", "`raise HTTPException(status_code=404, detail=...)`"],
                ["Mashina uchun xato kodi", "`detail={\"kod\": \"...\", \"xabar\": \"...\"}`"],
                ["Xato javobiga sarlavha", "`HTTPException(..., headers={...})`"],
                ["Biznes istisnolari", "O'z klassi + `@app.exception_handler(Klass)`"],
                ["422 formatini o'zgartirish", "`@app.exception_handler(RequestValidationError)`"],
            ]),
            ("summary", [
                "O'z istisnolaringizni bir marta HTTP javobiga aylantiring — biznes kodi HTTP'dan mustaqil qoladi.",
                "`RequestValidationError` handler'i 422 formatini butun ilova uchun o'zgartiradi.",
                "Kutilmagan xatolar baribir 500 bo'ladi — ularni loglarda kuzating (51-mavzu).",
            ]),
        ],
        "exercises": [
            ("O'z istisnongiz uchun javob yasaydigan dekorator? (`@app....(Klass)`)", ["exception_handler"]),
            ("Tekshiruv (422) xatosi qaysi istisno klassi?", ["RequestValidationError"]),
        ],
        "quiz": [
            ("O'z istisno klassini HTTP javobiga aylantirish?", ["`@app.exception_handler(Klass)`", "`try/except` har endpoint'da", "Mumkin emas", "Middleware majburiy"], "Bir marta yoziladi."),
            ("Handler qanday javob qaytaradi?", ["`JSONResponse(status_code=..., content=...)`", "Lug'at", "`HTTPException`", "Matn"], "Javobni o'zimiz yasaymiz."),
            ("`RequestValidationError` handler'i nimaga ta'sir qiladi?", ["Butun ilovadagi barcha 422 javoblarga", "Faqat bitta endpoint'ga", "Faqat 500 ga", "Hech narsaga"], "Global."),
            ("Biznes istisnosi nega HTTP bilmasligi kerak?", ["Biznes kodi veb qatlamdan mustaqil va qayta ishlatiladigan bo'lsin", "Tezlik", "Majburiy", "Farqi yo'q"], "Qatlamlar."),
            ("Handler yozilmagan kutilmagan xato?", ["500", "422", "404", "200"], "Server xatosi."),
        ],
    },
]

HOMEWORK = [
    "1) 4.4-darsdagi kitoblar katalogini qayta yozing: topilmasa 404, `detail` da `kod: \"KITOB_TOPILMADI\"` va so'ralgan id bo'lsin.",
    "2) `BalansYetarliEmas(kerak, bor)` istisnosi va uning handler'i: 402 yoki 409 status bilan, javobda yetishmayotgan summa bo'lsin.",
    "3) 24.3-darsdagi avatar tekshiruvida lug'at o'rniga to'g'ri status kodli `HTTPException` qaytaring (katta fayl — 413, noto'g'ri tur — 415).",
]

EXTRA = [
    ("404 qaytarish usuli?", ["`raise HTTPException(status_code=404)`", "`return 404`", "`status_code=404` dekoratorda", "`abort(404)`"], "raise."),
    ("HTTPException javob tanasi?", ["{\"detail\": ...}", "{\"error\": ...}", "{\"message\": ...}", "Bo'sh"], "detail."),
    ("O'z istisnosi uchun javob?", ["`@app.exception_handler`", "`@app.error`", "`@app.catch`", "`@app.on_error`"], "Handler."),
    ("422 formatini o'zgartirish?", ["RequestValidationError handler'i", "HTTPException", "response_model", "status_code"], "Global handler."),
    ("`detail` da ichki ma'lumot?", ["Yozmaslik kerak", "Yozish kerak", "Faqat 500 da", "Faqat dev'da majburiy"], "Xavfsizlik."),
]
