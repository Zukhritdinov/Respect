"""5-mavzu: Query parametrlari (FastAPI hujjati: Query Parameters).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Query Parameters), Lubanovich 3-bobi
(path, query, body, header — ma'lumot qayerdan keladi). Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 5,
    "group": "1-qism: Asoslar",
    "title": "Query parametrlari",
    "emoji": "❓",
    "description": "URL'dagi `?` dan keyingi parametrlar: standart qiymat, ixtiyoriy va majburiy parametrlar, bool o'girish, path bilan birga ishlatish va sahifalash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 5.1
    {
        "id": "5.1",
        "title": "Query parametri nima?",
        "body": [
            ("p", "Internet do'konda \"telefonlar, narxi 3 milliongacha, arzonidan boshlab\" deb qidirsangiz, manzil satrida shunga o'xshash narsa paydo bo'ladi: "
                  "`/telefonlar?max_narx=3000000&saralash=narx`. `?` belgisidan keyingi qism — **query satri** (so'rov satri), undagi har bir `nom=qiymat` juftligi esa **query parametri**."),
            ("table", [
                ["Qism", "Misol", "Vazifasi"],
                ["Path", "`/telefonlar`", "**Qaysi** resurs kerakligini aytadi"],
                ["`?`", "`?`", "Query satri shu yerdan boshlanadi"],
                ["Juftlik", "`max_narx=3000000`", "Resursni **qanday** ko'rsatishni sozlaydi (filtr, tartib, sahifa)"],
                ["`&`", "`&`", "Juftliklarni bir-biridan ajratadi"],
            ]),
            ("p", "FastAPI'da query parametri uchun hech qanday maxsus belgi kerak emas: funksiyaning **path'da yo'q** oddiy parametri avtomatik ravishda query parametri bo'ladi."),
            ("code", {
                "code": '''from fastapi import FastAPI

app = FastAPI()

KITOBLAR = ["Alpomish", "O'tkan kunlar", "Mehrobdan chayon", "Kecha va kunduz", "Sarob"]


@app.get("/kitoblar")
def kitoblar(boshi: int = 0, soni: int = 2):
    return KITOBLAR[boshi : boshi + soni]''',
                "http": [("GET", "/kitoblar"), ("GET", "/kitoblar?boshi=2"), ("GET", "/kitoblar?boshi=1&soni=3"), ("GET", "/kitoblar?soni=bir")],
                "out": '''→ GET /kitoblar
← 200
["Alpomish", "O'tkan kunlar"]

→ GET /kitoblar?boshi=2
← 200
["Mehrobdan chayon", "Kecha va kunduz"]

→ GET /kitoblar?boshi=1&soni=3
← 200
["O'tkan kunlar", "Mehrobdan chayon", "Kecha va kunduz"]

→ GET /kitoblar?soni=bir
← 422
{"detail": [{"type": "int_parsing", "loc": ["query", "soni"], "msg": "Input should be a valid integer, unable to parse string as an integer", "input": "bir"}]}''',
                "lines": [(5, "Hozircha ma'lumotlar bazasi o'rnida oddiy ro'yxat — 42-mavzuda haqiqiy bazaga o'tamiz."),
                          (8, "Path'da hech qanday `{...}` yo'q. Demak `boshi` va `soni` path parametri bo'la olmaydi."),
                          (9, "`boshi` va `soni` path'da yo'q, shuning uchun FastAPI ularni query satridan qidiradi. `= 0` va `= 2` — berilmasa ishlatiladigan standart qiymatlar."),
                          (10, "Ro'yxat kesimi (Python kursi, 7-mavzu): `boshi` dan boshlab `soni` ta element.")],
            }),
            ("p", "Natijalarni birma-bir ko'ramiz:"),
            ("list", [
                "`/kitoblar` — hech narsa berilmadi, standart qiymatlar ishladi: `boshi=0`, `soni=2`.",
                "`?boshi=2` — faqat bittasi berildi, ikkinchisi (`soni`) standart qiymatda qoldi.",
                "`?boshi=1&soni=3` — ikkalasi berildi. Tartibi muhim emas: `?soni=3&boshi=1` ham aynan shu natijani beradi.",
                "`?soni=bir` — path parametrlaridagi kabi tur tekshiriladi. Faqat `loc` endi `\"query\"` deb ko'rsatadi: xato query satrida.",
            ]),
            ("tip", "URL'dagi query qiymatlari ham path kabi aslida matn. `: int` tur izohi ularni songa o'giradi — 4.1-darsdagi qoidaning aynan o'zi."),
            ("summary", [
                "Query satri `?` dan keyin keladi, juftliklar `&` bilan ajratiladi.",
                "Path'da yo'q oddiy funksiya parametri — query parametri.",
                "Standart qiymat (`= 0`) berilsa, parametrni yubormaslik mumkin.",
                "Tur izohi query qiymatini ham o'giradi va tekshiradi; xatoda `loc` — `[\"query\", nom]`.",
            ]),
        ],
        "exercises": [
            ("URL'da query satri qaysi belgidan keyin boshlanadi?", ["?"]),
            ("Query parametrlarini bir-biridan qaysi belgi ajratadi?", ["&"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(a: int = 1, b: int = 10): return a * b`\n`print(TestClient(app).get(\"/x?a=3\").json())`", ["30"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(a: int = 1, b: int = 10): return a * b\nprint(TestClient(app).get("/x?a=3").json())'),
        ],
        "quiz": [
            ("`/telefonlar?rang=qora&xotira=128` da nechta query parametri bor?", ["2", "1", "3", "4"], "`rang` va `xotira`."),
            ("FastAPI qaysi parametrni query parametri deb hisoblaydi?", ["Path'da yo'q oddiy turdagi parametrni", "Nomi `q` bilan boshlanganini", "Faqat `Query()` bilan belgilanganini", "Birinchi parametrni"],
             "Path'da bo'lmasa va oddiy tur bo'lsa — query."),
            ("`def f(soni: int = 2)` va so'rov `/x` (parametrsiz). `soni` nima?", ["2", "None", "0", "422 xato"], "Standart qiymat ishlaydi."),
            ("`?b=1&a=2` va `?a=2&b=1` — farqi bormi?", ["Yo'q, tartib muhim emas", "Ha, birinchisi xato", "Ha, qiymatlar almashadi", "Faqat POST da farq qiladi"], "Query parametrlari nom bo'yicha olinadi."),
            ("`soni: int` va `?soni=bir` — `loc` qanday bo'ladi?", ["[\"query\", \"soni\"]", "[\"path\", \"soni\"]", "[\"body\", \"soni\"]", "[\"soni\"]"], "Xato query satrida."),
            ("Query parametri odatda nima uchun ishlatiladi?", ["Filtrlash, saralash, sahifalash", "Resursni yaratish", "Parol yuborish", "Fayl yuklash"], "Path — qaysi resurs, query — qanday ko'rsatish."),
        ],
    },
    # ------------------------------------------------------------------ 5.2
    {
        "id": "5.2",
        "title": "Majburiy, ixtiyoriy va bool parametrlar",
        "body": [
            ("p", "Query parametrining uch xil holati bor va ularni faqat **standart qiymat** belgilaydi:"),
            ("table", [
                ["Yozilishi", "Holati", "Berilmasa"],
                ["`soz: str`", "**Majburiy**", "422 — `missing` xatosi"],
                ["`soni: int = 10`", "Standart qiymatli", "`10` ishlatiladi"],
                ["`til: str | None = None`", "**Ixtiyoriy**", "`None` — \"berilmadi\" degani"],
            ]),
            ("code", {
                "code": '''from fastapi import FastAPI

app = FastAPI()


@app.get("/qidiruv")
def qidiruv(soz: str, til: str | None = None, faqat_bepul: bool = False):
    natija = {"soz": soz, "faqat_bepul": faqat_bepul}
    if til is not None:
        natija["til"] = til
    return natija''',
                "http": [("GET", "/qidiruv?soz=python"), ("GET", "/qidiruv?soz=python&til=uz&faqat_bepul=yes"), ("GET", "/qidiruv?til=uz")],
                "out": '''→ GET /qidiruv?soz=python
← 200
{"soz": "python", "faqat_bepul": false}

→ GET /qidiruv?soz=python&til=uz&faqat_bepul=yes
← 200
{"soz": "python", "faqat_bepul": true, "til": "uz"}

→ GET /qidiruv?til=uz
← 422
{"detail": [{"type": "missing", "loc": ["query", "soz"], "msg": "Field required", "input": null}]}''',
                "lines": [(7, "`soz` — standart qiymati yo'q, demak majburiy. `til` — ixtiyoriy (`None`). `faqat_bepul` — `bool`, standart qiymati `False`."),
                          (9, "`None` bilan solishtirish `is not None` orqali yoziladi — bu \"parametr berilganmi?\" degan savol."),
                          (10, "Til faqat berilganda javobga qo'shiladi. Berilmagan bo'lsa, javobda `til` kaliti umuman bo'lmaydi.")],
            }),
            ("p", "Uchinchi so'rovda `soz` berilmadi. Funksiya chaqirilmadi, mijoz `missing` (\"Field required\" — \"maydon majburiy\") xatosini oldi. `input: null` — qiymat umuman kelmaganini bildiradi."),
            ("h", "`str | None = None` nimani anglatadi?"),
            ("p", "Bu yozuvning ikki qismi bor va ular har xil ish qiladi:"),
            ("list", [
                "`str | None` — **tur izohi**: \"qiymat matn yoki `None` bo'lishi mumkin\". U hujjat va muharrir (editor) uchun.",
                "`= None` — **standart qiymat**: aynan shu parametrni ixtiyoriy qiladi. FastAPI majburiy yoki ixtiyoriylikni shundan biladi.",
            ]),
            ("warn", "`til: str | None` deb yozib, `= None` ni unutsangiz, parametr **majburiy** bo'lib qoladi (`None` ruxsat etilgan bo'lsa ham). Eski kodlarda `Optional[str] = None` ko'rinishini uchratasiz — bu `str | None = None` ning o'zi, faqat Python 3.10 dan oldingi yozuv."),
            ("h", "Bool qiymatlar"),
            ("p", "`bool` turidagi query parametri uchun FastAPI bir nechta yozuvni tushunadi. Quyidagi jadval FastAPI 0.162 da tekshirilgan:"),
            ("table", [
                ["Yuborilgan qiymat", "Natija"],
                ["`true`, `True`, `1`, `yes`, `on`", "`True`"],
                ["`false`, `False`, `0`, `no`, `off`", "`False`"],
                ["`ha`, `yo'q` va boshqa so'zlar", "422 — `bool_parsing` xatosi"],
            ]),
            ("summary", [
                "Standart qiymat yo'q — majburiy; berilmasa 422 `missing`.",
                "`x: str | None = None` — ixtiyoriy; berilmasa `None`, uni `is not None` bilan tekshiramiz.",
                "Parametrni ixtiyoriy qiladigan narsa `= None`, tur izohi emas.",
                "`bool` uchun `true/1/yes/on` va `false/0/no/off` qabul qilinadi.",
            ]),
        ],
        "exercises": [
            ("`soz: str` (standart qiymatsiz) query parametri berilmasa, xato turi (`type`) nima bo'ladi?", ["missing"]),
            ("Parametrni ixtiyoriy qilish uchun tur izohidan keyin nima yoziladi? (`til: str | None ...`)", ["= None", "=None"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(aktiv: bool = False): return aktiv`\n`print(TestClient(app).get(\"/x?aktiv=on\").json())`", ["True"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(aktiv: bool = False): return aktiv\nprint(TestClient(app).get("/x?aktiv=on").json())'),
        ],
        "quiz": [
            ("`def f(q: str)` va so'rov `/x` — natija?", ["422", "200, q=None", "200, q=\"\"", "404"], "Standart qiymat yo'q — majburiy."),
            ("Qaysi yozuv parametrni ixtiyoriy qiladi?", ["`q: str | None = None`", "`q: str | None`", "`q: Optional[str]`", "`q: str`"], "Ixtiyoriylikni `= None` beradi."),
            ("`aktiv: bool` va `?aktiv=ha` — natija?", ["422", "True", "False", "None"], "\"ha\" bool sifatida tanilmaydi."),
            ("`?aktiv=0` — `aktiv: bool` qiymati?", ["False", "True", "0", "422"], "0 — False."),
            ("`Optional[str] = None` va `str | None = None` — farqi?", ["Farqi yo'q, faqat yozuv uslubi", "Birinchisi majburiy", "Ikkinchisi faqat Python 2 da", "Birinchisi tezroq"], "Python 3.10+ da `|` yozuvi."),
            ("Ixtiyoriy parametr berilganini qanday tekshirish to'g'ri?", ["`if til is not None:`", "`if til == True:`", "`if til in None:`", "`if not til is True:`"], "`None` bilan `is` orqali solishtiriladi."),
        ],
    },
    # ------------------------------------------------------------------ 5.3
    {
        "id": "5.3",
        "title": "Path va query birga",
        "body": [
            ("p", "Haqiqiy API'larda path va query parametrlari ko'pincha bitta endpoint'da birga keladi: path **kimning** ma'lumoti kerakligini aytadi, query esa uni **qanday** ko'rsatishni."),
            ("code", {
                "code": '''from fastapi import FastAPI

app = FastAPI()

BAHOLAR = {
    "aziz": [5, 4, 5, 3],
    "malika": [5, 5, 4],
}


@app.get("/oquvchilar/{ism}/baholar")
def baholar(ism: str, eng_yaxshi: int | None = None, ortacha: bool = False):
    royxat = sorted(BAHOLAR.get(ism, []), reverse=True)
    if eng_yaxshi is not None:
        royxat = royxat[:eng_yaxshi]
    if ortacha:
        return {"ism": ism, "ortacha": round(sum(royxat) / len(royxat), 2)}
    return {"ism": ism, "baholar": royxat}''',
                "http": [("GET", "/oquvchilar/aziz/baholar"), ("GET", "/oquvchilar/aziz/baholar?eng_yaxshi=2"), ("GET", "/oquvchilar/aziz/baholar?ortacha=true"),
                         ("GET", "/oquvchilar/malika/baholar?eng_yaxshi=2&ortacha=1"), ("GET", "/oquvchilar/aziz/baholar?saralash=yoq")],
                "out": '''→ GET /oquvchilar/aziz/baholar
← 200
{"ism": "aziz", "baholar": [5, 5, 4, 3]}

→ GET /oquvchilar/aziz/baholar?eng_yaxshi=2
← 200
{"ism": "aziz", "baholar": [5, 5]}

→ GET /oquvchilar/aziz/baholar?ortacha=true
← 200
{"ism": "aziz", "ortacha": 4.25}

→ GET /oquvchilar/malika/baholar?eng_yaxshi=2&ortacha=1
← 200
{"ism": "malika", "ortacha": 5.0}

→ GET /oquvchilar/aziz/baholar?saralash=yoq
← 200
{"ism": "aziz", "baholar": [5, 5, 4, 3]}''',
                "lines": [(11, "Path'da `{ism}` bor — u path parametri. Qolgan ikkitasi path'da yo'q — ular query parametrlari."),
                          (12, "Path parametri funksiya parametrlari orasida qayerda turishi ahamiyatsiz — FastAPI uni nomi bo'yicha topadi."),
                          (13, "Baholar kamayish tartibida. Ism lug'atda bo'lmasa `.get` bo'sh ro'yxat qaytaradi."),
                          (15, "`eng_yaxshi` berilgan bo'lsa, faqat shuncha eng yuqori bahoni qoldiramiz."),
                          (17, "O'rtacha 2 xonagacha yaxlitlanadi: aziz uchun 17 / 4 = 4.25.")],
            }),
            ("p", "Oxirgi so'rovga e'tibor bering: `saralash` degan parametr funksiyada yo'q, lekin FastAPI xato bermadi — **noma'lum query parametrlari shunchaki e'tiborsiz qoldiriladi**. "
                  "Shuning uchun parametr nomidagi xato (`?ortach=true`) jim qolib ketadi: natija xuddi parametr berilmagandek bo'ladi."),
            ("h", "FastAPI parametr qayerdan kelishini qanday biladi?"),
            ("table", [
                ["Parametr", "Manba", "Misol"],
                ["Nomi path'da `{...}` ichida bor", "**Path**", "`ism`"],
                ["Oddiy tur (`int`, `str`, `bool`, ...), path'da yo'q", "**Query**", "`eng_yaxshi`, `ortacha`"],
                ["Pydantic modeli (`BaseModel`)", "**Body** (so'rov tanasi)", "6-mavzuda"],
            ]),
            ("warn", "`/oquvchilar/bobur/baholar?ortacha=true` so'rovini sinab ko'ring: ro'yxat bo'sh, `len(royxat)` nolga teng va `ZeroDivisionError` sababli server **500** qaytaradi (3.4-darsdagi kabi). "
                     "To'g'ri javob \"bunday o'quvchi yo'q\" — 404. Buni 26-mavzuda `HTTPException` bilan tuzatamiz."),
            ("summary", [
                "Path va query bitta endpoint'da erkin birlashadi; funksiyadagi parametrlar tartibi ahamiyatsiz.",
                "Path'da bor — path; oddiy tur va path'da yo'q — query; Pydantic modeli — body.",
                "Funksiyada yo'q query parametri xatosiz e'tiborsiz qoldiriladi — nomlarni diqqat bilan yozing.",
            ]),
        ],
        "exercises": [
            ("Funksiyada e'lon qilinmagan query parametri yuborilsa, FastAPI qaysi status kodini qaytaradi? (endpoint o'zi to'g'ri ishlasa)", ["200"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/u/{uid}\")`\n`def f(uid: int, kopaytir: int = 1): return uid * kopaytir`\n`print(TestClient(app).get(\"/u/4?kopaytir=5\").json())`", ["20"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/u/{uid}")\ndef f(uid: int, kopaytir: int = 1): return uid * kopaytir\nprint(TestClient(app).get("/u/4?kopaytir=5").json())'),
        ],
        "quiz": [
            ("`@app.get(\"/u/{uid}\")`, `def f(uid: int, q: str | None = None)` — `q` qayerdan olinadi?", ["Query satridan", "Path'dan", "Body'dan", "Header'dan"], "Path'da yo'q oddiy tur."),
            ("Funksiyada path parametri birinchi turishi shartmi?", ["Yo'q, nom bo'yicha topiladi", "Ha, majburiy", "Faqat `int` bo'lsa", "Faqat GET da"], "Tartib ahamiyatsiz."),
            ("`?ortach=true` (nomda xato) yuborildi, funksiyada `ortacha: bool = False`. Natija?", ["200, `ortacha=False` — xato jim qoladi", "422", "404", "`ortacha=True`"],
             "Noma'lum parametr e'tiborsiz qoldiriladi."),
            ("Pydantic modeli turidagi parametr qayerdan olinadi?", ["So'rov tanasidan (body)", "Query satridan", "Path'dan", "Cookie'dan"], "6-mavzu."),
            ("Bo'sh ro'yxat uchun o'rtacha hisoblanganda server nima qaytaradi?", ["500 (ZeroDivisionError)", "200 va 0", "404", "422"], "Bunday holat oldindan tekshirilishi kerak."),
        ],
    },
    # ------------------------------------------------------------------ 5.4
    {
        "id": "5.4",
        "title": "Sahifalash va mavzu xulosasi",
        "body": [
            ("p", "Ro'yxatda minglab yozuv bo'lsa, ularni bitta javobda yuborish sekin va keraksiz. Shuning uchun API'lar ma'lumotni **sahifalab** beradi. "
                  "Eng keng tarqalgan usul — ikki query parametri: `skip` (nechta yozuvni o'tkazib yuborish) va `limit` (nechta yozuv qaytarish)."),
            ("code", {
                "code": '''from fastapi import FastAPI

app = FastAPI()

MENYU = [
    {"nom": "Osh", "turi": "taom", "narx": 35000},
    {"nom": "Lag'mon", "turi": "taom", "narx": 30000},
    {"nom": "Somsa", "turi": "taom", "narx": 8000},
    {"nom": "Choy", "turi": "ichimlik", "narx": 5000},
    {"nom": "Ayron", "turi": "ichimlik", "narx": 7000},
]


@app.get("/menyu")
def menyu(turi: str | None = None, max_narx: int | None = None, skip: int = 0, limit: int = 3):
    natija = MENYU
    if turi is not None:
        natija = [t for t in natija if t["turi"] == turi]
    if max_narx is not None:
        natija = [t for t in natija if t["narx"] <= max_narx]
    return [t["nom"] for t in natija[skip : skip + limit]]''',
                "http": [("GET", "/menyu"), ("GET", "/menyu?skip=3"), ("GET", "/menyu?turi=taom&max_narx=30000"), ("GET", "/menyu?limit=-1")],
                "out": '''→ GET /menyu
← 200
["Osh", "Lag'mon", "Somsa"]

→ GET /menyu?skip=3
← 200
["Choy", "Ayron"]

→ GET /menyu?turi=taom&max_narx=30000
← 200
["Lag'mon", "Somsa"]

→ GET /menyu?limit=-1
← 200
["Osh", "Lag'mon", "Somsa", "Choy"]''',
                "lines": [(15, "To'rtta query parametri: ikkita ixtiyoriy filtr va sahifalash uchun ikkita standart qiymatli parametr."),
                          (17, "Filtrlar faqat berilganda qo'llanadi — har biri ro'yxatni toraytiradi (comprehension, Python kursi 12-mavzu)."),
                          (21, "Sahifalash eng oxirida: avval filtrlaymiz, keyin natijadan kerakli bo'lakni kesib olamiz.")],
            }),
            ("p", "Birinchi sahifa — `skip=0`, ikkinchi sahifa — `skip=3` (`limit` ga teng qadam). Filtrlar va sahifalash bir-biriga xalaqit bermaydi."),
            ("warn", "Oxirgi so'rovga qarang: `limit=-1` xato bermadi, aksincha `[0:-1]` kesimi sababli \"oxirgisidan tashqari hammasi\" qaytdi. Kimdir `limit=1000000` ham yuborishi mumkin. "
                     "`int` turi faqat \"bu son\" ekanini tekshiradi, \"0 dan 100 gacha\" kabi chegaralarni emas. Chegaralar `Query(ge=0, le=100)` bilan 7-mavzuda qo'yiladi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Yozilishi", "Ma'nosi"],
                ["`def f(q: str)`", "Majburiy query parametri"],
                ["`def f(limit: int = 10)`", "Standart qiymatli, `int` ga o'giriladi"],
                ["`def f(til: str | None = None)`", "Ixtiyoriy; berilmasa `None`"],
                ["`def f(aktiv: bool = False)`", "`true/1/yes/on` → `True`"],
                ["`@app.get(\"/a/{x}\")` + `def f(x: int, q: str = \"\")`", "Path va query birga"],
            ]),
            ("summary", [
                "Sahifalash: `skip` va `limit` query parametrlari; avval filtr, keyin kesish.",
                "Tur izohi qiymat turini tekshiradi, lekin chegaralarni emas — bu 7-mavzuda.",
                "Query parametrlari — filtr, tartib va sahifa uchun; resursning o'zi path'da.",
            ]),
        ],
        "exercises": [
            ("Sahifalashda \"nechta yozuvni o'tkazib yuborish\" parametri odatda qanday nomlanadi?", ["skip", "offset"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`S = list(range(10))`\n`@app.get(\"/s\")`\n`def f(skip: int = 0, limit: int = 3): return S[skip:skip + limit]`\n`print(TestClient(app).get(\"/s?skip=6\").json())`", ["[6, 7, 8]"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\nS = list(range(10))\n@app.get("/s")\ndef f(skip: int = 0, limit: int = 3): return S[skip:skip + limit]\nprint(TestClient(app).get("/s?skip=6").json())'),
        ],
        "quiz": [
            ("`limit=10` bo'lsa, 3-sahifa uchun `skip` qancha?", ["20", "30", "10", "3"], "1-sahifa 0, 2-sahifa 10, 3-sahifa 20."),
            ("`limit: int = 3` va `?limit=-1` — FastAPI nima qiladi?", ["Qabul qiladi (son bo'lgani uchun)", "422", "400", "limit=3 ni ishlatadi"], "Chegaralar alohida qo'yiladi (7-mavzu)."),
            ("Filtr va sahifalash qaysi tartibda qo'llanishi kerak?", ["Avval filtr, keyin kesish", "Avval kesish, keyin filtr", "Farqi yo'q", "Bir vaqtda"],
             "Aks holda sahifada kam yozuv chiqadi."),
            ("Nega API butun ro'yxatni bitta javobda bermaydi?", ["Sekin va keraksiz trafik", "JSON ruxsat bermaydi", "HTTP taqiqlaydi", "Brauzer ko'tarmaydi"], "Sahifalash — tezlik va resurs tejash."),
            ("`?turi=taom&max_narx=30000` — nechta filtr ishladi?", ["2", "1", "0", "4"], "Ikkalasi ham berilgan."),
        ],
    },
]

HOMEWORK = [
    "1) Kitob do'koni: `GET /kitoblar` endpoint'i `muallif` (ixtiyoriy), `max_narx` (ixtiyoriy, `int`), `mavjud` (`bool`, standart `False`), `skip` va `limit` query parametrlarini qabul qilsin. 6–8 ta kitobli ro'yxatda sinang.",
    "2) `GET /qidiruv?soz=...` — `soz` majburiy bo'lsin. Uni bermasdan so'rov yuborib, 422 javobidagi `type`, `loc` va `msg` ni o'z so'zingiz bilan tushuntiring.",
    "3) `bool` parametrga `yes`, `off`, `2`, `ha` yuborib ko'ring va natijalarni jadvalga yozing.",
]

EXTRA = [
    ("`/x?a=1&b=2` dagi `a=1` nima deyiladi?", ["Query parametri", "Path parametri", "Header", "Body"], "`?` dan keyingi juftlik."),
    ("`def f(q: str)` da `q` berilmasa?", ["422 missing", "q = None", "q = \"\"", "500"], "Majburiy parametr."),
    ("Parametrni ixtiyoriy qiladigan qism?", ["`= None`", "`str | None`", "`Optional`", "`: str`"], "Standart qiymat."),
    ("Funksiyada yo'q query parametri yuborilsa?", ["E'tiborsiz qoldiriladi", "422", "404", "500"], "Jim o'tib ketadi."),
    ("Sahifalash parametrlari?", ["skip va limit", "page va path", "start va body", "from va header"], "Eng keng tarqalgan juftlik."),
]
