"""15-mavzu: Cookie parametrlari (FastAPI hujjati: Cookie Parameters).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Cookie Parameters, Advanced — Response Cookies),
MDN: HTTP cookies (Set-Cookie atributlari). Barcha misollar TestClient bilan tekshiriladi; TestClient brauzer kabi
cookie'larni eslab qoladi, shuning uchun Set-Cookie → Cookie oqimi haqiqiy ko'rinishda chiqadi.
"""

STYLE = 2

TOPIC = {
    "id": 15,
    "group": "1-qism: Asoslar",
    "title": "Cookie parametrlari",
    "emoji": "🍪",
    "description": "Cookie nima, Cookie() bilan o'qish, server Set-Cookie bilan qanday o'rnatadi, HttpOnly/SameSite/Max-Age atributlari va cookie qiymatiga nega ishonib bo'lmaydi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 15.1
    {
        "id": "15.1",
        "title": "Cookie nima va uni qanday o'qiymiz",
        "body": [
            ("p", "HTTP \"xotirasiz\" protokol: har bir so'rov alohida, server oldingi so'rovni eslamaydi. Lekin saytlar sizni \"taniydi\" — tanlagan tilingiz, savatchangiz, kirganingiz saqlanib turadi. "
                  "Buning eng keng tarqalgan vositasi — **cookie**: server brauzerga kichik `nom=qiymat` juftligini beradi, brauzer esa uni keyingi har bir so'rovda serverga qaytarib yuboradi."),
            ("p", "Cookie so'rovda `Cookie` sarlavhasi (header) ichida keladi: `Cookie: sessiya=abc123; til=ru`. FastAPI'da uni o'qish uchun parametr `Cookie()` bilan belgilanadi — "
                  "xuddi `Query()` va `Path()` kabi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Cookie, FastAPI

app = FastAPI()


@app.get("/sozlamalar")
def sozlamalar(til: Annotated[str, Cookie()] = "uz", sessiya: Annotated[str | None, Cookie()] = None):
    return {"til": til, "sessiya": sessiya}


@app.get("/kabinet")
def kabinet(sessiya: Annotated[str, Cookie()]):
    return {"sessiya": sessiya}''',
                "http": [("GET", "/sozlamalar"), ("GET", "/sozlamalar", {"headers": {"Cookie": "sessiya=abc123; til=ru"}}), ("GET", "/kabinet")],
                "out": '''→ GET /sozlamalar
← 200
{"til": "uz", "sessiya": null}

→ GET /sozlamalar
  Cookie: sessiya=abc123; til=ru
← 200
{"til": "ru", "sessiya": "abc123"}

→ GET /kabinet
← 422
{"detail": [{"type": "missing", "loc": ["cookie", "sessiya"], "msg": "Field required", "input": null}]}''',
                "lines": [(3, "`Cookie` — FastAPI'dan import qilinadi."),
                          (9, "`Cookie()` belgisi bo'lmasa, `til` oddiy query parametri bo'lib qolardi. Standart qiymat va `None` qoidalari avvalgidek: `til` standart qiymatli, `sessiya` ixtiyoriy."),
                          (14, "Standart qiymatsiz cookie — majburiy. U bo'lmasa, 422 va `loc` da manba `\"cookie\"`.")],
            }),
            ("p", "Ikkinchi so'rovda bitta `Cookie` sarlavhasida ikki juftlik keldi (`;` bilan ajratilgan) — FastAPI ularni nomlari bo'yicha mos parametrlarga taqsimladi."),
            ("table", [
                ["Manba", "Vosita", "Xatodagi `loc`"],
                ["Path", "`Path()`", "`[\"path\", nom]`"],
                ["Query", "`Query()`", "`[\"query\", nom]`"],
                ["Cookie", "`Cookie()`", "`[\"cookie\", nom]`"],
                ["Header", "`Header()` (16-mavzu)", "`[\"header\", nom]`"],
                ["Body", "model yoki `Body()`", "`[\"body\", ...]`"],
            ]),
            ("summary", [
                "Cookie — server bergan, brauzer har so'rovda qaytaradigan `nom=qiymat` juftligi.",
                "O'qish: `Annotated[str | None, Cookie()] = None`; usiz parametr query bo'lib qoladi.",
                "Majburiy cookie bo'lmasa — 422, `loc: [\"cookie\", nom]`.",
            ]),
        ],
        "exercises": [
            ("Cookie parametrini belgilash uchun FastAPI'dagi vosita nomi?", ["Cookie", "Cookie()"]),
            ("Majburiy cookie bo'lmasa, 422 javobidagi `loc` ning birinchi elementi?", ["cookie"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import Cookie, FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(rang: Annotated[str, Cookie()] = \"oq\"): return rang`\n`print(TestClient(app).get(\"/x\", headers={\"Cookie\": \"rang=qora\"}).json())`", ["qora"],
             'from typing import Annotated\nfrom fastapi import Cookie, FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(rang: Annotated[str, Cookie()] = "oq"): return rang\nprint(TestClient(app).get("/x", headers={"Cookie": "rang=qora"}).json())'),
        ],
        "quiz": [
            ("Cookie so'rovda qayerda keladi?", ["`Cookie` sarlavhasida", "Query satrida", "Body'da", "Path'da"], "Header ichida."),
            ("`til: Annotated[str, Cookie()] = \"uz\"`, cookie yuborilmadi — `til`?", ["\"uz\"", "None", "422", "\"\""], "Standart qiymat."),
            ("`Cookie()` belgisi unutilsa, `til: str = \"uz\"` qayerdan o'qiladi?", ["Query", "Cookie", "Header", "Body"], "Oddiy tur — query."),
            ("Nega cookie kerak?", ["HTTP xotirasiz — server mijozni keyingi so'rovda tanishi uchun", "Tezlik uchun", "Body o'rniga", "Faqat reklama uchun"], "Holatni saqlash."),
            ("`Cookie: a=1; b=2` sarlavhasida nechta cookie?", ["2", "1", "3", "0"], "`;` bilan ajratilgan."),
        ],
    },
    # ------------------------------------------------------------------ 15.2
    {
        "id": "15.2",
        "title": "Set-Cookie: server cookie'ni qanday beradi",
        "body": [
            ("p", "Cookie'ni dastlab **server** o'rnatadi — javobdagi `Set-Cookie` sarlavhasi orqali. Brauzer uni saqlaydi va shu saytga keyingi so'rovlarda o'zi qaytaradi. "
                  "To'liq oqimni ko'ramiz. TestClient ham brauzer kabi cookie'larni eslab qoladi, shuning uchun natija haqiqiy hayotdagidek:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Cookie, FastAPI, Response

app = FastAPI()


@app.post("/kirish")
def kirish(response: Response):
    response.set_cookie("sessiya", "s-7f3a", httponly=True, max_age=3600)
    return {"xabar": "kirdingiz"}


@app.get("/profil")
def profil(sessiya: Annotated[str | None, Cookie()] = None):
    if sessiya is None:
        return {"holat": "mehmon"}
    return {"holat": "kirgan", "sessiya": sessiya}''',
                "http": [("GET", "/profil"), ("POST", "/kirish", {"show_headers": ["set-cookie"]}), ("GET", "/profil")],
                "out": '''→ GET /profil
← 200
{"holat": "mehmon"}

→ POST /kirish
← 200
  set-cookie: sessiya=s-7f3a; HttpOnly; Max-Age=3600; Path=/; SameSite=lax
{"xabar": "kirdingiz"}

→ GET /profil
← 200
{"holat": "kirgan", "sessiya": "s-7f3a"}''',
                "lines": [(9, "`response: Response` — FastAPI javob obyektini funksiyaga beradi; unga sarlavha va cookie qo'shish mumkin (59–60-mavzularda batafsil)."),
                          (10, "`set_cookie` javobga `Set-Cookie` sarlavhasini qo'shadi. `httponly=True` va `max_age=3600` — cookie atributlari (quyidagi jadval)."),
                          (11, "Javob tanasi odatdagidek qaytariladi — cookie sarlavhada alohida ketadi.")],
            }),
            ("p", "Uchinchi so'rovda biz hech qanday cookie yubormadik — mijoz (brauzer o'rnida TestClient) uni **o'zi** qo'shdi. Server endi bizni \"taniydi\"."),
            ("table", [
                ["Atribut", "Ma'nosi", "Nega muhim"],
                ["`HttpOnly`", "JavaScript `document.cookie` orqali o'qiy olmaydi", "XSS hujumida sessiya o'g'irlanmaydi"],
                ["`Max-Age=3600`", "1 soatdan keyin o'chadi", "Yo'qolgan qurilmada sessiya abadiy qolmaydi"],
                ["`Path=/`", "Saytning barcha manzillariga yuboriladi", "Qaysi yo'llarga tegishli ekanini belgilaydi"],
                ["`SameSite=lax`", "Boshqa saytdan kelgan so'rovlarda (ko'p hollarda) yuborilmaydi", "CSRF hujumidan himoya"],
                ["`Secure`", "Faqat HTTPS orqali yuboriladi", "Ochiq tarmoqda ushlab qolinmaydi (90-mavzu)"],
            ]),
            ("tip", "Sessiya cookie'si uchun amaliy minimum: `httponly=True`, `secure=True` (ishlab chiqarishda, HTTPS bilan), `samesite=\"lax\"` va mantiqiy `max_age`. "
                    "Cookie'ni o'chirish — `response.delete_cookie(\"sessiya\")`."),
            ("summary", [
                "Server cookie'ni javobdagi `Set-Cookie` bilan o'rnatadi: `response.set_cookie(nom, qiymat, ...)`.",
                "Brauzer uni keyingi so'rovlarda `Cookie` sarlavhasida o'zi qaytaradi.",
                "`HttpOnly`, `Secure`, `SameSite`, `Max-Age` — xavfsizlik atributlari.",
            ]),
        ],
        "exercises": [
            ("Server cookie'ni qaysi javob sarlavhasi orqali o'rnatadi?", ["Set-Cookie", "set-cookie"]),
            ("JavaScript cookie'ni o'qiy olmasligi uchun qaysi atribut qo'yiladi?", ["HttpOnly", "httponly"]),
            ("Cookie'ni o'chiradigan `Response` metodi nomi? (qavslarsiz)", ["delete_cookie"]),
        ],
        "quiz": [
            ("Cookie'ni dastlab kim o'rnatadi?", ["Server, `Set-Cookie` bilan", "Brauzer o'zi", "Foydalanuvchi qo'lda", "DNS"], "Javob sarlavhasi."),
            ("`HttpOnly` nimadan himoya qiladi?", ["XSS orqali sessiyani o'g'irlashdan", "Sekinlikdan", "422 dan", "Spamdan"], "JS o'qiy olmaydi."),
            ("`Max-Age=3600`?", ["Cookie 1 soatdan keyin o'chadi", "Cookie 3600 bayt", "3600 marta yuboriladi", "3600-portda ishlaydi"], "Soniyalarda."),
            ("`Secure` atributi?", ["Faqat HTTPS orqali yuboriladi", "Shifrlaydi", "Imzolaydi", "JS dan yashiradi"], "Transport darajasi."),
            ("Uchinchi so'rovda cookie'ni kim qo'shdi?", ["Mijoz (brauzer/TestClient) o'zi", "Biz qo'lda", "Server", "Hech kim"], "Brauzer eslab qoladi."),
        ],
    },
    # ------------------------------------------------------------------ 15.3
    {
        "id": "15.3",
        "title": "Cookie'ga ishonmang: xavfsizlik va mavzu xulosasi",
        "body": [
            ("p", "Eng muhim qoida: **cookie mijozda saqlanadi, demak mijoz uni o'zgartira oladi**. Brauzer dasturchi vositalari, `curl` yoki istalgan dastur bilan har qanday cookie yuborish mumkin. "
                  "Quyidagi kod — qilmaslik kerak bo'lgan narsaning namunasi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Cookie, FastAPI

app = FastAPI()


@app.get("/admin")
def admin(rol: Annotated[str, Cookie()] = "mehmon"):
    if rol == "admin":
        return {"natija": "maxfiy ma'lumotlar"}
    return {"natija": "ruxsat yo'q"}''',
                "http": [("GET", "/admin"), ("GET", "/admin", {"headers": {"Cookie": "rol=admin"}})],
                "out": '''→ GET /admin
← 200
{"natija": "ruxsat yo'q"}

→ GET /admin
  Cookie: rol=admin
← 200
{"natija": "maxfiy ma'lumotlar"}''',
                "lines": [(9, "Xato: foydalanuvchi roli cookie'dan to'g'ridan-to'g'ri olinmoqda."),
                          (10, "Har kim `Cookie: rol=admin` yuborib, \"admin\" bo'lib oladi — ikkinchi so'rov aynan shuni ko'rsatadi.")],
            }),
            ("p", "To'g'ri yondashuv: cookie'da faqat **taxmin qilib bo'lmaydigan identifikator** (sessiya id) yoki **imzolangan token** saqlanadi. Server esa ma'lumotni (kim, qanday rol) "
                  "o'zining bazasidan oladi yoki token imzosini tekshiradi. Bu usullar 36–39-mavzularda (xavfsizlik, JWT) to'liq o'rganiladi."),
            ("warn", "`/docs` (Swagger UI) dagi \"Try it out\" tugmasi bilan cookie parametrlarini sinab bo'lmasligi mumkin: brauzer xavfsizlik sababli JavaScript'ga `Cookie` sarlavhasini qo'lda "
                     "o'rnatishga ruxsat bermaydi. Cookie'li endpoint'larni TestClient, `curl` yoki brauzerda haqiqiy oqim (avval `/kirish`, keyin boshqa so'rov) bilan sinang."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Cookie o'qish", "`sessiya: Annotated[str | None, Cookie()] = None`"],
                ["Cookie o'rnatish", "`response.set_cookie(\"sessiya\", qiymat, httponly=True, max_age=3600)`"],
                ["Cookie o'chirish", "`response.delete_cookie(\"sessiya\")`"],
                ["Bir nechta cookie'ni modelga yig'ish", "`Annotated[Model, Cookie()]` (17-mavzu)"],
            ]),
            ("summary", [
                "Cookie qiymati — foydalanuvchi kiritgan ma'lumot; unga ishonib huquq bermang.",
                "Cookie'da sessiya id yoki imzolangan token saqlanadi, haqiqiy ma'lumot serverda.",
                "Swagger UI cookie'ni yuborolmasligi mumkin — boshqa vositalar bilan sinang.",
            ]),
        ],
        "exercises": [
            ("Foydalanuvchi o'z cookie qiymatini o'zgartira oladimi? (ha/yo'q)", ["ha"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import Cookie, FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(a: Annotated[int, Cookie()] = 0, b: Annotated[int, Cookie()] = 0): return a + b`\n`print(TestClient(app).get(\"/x\", headers={\"Cookie\": \"a=2; b=5\"}).json())`", ["7"],
             'from typing import Annotated\nfrom fastapi import Cookie, FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(a: Annotated[int, Cookie()] = 0, b: Annotated[int, Cookie()] = 0): return a + b\nprint(TestClient(app).get("/x", headers={"Cookie": "a=2; b=5"}).json())'),
        ],
        "quiz": [
            ("`rol` cookie'si bo'yicha admin huquqi berish to'g'rimi?", ["Yo'q — har kim `rol=admin` yubora oladi", "Ha", "HttpOnly bo'lsa ha", "Faqat HTTPS da ha"], "Cookie'ga ishonib bo'lmaydi."),
            ("Cookie'da nima saqlash to'g'ri?", ["Taxmin qilib bo'lmaydigan sessiya id yoki imzolangan token", "Parol", "Foydalanuvchi roli ochiq holda", "Karta raqami"], "Ma'lumot serverda."),
            ("Swagger UI'da cookie'li endpoint'ni sinashdagi muammo?", ["Brauzer JS'ga Cookie sarlavhasini o'rnatishga ruxsat bermaydi", "FastAPI ruxsat bermaydi", "Muammo yo'q", "422 chiqadi"],
             "Brauzer cheklovi."),
            ("Cookie turi `int` bo'lsa va `a=abc` yuborilsa?", ["422", "0", "None", "200"], "Tur tekshiruvi ishlaydi."),
            ("Rolni qayerdan olish kerak?", ["Server bazasidan yoki imzosi tekshirilgan tokendan", "Cookie'dan", "Query'dan", "User-Agent'dan"], "36–39-mavzular."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /til/{kod}` endpoint'i `til` cookie'sini o'rnatsin (`max_age` — 30 kun), `GET /salom` esa cookie'dagi tilga qarab \"Salom\", \"Привет\" yoki \"Hello\" qaytarsin. TestClient'da ketma-ket chaqirib sinang.",
    "2) `POST /chiqish` — `delete_cookie` bilan sessiyani o'chiring va javobdagi `set-cookie` sarlavhasi qanday ko'rinishini kuzating.",
    "3) 15.3-darsdagi xavfli `/admin` misolini qanday tuzatish mumkinligini o'z so'zingiz bilan yozing.",
]

EXTRA = [
    ("Cookie o'qish vositasi?", ["`Cookie()`", "`Query()`", "`Session()`", "`Header(\"cookie\")` majburiy"], "FastAPI Cookie."),
    ("Server cookie'ni qanday o'rnatadi?", ["`Set-Cookie` sarlavhasi", "Body'da", "Query'da", "Status kodda"], "Javob sarlavhasi."),
    ("`HttpOnly` nima qiladi?", ["JS cookie'ni o'qiy olmaydi", "Faqat HTTP da ishlaydi", "Cookie'ni shifrlaydi", "Muddatni belgilaydi"], "XSS himoyasi."),
    ("Cookie qiymatiga ishonish mumkinmi?", ["Yo'q", "Ha", "HttpOnly bo'lsa", "Secure bo'lsa"], "Mijoz o'zgartira oladi."),
    ("Majburiy cookie yo'q bo'lsa?", ["422, loc: [\"cookie\", nom]", "401", "None", "404"], "Odatiy tekshiruv."),
]
