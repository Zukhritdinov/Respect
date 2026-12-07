"""8-mavzu: Path va son validatsiyalari (FastAPI hujjati: Path Parameters and Numeric Validations).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Path Parameters and Numeric Validations).
5.4-darsdagi ochiq muammo (limit=-1 qabul qilinardi) shu mavzuda tuzatiladi. Barcha ilova misollari TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 8,
    "group": "1-qism: Asoslar",
    "title": "Path va son validatsiyalari",
    "emoji": "🔢",
    "description": "Path() bilan path parametrlarini sozlash, sonlarga chegara qo'yish (gt, ge, lt, le), path parametrining doim majburiyligi, eski uslubdagi * hiylasi va xavfsiz sahifalash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 8.1
    {
        "id": "8.1",
        "title": "Path() va son chegaralari",
        "body": [
            ("p", "`Query()` query parametrlari uchun qanday bo'lsa, `Path()` path parametrlari uchun xuddi shunday: qo'shimcha qoidalar va hujjat ma'lumotlari. "
                  "Sonlar uchun eng ko'p ishlatiladigan qoidalar — **chegaralar**: id musbat bo'lsin, baho 1 dan 5 gacha bo'lsin, narx noldan katta bo'lsin."),
            ("table", [
                ["Argument", "Ingliz tilida", "Ma'nosi", "Matematikada"],
                ["`gt`", "greater than", "katta", "`x > n`"],
                ["`ge`", "greater than or equal", "katta yoki teng", "`x ≥ n`"],
                ["`lt`", "less than", "kichik", "`x < n`"],
                ["`le`", "less than or equal", "kichik yoki teng", "`x ≤ n`"],
            ]),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()


@app.post("/kitoblar/{kitob_id}/baho")
def baho_qoy(
    kitob_id: Annotated[int, Path(title="Kitob ID", ge=1, le=1000)],
    baho: Annotated[int, Query(ge=1, le=5)],
    chegirma: Annotated[float, Query(ge=0, lt=1)] = 0,
):
    return {"kitob_id": kitob_id, "baho": baho, "chegirma": chegirma}''',
                "http": [("POST", "/kitoblar/7/baho?baho=5&chegirma=0.15"), ("POST", "/kitoblar/0/baho?baho=5"), ("POST", "/kitoblar/7/baho?baho=6"),
                         ("POST", "/kitoblar/7/baho?baho=4&chegirma=1")],
                "out": '''→ POST /kitoblar/7/baho?baho=5&chegirma=0.15
← 200
{"kitob_id": 7, "baho": 5, "chegirma": 0.15}

→ POST /kitoblar/0/baho?baho=5
← 422
{"detail": [{"type": "greater_than_equal", "loc": ["path", "kitob_id"], "msg": "Input should be greater than or equal to 1", "input": "0", "ctx": {"ge": 1}}]}

→ POST /kitoblar/7/baho?baho=6
← 422
{"detail": [{"type": "less_than_equal", "loc": ["query", "baho"], "msg": "Input should be less than or equal to 5", "input": "6", "ctx": {"le": 5}}]}

→ POST /kitoblar/7/baho?baho=4&chegirma=1
← 422
{"detail": [{"type": "less_than", "loc": ["query", "chegirma"], "msg": "Input should be less than 1", "input": "1", "ctx": {"lt": 1.0}}]}''',
                "lines": [(10, "`Path(...)` — path parametri uchun qoidalar. `title` hujjat uchun, `ge=1, le=1000` — id 1 dan 1000 gacha (ikkala chegara ham kiradi)."),
                          (11, "Xuddi shu argumentlar `Query` da ham ishlaydi: baho 1, 2, 3, 4 yoki 5."),
                          (12, "Kasr sonlar uchun ham: chegirma 0 dan boshlab, lekin 1 ga (100%) **yetmasligi** kerak — shuning uchun `lt`, `le` emas."),
                          (14, "Funksiya faqat uchala parametr ham qoidalardan o'tgandagina chaqiriladi.")],
            }),
            ("p", "Har bir xato o'z `type` i bilan keladi: `greater_than_equal`, `less_than_equal`, `less_than` — argument nomlarining to'liq inglizcha shakli. "
                  "`ctx` esa buzilgan chegarani beradi. `input` qo'shtirnoqda (`\"0\"`) — URL'dan matn bo'lib kelganini eslatadi."),
            ("tip", "Qaysi birini tanlash kerak, `ge` yoki `gt`? Chegara qiymatining o'zi ruxsat etilganmi, shuni o'ylang. \"Baho kamida 1\" — `ge=1`. "
                    "\"Narx musbat\" — `gt=0` (0 so'm narx ma'nosiz). \"Foiz 100 dan oshmasin\" — `le=100`."),
            ("summary", [
                "`Path()` — path parametrlari uchun `Query()` ning juftligi: qoidalar va metadata.",
                "`gt` (>), `ge` (≥), `lt` (<), `le` (≤) — `int` va `float` uchun, path'da ham, query'da ham.",
                "Xato turlari: `greater_than`, `greater_than_equal`, `less_than`, `less_than_equal`.",
            ]),
        ],
        "exercises": [
            ("\"Katta yoki teng\" chegarasi qaysi argument bilan beriladi?", ["ge"]),
            ("Narx 0 dan qat'iy katta bo'lishi uchun qaysi argument? (`...=0`)", ["gt", "gt=0"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Path`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x/{n}\")`\n`def f(n: Annotated[int, Path(lt=10)]): return n`\n`print(TestClient(app).get(\"/x/10\").json()[\"detail\"][0][\"type\"])`", ["less_than"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Path\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x/{n}")\ndef f(n: Annotated[int, Path(lt=10)]): return n\nprint(TestClient(app).get("/x/10").json()["detail"][0]["type"])'),
        ],
        "quiz": [
            ("`baho: Annotated[int, Query(ge=1, le=5)]` — qaysi qiymat o'tadi?", ["5", "6", "0", "-1"], "1 dan 5 gacha, chegaralar kiradi."),
            ("`Query(lt=1)` va qiymat `1` — natija?", ["422 less_than", "200", "422 less_than_equal", "422 missing"], "lt — qat'iy kichik."),
            ("Path parametriga chegara qanday qo'yiladi?", ["`Annotated[int, Path(ge=1)]`", "`Annotated[int, Query(ge=1)]`", "`int >= 1`", "`Path[int](1)`"], "Path parametri — Path()."),
            ("`gt=0` bilan `0.001` o'tadimi (float)?", ["Ha", "Yo'q", "Faqat int bo'lsa", "422 missing"], "0 dan katta."),
            ("Xato javobida `input: \"0\"` nega qo'shtirnoqda?", ["URL'dan matn bo'lib kelgani uchun", "Xato tufayli", "JSON qoidasi bo'yicha har doim", "Son 0 bo'lgani uchun"], "URL — matn."),
        ],
    },
    # ------------------------------------------------------------------ 8.2
    {
        "id": "8.2",
        "title": "Path doim majburiy va parametrlar tartibi",
        "body": [
            ("p", "Path parametri URL'ning bir qismi: `/kitoblar/{kitob_id}` dan `kitob_id` ni olib tashlasangiz, umuman boshqa manzil (`/kitoblar/`) hosil bo'ladi. "
                  "Shuning uchun path parametri **doim majburiy** va unga standart qiymat berib bo'lmaydi. FastAPI buni ilova ishga tushayotgandayoq tekshiradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Path

app = FastAPI()


@app.get("/kitoblar/{kitob_id}")
def kitob(kitob_id: Annotated[int, Path(ge=1)] = 1):
    return kitob_id''',
                "error": "AssertionError: Path parameters cannot have default values",
                "lines": [(8, "Xato shu dekorator qatorida — funksiya ro'yxatdan o'tkazilayotganda ko'tariladi. Server umuman ishga tushmaydi, demak bunday xatoni sezmay qolish imkonsiz."),
                          (9, "`= 1` — path parametriga standart qiymat. Aynan shu narsa taqiqlangan: path parametri doim URL'dan keladi.")],
            }),
            ("h", "Eski uslub va `*` hiylasi"),
            ("p", "`Annotated` paydo bo'lishidan oldin qoidalar standart qiymat o'rnida yozilardi: `kitob_id: int = Path(ge=1)`. Bu Python'ning bitta qoidasiga to'qnash kelardi: "
                  "**standart qiymatli parametrdan keyin standart qiymatsiz parametr kela olmaydi**. Majburiy `q: str` ni `Path(...)` li parametrdan keyin yozib bo'lmasdi."),
            ("p", "Eski kodlarda buning yechimi sifatida g'alati ko'rinadigan `*` ni uchratasiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Path

app = FastAPI()


@app.get("/kitoblar/{kitob_id}")
def kitob(*, kitob_id: int = Path(ge=1), q: str):
    return {"kitob_id": kitob_id, "q": q}''',
                "http": [("GET", "/kitoblar/3?q=sarob")],
                "out": '''→ GET /kitoblar/3?q=sarob
← 200
{"kitob_id": 3, "q": "sarob"}''',
                "lines": [(7, "`*` — \"bundan keyingi barcha parametrlar faqat nom bilan beriladi\" (Python kursi, funksiyalar mavzusi). Bunday parametrlar uchun tartib qoidasi amal qilmaydi, shuning uchun `q: str` ni oxirida yozish mumkin bo'ldi.")],
            }),
            ("p", "`Annotated` bilan bu muammo umuman yo'q: qoidalar tur izohi ichida, standart qiymat o'rni bo'sh. Parametrlarni istalgan tartibda yozasiz:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Path

app = FastAPI()


@app.get("/kitoblar/{kitob_id}")
def kitob(kitob_id: Annotated[int, Path(ge=1)], q: str):
    return {"kitob_id": kitob_id, "q": q}''',
                "http": [("GET", "/kitoblar/3?q=sarob")],
                "out": '''→ GET /kitoblar/3?q=sarob
← 200
{"kitob_id": 3, "q": "sarob"}''',
                "lines": [(9, "Hech qanday hiyla kerak emas: ikkala parametr ham standart qiymatsiz, Python qoidasi buzilmaydi.")],
            }),
            ("summary", [
                "Path parametri doim majburiy; standart qiymat berilsa — ilova ishga tushmaydi (`AssertionError`).",
                "Eski uslubda `= Path(...)` sababli parametrlar tartibi muammosi bo'lardi; yechimi — `*`.",
                "`Annotated` bilan tartib muammosi yo'q — `*` ga hojat qolmaydi.",
            ]),
        ],
        "exercises": [
            ("Path parametriga standart qiymat berilsa, qaysi xato turi ko'tariladi?", ["AssertionError"]),
            ("Eski uslubda \"keyingi parametrlar faqat nom bilan\" degan belgi qaysi?", ["*"]),
        ],
        "quiz": [
            ("Path parametri ixtiyoriy bo'lishi mumkinmi?", ["Yo'q, u doim majburiy", "Ha, `= None` bilan", "Ha, `Path(default=None)` bilan", "Faqat GET da"], "U URL'ning bir qismi."),
            ("`kitob_id: Annotated[int, Path()] = 1` — nima bo'ladi?", ["Ilova ishga tushayotganda AssertionError", "Hammasi ishlaydi", "422", "404"], "Standart qiymat taqiqlangan."),
            ("Eski kodda `def f(*, a: int = Path(), q: str)` dagi `*` nima uchun?", ["Standart qiymatli parametrdan keyin majburiy parametr yozish uchun", "Barcha argumentlarni ro'yxatga yig'ish", "Ko'paytirish", "Parametrlarni yashirish"],
             "Faqat nomli parametrlar."),
            ("`Annotated` uslubida `*` kerakmi?", ["Yo'q", "Ha, doim", "Faqat Path uchun", "Faqat Query uchun"], "Standart qiymat o'rni bo'sh."),
            ("Python'da qaysi tartib xato?", ["`def f(a=1, b)`", "`def f(a, b=1)`", "`def f(*, a=1, b)`", "`def f(a, *, b)`"], "Standart qiymatlidan keyin majburiy kelmaydi (`*` siz)."),
        ],
    },
    # ------------------------------------------------------------------ 8.3
    {
        "id": "8.3",
        "title": "Xavfsiz sahifalash va mavzu xulosasi",
        "body": [
            ("p", "5.4-darsda ochiq qolgan muammoni eslang: `limit=-1` xatosiz qabul qilinib, g'alati natija berardi, `limit=1000000` esa serverni ortiqcha yuklashi mumkin edi. "
                  "Endi chegaralar bilan buni tuzatamiz:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()

BAHOLAR = {1: [5, 4, 5, 3, 5, 4], 2: [3, 4]}


@app.get("/kitoblar/{kitob_id}/baholar")
def baholar(
    kitob_id: Annotated[int, Path(ge=1)],
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 3,
):
    royxat = BAHOLAR.get(kitob_id, [])
    return {"kitob_id": kitob_id, "baholar": royxat[skip : skip + limit], "jami": len(royxat)}''',
                "http": [("GET", "/kitoblar/1/baholar"), ("GET", "/kitoblar/1/baholar?skip=3"), ("GET", "/kitoblar/1/baholar?limit=-1"),
                         ("GET", "/kitoblar/1/baholar?limit=500")],
                "out": '''→ GET /kitoblar/1/baholar
← 200
{"kitob_id": 1, "baholar": [5, 4, 5], "jami": 6}

→ GET /kitoblar/1/baholar?skip=3
← 200
{"kitob_id": 1, "baholar": [3, 5, 4], "jami": 6}

→ GET /kitoblar/1/baholar?limit=-1
← 422
{"detail": [{"type": "greater_than_equal", "loc": ["query", "limit"], "msg": "Input should be greater than or equal to 1", "input": "-1", "ctx": {"ge": 1}}]}

→ GET /kitoblar/1/baholar?limit=500
← 422
{"detail": [{"type": "less_than_equal", "loc": ["query", "limit"], "msg": "Input should be less than or equal to 100", "input": "500", "ctx": {"le": 100}}]}''',
                "lines": [(13, "`skip` manfiy bo'lmasin: `ge=0`."),
                          (14, "`limit` kamida 1, ko'pi bilan 100. Yuqori chegara — serverni himoya qilish: hech kim bitta so'rovda million yozuv so'ray olmaydi."),
                          (17, "Javobga `jami` ham qo'shildi — frontend nechta sahifa borligini hisoblashi uchun.")],
            }),
            ("tip", "Yuqori chegara (`le=100`) — kichik, lekin muhim xavfsizlik chorasi. Usiz bitta yomon niyatli so'rov butun bazani o'qishga majbur qilishi mumkin. "
                    "Real loyihalarda deyarli har bir ro'yxat endpoint'ida shunday chegara bo'ladi."),
            ("h", "Mavzu xulosasi (7–8-mavzular)"),
            ("table", [
                ["Qoida", "Tur", "Yozilishi"],
                ["Uzunlik", "`str`", "`Query(min_length=3, max_length=50)`"],
                ["Andoza", "`str`", "`Query(pattern=r\"^...$\")` (`regex=` emas)"],
                ["Son chegarasi", "`int`, `float`", "`Path(ge=1)`, `Query(gt=0, le=100)`"],
                ["Ro'yxat", "`list[...]`", "`Annotated[list[str], Query()]`"],
                ["Hujjat", "har qanday", "`title=`, `description=`, `deprecated=True`"],
                ["Boshqa nom", "har qanday", "`Query(alias=\"nom-chiziqcha\")`"],
                ["O'z qoidangiz", "har qanday", "`Annotated[str, AfterValidator(funksiya)]`"],
            ]),
            ("summary", [
                "Ro'yxat endpoint'larida `skip: ge=0` va `limit: ge=1, le=...` — standart amaliyot.",
                "`Path()` va `Query()` bir xil argumentlarni qabul qiladi; farqi — qaysi manbaga tegishli.",
                "Keyingi mavzuda ko'p query parametrlarini bitta Pydantic modeliga yig'ishni o'rganamiz.",
            ]),
        ],
        "exercises": [
            ("`limit` ko'pi bilan 100 bo'lishi uchun qaysi argument? (`...=100`)", ["le", "le=100"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Query`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(limit: Annotated[int, Query(ge=1, le=50)] = 10): return limit`\n`print(TestClient(app).get(\"/x?limit=50\").json())`", ["50"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Query\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(limit: Annotated[int, Query(ge=1, le=50)] = 10): return limit\nprint(TestClient(app).get("/x?limit=50").json())'),
        ],
        "quiz": [
            ("Nega `limit` ga yuqori chegara qo'yiladi?", ["Serverni haddan tashqari katta so'rovlardan himoya qilish uchun", "Hujjat chiroyli bo'lishi uchun", "Majburiy talab", "Tezlik uchun ahamiyatsiz"],
             "Xavfsizlik va unumdorlik."),
            ("`skip: Annotated[int, Query(ge=0)]` va `?skip=-5`?", ["422", "200, skip=0", "200, skip=-5", "404"], "Manfiy taqiqlangan."),
            ("`Path()` va `Query()` farqi?", ["Qaysi manbaga tegishli ekanida; argumentlari deyarli bir xil", "Path faqat matn uchun", "Query son chegarasini bilmaydi", "Farqi yo'q, bir xil narsa"],
             "Manba farqi."),
            ("Javobga `jami` qo'shish nega foydali?", ["Frontend sahifalar sonini hisoblaydi", "Majburiy", "Tezlik uchun", "Xatolarni yashiradi"], "Sahifalash interfeysi uchun."),
            ("`limit=0` va `Query(ge=1)` — natija?", ["422 greater_than_equal", "200, bo'sh ro'yxat", "200, limit=1", "500"], "Kamida 1."),
        ],
    },
]

HOMEWORK = [
    "1) Restoran API'si: `GET /taomlar/{taom_id}` (`Path(ge=1)`), `GET /taomlar?max_narx=...&skip=...&limit=...` — narx musbat (`gt=0`), `limit` 1–50. Har bir chegarani chegara qiymatida (masalan 0, 1, 50, 51) sinab ko'ring.",
    "2) `POST /taomlar/{taom_id}/baho?baho=...` — baho 1–5, `izoh` esa ixtiyoriy va 200 belgidan oshmasin.",
    "3) Eski uslubdagi `def f(*, x: int = Path(ge=1), q: str)` funksiyasini `Annotated` uslubiga o'tkazing.",
]

EXTRA = [
    ("`ge=1` nimani bildiradi?", ["≥ 1", "> 1", "≤ 1", "< 1"], "greater than or equal."),
    ("`lt=1` bilan qiymat 1 — natija?", ["422", "200", "404", "500"], "Qat'iy kichik."),
    ("Path parametriga standart qiymat berish mumkinmi?", ["Yo'q", "Ha", "Faqat `None`", "Faqat int uchun"], "Path doim majburiy."),
    ("Sahifalashdagi xavfsizlik chorasi?", ["`limit` ga yuqori chegara (`le`)", "`skip` ni olib tashlash", "Faqat POST ishlatish", "Javobni shifrlash"], "Million yozuv so'rab bo'lmasin."),
    ("`Annotated` uslubida `*` hiylasi kerakmi?", ["Yo'q", "Ha", "Faqat path uchun", "Faqat ro'yxat uchun"], "Tartib muammosi yo'q."),
]
