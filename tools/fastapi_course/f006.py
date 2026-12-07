"""6-mavzu: So'rov tanasi (FastAPI hujjati: Request Body).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Request Body), Pydantic v2 hujjati (model_dump),
Lubanovich 3- va 5-boblari. Eskirgan joy tuzatildi: Pydantic v1 dagi `.dict()` o'rniga `.model_dump()`.
Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 6,
    "group": "1-qism: Asoslar",
    "title": "So'rov tanasi (Request Body)",
    "emoji": "📦",
    "description": "Mijoz serverga JSON yuboradi: Pydantic modeli, avtomatik o'girish va tekshirish, model_dump, body + path + query birga va body xatolarini o'qish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 6.1
    {
        "id": "6.1",
        "title": "So'rov tanasi va Pydantic modeli",
        "body": [
            ("p", "Hozirgacha mijoz serverga ma'lumotni faqat URL orqali berdi: path va query. Bu qisqa narsalar uchun qulay — id, filtr, sahifa raqami. "
                  "Lekin yangi mahsulot qo'shishda nomi, narxi, tavsifi, rasmlari kabi ko'p ma'lumot yuboriladi. Ular URL'ga sig'maydi va u yerda turishi ham noto'g'ri."),
            ("p", "Bunday ma'lumot so'rovning **tanasida** (body) yuboriladi — odatda JSON ko'rinishida va odatda `POST`, `PUT` yoki `PATCH` metodlari bilan. "
                  "Pochta tilida aytsak: URL — konvert ustidagi manzil, body — konvert ichidagi xat."),
            ("p", "FastAPI'da body qanday ko'rinishda bo'lishi kerakligini **Pydantic modeli** bilan tasvirlaymiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float
    tavsif: str | None = None


@app.post("/mahsulotlar")
def yarat(mahsulot: Mahsulot):
    return mahsulot''',
                "http": [("POST", "/mahsulotlar", {"json": {"nom": "Olma", "narx": 12000}}),
                         ("POST", "/mahsulotlar", {"json": {"nom": "Anor", "narx": "15000", "tavsif": "Qizil, shirin", "rang": "qizil"}})],
                "out": '''→ POST /mahsulotlar
  body: {"nom": "Olma", "narx": 12000}
← 200
{"nom": "Olma", "narx": 12000.0, "tavsif": null}

→ POST /mahsulotlar
  body: {"nom": "Anor", "narx": "15000", "tavsif": "Qizil, shirin", "rang": "qizil"}
← 200
{"nom": "Anor", "narx": 15000.0, "tavsif": "Qizil, shirin"}''',
                "lines": [(2, "`BaseModel` — Pydantic'ning asosiy klassi. Undan meros olgan har bir klass \"ma'lumot qolipi\" bo'ladi."),
                          (7, "Model — oddiy klass, maydonlar esa tur izohli klass atributlari (Python kursidagi dataclass'ga o'xshaydi)."),
                          (8, "`nom` va `narx` — standart qiymati yo'q, demak **majburiy** maydonlar (query parametrlaridagi qoidaning o'zi)."),
                          (10, "`tavsif` — ixtiyoriy: yuborilmasa `None` bo'ladi."),
                          (14, "Parametr turi — Pydantic modeli. FastAPI shundan bu parametrni body'dan o'qish kerakligini tushunadi."),
                          (15, "Model obyektini to'g'ridan-to'g'ri qaytarish mumkin — FastAPI uni o'zi JSON'ga aylantiradi.")],
            }),
            ("p", "Ikki so'rovda Pydantic qilgan ishlarni sanab chiqamiz:"),
            ("list", [
                "`narx: 12000` (butun son) `float` ga o'girildi — javobda `12000.0`.",
                "`tavsif` yuborilmadi — standart qiymat `null` (`None`) qo'yildi.",
                "Ikkinchi so'rovda `narx` matn (`\"15000\"`) bo'lib keldi, lekin son ko'rinishida bo'lgani uchun o'girildi.",
                "Modelda yo'q `rang` maydoni jimgina tashlab yuborildi — javobda u yo'q.",
            ]),
            ("tip", "Pydantic standart rejimda \"yumshoq\": `\"15000\"` ni songa o'giradi. Qat'iy tekshiruv (faqat haqiqiy son) va ortiqcha maydonlarni taqiqlash ham mumkin — "
                    "bular 11-mavzuda (`Field`) va 82-mavzuda ko'riladi."),
            ("p", "Bundan tashqari FastAPI modelni `/docs` ga ham qo'shadi: endpoint'da namunaviy JSON va pastda **Schemas** bo'limida `Mahsulot` sxemasi paydo bo'ladi. "
                  "Frontend dasturchi nima yuborish kerakligini o'sha yerdan ko'radi."),
            ("summary", [
                "Ko'p yoki murakkab ma'lumot URL'da emas, so'rov tanasida (body) JSON bo'lib yuboriladi.",
                "Body qolipi — `BaseModel` dan meros olgan klass; standart qiymatsiz maydonlar majburiy.",
                "Parametr turi model bo'lsa, FastAPI uni body'dan o'qiydi, o'giradi va tekshiradi.",
                "Modelda yo'q maydonlar standart rejimda tashlab yuboriladi.",
            ]),
        ],
        "exercises": [
            ("Pydantic modeli qaysi klassdan meros oladi?", ["BaseModel"]),
            ("Body odatda qaysi formatda yuboriladi?", ["JSON", "json"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    x: int`\n`    y: int = 5`\n`app = FastAPI()`\n`@app.post(\"/m\")`\n`def f(m: M): return m.x + m.y`\n`print(TestClient(app).post(\"/m\", json={\"x\": 2}).json())`", ["7"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass M(BaseModel):\n    x: int\n    y: int = 5\napp = FastAPI()\n@app.post("/m")\ndef f(m: M): return m.x + m.y\nprint(TestClient(app).post("/m", json={"x": 2}).json())'),
        ],
        "quiz": [
            ("Yangi foydalanuvchini ro'yxatdan o'tkazish ma'lumotlari qayerda yuborilishi kerak?", ["So'rov tanasida (body)", "Query satrida", "Path'da", "Cookie'da"],
             "Ko'p va maxfiy ma'lumot URL'da turmasligi kerak."),
            ("FastAPI parametr body'dan o'qilishini qanday biladi?", ["Parametr turi Pydantic modeli bo'lgani uchun", "Nomi `body` bo'lgani uchun", "Metod POST bo'lgani uchun", "Path'da yo'qligi uchun"],
             "Oddiy tur — query, model — body."),
            ("`narx: float` maydoniga `12000` yuborilsa, javobda?", ["12000.0", "12000", "\"12000\"", "422"], "int float'ga o'giriladi."),
            ("Modelda yo'q maydon yuborilsa (standart rejimda)?", ["Jimgina tashlab yuboriladi", "422", "Modelga qo'shiladi", "500"], "Ortiqcha maydonlar e'tiborsiz."),
            ("`tavsif: str | None = None` maydoni yuborilmasa?", ["None bo'ladi", "422", "\"\" bo'ladi", "Maydon yo'qoladi"], "Ixtiyoriy maydon."),
            ("Modelning sxemasi `/docs` da qayerda ko'rinadi?", ["Schemas bo'limida va endpoint namunasida", "Hech qayerda", "Faqat terminalda", "Faqat /redoc da"], "Avtomatik hujjat."),
        ],
    },
    # ------------------------------------------------------------------ 6.2
    {
        "id": "6.2",
        "title": "Model bilan ishlash: atributlar va model_dump",
        "body": [
            ("p", "Funksiya ichida model — oddiy Python obyekti. Uning maydonlariga nuqta orqali murojaat qilinadi va muharrir (editor) ularni avtomatik taklif qiladi, "
                  "chunki har bir maydonning turi ma'lum. Lug'atga aylantirish uchun `model_dump()` metodi bor."),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Buyurtma(BaseModel):
    nom: str
    narx: float
    soni: int = 1
    soliq: float | None = None


@app.post("/buyurtmalar")
def buyurtma(b: Buyurtma):
    malumot = b.model_dump()
    jami = b.narx * b.soni
    if b.soliq is not None:
        jami += jami * b.soliq / 100
    malumot["jami"] = jami
    return malumot''',
                "http": [("POST", "/buyurtmalar", {"json": {"nom": "Daftar", "narx": 5000, "soni": 3}}),
                         ("POST", "/buyurtmalar", {"json": {"nom": "Ruchka", "narx": 2000, "soni": 5, "soliq": 12}})],
                "out": '''→ POST /buyurtmalar
  body: {"nom": "Daftar", "narx": 5000, "soni": 3}
← 200
{"nom": "Daftar", "narx": 5000.0, "soni": 3, "soliq": null, "jami": 15000.0}

→ POST /buyurtmalar
  body: {"nom": "Ruchka", "narx": 2000, "soni": 5, "soliq": 12}
← 200
{"nom": "Ruchka", "narx": 2000.0, "soni": 5, "soliq": 12.0, "jami": 11200.0}''',
                "lines": [(10, "`soni` standart qiymatli: yuborilmasa 1 dona deb hisoblanadi."),
                          (11, "`soliq` foizda va ixtiyoriy: berilmasa soliq qo'shilmaydi."),
                          (16, "`model_dump()` — modeldagi barcha maydonlardan oddiy lug'at yasaydi. Unga yangi kalit qo'shish mumkin."),
                          (17, "Maydonlarga nuqta orqali murojaat: `b.narx`, `b.soni`. Ular allaqachon to'g'ri turda — `float` va `int`."),
                          (19, "Soliq faqat berilganda qo'shiladi: 10000 + 10000 × 12 / 100 = 11200."),
                          (20, "Hisoblangan qiymatni lug'atga qo'shib, uni javob sifatida qaytaramiz.")],
            }),
            ("warn", "Eski darsliklar va maqolalarda `b.dict()` ko'rinishini uchratasiz. Bu Pydantic v1 usuli; Pydantic v2 da u **eskirgan** (deprecated) — o'rniga `b.model_dump()` ishlatiladi. "
                     "Xuddi shunday `b.json()` o'rniga `b.model_dump_json()`."),
            ("p", "`model_dump()` ning foydali sozlamalari bor. Masalan, faqat mijoz haqiqatan yuborgan maydonlarni olish:"),
            ("code", {
                "code": '''from pydantic import BaseModel


class Buyurtma(BaseModel):
    nom: str
    soni: int = 1
    soliq: float | None = None


b = Buyurtma(nom="Daftar", soliq=12)
print(b.model_dump())
print(b.model_dump(exclude_unset=True))
print(b.model_dump(exclude_none=True))
print(b.model_dump(include={"nom"}))''',
                "out": "{'nom': 'Daftar', 'soni': 1, 'soliq': 12.0}\n{'nom': 'Daftar', 'soliq': 12.0}\n{'nom': 'Daftar', 'soni': 1, 'soliq': 12.0}\n{'nom': 'Daftar'}",
                "lines": [(10, "Modelni FastAPI'siz ham yasash mumkin — kalit so'zli argumentlar bilan. `soni` berilmadi."),
                          (11, "Oddiy holat: barcha maydonlar, standart qiymatlar ham (`soni: 1`)."),
                          (12, "`exclude_unset=True` — faqat aniq berilgan maydonlar. `soni` berilmagani uchun tushib qoldi; 29-mavzuda qisman yangilashda (PATCH) aynan shu kerak bo'ladi."),
                          (13, "`exclude_none=True` — qiymati `None` bo'lgan maydonlarni tashlaydi. Bu yerda `None` yo'q, shuning uchun hammasi qoldi."),
                          (14, "`include` — faqat ko'rsatilgan maydonlar (to'plam ko'rinishida).")],
            }),
            ("summary", [
                "Model maydonlariga nuqta orqali murojaat qilinadi; ular allaqachon kerakli turda.",
                "`model_dump()` — lug'atga aylantirish; eski `.dict()` Pydantic v2 da eskirgan.",
                "`exclude_unset`, `exclude_none`, `include`, `exclude` — lug'atga nima tushishini boshqaradi.",
            ]),
        ],
        "exercises": [
            ("Pydantic v2 da modelni lug'atga aylantiradigan metod nomi? (qavslarsiz)", ["model_dump"]),
            ("Faqat aniq berilgan maydonlarni olish uchun `model_dump` ga qaysi argument beriladi? (`...=True`)", ["exclude_unset", "exclude_unset=True"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    a: int = 1`\n`    b: int = 2`\n`print(M(b=5).model_dump(exclude_unset=True))`", ["{'b': 5}"],
             'from pydantic import BaseModel\nclass M(BaseModel):\n    a: int = 1\n    b: int = 2\nprint(M(b=5).model_dump(exclude_unset=True))'),
        ],
        "quiz": [
            ("`b.dict()` Pydantic v2 da?", ["Eskirgan, `model_dump()` ishlatiladi", "Asosiy usul", "Xato beradi va ishlamaydi", "Faqat FastAPI ichida ishlaydi"], "v1 → v2 o'zgarishi."),
            ("Model maydoniga qanday murojaat qilinadi?", ["`b.narx`", "`b[\"narx\"]`", "`b.get(\"narx\")`", "`narx(b)`"], "Model — obyekt, lug'at emas."),
            ("`exclude_none=True` nima qiladi?", ["Qiymati None maydonlarni tashlaydi", "Berilmagan maydonlarni tashlaydi", "Hammasini tashlaydi", "None'ni 0 ga almashtiradi"],
             "None qiymatlar chiqarilmaydi."),
            ("`soni: int = 1` va body'da `soni` yo'q — `b.soni`?", ["1", "None", "0", "422"], "Standart qiymat."),
            ("Funksiya lug'at qaytarsa, FastAPI uni?", ["JSON'ga aylantiradi", "Matn sifatida yuboradi", "Rad etadi", "Faylga yozadi"], "Avtomatik JSON."),
        ],
    },
    # ------------------------------------------------------------------ 6.3
    {
        "id": "6.3",
        "title": "Body, path va query birga",
        "body": [
            ("p", "Mavjud mahsulotni yangilashda uchala manba ham kerak bo'lishi mumkin: path — **qaysi** mahsulot, body — **yangi** ma'lumotlar, query — qo'shimcha sozlama."),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


@app.put("/mahsulotlar/{mahsulot_id}")
def yangila(mahsulot_id: int, mahsulot: Mahsulot, izoh: str | None = None):
    natija = {"id": mahsulot_id, **mahsulot.model_dump()}
    if izoh:
        natija["izoh"] = izoh
    return natija''',
                "http": [("PUT", "/mahsulotlar/7?izoh=aksiya", {"json": {"nom": "Olma", "narx": 10500}}),
                         ("PUT", "/mahsulotlar/olma", {"json": {"nom": "Olma", "narx": 10500}})],
                "out": '''→ PUT /mahsulotlar/7?izoh=aksiya
  body: {"nom": "Olma", "narx": 10500}
← 200
{"id": 7, "nom": "Olma", "narx": 10500.0, "izoh": "aksiya"}

→ PUT /mahsulotlar/olma
  body: {"nom": "Olma", "narx": 10500}
← 422
{"detail": [{"type": "int_parsing", "loc": ["path", "mahsulot_id"], "msg": "Input should be a valid integer, unable to parse string as an integer", "input": "olma"}]}''',
                "lines": [(12, "`PUT` — mavjud resursni yangi ma'lumot bilan almashtirish metodi (3.3-dars)."),
                          (13, "Uch parametr, uch manba: `mahsulot_id` — path'da bor; `mahsulot` — Pydantic modeli, ya'ni body; `izoh` — oddiy tur, path'da yo'q, ya'ni query."),
                          (14, "`**` — lug'atni boshqa lug'at ichiga yoyish: id va model maydonlari bitta lug'atga yig'iladi.")],
            }),
            ("p", "Ikkinchi so'rovda body to'g'ri bo'lsa ham, path xato — va `loc` aynan `path` ni ko'rsatadi. FastAPI barcha manbalarni tekshiradi va har bir xatoning joyini aniq aytadi."),
            ("h", "Qoidalar jadvali"),
            ("table", [
                ["Funksiya parametri", "FastAPI uni qayerdan o'qiydi", "Xatodagi `loc`"],
                ["Nomi path'da `{...}` ichida", "Path", "`[\"path\", nom]`"],
                ["Oddiy tur (`int`, `str`, `float`, `bool`, ...)", "Query satri", "`[\"query\", nom]`"],
                ["Pydantic modeli", "So'rov tanasi (JSON)", "`[\"body\", maydon]`"],
            ]),
            ("warn", "`GET` so'rovi bilan body yuborish HTTP standartida ma'nosiz deb hisoblanadi: ko'p proksi-serverlar va kutubxonalar uni tashlab yuboradi. "
                     "Ma'lumot olish uchun — `GET` + path/query; yuborish uchun — `POST`/`PUT`/`PATCH` + body."),
            ("summary", [
                "Bitta endpoint'da path, query va body erkin birlashadi.",
                "Manbani parametr turi va path belgilaydi, funksiyadagi tartib emas.",
                "Xato qaysi manbada ekanini `loc` ning birinchi elementi aytadi: `path`, `query` yoki `body`.",
                "Body faqat `POST`, `PUT`, `PATCH` (va kerak bo'lsa `DELETE`) bilan yuboriladi.",
            ]),
        ],
        "exercises": [
            ("`def f(uid: int, m: Model, q: str = \"\")` va path `/x/{uid}` — `q` qayerdan olinadi?", ["query", "query satri", "query satridan"]),
            ("Body xatosida `loc` ning birinchi elementi nima bo'ladi?", ["body"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    n: int`\n`app = FastAPI()`\n`@app.put(\"/a/{i}\")`\n`def f(i: int, m: M, k: int = 1): return i + m.n * k`\n`print(TestClient(app).put(\"/a/1?k=3\", json={\"n\": 2}).json())`", ["7"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass M(BaseModel):\n    n: int\napp = FastAPI()\n@app.put("/a/{i}")\ndef f(i: int, m: M, k: int = 1): return i + m.n * k\nprint(TestClient(app).put("/a/1?k=3", json={"n": 2}).json())'),
        ],
        "quiz": [
            ("`@app.put(\"/u/{uid}\")`, `def f(uid: int, u: User, xabar: bool = False)` — `u` qayerdan?", ["Body", "Query", "Path", "Header"], "Pydantic modeli — body."),
            ("Ma'lumot olish uchun body bilan GET yuborish?", ["Tavsiya etilmaydi — proksi va kutubxonalar tashlab yuborishi mumkin", "Eng to'g'ri usul", "Majburiy", "Faqat FastAPI'da ishlaydi"],
             "GET — path va query bilan."),
            ("`**model.model_dump()` nima qiladi?", ["Lug'atni boshqa lug'at ichiga yoyadi", "Modelni o'chiradi", "JSON matn yasaydi", "Xato beradi"], "Lug'atlarni birlashtirish."),
            ("Path xato, body to'g'ri — javob?", ["422, loc: [\"path\", ...]", "200", "422, loc: [\"body\", ...]", "404"], "Har bir manba tekshiriladi."),
            ("Funksiyadagi parametrlar tartibi manbaga ta'sir qiladimi?", ["Yo'q", "Ha, birinchisi doim path", "Ha, oxirgisi doim body", "Faqat PUT da"], "Tur va path belgilaydi."),
        ],
    },
    # ------------------------------------------------------------------ 6.4
    {
        "id": "6.4",
        "title": "Body xatolarini o'qish va mavzu xulosasi",
        "body": [
            ("p", "Body bilan ishlaganda mijoz xato qilishi mumkin bo'lgan joylar ko'p: maydonni unutish, noto'g'ri tur, umuman JSON yubormaslik. "
                  "Har biriga FastAPI 422 qaytaradi, lekin `type` va `loc` har xil — ularni o'qishni o'rgansangiz, xatoni bir qarashda topasiz."),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float


@app.post("/mahsulotlar")
def yarat(mahsulot: Mahsulot):
    return mahsulot''',
                "http": [("POST", "/mahsulotlar", {"json": {"nom": "Olma"}}),
                         ("POST", "/mahsulotlar", {"json": {"nom": "Olma", "narx": "arzon"}}),
                         ("POST", "/mahsulotlar", {"content": "salom"}),
                         ("POST", "/mahsulotlar")],
                "out": '''→ POST /mahsulotlar
  body: {"nom": "Olma"}
← 422
{"detail": [{"type": "missing", "loc": ["body", "narx"], "msg": "Field required", "input": {"nom": "Olma"}}]}

→ POST /mahsulotlar
  body: {"nom": "Olma", "narx": "arzon"}
← 422
{"detail": [{"type": "float_parsing", "loc": ["body", "narx"], "msg": "Input should be a valid number, unable to parse string as a number", "input": "arzon"}]}

→ POST /mahsulotlar
  body (JSON emas): salom
← 422
{"detail": [{"type": "model_attributes_type", "loc": ["body"], "msg": "Input should be a valid dictionary or object to extract fields from", "input": "salom"}]}

→ POST /mahsulotlar
← 422
{"detail": [{"type": "missing", "loc": ["body"], "msg": "Field required", "input": null}]}''',
                "lines": [(8, "Ikkala maydon ham majburiy — shuning uchun birinchi so'rovda `narx` yo'qligi xato."),
                          (13, "Funksiya to'rt so'rovning hech birida chaqirilmaydi: hamma xato undan oldin ushlanadi.")],
            }),
            ("table", [
                ["So'rov", "`type`", "`loc`", "Ma'nosi"],
                ["`narx` yo'q", "`missing`", "`[\"body\", \"narx\"]`", "Majburiy maydon yuborilmagan; `input` — kelgan butun obyekt"],
                ["`narx: \"arzon\"`", "`float_parsing`", "`[\"body\", \"narx\"]`", "Maydon bor, lekin songa o'girib bo'lmadi"],
                ["Oddiy matn", "`model_attributes_type`", "`[\"body\"]`", "Body JSON obyekt emas — maydon ajratib bo'lmaydi"],
                ["Body umuman yo'q", "`missing`", "`[\"body\"]`", "Butun body majburiy, lekin kelmadi"],
            ]),
            ("tip", "`loc` da ikki element bo'lsa (`[\"body\", \"narx\"]`), muammo aniq bir maydonda. Bitta element bo'lsa (`[\"body\"]`), muammo butun body'da — "
                    "odatda frontend JSON o'rniga boshqa narsa yuborgan yoki `Content-Type: application/json` sarlavhasini qo'ymagan."),
            ("p", "Bir nechta maydonda xato bo'lsa, FastAPI ularni **bittada** qaytaradi — `detail` ro'yxatida har bir xato alohida element. "
                  "Mijoz birinchisini tuzatib, keyingisini kutib o'tirmaydi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Body qolipi", "`class Mahsulot(BaseModel): nom: str; narx: float`"],
                ["Ixtiyoriy maydon", "`tavsif: str | None = None`"],
                ["Body'ni qabul qilish", "`def f(m: Mahsulot)`"],
                ["Lug'atga aylantirish", "`m.model_dump()` (eski `.dict()` emas)"],
                ["Path + body + query", "`def f(id: int, m: Mahsulot, q: str | None = None)`"],
            ]),
            ("summary", [
                "Body xatolari ham 422; `type` — nima bo'ldi, `loc` — qayerda.",
                "`[\"body\", maydon]` — bitta maydonda muammo; `[\"body\"]` — butun body'da.",
                "Bir nechta xato bitta javobda, `detail` ro'yxatida qaytadi.",
                "Keyingi mavzularda maydonlarga chegaralar (`Field`), ichma-ich modellar va misol ma'lumotlar qo'shamiz.",
            ]),
        ],
        "exercises": [
            ("Majburiy body maydoni yuborilmasa, xato turi (`type`) nima?", ["missing"]),
            ("Body JSON obyekt emas (oddiy matn) bo'lsa, `loc` nechta elementdan iborat bo'ladi? (son bilan)", ["1"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class M(BaseModel):`\n`    a: int`\n`    b: int`\n`app = FastAPI()`\n`@app.post(\"/m\")`\n`def f(m: M): return m`\n`print(len(TestClient(app).post(\"/m\", json={}).json()[\"detail\"]))`", ["2"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass M(BaseModel):\n    a: int\n    b: int\napp = FastAPI()\n@app.post("/m")\ndef f(m: M): return m\nprint(len(TestClient(app).post("/m", json={}).json()["detail"]))'),
        ],
        "quiz": [
            ("`loc: [\"body\", \"narx\"]`, `type: float_parsing` — muammo?", ["`narx` maydoni songa o'girilmadi", "`narx` yuborilmagan", "Body yo'q", "Server xatosi"], "parsing — o'girish xatosi."),
            ("`loc: [\"body\"]` (bitta element) odatda nimani bildiradi?", ["Butun body'da muammo (JSON emas yoki yo'q)", "Bitta maydon xato", "Path xato", "Query xato"],
             "Maydon nomi yo'q — butun body."),
            ("Ikki maydon xato bo'lsa, javobda nechta xato qaytadi?", ["Ikkalasi bitta javobda", "Faqat birinchisi", "Faqat oxirgisi", "Hech biri, faqat 500"], "`detail` — ro'yxat."),
            ("Body xatosida funksiya chaqiriladimi?", ["Yo'q", "Ha", "Yarmigacha", "Faqat GET da"], "Tekshiruv funksiyadan oldin."),
            ("Frontend JSON yuborsa-yu `loc: [\"body\"]` xatosi chiqsa, nimani tekshirish kerak?", ["`Content-Type: application/json` sarlavhasi va JSON formati", "Server portini",
                                                                                                 "Python versiyasini", "Brauzer keshini"],
             "Server body'ni JSON deb taniy olmagan."),
        ],
    },
]

HOMEWORK = [
    "1) `Talaba` modeli: `ism` (majburiy), `yosh` (`int`, majburiy), `guruh` (ixtiyoriy). `POST /talabalar` uni qabul qilib, `model_dump()` ga `\"qabul_qilindi\": True` qo'shib qaytarsin.",
    "2) Shu endpoint'ga ataylab to'rt xil xato so'rov yuboring (maydonsiz, noto'g'ri tur, JSON emas, bo'sh body) va har biri uchun `type` va `loc` ni jadvalga yozing.",
    "3) `PUT /talabalar/{talaba_id}?xabar_yubor=true` — path, body va query birga. `/docs` da sinang va qaysi parametr qayerda ko'rsatilganiga e'tibor bering.",
]

EXTRA = [
    ("Pydantic modeli turidagi parametr qayerdan o'qiladi?", ["So'rov tanasidan", "Query satridan", "Path'dan", "Header'dan"], "Model — body."),
    ("Pydantic v2 da `.dict()` o'rniga?", ["`.model_dump()`", "`.to_dict()`", "`.as_dict()`", "`.json()`"], "v2 nomlari `model_` bilan boshlanadi."),
    ("`narx: float` ga `\"15000\"` yuborilsa (standart rejim)?", ["15000.0 ga o'giriladi", "422", "Matn bo'lib qoladi", "500"], "Son ko'rinishidagi matn o'giriladi."),
    ("Majburiy body maydoni yo'q bo'lsa?", ["422 missing", "200", "None qo'yiladi", "404"], "Standart qiymatsiz maydon majburiy."),
    ("Ma'lumot yaratish uchun qaysi metod + manba?", ["POST + body", "GET + body", "GET + path", "DELETE + query"], "Yaratish — POST va body."),
]
