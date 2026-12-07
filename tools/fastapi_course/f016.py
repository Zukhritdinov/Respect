"""16-mavzu: Header parametrlari (FastAPI hujjati: Header Parameters).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Header Parameters), MDN: HTTP headers.
Barcha misollar TestClient bilan tekshiriladi (TestClient standart holatda `User-Agent: testclient` yuboradi).
"""

STYLE = 2

TOPIC = {
    "id": 16,
    "group": "1-qism: Asoslar",
    "title": "Header parametrlari",
    "emoji": "📨",
    "description": "HTTP sarlavhalarini Header() bilan o'qish, pastki chiziqning chiziqchaga avtomatik o'girilishi, katta-kichik harf farqsizligi, takroriy sarlavhalar va keng tarqalgan sarlavhalar.",
}

LESSONS = [
    # ------------------------------------------------------------------ 16.1
    {
        "id": "16.1",
        "title": "Header() va nomlarning avtomatik o'girilishi",
        "body": [
            ("p", "Har bir HTTP so'rov, URL va body'dan tashqari, **sarlavhalar** (headers) bilan keladi: brauzer turi (`User-Agent`), qaysi tilni afzal ko'rishi (`Accept-Language`), "
                  "kimligini tasdiqlovchi token (`Authorization`) va hokazo. Ular `Nom: qiymat` ko'rinishidagi qatorlar."),
            ("p", "Sarlavha nomlarida odatda chiziqcha bo'ladi (`User-Agent`), Python o'zgaruvchilarida esa chiziqcha bo'lishi mumkin emas. FastAPI buni o'zi hal qiladi: "
                  "`Header()` bilan belgilangan parametr nomidagi `_` ni `-` ga almashtiradi va katta-kichik harfga e'tibor bermaydi."),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Header

app = FastAPI()


@app.get("/kim")
def kim(user_agent: Annotated[str | None, Header()] = None, x_til: Annotated[str, Header()] = "uz"):
    return {"brauzer": user_agent, "til": x_til}


@app.get("/maxfiy")
def maxfiy(x_api_kalit: Annotated[str, Header()]):
    return {"kalit_uzunligi": len(x_api_kalit)}''',
                "http": [("GET", "/kim"), ("GET", "/kim", {"headers": {"User-Agent": "Mozilla/5.0", "X-Til": "en"}}), ("GET", "/maxfiy"),
                         ("GET", "/maxfiy", {"headers": {"x-api-kalit": "k-12345"}})],
                "out": '''→ GET /kim
← 200
{"brauzer": "testclient", "til": "uz"}

→ GET /kim
  User-Agent: Mozilla/5.0
  X-Til: en
← 200
{"brauzer": "Mozilla/5.0", "til": "en"}

→ GET /maxfiy
← 422
{"detail": [{"type": "missing", "loc": ["header", "x-api-kalit"], "msg": "Field required", "input": null}]}

→ GET /maxfiy
  x-api-kalit: k-12345
← 200
{"kalit_uzunligi": 7}''',
                "lines": [(9, "`user_agent` → `user-agent` sarlavhasi; `x_til` → `x-til`. Harf katta-kichikligi muhim emas: `User-Agent` ham, `user-agent` ham bir xil."),
                          (14, "Standart qiymatsiz sarlavha — majburiy. Xatodagi `loc` da sarlavhaning **haqiqiy** nomi: `x-api-kalit` (chiziqcha bilan).")],
            }),
            ("p", "Birinchi so'rovga qarang: biz `User-Agent` yubormadik, lekin `testclient` keldi — har bir HTTP mijoz bu sarlavhani o'zi qo'shadi (brauzer — o'z nomini, `curl` — `curl/8.x`). "
                  "To'rtinchi so'rovda sarlavha kichik harflar bilan yozildi va baribir topildi."),
            ("tip", "`X-` bilan boshlanadigan nomlar (`X-Til`, `X-Api-Kalit`) — an'anaviy ravishda \"standartdan tashqari, ilovaning o'z sarlavhasi\" degani. "
                    "Hozirgi tavsiyalarda `X-` prefiksi majburiy emas, lekin amalda hali ham keng ishlatiladi."),
            ("summary", [
                "Sarlavha o'qish: `Annotated[str | None, Header()] = None`.",
                "Parametr nomidagi `_` avtomatik `-` ga o'giriladi: `user_agent` → `user-agent`.",
                "Sarlavha nomlari katta-kichik harfga sezgir emas.",
                "Majburiy sarlavha yo'q bo'lsa — 422, `loc: [\"header\", \"haqiqiy-nom\"]`.",
            ]),
        ],
        "exercises": [
            ("`accept_language` parametri qaysi sarlavhaga mos keladi? (kichik harflar bilan)", ["accept-language"]),
            ("Sarlavha nomlari katta-kichik harfga sezgirmi? (ha/yo'q)", ["yo'q", "yoq"]),
            ("Natija nima?\n`from typing import Annotated`\n`from fastapi import FastAPI, Header`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f(x_son: Annotated[int, Header()] = 0): return x_son * 2`\n`print(TestClient(app).get(\"/x\", headers={\"X-SON\": \"21\"}).json())`", ["42"],
             'from typing import Annotated\nfrom fastapi import FastAPI, Header\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/x")\ndef f(x_son: Annotated[int, Header()] = 0): return x_son * 2\nprint(TestClient(app).get("/x", headers={"X-SON": "21"}).json())'),
        ],
        "quiz": [
            ("`user_agent: Annotated[str, Header()]` qaysi sarlavhani o'qiydi?", ["User-Agent", "user_agent", "UserAgent", "Agent"], "`_` → `-`."),
            ("`X-Til: en` va `x-til: en` — farqi?", ["Yo'q, nomlar katta-kichik harfga sezgir emas", "Ha, biri ishlamaydi", "Faqat HTTPS da farq", "Ikkinchisi 422"], "HTTP qoidasi."),
            ("Majburiy `x_api_kalit` sarlavhasi bo'lmasa, `loc`?", ["[\"header\", \"x-api-kalit\"]", "[\"header\", \"x_api_kalit\"]", "[\"query\", \"x_api_kalit\"]", "[\"body\"]"], "Haqiqiy nom."),
            ("`User-Agent` yubormasangiz ham nega qiymat keladi?", ["HTTP mijoz uni o'zi qo'shadi", "FastAPI o'ylab topadi", "Server qo'shadi", "Kelmaydi"], "testclient, curl/..., brauzer nomi."),
            ("Sarlavha qiymati `int` turiga o'giriladimi?", ["Ha, tur izohi bo'yicha", "Yo'q, doim matn", "Faqat body'da", "Faqat Query'da"], "Odatiy Pydantic tekshiruvi."),
        ],
    },
    # ------------------------------------------------------------------ 16.2
    {
        "id": "16.2",
        "title": "convert_underscores va takroriy sarlavhalar",
        "body": [
            ("p", "Kamdan-kam hollarda sarlavha nomida haqiqatan **pastki chiziq** bo'ladi (ba'zi eski tizimlar shunday yuboradi). Avtomatik o'girishni o'chirish uchun `convert_underscores=False` ishlatiladi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Header

app = FastAPI()


@app.get("/eski-tizim")
def eski(x_til: Annotated[str | None, Header(convert_underscores=False)] = None):
    return {"x_til": x_til}''',
                "http": [("GET", "/eski-tizim", {"headers": {"X-Til": "en"}}), ("GET", "/eski-tizim", {"headers": {"x_til": "en"}})],
                "out": '''→ GET /eski-tizim
  X-Til: en
← 200
{"x_til": null}

→ GET /eski-tizim
  x_til: en
← 200
{"x_til": "en"}''',
                "lines": [(9, "Endi parametr aynan `x_til` (pastki chiziq bilan) sarlavhasini qidiradi. Chiziqchali `X-Til` unga mos kelmaydi — birinchi so'rov shuni ko'rsatadi.")],
            }),
            ("warn", "Ko'p proksi-serverlar (masalan, Nginx standart sozlamada) nomida pastki chiziq bo'lgan sarlavhalarni **jimgina tashlab yuboradi**. Shuning uchun o'z API'ingizda "
                     "faqat chiziqchali nomlardan foydalaning; `convert_underscores=False` faqat eski tizimlar bilan ishlash uchun."),
            ("h", "Bir sarlavha bir necha marta"),
            ("p", "HTTP'da bitta sarlavha so'rovda bir necha marta kelishi mumkin. Barcha qiymatlarni olish uchun tur — ro'yxat (query'dagi `?teg=a&teg=b` ga o'xshash, 7.3-dars):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Header

app = FastAPI()


@app.get("/teglar")
def teglar(x_teg: Annotated[list[str] | None, Header()] = None):
    return {"teglar": x_teg}''',
                "http": [("GET", "/teglar", {"headers": [("X-Teg", "python"), ("X-Teg", "api")]}), ("GET", "/teglar")],
                "out": '''→ GET /teglar
  X-Teg: python
  X-Teg: api
← 200
{"teglar": ["python", "api"]}

→ GET /teglar
← 200
{"teglar": null}''',
                "lines": [(9, "`list[str]` — takroriy sarlavhaning barcha qiymatlari ro'yxatga yig'iladi. Header uchun `Header()` belgisi bilan ro'yxat to'g'ri ishlaydi.")],
            }),
            ("summary", [
                "`Header(convert_underscores=False)` — nomdagi `_` ni saqlab qolish (faqat eski tizimlar uchun).",
                "Pastki chiziqli sarlavhalar ko'p proksilarda tashlab yuboriladi — o'z API'ingizda chiziqcha ishlating.",
                "Takroriy sarlavha: `Annotated[list[str] | None, Header()] = None`.",
            ]),
        ],
        "exercises": [
            ("Sarlavha nomidagi `_` ning `-` ga o'girilishini o'chiradigan `Header` argumenti?", ["convert_underscores", "convert_underscores=False"]),
            ("Takroriy sarlavhaning barcha qiymatlarini olish uchun tur izohi? (matnlar)", ["list[str]"]),
        ],
        "quiz": [
            ("`convert_underscores=False` bilan `x_til` parametri `X-Til` sarlavhasini o'qiydimi?", ["Yo'q", "Ha", "Faqat kichik harfda", "422"], "Endi aynan `x_til` qidiriladi."),
            ("Nginx pastki chiziqli sarlavhalar bilan standart holatda nima qiladi?", ["Tashlab yuboradi", "O'zgartirmaydi", "Chiziqchaga aylantiradi", "Xato qaytaradi"], "Shuning uchun chiziqcha."),
            ("Takroriy `X-Teg: a`, `X-Teg: b` va `x_teg: list[str]`?", ["[\"a\", \"b\"]", "\"b\"", "\"a, b\"", "422"], "Ro'yxatga yig'iladi."),
            ("O'z API'ingizda sarlavha nomlari qanday bo'lishi kerak?", ["Chiziqcha bilan (X-Api-Kalit)", "Pastki chiziq bilan", "Bo'shliq bilan", "Farqi yo'q"], "Proksilar bilan muammo bo'lmasin."),
            ("Takroriy sarlavha yuborilmasa (`= None`)?", ["None", "[]", "422", "\"\""], "Standart qiymat."),
        ],
    },
    # ------------------------------------------------------------------ 16.3
    {
        "id": "16.3",
        "title": "Amaliyot: til va API versiyasi, mavzu xulosasi",
        "body": [
            ("p", "Sarlavhalar \"so'rov haqidagi ma'lumot\" uchun qulay joy: ular resursning o'zini emas, uni **qanday** qaytarishni belgilaydi. Masalan, javob tili va API versiyasi:"),
            ("code", {
                "code": '''from typing import Annotated, Literal

from fastapi import FastAPI, Header

app = FastAPI()

SALOM = {"uz": "Salom", "ru": "Привет", "en": "Hello"}


@app.get("/salom")
def salom(
    accept_language: Annotated[str, Header()] = "uz",
    x_api_versiya: Annotated[Literal["1", "2"], Header()] = "1",
):
    til = accept_language.split(",")[0].split("-")[0].lower()
    matn = SALOM.get(til, SALOM["uz"])
    if x_api_versiya == "2":
        return {"xabar": matn, "til": til, "versiya": 2}
    return matn''',
                "http": [("GET", "/salom"), ("GET", "/salom", {"headers": {"Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8"}}),
                         ("GET", "/salom", {"headers": {"Accept-Language": "en-US", "X-Api-Versiya": "2"}}), ("GET", "/salom", {"headers": {"X-Api-Versiya": "3"}})],
                "out": '''→ GET /salom
← 200
"Salom"

→ GET /salom
  Accept-Language: ru-RU,ru;q=0.9,en;q=0.8
← 200
"Привет"

→ GET /salom
  Accept-Language: en-US
  X-Api-Versiya: 2
← 200
{"xabar": "Hello", "til": "en", "versiya": 2}

→ GET /salom
  X-Api-Versiya: 3
← 422
{"detail": [{"type": "literal_error", "loc": ["header", "x-api-versiya"], "msg": "Input should be '1' or '2'", "input": "3", "ctx": {"expected": "'1' or '2'"}}]}''',
                "lines": [(12, "`Accept-Language` — standart sarlavha: brauzer foydalanuvchi tillarini afzallik tartibida yuboradi."),
                          (13, "O'z sarlavhamiz, faqat ikki qiymat ruxsat etilgan (`Literal`, 9.1-dars). Sarlavha qiymati doim matn, shuning uchun `\"1\"`, `\"2\"`."),
                          (15, "`\"ru-RU,ru;q=0.9,...\"` dan birinchi tilni ajratamiz: vergulgacha → `ru-RU`, chiziqchagacha → `ru`."),
                          (16, "Noma'lum til bo'lsa — o'zbekcha.")],
            }),
            ("p", "`Accept-Language` sarlavhasidagi `q=0.9` — \"afzallik darajasi\" (1 dan 0 gacha). To'liq tahlil uchun ularni tartiblash kerak bo'ladi; bizning soddalashtirilgan kodimiz faqat birinchi tilni oladi."),
            ("table", [
                ["Sarlavha", "Kim yuboradi", "Nima uchun"],
                ["`User-Agent`", "Mijoz", "Brauzer/dastur turi"],
                ["`Accept-Language`", "Brauzer", "Afzal ko'rilgan tillar"],
                ["`Authorization`", "Mijoz", "Token yoki login ma'lumoti (36–39-mavzular)"],
                ["`Content-Type`", "Mijoz va server", "Body formati, masalan `application/json`"],
                ["`Cookie` / `Set-Cookie`", "Brauzer / server", "15-mavzu"],
                ["`X-Request-ID`", "Mijoz yoki proksi", "So'rovni loglarda kuzatish"],
            ]),
            ("warn", "Sarlavhalar ham cookie kabi mijoz qo'lida: `User-Agent` yoki `X-Forwarded-For` ni istalgancha soxtalashtirish mumkin. Ular asosida xavfsizlik qarorlari qabul qilmang "
                     "(masalan, \"faqat shu IP'dan ruxsat\" — proksi orqasida bu alohida sozlashni talab qiladi, 69-mavzu)."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Ixtiyoriy sarlavha", "`user_agent: Annotated[str | None, Header()] = None`"],
                ["Majburiy sarlavha", "`x_api_kalit: Annotated[str, Header()]`"],
                ["Takroriy sarlavha", "`x_teg: Annotated[list[str] | None, Header()] = None`"],
                ["Pastki chiziqli nom", "`Header(convert_underscores=False)`"],
                ["Bir nechta sarlavhani modelga yig'ish", "`Annotated[Model, Header()]` (18-mavzu)"],
            ]),
            ("summary", [
                "Sarlavhalar — so'rov haqidagi qo'shimcha ma'lumot: til, versiya, token, format.",
                "Sarlavha qiymatlari ham tur bo'yicha tekshiriladi (`Literal`, `int` va hokazo).",
                "Sarlavhalarni mijoz soxtalashtira oladi — ularga ishonib huquq bermang.",
            ]),
        ],
        "exercises": [
            ("Brauzer afzal ko'rgan tillarni yuboradigan standart sarlavha nomi?", ["Accept-Language", "accept-language"]),
            ("Token yuboriladigan standart sarlavha nomi?", ["Authorization", "authorization"]),
            ("Natija nima?\n`print(\"ru-RU,ru;q=0.9\".split(\",\")[0].split(\"-\")[0])`", ["ru"], 'print("ru-RU,ru;q=0.9".split(",")[0].split("-")[0])'),
        ],
        "quiz": [
            ("`X-Api-Versiya: 3`, tur `Literal[\"1\", \"2\"]`?", ["422 literal_error", "200, versiya 1", "404", "500"], "Ruxsat etilmagan qiymat."),
            ("`Accept-Language` dagi `q=0.9`?", ["Afzallik darajasi", "Sifat foizi", "Versiya", "Til kodi"], "1 — eng afzal."),
            ("Body formati qaysi sarlavhada?", ["Content-Type", "Accept", "User-Agent", "Host"], "application/json kabi."),
            ("`User-Agent` bo'yicha xavfsizlik qarori qabul qilish to'g'rimi?", ["Yo'q, uni soxtalashtirish oson", "Ha", "Faqat HTTPS da", "Faqat mobil uchun"], "Mijoz nazoratida."),
            ("Sarlavhalar odatda nima uchun ishlatiladi?", ["Resursni qanday qaytarishni belgilash va metadata uchun", "Asosiy ma'lumotni yuborish uchun", "Fayl yuklash uchun", "Hech nima"], "Til, versiya, token."),
        ],
    },
]

HOMEWORK = [
    "1) `GET /narx/{mahsulot_id}` — `X-Valyuta` sarlavhasi (`Literal[\"UZS\", \"USD\"]`, standart `UZS`) bo'yicha narxni qaytarsin (kursni o'zingiz belgilang).",
    "2) `X-Request-ID` sarlavhasini qabul qiling (ixtiyoriy); berilmagan bo'lsa `uuid4()` bilan yarating va javobda qaytaring.",
    "3) `X-Teg` sarlavhasini uch marta yuborib, takroriy sarlavhalar ro'yxatga yig'ilishini tekshiring.",
]

EXTRA = [
    ("Sarlavha o'qish vositasi?", ["`Header()`", "`Query()`", "`Meta()`", "`Request.header`"], "FastAPI Header."),
    ("`x_til` parametri qaysi sarlavha?", ["x-til", "x_til", "XTil", "til"], "`_` → `-`."),
    ("Sarlavha nomlari katta-kichik harfga sezgirmi?", ["Yo'q", "Ha", "Faqat X- larda", "Faqat HTTP/2 da"], "HTTP qoidasi."),
    ("Takroriy sarlavha uchun tur?", ["list[str]", "set", "str", "tuple"], "Ro'yxat."),
    ("Pastki chiziqli sarlavhalar xavfi?", ["Proksilar tashlab yuborishi mumkin", "Tez ishlaydi", "Shifrlanadi", "Xavfi yo'q"], "Nginx standart sozlamasi."),
]
