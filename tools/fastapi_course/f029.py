"""29-mavzu: Ma'lumotni yangilash — PUT va PATCH (FastAPI hujjati: Body - Updates).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Body - Updates), Pydantic hujjati (model_dump, model_copy).
Barcha misollar TestClient bilan haqiqatan ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 29,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Ma'lumotni yangilash (PUT va PATCH)",
    "emoji": "✏️",
    "description": "PUT bilan to'liq almashtirish va uning tuzog'i, PATCH bilan qisman yangilash: exclude_unset, model_copy(update=...), alohida yangilash modeli va birlashtirilgan natijani qayta tekshirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 29.1
    {
        "id": "29.1",
        "title": "PUT: yozuvni butunlay almashtirish",
        "body": [
            ("p", "Yaratish (`POST`) va o'qishdan (`GET`) keyin navbat **yangilashga** keladi. HTTP'da buning ikki usuli bor: `PUT` — yozuvni **butunlay** yangisiga almashtiradi, "
                  "`PATCH` — faqat yuborilgan maydonlarni o'zgartiradi. Avval `PUT` ni ko'ramiz. Misolda baza o'rnida oddiy lug'at, yozuvlar esa 28-mavzudagi `jsonable_encoder` bilan saqlanadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

app = FastAPI()


class Kitob(BaseModel):
    nom: str
    muallif: str
    narx: int = 50000
    teglar: list[str] = []


baza = {"k1": {"nom": "Sarob", "muallif": "A. Qahhor", "narx": 70000, "teglar": ["roman"]}}


@app.put("/kitoblar/{kid}")
def almashtir(kid: str, kitob: Kitob):
    if kid not in baza:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    baza[kid] = jsonable_encoder(kitob)
    return baza[kid]''',
                "http": [("PUT", "/kitoblar/k1", {"json": {"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 75000, "teglar": ["roman", "klassika"]}}),
                         ("PUT", "/kitoblar/k1", {"json": {"nom": "Sarob", "muallif": "Abdulla Qahhor"}}),
                         ("PUT", "/kitoblar/k9", {"json": {"nom": "X", "muallif": "Y"}})],
                "out": '''→ PUT /kitoblar/k1
  body: {"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 75000, "teglar": ["roman", "klassika"]}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 75000, "teglar": ["roman", "klassika"]}

→ PUT /kitoblar/k1
  body: {"nom": "Sarob", "muallif": "Abdulla Qahhor"}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 50000, "teglar": []}

→ PUT /kitoblar/k9
  body: {"nom": "X", "muallif": "Y"}
← 404
{"detail": "Kitob topilmadi"}''',
                "lines": [(8, "Bitta model ham yaratish, ham `PUT` uchun: `PUT` to'liq yozuvni kutadi, shuning uchun majburiy maydonlar majburiyligicha qoladi."),
                          (11, "Standart qiymatli maydonlar — `PUT` ning tuzog'i shu yerda: yuborilmasa standart qiymat bilan to'ldiriladi."),
                          (20, "Yo'q yozuvni yangilab bo'lmaydi — 26-mavzudagidek 404."),
                          (22, "Eski yozuv **butunlay** yangisi bilan almashtiriladi, eski qiymatlardan hech narsa qolmaydi.")],
            }),
            ("p", "Ikkinchi so'rovga diqqat qiling. Mijoz faqat muallif ismini to'g'rilamoqchi edi va `narx` hamda `teglar` ni yubormadi. Natijada narx **50000** ga, teglar **bo'sh ro'yxatga** qaytdi — "
                  "70000 so'mlik kitob ogohlantirishsiz arzonlashdi. Bu xato emas, `PUT` ning ma'nosi shunday: \"mana yozuvning yangi to'liq holati\". Yuborilmagan maydon — \"standart qiymat\" degani."),
            ("warn", "`PUT` bilan faqat bitta maydonni o'zgartirmoqchi bo'lsangiz, mijoz **barcha** maydonlarni (o'zgarmaganlarini ham) yuborishi shart. Aks holda ma'lumot jimgina yo'qoladi. Qisman yangilash uchun `PATCH` bor (keyingi dars)."),
            ("table", [
                ["Usul", "Ma'nosi", "Yuborilmagan maydon"],
                ["`PUT`", "Yozuvni to'liq almashtirish", "Standart qiymatga qaytadi (yoki majburiy bo'lsa 422)"],
                ["`PATCH`", "Faqat yuborilganini o'zgartirish", "Eski qiymati saqlanadi"],
            ]),
            ("summary", [
                "`PUT` — yozuvning to'liq yangi holati; eski qiymatlar saqlanmaydi.",
                "Standart qiymatli maydon yuborilmasa, `PUT` uni standart qiymatga qaytaradi — ma'lumot yo'qolishi mumkin.",
                "Yo'q yozuvni yangilashda 404 qaytaring.",
            ]),
        ],
        "exercises": [
            ("Yozuvni butunlay almashtiradigan HTTP metodi?", ["PUT", "put"]),
            ("`narx: int = 50000` maydoni `PUT` so'rovida yuborilmasa, saqlangan narx qancha bo'ladi?", ["50000"]),
        ],
        "quiz": [
            ("`PUT` ning ma'nosi?", ["Yozuvni to'liq yangi holat bilan almashtirish", "Faqat yuborilgan maydonlarni o'zgartirish", "Yozuvni o'chirish", "Yangi yozuv yaratish"], "To'liq almashtirish."),
            ("`PUT` da standart qiymatli maydon yuborilmasa?", ["Standart qiymatga qaytadi", "Eski qiymat saqlanadi", "422", "None bo'ladi"], "Ma'lumot yo'qolishi mumkin."),
            ("`PUT` da majburiy maydon yuborilmasa?", ["422", "Eski qiymat saqlanadi", "None", "200"], "Model to'liq tekshiriladi."),
            ("Yo'q yozuvni `PUT` bilan yangilash?", ["404 qaytarish kerak", "200", "201", "500"], "26-mavzu."),
            ("Faqat bitta maydonni o'zgartirish uchun mosroq metod?", ["PATCH", "PUT", "POST", "GET"], "Qisman yangilash."),
        ],
    },
    # ------------------------------------------------------------------ 29.2
    {
        "id": "29.2",
        "title": "PATCH: faqat yuborilganini o'zgartirish (exclude_unset)",
        "body": [
            ("p", "`PATCH` uchun ikkita narsa kerak. Birinchisi — **barcha maydonlari ixtiyoriy** bo'lgan alohida model: mijoz istalgan maydonni yubormasligi mumkin. "
                  "Ikkinchisi — mijoz **haqiqatan yuborgan** maydonlarni ajratib olish. Buni 19-mavzuda ko'rgan `exclude_unset=True` qiladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Kitob(BaseModel):
    nom: str
    muallif: str
    narx: int = 50000
    teglar: list[str] = []


class KitobYangilash(BaseModel):
    nom: str | None = None
    muallif: str | None = None
    narx: int | None = None
    teglar: list[str] | None = None


baza = {"k1": Kitob(nom="Sarob", muallif="A. Qahhor", narx=70000, teglar=["roman"])}


@app.patch("/kitoblar/{kid}")
def yangila(kid: str, ozgarish: KitobYangilash):
    if kid not in baza:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    yuborilgan = ozgarish.model_dump(exclude_unset=True)
    print("yuborilgan:", yuborilgan)
    baza[kid] = baza[kid].model_copy(update=yuborilgan)
    return baza[kid]''',
                "http": [("PATCH", "/kitoblar/k1", {"json": {"muallif": "Abdulla Qahhor"}}),
                         ("PATCH", "/kitoblar/k1", {"json": {"narx": 65000, "teglar": ["roman", "klassika"]}}),
                         ("PATCH", "/kitoblar/k1", {"json": {}})],
                "out": '''yuborilgan: {'muallif': 'Abdulla Qahhor'}
yuborilgan: {'narx': 65000, 'teglar': ['roman', 'klassika']}
yuborilgan: {}
→ PATCH /kitoblar/k1
  body: {"muallif": "Abdulla Qahhor"}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 70000, "teglar": ["roman"]}

→ PATCH /kitoblar/k1
  body: {"narx": 65000, "teglar": ["roman", "klassika"]}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 65000, "teglar": ["roman", "klassika"]}

→ PATCH /kitoblar/k1
  body: {}
← 200
{"nom": "Sarob", "muallif": "Abdulla Qahhor", "narx": 65000, "teglar": ["roman", "klassika"]}''',
                "lines": [(14, "Yangilash modeli: o'sha maydonlar, lekin hammasi ixtiyoriy va standart qiymati `None`. Mijoz bittasini ham, hammasini ham yuborishi mumkin."),
                          (28, "Asosiy qator: `exclude_unset=True` faqat mijoz **yuborgan** maydonlarni qaytaradi. Standart `None` bilan to'ldirilganlari tushib qoladi."),
                          (30, "`model_copy(update=...)` — eski yozuvning nusxasi, unda faqat lug'atdagi maydonlar almashtirilgan. Qolgani eski qiymatida qoladi."),
                          (31, "Javobda — yangilangan to'liq yozuv. Mijoz natijani darhol ko'radi.")],
            }),
            ("p", "Uchala so'rovda ham narx ham, teglar ham kutilmaganda yo'qolmadi: har safar faqat yuborilgan maydon o'zgardi. Bo'sh `{}` esa hech narsani o'zgartirmadi."),
            ("h3", "Nega `exclude_none=True` emas?"),
            ("p", "`exclude_unset` o'rniga `exclude_none` ham o'xshash ishlaydigandek ko'rinadi, lekin farqi muhim. `exclude_none` qiymati `None` bo'lgan **barcha** maydonlarni tashlab yuboradi — "
                  "mijoz ataylab `null` yuborgan maydonni ham. `exclude_unset` esa \"yuborilmadi\" va \"`null` yuborildi\" holatlarini ajratadi:"),
            ("code", {
                "code": '''from pydantic import BaseModel


class Yangilash(BaseModel):
    izoh: str | None = None
    narx: int | None = None


u = Yangilash.model_validate({"izoh": None})
print(u.model_dump(exclude_unset=True))
print(u.model_dump(exclude_none=True))''',
                "out": "{'izoh': None}\n{}",
                "lines": [(9, "Mijoz izohni o'chirmoqchi: `izoh` ga ataylab `null` yubordi, `narx` ni esa umuman yubormadi."),
                          (10, "`exclude_unset` — `izoh: None` saqlanadi: izoh haqiqatan o'chiriladi, narx tegilmaydi."),
                          (11, "`exclude_none` — izoh ham tushib qoldi: mijozning \"izohni o'chir\" degan buyrug'i jimgina e'tiborsiz qoldi.")],
            }),
            ("summary", [
                "`PATCH` uchun alohida model: barcha maydonlar `X | None = None`.",
                "`model_dump(exclude_unset=True)` — faqat mijoz yuborgan maydonlar.",
                "`model_copy(update=lug'at)` — eski yozuv nusxasi, faqat ko'rsatilgan maydonlar almashtirilgan.",
                "`exclude_none` emas, `exclude_unset`: ataylab yuborilgan `null` ham o'zgarish hisoblanadi.",
            ]),
        ],
        "exercises": [
            ("Faqat mijoz yuborgan maydonlarni olish uchun `model_dump` argumenti? (`...=True`)", ["exclude_unset", "exclude_unset=True"]),
            ("Eski modelning nusxasini ba'zi maydonlarini almashtirib olish metodi? (`model....(update=...)`)", ["model_copy"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class U(BaseModel):`\n`    a: int | None = None`\n`    b: int | None = None`\n`print(U(b=5).model_dump(exclude_unset=True))`", ["{'b': 5}"],
             'from pydantic import BaseModel\nclass U(BaseModel):\n    a: int | None = None\n    b: int | None = None\nprint(U(b=5).model_dump(exclude_unset=True))'),
        ],
        "quiz": [
            ("`PATCH` modelida maydonlar qanday e'lon qilinadi?", ["`X | None = None` — hammasi ixtiyoriy", "Hammasi majburiy", "Faqat `str`", "Asosiy model bilan bir xil"], "Mijoz istalganini yubormasligi mumkin."),
            ("`exclude_unset=True` nimani qaytaradi?", ["Faqat yuborilgan maydonlarni", "None bo'lmaganlarni", "Barcha maydonlarni", "Standart qiymatlilarni"], "Yuborilganlar."),
            ("`model_copy(update={\"narx\": 5})` asl modelni o'zgartiradimi?", ["Yo'q, yangi nusxa qaytaradi", "Ha", "Xato beradi", "Faqat narxni o'chiradi"], "Nusxa."),
            ("Mijoz `{\"izoh\": null}` yubordi. Qaysi usul izohni o'chiradi?", ["exclude_unset", "exclude_none", "Ikkalasi ham", "Hech biri"], "exclude_none null'ni tashlab yuboradi."),
            ("Bo'sh `{}` PATCH so'rovi natijasi?", ["Yozuv o'zgarmaydi", "Hamma maydon None bo'ladi", "422", "Yozuv o'chadi"], "Yuborilgan narsa yo'q."),
            ("PATCH ning PUT dan afzalligi?", ["Yuborilmagan maydonlar saqlanadi", "Tezroq", "Xavfsizroq", "Kamroq kod"], "Qisman yangilash."),
        ],
    },
    # ------------------------------------------------------------------ 29.3
    {
        "id": "29.3",
        "title": "Birlashtirilgan natijani qayta tekshirish va mavzu xulosasi",
        "body": [
            ("p", "`model_copy(update=...)` da yashirin tuzoq bor: u **tekshiruv o'tkazmaydi**. Lug'atda nima bo'lsa, shuni modelga yozib qo'yadi. "
                  "Yangilash modelida maydon `None` ga ruxsat bergani uchun, mijoz majburiy maydonga `null` yuborsa, yozuv buzilib qoladi:"),
            ("code", {
                "code": '''from pydantic import BaseModel, ValidationError


class Kitob(BaseModel):
    nom: str
    narx: int


class KitobYangilash(BaseModel):
    nom: str | None = None
    narx: int | None = None


eski = Kitob(nom="Sarob", narx=70000)
ozgarish = KitobYangilash.model_validate({"nom": None})

buzuq = eski.model_copy(update=ozgarish.model_dump(exclude_unset=True))
print(buzuq)

try:
    Kitob.model_validate(eski.model_dump() | ozgarish.model_dump(exclude_unset=True))
except ValidationError as e:
    print(e.errors()[0]["type"], e.errors()[0]["loc"])''',
                "out": '''nom=None narx=70000
string_type ('nom',)''',
                "lines": [(5, "Asosiy modelda `nom` — majburiy matn, `None` bo'lishi mumkin emas."),
                          (15, "Mijoz `nom` ga `null` yubordi. Yangilash modeli buni qabul qiladi, chunki u yerda `nom: str | None`."),
                          (17, "`model_copy` tekshirmaydi — `nom=None` bo'lgan \"imkonsiz\" kitob paydo bo'ldi."),
                          (21, "To'g'ri yo'l: eski lug'atni yangilari bilan birlashtirib (`|`), natijani **asosiy model** orqali qayta tekshirish. Endi xato ushlanadi.")],
            }),
            ("p", "Endpoint'da buni 422 sifatida qaytarish qulay: birlashtirilgan natija asosiy modelga mos kelmasa, mijozga nima noto'g'ri ekanini aytamiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ValidationError

app = FastAPI()


class Kitob(BaseModel):
    nom: str
    narx: int


class KitobYangilash(BaseModel):
    nom: str | None = None
    narx: int | None = None


baza = {"k1": Kitob(nom="Sarob", narx=70000)}


@app.patch("/kitoblar/{kid}")
def yangila(kid: str, ozgarish: KitobYangilash):
    if kid not in baza:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    birlashgan = baza[kid].model_dump() | ozgarish.model_dump(exclude_unset=True)
    try:
        baza[kid] = Kitob.model_validate(birlashgan)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors(include_url=False))
    return baza[kid]''',
                "http": [("PATCH", "/kitoblar/k1", {"json": {"narx": 65000}}),
                         ("PATCH", "/kitoblar/k1", {"json": {"nom": None}})],
                "out": '''→ PATCH /kitoblar/k1
  body: {"narx": 65000}
← 200
{"nom": "Sarob", "narx": 65000}

→ PATCH /kitoblar/k1
  body: {"nom": null}
← 422
{"detail": [{"type": "string_type", "loc": ["nom"], "msg": "Input should be a valid string", "input": null}]}''',
                "lines": [(24, "Eski qiymatlar ustiga yuborilganlarini yozamiz: `|` operatori lug'atlarni birlashtiradi, o'ngdagisi ustun."),
                          (26, "Natija asosiy model orqali o'tadi — barcha qoidalar (majburiylik, `Field` cheklovlari) qayta tekshiriladi."),
                          (28, "Xato bo'lsa — 422 va Pydantic xatolari ro'yxati. `include_url=False` hujjat havolalarini olib tashlaydi. `loc` da `body` yo'q: bu xatoni FastAPI emas, o'zimiz tekshirib topdik.")],
            }),
            ("tip", "Ma'lumotlar bazasi bilan ishlaganda (42-mavzu, SQLModel) xuddi shu g'oya ishlatiladi: `ozgarish.model_dump(exclude_unset=True)` ni olib, bazadagi obyektga `sqlmodel_update()` bilan yoziladi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Vazifa", "Yozilishi"],
                ["To'liq almashtirish", "`@app.put(...)`, asosiy model"],
                ["Qisman yangilash modeli", "barcha maydonlar `X | None = None`"],
                ["Faqat yuborilganlar", "`ozgarish.model_dump(exclude_unset=True)`"],
                ["Tez birlashtirish (tekshiruvsiz)", "`eski.model_copy(update=...)`"],
                ["Xavfsiz birlashtirish", "`Model.model_validate(eski.model_dump() | yangi)`"],
            ]),
            ("summary", [
                "`model_copy(update=...)` tekshiruv o'tkazmaydi — buzuq yozuv paydo bo'lishi mumkin.",
                "Xavfsiz yo'l: lug'atlarni birlashtirib, asosiy model bilan `model_validate` qilish.",
                "Keyingi mavzu: bog'liqliklar (`Depends`) — takrorlanuvchi kodni bir joyga yig'ish.",
            ]),
        ],
        "exercises": [
            ("`model_copy(update=...)` qiymatlarni tekshiradimi? (ha/yo'q)", ["yo'q", "yoq", "Yo'q", "Yoq"]),
            ("Ikki lug'atni birlashtiradigan operator (Python 3.9+)?", ["|"]),
        ],
        "quiz": [
            ("`model_copy(update={\"nom\": None})` majburiy `nom: str` bo'lgan modelda?", ["Xatosiz bajariladi, model buziladi", "ValidationError", "422", "nom o'zgarmaydi"], "Tekshiruv yo'q."),
            ("Birlashtirilgan natijani tekshirishning to'g'ri usuli?", ["`Model.model_validate(eski | yangi)`", "`model_copy`", "`exclude_none`", "Tekshirish shart emas"], "Asosiy model orqali."),
            ("`{\"a\": 1, \"b\": 2} | {\"b\": 3}` natijasi?", ["{'a': 1, 'b': 3}", "{'a': 1, 'b': 2}", "Xato", "{'b': 3}"], "O'ngdagisi ustun."),
            ("`e.errors(include_url=False)` nima qiladi?", ["Xatolardan hujjat havolasini olib tashlaydi", "Xatolarni yashiradi", "Faqat birinchisini", "URL'ni tekshiradi"], "Toza javob."),
            ("Nega yangilash modelida `nom: str | None`?", ["Mijoz nomni yubormasligi mumkin", "Nom har doim None", "Pydantic talabi", "Tezlik uchun"], "Ixtiyoriylik."),
        ],
    },
]

HOMEWORK = [
    "1) `Talaba` (`ism`, `guruh`, `ball: int = 0`, `email`) uchun `PUT /talabalar/{id}` va `PATCH /talabalar/{id}` yozing. Faqat `guruh` yuborib, ikkala usulda `ball` nima bo'lishini solishtiring.",
    "2) `PATCH` da birlashtirilgan natijani asosiy model orqali qayta tekshiring: `ball` ga `-5` (asosiy modelda `Field(ge=0)`) yuborilsa 422 qaytsin.",
]

EXTRA = [
    ("To'liq almashtirish metodi?", ["PUT", "PATCH", "POST", "GET"], "Butun yozuv."),
    ("Qisman yangilash metodi?", ["PATCH", "PUT", "POST", "DELETE"], "Faqat yuborilganlar."),
    ("Faqat yuborilgan maydonlar?", ["`model_dump(exclude_unset=True)`", "`model_dump(exclude_none=True)`", "`model_dump()`", "`dict(model)`"], "unset."),
    ("`model_copy(update=...)` tekshiradimi?", ["Yo'q", "Ha", "Faqat str", "Faqat int"], "Qayta tekshiring."),
    ("PUT da yuborilmagan standart qiymatli maydon?", ["Standart qiymatga qaytadi", "Eskisi qoladi", "422", "None"], "Tuzoq."),
]
