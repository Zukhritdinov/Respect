"""35-mavzu: yield bilan bog'liqliklar (FastAPI hujjati: Dependencies with yield).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Dependencies with yield, "Early exit and scope"), Python contextlib.
Barcha misollar TestClient bilan; bajarilish tartibi print orqali ko'rsatiladi.
"""

STYLE = 2

TOPIC = {
    "id": 35,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "yield bilan bog'liqliklar",
    "emoji": "♻️",
    "description": "Resursni ochib, ishdan keyin albatta yopish: yield'dan oldingi va keyingi kod, try/finally, endpoint xatolarini ushlash va qayta ko'tarish, scope=\"function\" va \"request\" farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 35.1
    {
        "id": "35.1",
        "title": "yield: ochish, berish, yopish",
        "body": [
            ("p", "Ba'zi resurslar ishlatib bo'lingach **yopilishi** shart: ma'lumotlar bazasi sessiyasi, fayl, tarmoq ulanishi. Yopilmasa, ular to'planib, oxiri server ulanishlar tugab qoladi. "
                  "Bog'liqlikda `return` o'rniga `yield` yozsangiz, FastAPI uni uch bosqichda bajaradi: `yield` gacha — ochish, `yield` qiymati — endpoint'ga beriladi, `yield` dan keyin — tozalash:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI


class Sessiya:
    def __init__(self):
        self.ochiq = True

    def yop(self):
        self.ochiq = False


def sessiya_olish():
    s = Sessiya()
    print("1) sessiya ochildi")
    try:
        yield s
    finally:
        s.yop()
        print("3) sessiya yopildi")


app = FastAPI()


@app.get("/kurslar")
def kurslar(s: Annotated[Sessiya, Depends(sessiya_olish)]):
    print("2) endpoint ishlayapti, sessiya ochiqmi:", s.ochiq)
    return ["Python", "FastAPI"]''',
                "http": [("GET", "/kurslar")],
                "out": '''1) sessiya ochildi
2) endpoint ishlayapti, sessiya ochiqmi: True
3) sessiya yopildi
→ GET /kurslar
← 200
["Python", "FastAPI"]''',
                "lines": [(15, "`yield` gacha bo'lgan kod — endpoint'dan **oldin**: resursni ochish."),
                          (18, "`yield s` — sessiya endpoint parametriga beriladi. Funksiya shu yerda \"pauza\" qiladi va endpoint ishini kutadi."),
                          (19, "`finally` — endpoint'da xato bo'lsa ham albatta bajariladi. Tozalash kodini doim shunga qo'ying."),
                          (20, "`yield` dan keyingi kod — endpoint tugagandan keyin: resursni yopish.")],
            }),
            ("p", "Tartibni chop etilgan qatorlar ko'rsatadi: ochildi → endpoint → yopildi (`print` lar so'rov natijasidan oldin chiqqan, chunki dastur ularni so'rov paytida yozdi). "
                  "Bu Python'ning `with` operatori g'oyasi bilan bir xil: `with open(...)` faylni o'zi yopgandek, `yield` li bog'liqlik ham resursni o'zi yopadi."),
            ("tip", "42-mavzuda ma'lumotlar bazasi sessiyasi aynan shunday olinadi: `def get_session(): with Session(engine) as session: yield session`. Bu yerda tozalashni `with` o'zi bajaradi."),
            ("summary", [
                "`yield` li bog'liqlik: oldidagi kod — ochish, `yield` qiymati — endpoint'ga, keyingi kod — yopish.",
                "Tozalash kodini `try/finally` ichiga yozing — xato bo'lsa ham bajariladi.",
                "Har bog'liqlikda faqat bitta `yield` bo'lishi kerak.",
            ]),
        ],
        "exercises": [
            ("Bog'liqlikda resursni berib, keyin tozalash uchun `return` o'rniga qaysi kalit so'z ishlatiladi?", ["yield"]),
            ("Endpoint'da xato bo'lsa ham tozalash kodi bajarilishi uchun qaysi blok ishlatiladi? (`try/...`)", ["finally"]),
        ],
        "quiz": [
            ("`yield` dan oldingi kod qachon bajariladi?", ["Endpoint'dan oldin", "Endpoint'dan keyin", "Ilova yuklanganda", "Hech qachon"], "Ochish."),
            ("`yield` qiymati qayerga boradi?", ["Endpoint parametriga", "Javobga", "Log'ga", "Bazaga"], "Injection."),
            ("`yield` dan keyingi kod qachon?", ["Endpoint tugagandan keyin", "Oldin", "Har soniyada", "Faqat xatoda"], "Tozalash."),
            ("Nega `finally` kerak?", ["Xato bo'lsa ham tozalash bajarilishi uchun", "Tezlik uchun", "FastAPI talab qiladi", "Qiymat qaytarish uchun"], "Kafolat."),
            ("Bog'liqlikda nechta `yield` bo'lishi mumkin?", ["Bitta", "Ikkita", "Istalgancha", "Nol"], "Bitta pauza."),
        ],
    },
    # ------------------------------------------------------------------ 35.2
    {
        "id": "35.2",
        "title": "Endpoint xatolari: except va qayta ko'tarish",
        "body": [
            ("p", "Endpoint'da istisno ko'tarilsa, u `yield` qatoriga \"qaytib keladi\" — bog'liqlik uni `try/except` bilan ko'ra oladi. Masalan, xato bo'lsa bazadagi o'zgarishlarni bekor qilish (rollback) uchun:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


class XatoTopildi(Exception):
    pass


def tranzaksiya():
    print("tranzaksiya boshlandi")
    try:
        yield "tx"
        print("commit: o'zgarishlar saqlandi")
    except XatoTopildi:
        print("rollback: o'zgarishlar bekor qilindi")
        raise HTTPException(status_code=409, detail="Amal bajarilmadi")
    finally:
        print("ulanish yopildi")


@app.post("/tolov/{summa}")
def tolov(summa: int, tx: Annotated[str, Depends(tranzaksiya)]):
    if summa > 1000:
        raise XatoTopildi()
    if summa <= 0:
        raise HTTPException(status_code=400, detail="Summa musbat bo'lsin")
    return {"tolandi": summa}''',
                "http": [("POST", "/tolov/500"), ("POST", "/tolov/5000"), ("POST", "/tolov/0")],
                "out": '''tranzaksiya boshlandi
commit: o'zgarishlar saqlandi
ulanish yopildi
tranzaksiya boshlandi
rollback: o'zgarishlar bekor qilindi
ulanish yopildi
tranzaksiya boshlandi
ulanish yopildi
→ POST /tolov/500
← 200
{"tolandi": 500}

→ POST /tolov/5000
← 409
{"detail": "Amal bajarilmadi"}

→ POST /tolov/0
← 400
{"detail": "Summa musbat bo'lsin"}''',
                "lines": [(16, "Endpoint xatosiz tugasa, `yield` dan keyingi qator bajariladi — o'zgarishlarni saqlash vaqti."),
                          (17, "Endpoint `XatoTopildi` ko'tarsa, istisno shu yerda ushlanadi — bekor qilish vaqti."),
                          (19, "Ushlangan xatoni mijozga tushunarli `HTTPException` ga aylantiramiz — ham tozalaymiz, ham to'g'ri status beramiz."),
                          (20, "`finally` — uch holatda ham ishladi: muvaffaqiyat, `XatoTopildi`, `HTTPException`."),
                          (29, "Endpoint'ning o'z `HTTPException` i `except XatoTopildi` ga tushmaydi (boshqa tur), lekin `finally` baribir ishlaydi.")],
            }),
            ("h3", "Xatoni \"yutib yubormang\""),
            ("p", "Eng xavfli xato — `except` da istisnoni ushlab, qayta ko'tarmaslik. Shunda FastAPI xato bo'lganini bilmay qoladi va javob bera olmaydi. "
                  "FastAPI buni sezadi va dasturchiga tushunarli xato bilan to'xtaydi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def yomon_bogliqlik():
    try:
        yield
    except Exception:
        print("xato ushlandi va... unutildi")


@app.get("/x")
def x(_: Annotated[None, Depends(yomon_bogliqlik)]):
    raise ValueError("kutilmagan xato")


TestClient(app).get("/x")''',
                "error": "FastAPIError: Response not awaited",
                "lines": [(12, "`except Exception` hamma xatoni ushlaydi va keyin hech narsa qilmaydi — `raise` yo'q."),
                          (21, "Natija — so'rov javobsiz qoldi va FastAPI \"javob kutilmadi\" xatosini beradi. Xabarning o'zida sababi ham yozilgan: `except` da `raise` yo'q.")],
            }),
            ("warn", "`except` blokida har doim `raise` qiling: yoki o'sha xatoni (`raise`), yoki `HTTPException` ni. Faqat log yozish kerak bo'lsa — log yozib, keyin `raise`."),
            ("summary", [
                "Endpoint xatosi `yield` qatorida ko'tariladi — bog'liqlik `except` bilan ushlay oladi.",
                "`except` da xatoni qayta ko'taring yoki `HTTPException` ga aylantiring.",
                "Xatoni yutib yuborish — so'rov javobsiz qoladi (`FastAPIError`).",
            ]),
        ],
        "exercises": [
            ("`except` blokida ushlangan xatoni o'zgartirmasdan qayta ko'taradigan bitta kalit so'z?", ["raise"]),
            ("Endpoint muvaffaqiyatli tugasa, `try: yield ... except ... finally` dagi qaysi bloklar bajariladi? (`yield` dan keyingi qator va ...)", ["finally"]),
        ],
        "quiz": [
            ("Endpoint xatosi bog'liqlikda qayerda ko'rinadi?", ["`yield` qatorida", "Funksiya boshida", "Ko'rinmaydi", "finally'da emas"], "Pauza joyida."),
            ("`except` da `raise` qilinmasa?", ["FastAPI xato beradi: javob kutilmadi", "Hammasi yaxshi", "200", "Xato e'tiborsiz"], "Yutib yuborish."),
            ("Endpoint'dagi `HTTPException(400)` `except XatoTopildi` ga tushadimi?", ["Yo'q, boshqa tur; lekin finally ishlaydi", "Ha", "500 bo'ladi", "Bog'liqlik chaqirilmaydi"], "Turi boshqa."),
            ("Rollback qaysi blokka yoziladi?", ["except", "finally", "yield'dan oldin", "Endpoint'ga"], "Xatoda."),
            ("Commit qayerga yoziladi?", ["`yield` dan keyin, `try` ichida", "finally'ga", "except'ga", "yield'dan oldin"], "Faqat muvaffaqiyatda."),
            ("`except` da faqat log yozish kerak bo'lsa?", ["Log yozib, keyin `raise`", "Faqat log", "return", "pass"], "Xatoni qaytaring."),
        ],
    },
    # ------------------------------------------------------------------ 35.3
    {
        "id": "35.3",
        "title": "Tozalash qachon: scope=\"request\" va \"function\", mavzu xulosasi",
        "body": [
            ("p", "`yield` dan keyingi kod aynan qachon ishlaydi — javob yuborilishidan **oldinmi** yoki **keyinmi**? Standart holatda — **keyin**: resurs javob mijozga ketguncha ochiq turadi "
                  "(bu, masalan, oqimli javoblar uchun kerak). `Depends(..., scope=\"function\")` esa tozalashni endpoint funksiyasi tugashi bilanoq, javobdan oldin bajaradi. "
                  "Farqni ko'rish uchun middleware (40-mavzu) qo'shamiz — u javob yuborilishi chegarasini belgilaydi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Request

app = FastAPI()


@app.middleware("http")
async def chegara(request: Request, call_next):
    javob = await call_next(request)
    print("--- javob tayyor, mijozga ketyapti ---")
    return javob


def sorov_doirasi():
    print("request: ochildi")
    yield
    print("request: yopildi")


def funksiya_doirasi():
    print("function: ochildi")
    yield
    print("function: yopildi")


@app.get("/x")
def x(
    a: Annotated[None, Depends(sorov_doirasi)],
    b: Annotated[None, Depends(funksiya_doirasi, scope="function")],
):
    print("endpoint")
    return "ok"''',
                "http": [("GET", "/x")],
                "out": '''request: ochildi
function: ochildi
endpoint
function: yopildi
--- javob tayyor, mijozga ketyapti ---
request: yopildi
→ GET /x
← 200
"ok"''',
                "lines": [(10, "Middleware: `call_next` qaytganda javob tayyor bo'ladi va mijozga yuboriladi."),
                          (29, "Standart (`scope=\"request\"`): tozalash javob yuborilgandan **keyin** — chegaradan pastda."),
                          (30, "`scope=\"function\"`: tozalash endpoint tugashi bilan — javob hali yuborilmasdan."),
                          (32, "Endpoint ikkala doiraning o'rtasida ishlaydi.")],
            }),
            ("p", "Qachon `scope=\"function\"` kerak? Masalan, bog'liqlik bazada qulf (lock) ushlab tursa va uni javob sekin tarmoqda mijozga borguncha ushlab turish shart bo'lmasa. "
                  "Ko'p hollarda standart holat to'g'ri ishlaydi. `scope` parametri FastAPI'ga nisbatan yaqinda qo'shilgan — eski versiyalarda u yo'q."),
            ("warn", "Standart holatda tozalash javobdan **keyin** ishlagani uchun, `yield` dan keyingi koddan `HTTPException` ko'tarish foydasiz — javob allaqachon ketgan. "
                     "Mijozga xato qaytarish kerak bo'lsa, buni `yield` dan oldin yoki `except` blokida qiling."),
            ("h", "Mavzu xulosasi (30–35-mavzular)"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Takrorlanuvchi parametrlar", "`def f(...)` + `Annotated[T, Depends(f)]`"],
                ["Obyekt bilan", "klass yoki `__call__` li obyekt"],
                ["Zanjir", "bog'liqlik ichida `Depends`"],
                ["Faqat tekshiruv", "`dependencies=[Depends(f)]` (dekorator, router, ilova)"],
                ["Resursni ochib-yopish", "`yield` + `try/finally`"],
                ["Endpoint xatosiga javob", "`except ...: raise`"],
                ["Tozalashni javobdan oldin", "`Depends(f, scope=\"function\")`"],
            ]),
            ("summary", [
                "Standart: tozalash javob yuborilgandan keyin (`scope=\"request\"`).",
                "`scope=\"function\"` — tozalash endpoint tugashi bilan, javobdan oldin.",
                "`yield` dan keyin `HTTPException` ko'tarmang — javob ketib bo'lgan.",
                "Keyingi mavzu: xavfsizlik — tokenni qabul qilish (`OAuth2PasswordBearer`).",
            ]),
        ],
        "exercises": [
            ("Tozalashni javobdan oldin bajarish uchun `Depends` ga beriladigan argument? (`scope=...`)", ["\"function\"", "function", "'function'", "scope=\"function\"", "scope='function'"]),
            ("Standart holatda `yield` dan keyingi kod javob yuborilishidan oldin ishlaydimi yoki keyinmi?", ["keyin", "Keyin"]),
        ],
        "quiz": [
            ("Standart `scope` qiymati?", ["request", "function", "app", "session"], "Javobdan keyin tozalash."),
            ("`scope=\"function\"` da tozalash qachon?", ["Endpoint tugashi bilan, javobdan oldin", "Javobdan keyin", "Ilova to'xtaganda", "Hech qachon"], "Funksiya atrofida."),
            ("`yield` dan keyin `HTTPException` (standart scope)?", ["Foydasiz — javob ketgan", "Mijoz 4xx oladi", "Javob o'zgaradi", "Majburiy"], "Kech."),
            ("Nega standart holatda resurs javobgacha ochiq?", ["Oqimli javoblar resursdan foydalanishi mumkin", "Tezlik uchun", "Xato", "Xavfsizlik"], "StreamingResponse."),
            ("Middleware'dagi `call_next` qaytgani nimani anglatadi?", ["Javob tayyor", "So'rov boshlandi", "Xato", "Ilova to'xtadi"], "40-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) `fayl_jurnal` bog'liqligini yozing: `yield` dan oldin faylni `open(..., \"a\")` bilan oching, endpoint unga qator yozsin, keyin `finally` da yoping. Endpoint'da xato bo'lganda ham fayl yopilishini tekshiring.",
    "2) 35.2-darsdagi `tranzaksiya` ga yana bitta istisno turi (`YetarliMablagYoq`) qo'shing va uni 402 ga aylantiring.",
]

EXTRA = [
    ("Resursni ochib-yopish uchun?", ["yield li bog'liqlik", "return", "middleware", "global"], "Tozalash."),
    ("Tozalash kafolati?", ["try/finally", "if", "while", "return"], "Xatoda ham."),
    ("`except` da raise qilinmasa?", ["Javob kutilmadi xatosi", "200", "Hech narsa", "404"], "Yutib yuborish."),
    ("Standart scope?", ["request", "function", "global", "app"], "Javobdan keyin."),
    ("`yield` qiymati?", ["Endpoint parametriga", "Javobga", "Header'ga", "Log'ga"], "Injection."),
]
