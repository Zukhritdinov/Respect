"""22-mavzu: Forma ma'lumotlari (FastAPI hujjati: Form Data).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Form Data), MDN: HTML forms (enctype).
Talab: `python-multipart` paketi (backend muhitiga o'rnatilgan). Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 22,
    "group": "3-qism: Forma va fayllar",
    "title": "Forma ma'lumotlari",
    "emoji": "📋",
    "description": "HTML formadan kelgan ma'lumotni Form() bilan qabul qilish, application/x-www-form-urlencoded formati, python-multipart, forma va JSON farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 22.1
    {
        "id": "22.1",
        "title": "Form(): HTML formadan ma'lumot olish",
        "body": [
            ("p", "Hozirgacha body doim JSON edi. Lekin oddiy HTML forma (`<form method=\"post\">`) ma'lumotni JSON'da emas, boshqa formatda yuboradi: "
                  "`login=aziz&parol=maxfiy123` — query satriga o'xshash, faqat body ichida. Bu format **`application/x-www-form-urlencoded`** deyiladi."),
            ("p", "Bunday maydonlarni qabul qilish uchun `Form()` ishlatiladi. Oldin paketni o'rnatish kerak — FastAPI formani o'qish uchun undan foydalanadi:"),
            ("shell", "pip install python-multipart"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/kirish")
def kirish(login: Annotated[str, Form()], parol: Annotated[str, Form(min_length=8)]):
    return {"login": login, "parol_uzunligi": len(parol)}''',
                "http": [("POST", "/kirish", {"data": {"login": "aziz", "parol": "maxfiy123"}}), ("POST", "/kirish", {"data": {"login": "aziz"}}),
                         ("POST", "/kirish", {"json": {"login": "aziz", "parol": "maxfiy123"}})],
                "out": '''→ POST /kirish
  forma: login=aziz, parol=maxfiy123
← 200
{"login": "aziz", "parol_uzunligi": 9}

→ POST /kirish
  forma: login=aziz
← 422
{"detail": [{"type": "missing", "loc": ["body", "parol"], "msg": "Field required", "input": null}]}

→ POST /kirish
  body: {"login": "aziz", "parol": "maxfiy123"}
← 422
{"detail": [{"type": "missing", "loc": ["body", "login"], "msg": "Field required", "input": null}, {"type": "missing", "loc": ["body", "parol"], "msg": "Field required", "input": null}]}''',
                "lines": [(3, "`Form` — FastAPI'dan import qilinadi, xuddi `Query`, `Body` kabi."),
                          (9, "Har bir forma maydoni — alohida parametr, `Form()` bilan belgilangan. `min_length` kabi qoidalar ham ishlaydi.")],
            }),
            ("p", "Uchinchi so'rovga e'tibor bering: xuddi shu ma'lumot **JSON** bo'lib yuborilganda FastAPI uni topa olmadi — `login` ham, `parol` ham \"yo'q\". "
                  "Forma endpoint'i faqat forma formatini o'qiydi. Xatoda `loc` baribir `body` — forma ham so'rov tanasida keladi."),
            ("table", [
                ["", "JSON body", "Forma"],
                ["Content-Type", "`application/json`", "`application/x-www-form-urlencoded` yoki `multipart/form-data`"],
                ["Ko'rinishi", "`{\"login\": \"aziz\"}`", "`login=aziz&parol=...`"],
                ["FastAPI'da", "Pydantic modeli yoki `Body()`", "`Form()`"],
                ["Kim yuboradi", "JavaScript (fetch), mobil ilovalar", "HTML forma, OAuth2 login (38-mavzu)"],
            ]),
            ("warn", "Bitta endpoint'da `Form()` va JSON body'ni aralashtirib bo'lmaydi: so'rov tanasi yo JSON, yo forma bo'ladi, ikkalasi birdaniga emas. Bu FastAPI'ning emas, HTTP'ning cheklovi."),
            ("summary", [
                "HTML forma ma'lumoti JSON emas — `application/x-www-form-urlencoded`.",
                "Qabul qilish: `login: Annotated[str, Form()]`; `python-multipart` paketi kerak.",
                "Forma endpoint'iga JSON yuborilsa — maydonlar topilmaydi (422).",
                "Forma va JSON body bitta endpoint'da aralashmaydi.",
            ]),
        ],
        "exercises": [
            ("Forma maydonlarini o'qish uchun FastAPI vositasi?", ["Form", "Form()"]),
            ("FastAPI formani o'qishi uchun o'rnatiladigan paket nomi?", ["python-multipart"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Form`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.post(\"/x\")`\n`def f(a: Annotated[int, Form()], b: Annotated[int, Form()]): return a * b`\n`print(TestClient(app).post(\"/x\", data={\"a\": \"6\", \"b\": \"7\"}).json())`", ["42"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Form\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.post("/x")\ndef f(a: Annotated[int, Form()], b: Annotated[int, Form()]): return a * b\nprint(TestClient(app).post("/x", data={"a": "6", "b": "7"}).json())'),
        ],
        "quiz": [
            ("Oddiy HTML forma ma'lumotni qanday formatda yuboradi?", ["application/x-www-form-urlencoded", "application/json", "text/plain", "XML"], "nom=qiymat&..."),
            ("Forma endpoint'iga JSON yuborilsa?", ["422 — maydonlar topilmaydi", "200", "Avtomatik o'giriladi", "415"], "Faqat forma o'qiladi."),
            ("`Form()` ishlatish uchun qaysi paket kerak?", ["python-multipart", "jinja2", "requests", "httpx"], "Rasmiy qo'shimcha."),
            ("Forma va JSON body'ni bitta endpoint'da aralashtirish mumkinmi?", ["Yo'q", "Ha", "Faqat GET da", "Faqat PUT da"], "HTTP cheklovi."),
            ("Forma maydoni xatosida `loc` birinchi elementi?", ["body", "form", "query", "header"], "Forma ham body'da."),
            ("OAuth2 login odatda qaysi formatda yuboriladi?", ["Forma", "JSON", "Query", "Header"], "38-mavzu."),
        ],
    },
    # ------------------------------------------------------------------ 22.2
    {
        "id": "22.2",
        "title": "Forma qiymatlari: turlar, checkbox va ro'yxat",
        "body": [
            ("p", "Forma maydonlari ham URL kabi doim **matn** bo'lib keladi, va FastAPI ularni tur izohi bo'yicha o'giradi. HTML formalardagi ba'zi elementlarning o'ziga xos xulqi bor:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/sorovnoma")
def sorovnoma(
    yosh: Annotated[int, Form(ge=7, le=100)],
    obuna: Annotated[bool, Form()] = False,
    fanlar: Annotated[list[str], Form()] = [],
):
    return {"yosh": yosh, "obuna": obuna, "fanlar": fanlar}''',
                "http": [("POST", "/sorovnoma", {"data": {"yosh": "15", "obuna": "on", "fanlar": ["matematika", "fizika"]}}),
                         ("POST", "/sorovnoma", {"data": {"yosh": "15"}})],
                "out": '''→ POST /sorovnoma
  forma: yosh=15, obuna=on, fanlar=['matematika', 'fizika']
← 200
{"yosh": 15, "obuna": true, "fanlar": ["matematika", "fizika"]}

→ POST /sorovnoma
  forma: yosh=15
← 200
{"yosh": 15, "obuna": false, "fanlar": []}''',
                "lines": [(10, "Forma qiymati matn `\"15\"` — u `int` ga o'giriladi va 7–100 chegarasida tekshiriladi."),
                          (11, "HTML checkbox belgilansa `on` yuboradi (5.2-darsdagi bool qoidasi bo'yicha `True`), belgilanmasa — **umuman hech narsa** yubormaydi. Shuning uchun standart qiymat `False` muhim."),
                          (12, "Bir xil nomli bir nechta maydon (masalan, `<select multiple>` yoki bir nechta checkbox) ro'yxatga yig'iladi.")],
            }),
            ("tip", "Ikkinchi so'rov HTML formaning odatiy xulqini ko'rsatadi: belgilanmagan checkbox va tanlanmagan variantlar so'rovda umuman bo'lmaydi. Standart qiymatsiz bo'lsa — 422 olardingiz."),
            ("summary", [
                "Forma qiymatlari matn; tur izohi o'giradi va chegaralar tekshiriladi.",
                "Checkbox belgilanmasa hech narsa yubormaydi — `bool` maydonga `= False` bering.",
                "Takroriy maydonlar: `Annotated[list[str], Form()] = []`.",
            ]),
        ],
        "exercises": [
            ("HTML checkbox belgilanganda standart holatda qanday qiymat yuboradi?", ["on"]),
            ("Belgilanmagan checkbox so'rovda nima yuboradi? (bir so'z)", ["hech narsa", "hechnarsa", "yuborilmaydi"]),
        ],
        "quiz": [
            ("`obuna: Annotated[bool, Form()]` (standart qiymatsiz), checkbox belgilanmagan?", ["422 — maydon kelmadi", "False", "True", "None"], "Checkbox hech narsa yubormaydi."),
            ("Forma qiymati `\"15\"` va tur `int`?", ["15 ga o'giriladi", "422", "Matn qoladi", "0"], "Odatiy o'girish."),
            ("Bir nechta tanlangan variant (`fanlar`)?", ["`list[str]` bilan ro'yxatga yig'iladi", "Faqat oxirgisi", "Faqat birinchisi", "422"], "Takroriy maydon."),
            ("Checkbox `on` qiymati bool sifatida?", ["True", "False", "422", "\"on\""], "on → True."),
            ("Forma maydonlariga chegara qo'yish mumkinmi?", ["Ha, `Form(ge=..., le=...)`", "Yo'q", "Faqat matnga", "Faqat Field bilan"], "Bir xil argumentlar."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /aloqa` — `ism` (2–50), `email`, `xabar` (10–1000), `javob_kerak` (checkbox) forma maydonlari. TestClient'da to'g'ri va noto'g'ri so'rovlar yuboring.",
    "2) Shu endpoint'ga JSON yuborib ko'ring va 422 javobini izohlang.",
]

EXTRA = [
    ("Forma maydoni vositasi?", ["`Form()`", "`Body()`", "`Query()`", "`Field()`"], "FastAPI Form."),
    ("Forma uchun kerakli paket?", ["python-multipart", "aiofiles", "jinja2", "uvloop"], "Rasmiy qo'shimcha."),
    ("Forma + JSON bitta endpoint'da?", ["Mumkin emas", "Mumkin", "Faqat async", "Faqat GET"], "Body bitta formatda."),
    ("Belgilanmagan checkbox?", ["Yuborilmaydi", "false yuboradi", "off yuboradi", "0 yuboradi"], "Standart qiymat kerak."),
    ("Forma xatosidagi `loc`?", ["[\"body\", nom]", "[\"form\", nom]", "[\"query\", nom]", "[nom]"], "Body."),
]
