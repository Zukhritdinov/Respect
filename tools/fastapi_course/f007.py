"""7-mavzu: Query validatsiyalari (FastAPI hujjati: Query Parameters and String Validations).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Query Parameters and String Validations),
Pydantic v2 hujjati (AfterValidator). Eskirgan joylar: `regex=` → `pattern=`; `q: str = Query(None)` → `Annotated`.
Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 7,
    "group": "1-qism: Asoslar",
    "title": "Query validatsiyalari",
    "emoji": "🔍",
    "description": "Query() va Annotated: matn uzunligi, pattern, majburiy parametrlar, bir nechta qiymatli ro'yxat, hujjat uchun metadata, alias, deprecated va o'z tekshiruvingiz.",
}

LESSONS = [
    # ------------------------------------------------------------------ 7.1
    {
        "id": "7.1",
        "title": "Query() va Annotated: uzunlik chegarasi",
        "body": [
            ("p", "5-mavzuda tur izohi faqat \"bu matnmi, sonmi?\" degan savolga javob berishini ko'rdik. Lekin real hayotda ko'proq talab bo'ladi: "
                  "qidiruv so'zi kamida 3 harf bo'lsin (bitta harf bilan qidirish bazani behuda yuklaydi), 50 harfdan oshmasin, faqat lotin harflaridan iborat bo'lsin..."),
            ("p", "Bunday qo'shimcha qoidalar `Query()` bilan yoziladi va tur izohi bilan birga `Annotated` ichiga joylanadi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/kitoblar")
def kitoblar(soz: Annotated[str | None, Query(min_length=3, max_length=10)] = None):
    if soz is None:
        return {"natija": "hamma kitoblar"}
    return {"natija": f"'{soz}' bo'yicha qidiruv"}''',
                "http": [("GET", "/kitoblar"), ("GET", "/kitoblar?soz=sarob"), ("GET", "/kitoblar?soz=ab"), ("GET", "/kitoblar?soz=otkankunlar")],
                "out": '''→ GET /kitoblar
← 200
{"natija": "hamma kitoblar"}

→ GET /kitoblar?soz=sarob
← 200
{"natija": "'sarob' bo'yicha qidiruv"}

→ GET /kitoblar?soz=ab
← 422
{"detail": [{"type": "string_too_short", "loc": ["query", "soz"], "msg": "String should have at least 3 characters", "input": "ab", "ctx": {"min_length": 3}}]}

→ GET /kitoblar?soz=otkankunlar
← 422
{"detail": [{"type": "string_too_long", "loc": ["query", "soz"], "msg": "String should have at most 10 characters", "input": "otkankunlar", "ctx": {"max_length": 10}}]}''',
                "lines": [(1, "`Annotated` — Python'ning standart vositasi: tur izohiga qo'shimcha ma'lumot \"yopishtirish\" imkonini beradi."),
                          (3, "`Query` — FastAPI'dan import qilinadi. U \"bu query parametri va mana uning qoidalari\" degan belgi."),
                          (9, "`Annotated[tur, qo'shimcha]`: birinchi element — oddiy tur izohi, ikkinchisi — FastAPI uchun qoidalar. `= None` esa avvalgidek parametrni ixtiyoriy qiladi."),
                          (10, "Qoidalar faqat qiymat **berilganda** tekshiriladi. Berilmasa — `None`, va bu ruxsat etilgan.")],
            }),
            ("p", "Xato javobida yangi maydon paydo bo'ldi: `ctx` (context — kontekst). U qaysi chegara buzilganini mashina o'qiy oladigan ko'rinishda beradi: `{\"min_length\": 3}`. "
                  "Frontend undan foydalanuvchiga \"kamida 3 ta harf kiriting\" degan xabar yasashi mumkin."),
            ("h", "Nega aynan Annotated?"),
            ("p", "Eski kodlarda (va eski darsliklarda) xuddi shu narsa boshqacha yozilgan. Ikkalasi hozir ham ishlaydi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/eski")
def eski(soz: str | None = Query(default=None, max_length=5)):
    return soz


print(TestClient(app).get("/eski?soz=salomlar").json()["detail"][0]["type"])''',
                "out": "string_too_long",
                "lines": [(8, "Eski uslub: `Query(...)` standart qiymat o'rnida turadi va standart qiymatning o'zi `default=` ichiga yashiringan.")],
            }),
            ("table", [
                ["", "Eski: `= Query(default=None, ...)`", "Yangi: `Annotated[..., Query(...)] = None`"],
                ["Standart qiymat", "`Query` ichida yashiringan", "Odatdagidek `=` dan keyin — ko'rinib turadi"],
                ["Funksiyani FastAPI'siz chaqirish", "Standart qiymat o'rniga `Query` obyekti tushadi", "Oddiy Python funksiyasidek ishlaydi"],
                ["FastAPI hujjati tavsiyasi", "Eskirgan uslub", "**Tavsiya etiladi**"],
            ]),
            ("tip", "Bu kursda bundan buyon faqat `Annotated` uslubidan foydalanamiz. Eski uslubni boshqa loyihalarda uchratsangiz, ma'nosi bir xil ekanini bilasiz."),
            ("summary", [
                "Qo'shimcha qoidalar: `Annotated[tur, Query(...)]`.",
                "`min_length`, `max_length` — matn uzunligi chegaralari.",
                "Ixtiyoriylikni avvalgidek `= None` belgilaydi; qoidalar faqat qiymat berilganda tekshiriladi.",
                "Xatodagi `ctx` — buzilgan chegaraning qiymati.",
                "Eski `= Query(default=...)` uslubi ishlaydi, lekin `Annotated` tavsiya etiladi.",
            ]),
        ],
        "exercises": [
            ("Matnning eng kam uzunligini belgilaydigan `Query` argumenti nomi?", ["min_length"]),
            ("Qo'shimcha qoidalarni tur izohiga biriktiradigan `typing` vositasi nomi?", ["Annotated"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(s: Annotated[str, Query(max_length=3)] = \"abc\"): return s`\n`print(TestClient(app).get(\"/x?s=abcd\").status_code)`", ["422"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(s: Annotated[str, Query(max_length=3)] = "abc"): return s\nprint(TestClient(app).get("/x?s=abcd").status_code)'),
        ],
        "quiz": [
            ("`Annotated[str | None, Query(min_length=3)] = None` — parametr berilmasa?", ["`None`, xatosiz", "422 string_too_short", "422 missing", "Bo'sh matn"], "Qoidalar faqat qiymat berilganda."),
            ("`?soz=ab`, `min_length=3` — xato turi?", ["string_too_short", "missing", "string_too_long", "value_error"], "Qisqa matn."),
            ("Xato javobidagi `ctx` nima beradi?", ["Buzilgan chegara qiymatini (masalan min_length: 3)", "Server vaqtini", "So'rov sarlavhalarini", "Stack trace"], "Kontekst."),
            ("Nega `Annotated` uslubi tavsiya etiladi?", ["Standart qiymat ko'rinib turadi va funksiya oddiy Python'dek ishlaydi", "Tezroq ishlaydi", "Majburiy sintaksis", "Eski uslub ishlamaydi"],
             "Ikkalasi ishlaydi, lekin Annotated aniqroq."),
            ("`Query` qayerdan import qilinadi?", ["fastapi", "typing", "pydantic", "starlette.query"], "`from fastapi import Query`."),
        ],
    },
    # ------------------------------------------------------------------ 7.2
    {
        "id": "7.2",
        "title": "pattern va majburiy parametrlar",
        "body": [
            ("p", "Uzunlik yetmaydi, matnning **ko'rinishi** ham muhim bo'lgan holatlar bor: telefon raqami, mahsulot kodi, faqat kichik lotin harflari. "
                  "Buning uchun `pattern` argumentiga **muntazam ifoda** (regular expression, regex) beriladi (Python kursi, 23-mavzu)."),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/mahsulot")
def mahsulot(kod: Annotated[str, Query(pattern=r"^[A-Z]{2}-\\d{3}$")]):
    return {"kod": kod}''',
                "http": [("GET", "/mahsulot?kod=AB-123"), ("GET", "/mahsulot?kod=ab-123"), ("GET", "/mahsulot")],
                "out": '''→ GET /mahsulot?kod=AB-123
← 200
{"kod": "AB-123"}

→ GET /mahsulot?kod=ab-123
← 422
{"detail": [{"type": "string_pattern_mismatch", "loc": ["query", "kod"], "msg": "String should match pattern '^[A-Z]{2}-\\\\d{3}$'", "input": "ab-123", "ctx": {"pattern": "^[A-Z]{2}-\\\\d{3}$"}}]}

→ GET /mahsulot
← 422
{"detail": [{"type": "missing", "loc": ["query", "kod"], "msg": "Field required", "input": null}]}''',
                "lines": [(9, "Andoza: `^` — boshi, `[A-Z]{2}` — ikkita katta harf, `-` — chiziqcha, `\\d{3}` — uchta raqam, `$` — oxiri. `r\"...\"` — xom satr, `\\` belgisi o'zgarmasin uchun. Standart qiymat yo'q — demak parametr **majburiy**.")],
            }),
            ("p", "Xato xabarida `\\\\d` ko'rinishi sizni chalg'itmasin: JSON ichida `\\` belgisining o'zi `\\\\` deb yoziladi. Andoza aslida `^[A-Z]{2}-\\d{3}$`."),
            ("tip", "`^` va `$` ni unutmang. Ularsiz `[A-Z]{2}-\\d{3}` andozasi `xxAB-123yy` ga ham mos keladi, chunki andoza matnning **istalgan joyidan** topilsa yetarli."),
            ("warn", "Eski kodlarda `Query(regex=\"...\")` uchraydi. Bu argument **eskirgan**: FastAPI hozir ham uni qabul qiladi, lekin \"`regex` has been deprecated, please use `pattern` instead\" "
                     "ogohlantirishini chiqaradi. Bundan ham xavflisi: SQLModel'ning `Field(regex=...)` argumenti umuman tekshirmaydi — jimgina e'tiborsiz qoldiriladi (42-mavzuda ko'ramiz). Har doim `pattern=` yozing."),
            ("h", "Majburiy parametr: eski `...` belgisi"),
            ("p", "Ba'zi darsliklarda majburiy parametr `Query(default=...)` yoki `Query(...)` deb yozilgan — bu yerda `...` (Ellipsis) \"standart qiymat yo'q\" degani. "
                  "`Annotated` bilan bunga hojat yo'q: standart qiymat yozmaslikning o'zi yetarli."),
            ("table", [
                ["Maqsad", "Yozilishi"],
                ["Majburiy", "`kod: Annotated[str, Query(pattern=...)]`"],
                ["Ixtiyoriy (`None`)", "`kod: Annotated[str | None, Query(pattern=...)] = None`"],
                ["Standart qiymatli", "`kod: Annotated[str, Query(pattern=...)] = \"AA-000\"`"],
                ["Majburiy, lekin `None` ham ruxsat", "`kod: Annotated[str | None, Query()]` — mijoz parametrni yuborishi shart"],
            ]),
            ("summary", [
                "`pattern=r\"^...$\"` — matn ko'rinishini muntazam ifoda bilan tekshirish.",
                "`^` va `$` — butun matn andozaga mos kelishi uchun.",
                "`regex=` eskirgan; SQLModel'da esa umuman ishlamaydi — faqat `pattern=`.",
                "Majburiylikni standart qiymatning yo'qligi belgilaydi; `...` ga hojat yo'q.",
            ]),
        ],
        "exercises": [
            ("Matnni muntazam ifoda bilan tekshiradigan `Query` argumenti nomi? (yangi nom)", ["pattern"]),
            ("Andozada \"matn boshi\" qaysi belgi bilan belgilanadi?", ["^"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(t: Annotated[str, Query(pattern=r\"^\\d+$\")]): return t`\n`print(TestClient(app).get(\"/x?t=12a\").json()[\"detail\"][0][\"type\"])`", ["string_pattern_mismatch"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(t: Annotated[str, Query(pattern=r"^\\d+$")]): return t\nprint(TestClient(app).get("/x?t=12a").json()["detail"][0]["type"])'),
        ],
        "quiz": [
            ("`Query(regex=\"^a\")` bugun?", ["Ishlaydi, lekin eskirgan — `pattern` ishlatish kerak", "Asosiy usul", "Xato beradi", "Tekshirmaydi"], "Deprecation ogohlantirishi chiqadi."),
            ("`pattern=r\"[0-9]{3}\"` (^ va $ siz) — `\"ab123cd\"` o'tadimi?", ["Ha, chunki andoza matn ichida topiladi", "Yo'q", "Faqat raqamlar bo'lsa", "422 missing"], "To'liq moslik uchun ^ va $."),
            ("`kod: Annotated[str, Query(pattern=...)]` (standart qiymatsiz) — berilmasa?", ["422 missing", "None", "Bo'sh matn", "200"], "Majburiy."),
            ("SQLModel `Field(regex=...)` bilan nima bo'ladi?", ["Tekshiruv jimgina ishlamaydi", "To'g'ri tekshiradi", "Server ishga tushmaydi", "422 qaytaradi"], "Shuning uchun `pattern=`."),
            ("`Query(...)` dagi `...` nimani anglatadi?", ["Standart qiymat yo'q — majburiy (eski yozuv)", "Istalgan qiymat", "Ro'yxat", "Xato"], "Ellipsis."),
        ],
    },
    # ------------------------------------------------------------------ 7.3
    {
        "id": "7.3",
        "title": "Bir nechta qiymat: ro'yxat",
        "body": [
            ("p", "Kurslarni bir nechta teg bo'yicha filtrlash kerak bo'lsin: `python` **va** `web`. URL'da bu bitta parametrni takrorlash bilan yoziladi: `/kurslar?teg=python&teg=web`. "
                  "FastAPI barcha qiymatlarni ro'yxatga yig'ib berishi uchun parametr turi `list[str]` bo'lishi va `Query()` bilan belgilanishi kerak."),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/kurslar")
def kurslar(teg: Annotated[list[str], Query()] = ["python", "web"]):
    return {"teglar": teg, "soni": len(teg)}''',
                "http": [("GET", "/kurslar?teg=api&teg=sql&teg=docker"), ("GET", "/kurslar?teg=api"), ("GET", "/kurslar")],
                "out": '''→ GET /kurslar?teg=api&teg=sql&teg=docker
← 200
{"teglar": ["api", "sql", "docker"], "soni": 3}

→ GET /kurslar?teg=api
← 200
{"teglar": ["api"], "soni": 1}

→ GET /kurslar
← 200
{"teglar": ["python", "web"], "soni": 2}''',
                "lines": [(9, "`list[str]` — matnlar ro'yxati. `Query()` majburiy: usiz FastAPI ro'yxatni query'dan emas, boshqa joydan qidiradi (quyida). Standart qiymat — ikki tegli ro'yxat."),
                          (10, "`teg` funksiyaga allaqachon tayyor Python ro'yxati bo'lib keladi — bitta qiymat bo'lsa ham.")],
            }),
            ("h", "Query() ni unutsangiz nima bo'ladi?"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/kurslar")
def kurslar(teg: list[str] | None = None):
    return teg


print(TestClient(app).get("/kurslar?teg=api&teg=sql").json())''',
                "out": "None",
                "lines": [(8, "`Query()` yo'q. FastAPI qoidasi: oddiy tur (`str`, `int`) — query, lekin `list` kabi murakkab tur — **body**. Parametr body'dan kutiladi."),
                          (12, "Query'da ikkita qiymat bor, lekin funksiya ularni ko'rmaydi: body bo'sh, shuning uchun `None`. Xato ham chiqmaydi — eng yomon turdagi jim xato.")],
            }),
            ("warn", "Ro'yxatli query parametrini doim `Annotated[list[...], Query()]` deb yozing. `/docs` da ham farqni ko'rasiz: `Query()` bilan parametr query bo'limida, usiz — body bo'limida turadi."),
            ("p", "Ro'yxat elementlari ham tur bo'yicha tekshiriladi: `Annotated[list[int], Query()]` va `?id=1&id=ikki` — 422, `loc` esa `[\"query\", \"id\", 1]` bo'ladi (ikkinchi element, indeks 1)."),
            ("summary", [
                "Bitta parametrni takrorlash (`?teg=a&teg=b`) — ro'yxat yuborish usuli.",
                "Tur: `Annotated[list[str], Query()]`; `Query()` shart, aks holda parametr body'dan kutiladi.",
                "Standart qiymat ro'yxat bo'lishi mumkin; elementlar ham tur bo'yicha tekshiriladi.",
            ]),
        ],
        "exercises": [
            ("URL'da `teg` parametriga ikki qiymat qanday yuboriladi? (`?` dan keyingi qism, qiymatlar: a va b)", ["teg=a&teg=b"]),
            ("Ro'yxatli query parametri uchun `Annotated` ichida tur izohidan tashqari nima bo'lishi shart?", ["Query()", "Query"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(n: Annotated[list[int], Query()] = []): return sum(n)`\n`print(TestClient(app).get(\"/x?n=2&n=5&n=10\").json())`", ["17"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(n: Annotated[list[int], Query()] = []): return sum(n)\nprint(TestClient(app).get("/x?n=2&n=5&n=10").json())'),
        ],
        "quiz": [
            ("`teg: Annotated[list[str], Query()]` va `?teg=a&teg=b` — `teg`?", ["[\"a\", \"b\"]", "\"b\"", "\"a,b\"", "422"], "Takrorlangan qiymatlar ro'yxatga yig'iladi."),
            ("`teg: list[str] | None = None` (`Query` siz) va `?teg=a` — `teg`?", ["None — parametr body'dan kutiladi", "[\"a\"]", "\"a\"", "422"], "Jim xato."),
            ("`?teg=a` (bitta qiymat), tur `list[str]` bilan `Query()` — `teg`?", ["[\"a\"]", "\"a\"", "None", "422"], "Bitta element bo'lsa ham ro'yxat."),
            ("`list[int]` va `?id=1&id=x` — `loc`?", ["[\"query\", \"id\", 1]", "[\"query\", \"id\"]", "[\"body\", \"id\"]", "[\"id\", 0]"], "Xato ikkinchi elementda."),
            ("Ro'yxat query parametri `/docs` da qayerda ko'rinishi kerak?", ["Parameters (query) bo'limida", "Request body bo'limida", "Ko'rinmaydi", "Headers bo'limida"], "Body'da bo'lsa — Query() unutilgan."),
        ],
    },
    # ------------------------------------------------------------------ 7.4
    {
        "id": "7.4",
        "title": "Metadata, alias, deprecated va o'z tekshiruvingiz",
        "body": [
            ("p", "`Query()` faqat tekshirish uchun emas, **hujjat** uchun ham ishlatiladi. Siz yozgan tavsiflar `/docs` da va OpenAPI sxemasida paydo bo'ladi — "
                  "frontend dasturchi parametr nimaga kerakligini sizdan so'rab o'tirmaydi."),
            ("code", {
                "code": '''import json
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/kitoblar")
def kitoblar(
    soz: Annotated[str | None, Query(title="Qidiruv", description="Kitob nomidan qidiriladi")] = None,
    q: Annotated[str | None, Query(deprecated=True)] = None,
    ichki: Annotated[str | None, Query(include_in_schema=False)] = None,
):
    return [soz, q, ichki]


sxema = TestClient(app).get("/openapi.json").json()
for p in sxema["paths"]["/kitoblar"]["get"]["parameters"]:
    print(p["name"], "|", p.get("description"), "| eskirgan:", p.get("deprecated", False))''',
                "out": "soz | Kitob nomidan qidiriladi | eskirgan: False\nq | None | eskirgan: True",
                "lines": [(12, "`title` va `description` — hujjat uchun nom va tavsif. Tekshiruvga ta'sir qilmaydi."),
                          (13, "`deprecated=True` — \"bu parametr eskirgan, yangisiga o'ting\". U ishlashda davom etadi, lekin `/docs` da ustidan chizilgan holda ko'rinadi."),
                          (14, "`include_in_schema=False` — parametr ishlaydi, lekin hujjatda umuman ko'rinmaydi (ichki yoki sinov parametrlari uchun)."),
                          (19, "OpenAPI sxemasini o'zimiz o'qiymiz (3.2-darsdagi kabi) va har bir parametrning hujjatdagi ko'rinishini chiqaramiz."),
                          (21, "Natijada faqat ikkita parametr: `ichki` sxemada yo'q.")],
            }),
            ("h", "alias: Python'da bo'lmaydigan nom"),
            ("p", "Ba'zan URL'dagi parametr nomi Python o'zgaruvchisi bo'la olmaydi, masalan `qidiruv-sozi` (chiziqcha minus amali hisoblanadi). Bunda `alias` yordam beradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/qidiruv")
def qidiruv(qidiruv_sozi: Annotated[str, Query(alias="qidiruv-sozi")]):
    return {"soz": qidiruv_sozi}''',
                "http": [("GET", "/qidiruv?qidiruv-sozi=fastapi"), ("GET", "/qidiruv?qidiruv_sozi=fastapi")],
                "out": '''→ GET /qidiruv?qidiruv-sozi=fastapi
← 200
{"soz": "fastapi"}

→ GET /qidiruv?qidiruv_sozi=fastapi
← 422
{"detail": [{"type": "missing", "loc": ["query", "qidiruv-sozi"], "msg": "Field required", "input": null}]}''',
                "lines": [(9, "Python ichida nom `qidiruv_sozi`, URL'da esa `qidiruv-sozi`. Alias berilgandan keyin URL'da **faqat** alias ishlaydi — ikkinchi so'rov shuni ko'rsatadi.")],
            }),
            ("h", "O'z tekshiruvingiz: AfterValidator"),
            ("p", "Tayyor argumentlar yetmasa, oddiy funksiya yozib, uni Pydantic'ning `AfterValidator` i bilan ulash mumkin. Funksiya qiymatni qaytaradi yoki `ValueError` ko'taradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI
from pydantic import AfterValidator

app = FastAPI()


def kod_tekshir(qiymat: str) -> str:
    if not qiymat.startswith(("isbn-", "imdb-")):
        raise ValueError("Kod isbn- yoki imdb- bilan boshlanishi kerak")
    return qiymat


@app.get("/manba")
def manba(kod: Annotated[str, AfterValidator(kod_tekshir)]):
    return {"kod": kod}''',
                "http": [("GET", "/manba?kod=isbn-978"), ("GET", "/manba?kod=abc")],
                "out": '''→ GET /manba?kod=isbn-978
← 200
{"kod": "isbn-978"}

→ GET /manba?kod=abc
← 422
{"detail": [{"type": "value_error", "loc": ["query", "kod"], "msg": "Value error, Kod isbn- yoki imdb- bilan boshlanishi kerak", "input": "abc", "ctx": {"error": {}}}]}''',
                "lines": [(9, "Tekshiruvchi — oddiy funksiya: qiymatni oladi, to'g'ri bo'lsa qaytaradi (xohlasa o'zgartirib)."),
                          (10, "`startswith` ga kortej berilsa, \"shulardan birortasi bilan boshlanadimi\" deb tekshiriladi."),
                          (11, "`ValueError` xabari 422 javobining `msg` maydoniga tushadi (\"Value error, \" so'zlari bilan)."),
                          (16, "`AfterValidator` — Pydantic tur tekshiruvidan **keyin** chaqiriladi: funksiyaga allaqachon `str` keladi.")],
            }),
            ("summary", [
                "`title`, `description` — hujjat uchun; `deprecated=True` — eskirgan deb belgilash; `include_in_schema=False` — hujjatdan yashirish.",
                "`alias=\"nom-chiziqcha\"` — URL'dagi nom Python'dagidan farq qilganda; URL'da faqat alias ishlaydi.",
                "`AfterValidator(funksiya)` — o'z qoidangiz; `ValueError` → 422 `value_error`.",
            ]),
        ],
        "exercises": [
            ("URL'dagi `sort-by` nomini Python'dagi `sort_by` ga bog'lash uchun `Query` ning qaysi argumenti ishlatiladi?", ["alias"]),
            ("Parametrni hujjatda eskirgan deb belgilash uchun `Query(...=True)`?", ["deprecated", "deprecated=True"]),
            ("O'z tekshiruv funksiyasida noto'g'ri qiymat uchun qaysi xato ko'tariladi?", ["ValueError"]),
        ],
        "quiz": [
            ("`description` argumenti tekshiruvga ta'sir qiladimi?", ["Yo'q, faqat hujjat uchun", "Ha, matnni tekshiradi", "Uzunlikni cheklaydi", "Parametrni majburiy qiladi"], "Metadata."),
            ("`deprecated=True` parametr bilan so'rov yuborilsa?", ["Ishlaydi, faqat hujjatda eskirgan deb ko'rinadi", "422", "410 Gone", "Server xato beradi"], "Ogohlantirish, taqiq emas."),
            ("`alias=\"qidiruv-sozi\"` dan keyin `?qidiruv_sozi=x`?", ["422 missing", "200", "Ikkalasi ishlaydi", "404"], "Faqat alias nomi."),
            ("`include_in_schema=False` nima qiladi?", ["Parametrni hujjatdan yashiradi, lekin u ishlaydi", "Parametrni o'chiradi", "Majburiy qiladi", "Eskirgan qiladi"], "Yashirin parametr."),
            ("`AfterValidator` qachon chaqiriladi?", ["Pydantic tur tekshiruvidan keyin", "Undan oldin", "Javob qaytgandan keyin", "Server ishga tushganda"], "Funksiyaga allaqachon to'g'ri tur keladi."),
            ("`ValueError(\"X\")` 422 javobida qanday ko'rinadi?", ["msg: \"Value error, X\"", "msg: \"X\"", "500", "type: missing"], "Pydantic prefiks qo'shadi."),
        ],
    },
]

HOMEWORK = [
    "1) `GET /talabalar` — `ism` (ixtiyoriy, 2–30 harf), `guruh` (majburiy, andoza `^[A-Z]{2}-\\d{2}$`, masalan `IT-21`) va `fan` (ro'yxat, `Query()` bilan) query parametrlari. Har biriga noto'g'ri qiymat yuborib, 422 dagi `type` va `ctx` ni yozing.",
    "2) `fan` parametridagi `Query()` ni olib tashlang va `/docs` da nima o'zgarganini, so'rov natijasi qanday bo'lganini izohlang.",
    "3) `AfterValidator` bilan telefon raqamini tekshiring: `+998` bilan boshlanib, jami 13 belgidan iborat bo'lsin.",
]

EXTRA = [
    ("Query qoidalarini tur izohiga biriktirishning tavsiya etilgan usuli?", ["`Annotated[str, Query(...)]`", "`str = Query(...)`", "`Query[str]`", "`@query` dekoratori"], "Annotated."),
    ("`regex=` o'rniga?", ["`pattern=`", "`re=`", "`match=`", "`format=`"], "`regex` eskirgan."),
    ("Ro'yxatli query parametrida `Query()` unutilsa?", ["Parametr body'dan kutiladi va query qiymatlari ko'rinmaydi", "Hammasi ishlaydi", "Server ishga tushmaydi", "422"], "Jim xato."),
    ("`min_length=3` va `?soz=ab` — xato turi?", ["string_too_short", "missing", "value_error", "int_parsing"], "Qisqa matn."),
    ("`alias` nimaga kerak?", ["URL'dagi nom Python nomidan farq qilganda", "Parametrni yashirish uchun", "Turini o'zgartirish uchun", "Standart qiymat uchun"], "Masalan chiziqchali nomlar."),
]
