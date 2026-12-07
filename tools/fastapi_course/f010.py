"""10-mavzu: Body — bir nechta parametr (FastAPI hujjati: Body - Multiple Parameters).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Body - Multiple Parameters).
Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 10,
    "group": "1-qism: Asoslar",
    "title": "Body: bir nechta parametr",
    "emoji": "📚",
    "description": "Ixtiyoriy body, bitta so'rovda bir nechta model, body ichidagi yakka qiymat (Body()), embed=True va JSON shakli qanday o'zgarishi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 10.1
    {
        "id": "10.1",
        "title": "Ixtiyoriy body",
        "body": [
            ("p", "6-mavzuda body doim majburiy edi. Lekin ba'zan body ixtiyoriy bo'ladi: masalan, buyurtma holatini o'zgartirishda izoh qo'shish shart emas. "
                  "Model turidagi parametr ham oddiy parametrlar kabi `| None = None` bilan ixtiyoriy qilinadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Izoh(BaseModel):
    matn: str
    muallif: str


@app.put("/buyurtmalar/{buyurtma_id}/holat")
def holat(buyurtma_id: int, yangi: str, izoh: Izoh | None = None):
    natija = {"id": buyurtma_id, "holat": yangi}
    if izoh is not None:
        natija["izoh"] = f"{izoh.muallif}: {izoh.matn}"
    return natija''',
                "http": [("PUT", "/buyurtmalar/12/holat?yangi=yetkazildi"),
                         ("PUT", "/buyurtmalar/12/holat?yangi=bekor", {"json": {"matn": "Mijoz rad etdi", "muallif": "Kuryer"}})],
                "out": '''→ PUT /buyurtmalar/12/holat?yangi=yetkazildi
← 200
{"id": 12, "holat": "yetkazildi"}

→ PUT /buyurtmalar/12/holat?yangi=bekor
  body: {"matn": "Mijoz rad etdi", "muallif": "Kuryer"}
← 200
{"id": 12, "holat": "bekor", "izoh": "Kuryer: Mijoz rad etdi"}''',
                "lines": [(13, "Uch manba: `buyurtma_id` — path, `yangi` — query (majburiy), `izoh` — body, lekin ixtiyoriy (`| None = None`)."),
                          (15, "Body yuborilmagan bo'lsa `izoh` — `None`; shuning uchun undan foydalanishdan oldin tekshiramiz.")],
            }),
            ("p", "E'tibor bering: body ixtiyoriy bo'lsa ham, yuborilgan body **to'liq tekshiriladi**. `{\"matn\": \"...\"}` (muallifsiz) yuborilsa — 422, chunki model ichida `muallif` majburiy. "
                  "\"Ixtiyoriy\" degani \"butunlay yubormaslik mumkin\", \"yarmini yuborish mumkin\" emas."),
            ("summary", [
                "Ixtiyoriy body: `izoh: Model | None = None`.",
                "Body yuborilmasa — `None`; yuborilsa — model qoidalari bo'yicha to'liq tekshiriladi.",
            ]),
        ],
        "exercises": [
            ("Body'ni ixtiyoriy qilish uchun `izoh: Izoh` dan keyin nima qo'shiladi? (`| ...`)", ["| None = None", "|None=None"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    x: int`\n`app = FastAPI()`\n`@app.post(\"/m\")`\n`def f(m: M | None = None): return m is None`\n`print(TestClient(app).post(\"/m\").json())`", ["True"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass M(BaseModel):\n    x: int\napp = FastAPI()\n@app.post("/m")\ndef f(m: M | None = None): return m is None\nprint(TestClient(app).post("/m").json())'),
        ],
        "quiz": [
            ("`izoh: Izoh | None = None` va body yuborilmadi — `izoh`?", ["None", "422", "Bo'sh model", "{}"], "Ixtiyoriy body."),
            ("Ixtiyoriy body'ning yarmi yuborilsa (majburiy maydon yo'q)?", ["422", "200, qolganlari None", "Body e'tiborsiz qoldiriladi", "500"], "Yuborilgan body to'liq tekshiriladi."),
            ("Ixtiyoriy body bilan ishlashda nima qilish kerak?", ["`is not None` bilan tekshirib, keyin foydalanish", "Darhol `izoh.matn` ni o'qish", "try/except bilan o'rash", "Hech narsa"],
             "Aks holda AttributeError."),
            ("`yangi: str` (path'da yo'q, oddiy tur) qayerdan?", ["Query", "Body", "Path", "Header"], "Oddiy tur — query."),
            ("Ixtiyoriy body qachon foydali?", ["Qo'shimcha ma'lumot (izoh kabi) har doim ham kerak bo'lmaganda", "Body'ni tekshirmaslik uchun", "GET so'rovlarida", "Hech qachon"],
             "Masalan, holat o'zgarishiga izoh."),
        ],
    },
    # ------------------------------------------------------------------ 10.2
    {
        "id": "10.2",
        "title": "Bir nechta body parametri",
        "body": [
            ("p", "Bitta so'rovda ikki xil ma'lumot kerak bo'lsin: mahsulot va uni qo'shayotgan sotuvchi. Ikkalasi uchun alohida model yozib, ikkalasini ham parametr qilamiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


class Sotuvchi(BaseModel):
    ism: str
    dokon: str


@app.post("/mahsulotlar")
def qosh(mahsulot: Mahsulot, sotuvchi: Sotuvchi):
    return {"mahsulot": mahsulot.nom, "sotuvchi": f"{sotuvchi.ism} ({sotuvchi.dokon})"}''',
                "http": [("POST", "/mahsulotlar", {"json": {"mahsulot": {"nom": "Choynak", "narx": 85000}, "sotuvchi": {"ism": "Dilnoza", "dokon": "Chorsu"}}}),
                         ("POST", "/mahsulotlar", {"json": {"nom": "Choynak", "narx": 85000}})],
                "out": '''→ POST /mahsulotlar
  body: {"mahsulot": {"nom": "Choynak", "narx": 85000}, "sotuvchi": {"ism": "Dilnoza", "dokon": "Chorsu"}}
← 200
{"mahsulot": "Choynak", "sotuvchi": "Dilnoza (Chorsu)"}

→ POST /mahsulotlar
  body: {"nom": "Choynak", "narx": 85000}
← 422
{"detail": [{"type": "missing", "loc": ["body", "mahsulot"], "msg": "Field required", "input": null}, {"type": "missing", "loc": ["body", "sotuvchi"], "msg": "Field required", "input": null}]}''',
                "lines": [(18, "Ikkita body parametri. FastAPI ularni bitta JSON obyekti ichida, **parametr nomlari bilan** kutadi: `{\"mahsulot\": {...}, \"sotuvchi\": {...}}`."),
                          (19, "Har bir parametr o'z modeli sifatida keladi va alohida tekshiriladi.")],
            }),
            ("p", "Muhim nuqta: body parametri **bitta** bo'lganda JSON to'g'ridan-to'g'ri model maydonlaridan iborat edi (`{\"nom\": ..., \"narx\": ...}`). "
                  "**Ikkita** bo'lishi bilanoq shakl o'zgaradi: endi har bir model o'z parametr nomi ostida turadi. Ikkinchi so'rov eski shaklda yuborildi — va FastAPI "
                  "`mahsulot` ham, `sotuvchi` ham topilmaganini aytdi."),
            ("table", [
                ["Body parametrlari", "Kutiladigan JSON"],
                ["`mahsulot: Mahsulot`", "`{\"nom\": \"Choynak\", \"narx\": 85000}`"],
                ["`mahsulot: Mahsulot, sotuvchi: Sotuvchi`", "`{\"mahsulot\": {\"nom\": ...}, \"sotuvchi\": {\"ism\": ...}}`"],
            ]),
            ("warn", "Ishlab turgan API'da ikkinchi body parametrini qo'shish — **buzuvchi o'zgarish** (breaking change): eski frontend yuborayotgan JSON endi 422 oladi. "
                     "Buni oldindan rejalashtiring yoki 10.3-darsdagi `embed=True` bilan boshidanoq bir xil shaklni tanlang."),
            ("summary", [
                "Bir nechta model parametri — bitta JSON obyekti, har bir model o'z nomi ostida.",
                "Bitta body parametridan ikkitaga o'tish JSON shaklini o'zgartiradi.",
                "`/docs` dagi namunaviy JSON qaysi shakl kutilayotganini doim to'g'ri ko'rsatadi.",
            ]),
        ],
        "exercises": [
            ("Ikki body parametri (`a: A`, `b: B`) bo'lsa, JSON'ning yuqori darajadagi kalitlari nima bo'ladi? (vergul bilan)", ["a, b", "a,b"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class A(BaseModel):`\n`    x: int`\n`class B(BaseModel):`\n`    y: int`\n`app = FastAPI()`\n`@app.post(\"/s\")`\n`def f(a: A, b: B): return a.x + b.y`\n`print(TestClient(app).post(\"/s\", json={\"a\": {\"x\": 3}, \"b\": {\"y\": 4}}).json())`", ["7"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass A(BaseModel):\n    x: int\nclass B(BaseModel):\n    y: int\napp = FastAPI()\n@app.post("/s")\ndef f(a: A, b: B): return a.x + b.y\nprint(TestClient(app).post("/s", json={"a": {"x": 3}, "b": {"y": 4}}).json())'),
        ],
        "quiz": [
            ("`def f(m: Mahsulot, s: Sotuvchi)` — JSON shakli?", ["`{\"m\": {...}, \"s\": {...}}`", "`{...mahsulot maydonlari, ...sotuvchi maydonlari}`", "Ikki alohida so'rov", "`[{...}, {...}]`"],
             "Har bir model o'z nomi ostida."),
            ("Bitta body parametrli endpoint'ga ikkinchisini qo'shsak, eski frontend?", ["422 oladi — JSON shakli o'zgardi", "Ishlashda davom etadi", "500 oladi", "Avtomatik moslashadi"],
             "Buzuvchi o'zgarish."),
            ("Eski shaklda yuborilganda nechta xato qaytdi?", ["2 (mahsulot va sotuvchi topilmadi)", "1", "0", "3"], "Ikkala kalit ham yo'q."),
            ("Qaysi shakl kutilayotganini qayerdan ko'rish mumkin?", ["`/docs` dagi namunaviy JSON'dan", "Terminaldan", "Faqat koddan", "Brauzer konsolidan"], "Avtomatik hujjat."),
            ("`def f(m: Mahsulot)` (bitta body) — JSON shakli?", ["`{\"nom\": ..., \"narx\": ...}`", "`{\"m\": {...}}`", "`[...]`", "Matn"], "Bitta model — yalang'och shakl."),
        ],
    },
    # ------------------------------------------------------------------ 10.3
    {
        "id": "10.3",
        "title": "Body() va embed=True",
        "body": [
            ("p", "Ba'zan body'ga model emas, bitta oddiy qiymat ham qo'shish kerak, masalan `muhimlik: int`. Lekin oddiy tur avtomatik **query** bo'lib qoladi (5.3-dars qoidasi). "
                  "Uni body'da kutish uchun `Body()` belgisi ishlatiladi — xuddi `Query()` va `Path()` kabi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


@app.post("/buyurtmalar")
def buyurtma(mahsulot: Mahsulot, soni: Annotated[int, Body(ge=1)], muhim: Annotated[bool, Body()] = False):
    return {"jami": mahsulot.narx * soni, "muhim": muhim}''',
                "http": [("POST", "/buyurtmalar", {"json": {"mahsulot": {"nom": "Daftar", "narx": 5000}, "soni": 4}}),
                         ("POST", "/buyurtmalar", {"json": {"mahsulot": {"nom": "Daftar", "narx": 5000}, "soni": 0, "muhim": True}})],
                "out": '''→ POST /buyurtmalar
  body: {"mahsulot": {"nom": "Daftar", "narx": 5000}, "soni": 4}
← 200
{"jami": 20000.0, "muhim": false}

→ POST /buyurtmalar
  body: {"mahsulot": {"nom": "Daftar", "narx": 5000}, "soni": 0, "muhim": true}
← 422
{"detail": [{"type": "greater_than_equal", "loc": ["body", "soni"], "msg": "Input should be greater than or equal to 1", "input": 0, "ctx": {"ge": 1}}]}''',
                "lines": [(15, "`soni` — oddiy `int`, lekin `Body()` bilan belgilangan: u JSON ichida `mahsulot` yonida kutiladi. `Body()` ham `ge`, `le` kabi chegaralarni qabul qiladi. `muhim` — ixtiyoriy body qiymati (standart `False`), shuning uchun JSON'da uchta kalit bo'lishi mumkin."),
                          (16, "`mahsulot.narx * soni` — 5000.0 × 4 = 20000.0 (float, chunki narx float).")],
            }),
            ("p", "Xato javobidagi `input` ga qarang: `0` — qo'shtirnoqsiz. Path va query'da qiymat doim matn bo'lib kelardi (`\"0\"`), JSON'da esa son haqiqiy son bo'lib keladi."),
            ("h", "embed=True: yagona modelni ham nom ostiga qo'yish"),
            ("p", "10.2-darsda ko'rdik: bitta model — \"yalang'och\" JSON, ikkita — nomlar ostida. Agar bitta model bo'lsa ham `{\"mahsulot\": {...}}` shaklini xohlasangiz — `Body(embed=True)`:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


@app.put("/mahsulotlar/{mahsulot_id}")
def yangila(mahsulot_id: int, mahsulot: Annotated[Mahsulot, Body(embed=True)]):
    return {"id": mahsulot_id, "nom": mahsulot.nom}''',
                "http": [("PUT", "/mahsulotlar/3", {"json": {"mahsulot": {"nom": "Olma", "narx": 12000}}}),
                         ("PUT", "/mahsulotlar/3", {"json": {"nom": "Olma", "narx": 12000}})],
                "out": '''→ PUT /mahsulotlar/3
  body: {"mahsulot": {"nom": "Olma", "narx": 12000}}
← 200
{"id": 3, "nom": "Olma"}

→ PUT /mahsulotlar/3
  body: {"nom": "Olma", "narx": 12000}
← 422
{"detail": [{"type": "missing", "loc": ["body", "mahsulot"], "msg": "Field required", "input": null}]}''',
                "lines": [(15, "`embed=True` — \"bu modelni JSON ichida o'z nomi ostida kut\". Endi yalang'och shakl qabul qilinmaydi — ikkinchi so'rov shuni ko'rsatadi.")],
            }),
            ("tip", "`embed=True` ni qachon ishlatish kerak? Kelajakda body'ga yana nimadir qo'shilishi aniq bo'lsa. Shunda JSON shakli boshidanoq `{\"mahsulot\": {...}}` bo'ladi va yangi kalit qo'shish "
                    "eski frontend'ni buzmaydi (10.2-darsdagi ogohlantirish)."),
            ("summary", [
                "Oddiy turdagi qiymatni body'da kutish: `Annotated[int, Body()]`; chegaralar ham qo'yiladi.",
                "JSON'dagi son haqiqiy son — `input` qo'shtirnoqsiz.",
                "`Body(embed=True)` — yagona modelni ham o'z nomi ostida kutish.",
            ]),
        ],
        "exercises": [
            ("Oddiy `int` parametrni body'dan o'qish uchun `Annotated` ichida qaysi belgi yoziladi?", ["Body()", "Body"]),
            ("Yagona modelni JSON ichida o'z nomi ostida kutish uchun `Body` ning qaysi argumenti? (`...=True`)", ["embed", "embed=True"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import Body, FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.post(\"/k\")`\n`def f(k: Annotated[int, Body()], n: Annotated[int, Body()]): return k * n`\n`print(TestClient(app).post(\"/k\", json={\"k\": 6, \"n\": 7}).json())`", ["42"],
             'from typing import Annotated\nfrom fastapi import Body, FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.post("/k")\ndef f(k: Annotated[int, Body()], n: Annotated[int, Body()]): return k * n\nprint(TestClient(app).post("/k", json={"k": 6, "n": 7}).json())'),
        ],
        "quiz": [
            ("`soni: int` (`Body()` siz) qayerdan o'qiladi?", ["Query", "Body", "Path", "Header"], "Oddiy tur — query."),
            ("`soni: Annotated[int, Body()]` qayerdan?", ["Body (JSON ichida `soni` kaliti)", "Query", "Path", "Cookie"], "Body() belgisi."),
            ("`Body(embed=True)` bilan yagona model uchun JSON?", ["`{\"mahsulot\": {...}}`", "`{...maydonlar}`", "`[{...}]`", "Matn"], "Nom ostida."),
            ("JSON body'dagi son 422 javobidagi `input` da qanday?", ["Qo'shtirnoqsiz son", "Qo'shtirnoqli matn", "null", "Ko'rinmaydi"], "JSON haqiqiy turni saqlaydi."),
            ("`embed=True` ning foydasi?", ["Keyin body'ga yangi kalit qo'shish eski mijozlarni buzmaydi", "Tezlik", "Xavfsizlik", "Hujjatni yashirish"], "Barqaror JSON shakli."),
        ],
    },
    # ------------------------------------------------------------------ 10.4
    {
        "id": "10.4",
        "title": "Amaliyot: buyurtma API'si va mavzu xulosasi",
        "body": [
            ("p", "Hammasini bitta endpoint'da birlashtiramiz: path — qaysi do'kon, query — yetkazish turi, body — mahsulotlar ro'yxati, mijoz va izoh."),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import Body, FastAPI, Path, Query
from pydantic import BaseModel

app = FastAPI()


class Qator(BaseModel):
    nom: str
    narx: float
    soni: int = 1


class Mijoz(BaseModel):
    ism: str
    telefon: str


@app.post("/dokonlar/{dokon_id}/buyurtmalar")
def buyurtma(
    dokon_id: Annotated[int, Path(ge=1)],
    qatorlar: list[Qator],
    mijoz: Mijoz,
    yetkazish: Annotated[Literal["kuryer", "olib_ketish"], Query()] = "kuryer",
    izoh: Annotated[str | None, Body(max_length=100)] = None,
):
    jami = sum(q.narx * q.soni for q in qatorlar)
    if yetkazish == "kuryer":
        jami += 15000
    return {"dokon": dokon_id, "mijoz": mijoz.ism, "jami": jami, "izoh": izoh}''',
                "http": [("POST", "/dokonlar/2/buyurtmalar", {"json": {"qatorlar": [{"nom": "Non", "narx": 4000, "soni": 3}, {"nom": "Sut", "narx": 12000}],
                                                                       "mijoz": {"ism": "Malika", "telefon": "+998901234567"}, "izoh": "Eshik oldiga"}}),
                         ("POST", "/dokonlar/2/buyurtmalar?yetkazish=olib_ketish", {"json": {"qatorlar": [{"nom": "Non", "narx": 4000}], "mijoz": {"ism": "Aziz", "telefon": "+998"}}})],
                "out": '''→ POST /dokonlar/2/buyurtmalar
  body: {"qatorlar": [{"nom": "Non", "narx": 4000, "soni": 3}, {"nom": "Sut", "narx": 12000}], "mijoz": {"ism": "Malika", "telefon": "+998901234567"}, "izoh": "Eshik oldiga"}
← 200
{"dokon": 2, "mijoz": "Malika", "jami": 39000.0, "izoh": "Eshik oldiga"}

→ POST /dokonlar/2/buyurtmalar?yetkazish=olib_ketish
  body: {"qatorlar": [{"nom": "Non", "narx": 4000}], "mijoz": {"ism": "Aziz", "telefon": "+998"}}
← 200
{"dokon": 2, "mijoz": "Aziz", "jami": 4000.0, "izoh": null}''',
                "lines": [(23, "`list[Qator]` — modellar ro'yxati ham body bo'ladi (Python ro'yxati, ichida modellar). Ichma-ich modellarni 12-mavzuda chuqurroq ko'ramiz."),
                          (24, "Ikkinchi body parametri — shuning uchun JSON'da `qatorlar` va `mijoz` kalitlari."),
                          (25, "`Literal` + `Query()` — query'da faqat ikki qiymat ruxsat etiladi, standart `kuryer`."),
                          (26, "Ixtiyoriy body qiymati: `izoh` kaliti bo'lmasa — `None`, bo'lsa — 100 belgigacha."),
                          (28, "Generator ifoda bilan yig'indi: 4000×3 + 12000×1 = 24000, kuryer bilan +15000 = 39000.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi", "JSON shakli"],
                ["Bitta model", "`m: Model`", "`{...maydonlar}`"],
                ["Bitta model, nom ostida", "`m: Annotated[Model, Body(embed=True)]`", "`{\"m\": {...}}`"],
                ["Bir nechta model", "`a: A, b: B`", "`{\"a\": {...}, \"b\": {...}}`"],
                ["Body'dagi oddiy qiymat", "`k: Annotated[int, Body()]`", "`{..., \"k\": 5}`"],
                ["Ixtiyoriy body", "`m: Model | None = None`", "body bo'lmasligi mumkin"],
            ]),
            ("summary", [
                "Path, query va bir nechta body qismlari bitta endpoint'da erkin birlashadi.",
                "Body parametrlari soni JSON shaklini belgilaydi — buni frontend bilan kelishib oling.",
                "Keyingi mavzuda model maydonlarining o'ziga qoidalar va hujjat qo'shamiz (`Field`).",
            ]),
        ],
        "exercises": [
            ("Modellar ro'yxatini body sifatida qabul qilish uchun tur izohi? (`Qator` modeli uchun)", ["list[Qator]"]),
            ("10.4-darsdagi birinchi so'rovda kuryersiz summa qancha bo'lardi? (son)", ["24000", "24000.0"]),
        ],
        "quiz": [
            ("`qatorlar: list[Qator], mijoz: Mijoz` — JSON kalitlari?", ["qatorlar va mijoz", "Faqat maydonlar", "items va user", "Bitta ro'yxat"], "Ikki body parametri — ikki kalit."),
            ("`yetkazish: Annotated[Literal[...], Query()]` qayerdan o'qiladi?", ["Query", "Body", "Path", "Header"], "Query() belgisi."),
            ("`izoh: Annotated[str | None, Body(max_length=100)] = None` yuborilmasa?", ["None", "422", "\"\"", "500"], "Ixtiyoriy body qiymati."),
            ("Body parametrlari sonini o'zgartirish nimaga ta'sir qiladi?", ["Kutiladigan JSON shakliga", "Faqat hujjatga", "Hech narsaga", "Status kodga"], "Frontend bilan kelishish kerak."),
            ("`soni` yuborilmagan qatorda `soni: int = 1` — hisobda?", ["1 dona deb olinadi", "422", "0", "None"], "Standart qiymat."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /kurslar/{kurs_id}/yozilish`: body'da `talaba` (ism, telefon) modeli va `chegirma_kodi` (`Body()`, ixtiyoriy, 6 belgi). Query'da `tolov: Literal[\"naqd\", \"karta\"]`.",
    "2) Shu endpoint'ga avval faqat `talaba` maydonlarini (yalang'och shaklda) yuboring va 422 ni izohlang. Keyin to'g'ri shaklni yuboring.",
    "3) Yagona body parametrli endpoint yozing va `embed=True` bilan va usiz `/docs` dagi namunaviy JSON'ni solishtiring.",
]

EXTRA = [
    ("Ikki body parametrli endpoint uchun JSON?", ["Har bir model o'z nomi ostida", "Maydonlar aralash", "Ikki so'rov", "Ro'yxat"], "Nomlar ostida."),
    ("Oddiy `int` ni body'dan o'qish?", ["`Annotated[int, Body()]`", "`int = Body`", "`Body[int]`", "Mumkin emas"], "Body() belgisi."),
    ("`Body(embed=True)` nima qiladi?", ["Yagona modelni ham nom ostida kutadi", "Body'ni ixtiyoriy qiladi", "Body'ni yashiradi", "JSON'ni siqadi"], "Barqaror shakl."),
    ("Ixtiyoriy body qanday yoziladi?", ["`m: Model | None = None`", "`m: Model = {}`", "`m: Optional`", "`Body(optional=True)`"], "Oddiy parametrlar kabi."),
    ("JSON body'dagi son 422 `input` da?", ["Son (qo'shtirnoqsiz)", "Matn", "null", "Ko'rinmaydi"], "URL'dagidan farqli."),
]
