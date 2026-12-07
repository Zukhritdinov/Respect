"""3-mavzu: Birinchi qadamlar (FastAPI hujjati: First Steps).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — First Steps), Lubanovich 3-bob, B. Nurmamatov "FastAPI ga kirish" slaydlari.
Har bir ilova misoli TestClient orqali haqiqatan ishga tushirib tekshiriladi (FastAPI 0.16x).
"""

STYLE = 2

TOPIC = {
    "id": 3,
    "group": "1-qism: Asoslar",
    "title": "Birinchi qadamlar",
    "emoji": "🚀",
    "description": "FastAPI'ni o'rnatish, birinchi ilova, avtomatik hujjatlar (Swagger, OpenAPI), path, HTTP metodlar va dekoratorlar.",
}

LESSONS = [
    # ------------------------------------------------------------------ 3.1
    {
        "id": "3.1",
        "title": "Birinchi ilova va server",
        "body": [
            ("p", "**FastAPI** — Python'da veb **API** yozish uchun framework. API — bu boshqa dasturlar (sayt, mobil ilova, Telegram bot) murojaat qilib, "
                  "ma'lumot oladigan yoki yuboradigan \"eshik\". Masalan, mobil ilova `GET /products` deb so'rasa, server mahsulotlar ro'yxatini JSON ko'rinishida qaytaradi."),
            ("life", "Restoran: mijoz (mobil ilova) ofitsiantga (API) buyurtma beradi, ofitsiant oshxonaga (server kodi, baza) yetkazadi va tayyor ovqatni (JSON javob) olib keladi. "
                     "Mijoz oshxonaga kirmaydi — faqat menyudagi narsalarni so'raydi."),
            ("h", "Nega aynan FastAPI?"),
            ("list", [
                "**Tez**: Starlette (veb qism) va Pydantic (ma'lumot tekshiruvi) ustiga qurilgan — Python frameworklari orasida eng tezlaridan biri.",
                "**Tur izohlari asosida ishlaydi**: parametr turini bir marta yozasiz — FastAPI ma'lumotni o'zi tekshiradi, o'giradi va hujjatlashtiradi (1-mavzu).",
                "**Avtomatik hujjat**: kod yozishingiz bilan brauzerda interaktiv hujjat paydo bo'ladi (3.2-dars).",
                "**async qo'llab-quvvatlash**: ko'p so'rovlarni kutishsiz qayta ishlay oladi (2-mavzu).",
            ]),
            ("h", "1-qadam. O'rnatish"),
            ("p", "Har bir loyiha uchun alohida virtual muhit yarating (Python kursi, 18.3-dars). So'ng FastAPI'ni \"standart\" qo'shimchalari bilan o'rnating — "
                  "unga server (Uvicorn) va `fastapi` buyrug'i ham kiradi:"),
            ("shell", "PS> python -m venv .venv\nPS> .venv\\Scripts\\Activate.ps1\n(.venv) PS> pip install \"fastapi[standard]\""),
            ("warn", "PowerShell'da qo'shtirnoqlarni unutmang: `\"fastapi[standard]\"`. Ba'zi terminallar kvadrat qavslarni maxsus belgi deb tushunadi."),
            ("h", "2-qadam. Eng kichik ilova"),
            ("p", "`main.py` faylini yarating:"),
            ("code", {
                "title": "main.py",
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/")\nasync def bosh_sahifa():\n    return {"xabar": "Salom, dunyo!"}',
                "http": [("GET", "/")],
                "out": "→ GET /\n← 200\n{\"xabar\": \"Salom, dunyo!\"}",
                "lines": [(1, "`FastAPI` klassini import qilamiz — butun ilova shu klassdan yaratiladi."),
                          (3, "`app` — ilovaning o'zi. Server aynan shu nom orqali ilovani topadi, shuning uchun nomini eslab qoling."),
                          (6, "Dekorator: \"`/` manziliga **GET** so'rov kelsa, pastdagi funksiyani chaqir\" degani. Bu haqda 3.3-darsda batafsil."),
                          (7, "So'rovni qayta ishlovchi funksiya. `async def` — asinxron funksiya (2-mavzu); oddiy `def` ham ishlaydi."),
                          (8, "Python lug'atini qaytaramiz — FastAPI uni avtomatik **JSON** ga aylantirib, mijozga yuboradi.")],
            }),
            ("p", "Darsdagi \"Natija\" bloklarida `→` — mijoz yuborgan so'rov, `←` — server javobining **status kodi** (200 — \"hammasi joyida\"), keyingi qator — javob tanasi. "
                  "Bu natijalar haqiqiy ilovani ishga tushirib olingan."),
            ("h", "3-qadam. Serverni ishga tushirish"),
            ("shell", "(.venv) PS> fastapi dev main.py\n\n   Serving at: http://127.0.0.1:8000\n   API docs:   http://127.0.0.1:8000/docs\n   ...\n   Application startup complete."),
            ("p", "Endi brauzerda **http://127.0.0.1:8000** ni oching — `{\"xabar\":\"Salom, dunyo!\"}` ko'rinadi. "
                  "`fastapi dev` — rivojlantirish rejimi: faylni saqlashingiz bilan server o'zi qayta yuklanadi. Serverni to'xtatish — **Ctrl + C**."),
            ("table", [
                ["Buyruq", "Qachon"],
                ["`fastapi dev main.py`", "Rivojlantirish: avtomatik qayta yuklash, faqat o'z kompyuteringizdan kirish mumkin"],
                ["`fastapi run main.py`", "Ishlab chiqarish (production): qayta yuklashsiz, tarmoqdan kirish mumkin"],
                ["`uvicorn main:app --reload`", "Eski darsliklarda uchraydigan usul — natija `fastapi dev` bilan bir xil"],
            ]),
            ("tip", "`uvicorn main:app` dagi `main` — fayl nomi (`main.py`, kengaytmasiz), `app` — fayl ichidagi o'zgaruvchi. Fayl yoki o'zgaruvchi boshqacha nomlansa, buyruq ham o'zgaradi."),
            ("summary", [
                "API — boshqa dasturlar murojaat qiladigan \"eshik\"; FastAPI uni Python'da yozish uchun.",
                "O'rnatish: virtual muhitda `pip install \"fastapi[standard]\"`.",
                "`app = FastAPI()` — ilova; `@app.get(\"/\")` — manzil va metod; funksiya qaytargan lug'at JSON bo'lib ketadi.",
                "`fastapi dev main.py` — rivojlantirish serveri (http://127.0.0.1:8000), to'xtatish — Ctrl + C.",
            ]),
        ],
        "exercises": [
            ("FastAPI'ni standart qo'shimchalari bilan o'rnatish buyrug'ini yozing:", ["pip install \"fastapi[standard]\"", "pip install fastapi[standard]"]),
            ("Rivojlantirish serverini ishga tushirish buyrug'i: `fastapi ____ main.py`", ["dev"]),
            ("`uvicorn main:app` da `app` nima? (bir so'z: fayl yoki o'zgaruvchi)", ["o'zgaruvchi", "ozgaruvchi", "variable"]),
        ],
        "quiz": [
            ("FastAPI funksiyasi `{\"a\": 1}` lug'atini qaytarsa, mijozga nima boradi?", ["JSON: `{\"a\": 1}`", "Python kodi", "HTML sahifa", "Hech narsa"],
             "FastAPI lug'atni avtomatik JSON ga aylantiradi."),
            ("`fastapi dev` va `fastapi run` farqi?", ["dev — avtomatik qayta yuklaydigan rivojlantirish rejimi, run — production", "Farqi yo'q", "run tezroq yoziladi", "dev faqat Linux'da"],
             "dev faylni saqlaganda serverni o'zi qayta yuklaydi."),
            ("Serverni to'xtatish uchun?", ["Ctrl + C", "Ctrl + Z", "exit()", "Brauzerni yopish"], "Terminaldagi jarayonni to'xtatadi."),
            ("`uvicorn api:server` buyrug'i qaysi faylni va qaysi o'zgaruvchini ishga tushiradi?", ["`api.py` fayldagi `server` o'zgaruvchisi", "`server.py` dagi `api`",
                                                                                                   "`api` papkasini", "Xato buyruq"],
             "`fayl:ozgaruvchi`."),
            ("Status kodi 200 nimani bildiradi?", ["So'rov muvaffaqiyatli bajarildi", "Sahifa topilmadi", "Server xatosi", "Ruxsat yo'q"], "2xx — muvaffaqiyat."),
            ("FastAPI qaysi ikki kutubxona ustiga qurilgan?", ["Starlette va Pydantic", "Django va Flask", "NumPy va Pandas", "React va Node"],
             "Starlette — veb qism, Pydantic — ma'lumot tekshiruvi."),
        ],
    },
    # ------------------------------------------------------------------ 3.2
    {
        "id": "3.2",
        "title": "Avtomatik hujjatlar va OpenAPI",
        "body": [
            ("p", "FastAPI'ning eng yoqimli imkoniyatlaridan biri: siz faqat kod yozasiz, API **hujjati** esa avtomatik paydo bo'ladi va kod o'zgarishi bilan yangilanib turadi. "
                  "Frontend dasturchi yoki mobil ilova muallifi qaysi manzillar borligini, nima yuborish va nima olish mumkinligini shu yerdan ko'radi."),
            ("h", "Uchta manzil"),
            ("table", [
                ["Manzil", "Nima"],
                ["`/docs`", "**Swagger UI** — interaktiv hujjat: har bir so'rovni brauzerning o'zida sinab ko'rish mumkin (\"Try it out\" tugmasi)"],
                ["`/redoc`", "**ReDoc** — o'qish uchun chiroyli, bir sahifali hujjat"],
                ["`/openapi.json`", "Mashina o'qiydigan **OpenAPI sxemasi** — ikkala hujjat ham shu fayldan yasaladi"],
            ]),
            ("tip", "Serverni ishga tushiring va http://127.0.0.1:8000/docs ni oching. `GET /` qatorini bosing → **Try it out** → **Execute**. Pastda serverning haqiqiy javobi chiqadi — "
                    "bu API'ni tekshirishning eng tez usuli."),
            ("h", "OpenAPI sxemasi nima?"),
            ("p", "**OpenAPI** — API'ni tasvirlash uchun xalqaro standart. **Sxema** — shu standartga ko'ra yozilgan tavsif: qaysi manzillar bor, ular qaysi metodlarni qabul qiladi, "
                  "qanday ma'lumot kutadi va nima qaytaradi. FastAPI uni kodingizdan avtomatik yasaydi. Kichik ilovaning sxemasi qanday ko'rinishini ko'raylik:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI(title="Kutubxona API", version="1.0")\n\n\n@app.get("/kitoblar")\ndef kitoblar():\n    return ["O\'tkan kunlar", "Kecha va kunduz"]',
                "http": [("GET", "/kitoblar"), ("GET", "/openapi.json")],
                "out": "→ GET /kitoblar\n← 200\n[\"O'tkan kunlar\", \"Kecha va kunduz\"]\n\n→ GET /openapi.json\n← 200\n{\"openapi\": \"3.1.0\", \"info\": {\"title\": \"Kutubxona API\", \"version\": \"1.0\"}, \"paths\": {\"/kitoblar\": {\"get\": {\"summary\": \"Kitoblar\", \"operationId\": \"kitoblar_kitoblar_get\", \"responses\": {\"200\": {\"description\": \"Successful Response\", \"content\": {\"application/json\": {\"schema\": {}}}}}}}}}",
                "lines": [(3, "`title` va `version` — hujjat sarlavhasida ko'rinadigan nom va versiya. Ular sxemaning `info` qismiga tushadi."),
                          (6, "Bitta manzil — u sxemaning `paths` qismida paydo bo'ladi."),
                          (8, "Funksiya ro'yxat qaytaradi — JSON massivga aylanadi. `summary` maydoni funksiya nomidan avtomatik yasaldi: `kitoblar` → \"Kitoblar\".")],
            }),
            ("p", "Sxema uzun ko'rinadi, lekin uni qo'lda o'qish shart emas — uni dasturlar o'qiydi. Masalan, shu sxema asosida frontend uchun tayyor kod (SDK) generatsiya qilish mumkin (81-mavzu)."),
            ("h", "Hujjatni boyitish"),
            ("p", "Funksiyaning docstring'i (Python kursi, 13.4) avtomatik ravishda hujjatdagi tavsifga aylanadi. Dekoratorga `summary` va `tags` berib, bo'limlarga ajratish mumkin:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/kitoblar", tags=["Kitoblar"], summary="Barcha kitoblar")\ndef kitoblar():\n    """Kutubxonadagi barcha kitoblar ro\'yxatini qaytaradi."""\n    return []',
                "http": [("GET", "/kitoblar")],
                "out": "→ GET /kitoblar\n← 200\n[]",
                "lines": [(6, "`tags` — Swagger'da shu nomdagi bo'lim ostida guruhlanadi, `summary` — qisqa sarlavha."),
                          (8, "Docstring hujjatda batafsil tavsif sifatida ko'rinadi — kod va hujjat bir joyda saqlanadi.")],
            }),
            ("warn", "Ishlab chiqarishda (production) hujjat sahifalari hammaga ochiq bo'lishi xavfsizlik nuqtai nazaridan har doim ham yaxshi emas. Ularni o'chirish yoki yashirish usuli 98-mavzuda."),
            ("summary", [
                "`/docs` — Swagger UI (interaktiv), `/redoc` — ReDoc, `/openapi.json` — sxemaning o'zi.",
                "OpenAPI — API'ni tasvirlash standarti; FastAPI sxemani kodingizdan avtomatik yasaydi.",
                "`FastAPI(title=..., version=...)` — hujjat sarlavhasi; docstring — tavsif; `tags`, `summary` — bo'lim va sarlavha.",
                "Swagger'dagi \"Try it out\" — API'ni brauzerda tekshirishning eng tez usuli.",
            ]),
        ],
        "exercises": [
            ("Interaktiv Swagger hujjati qaysi manzilda? (`/` bilan)", ["/docs"]),
            ("Mashina o'qiydigan sxema fayli manzili:", ["/openapi.json"]),
            ("Endpoint'larni hujjatda bo'limlarga ajratuvchi dekorator parametri:", ["tags"]),
        ],
        "quiz": [
            ("`/docs` va `/redoc` ikkalasi qaysi fayldan yasaladi?", ["`/openapi.json`", "`main.py` dan to'g'ridan-to'g'ri", "`README.md`", "Ular qo'lda yoziladi"],
             "Ikkala hujjat ham OpenAPI sxemasini o'qiydi."),
            ("Swagger UI ning asosiy afzalligi?", ["So'rovlarni brauzerda sinab ko'rish mumkin", "Tezroq ishlaydi", "Kod yozadi", "Bazani yaratadi"], "\"Try it out\" tugmasi."),
            ("OpenAPI nima?", ["API'ni tasvirlash uchun standart", "Python kutubxonasi", "Ma'lumotlar bazasi", "Brauzer"], "FastAPI sxemani shu standart bo'yicha yasaydi."),
            ("Funksiya docstring'i hujjatda qayerda ko'rinadi?", ["Endpoint tavsifida", "Hech qayerda", "Faqat terminalda", "URL ichida"], "Kod va hujjat bir joyda."),
            ("`FastAPI(title=\"Do'kon\")` nima qiladi?", ["Hujjat sarlavhasini o'rnatadi", "Server nomini o'zgartiradi", "Domen yaratadi", "Xato beradi"],
             "Sxemaning `info.title` qismi."),
            ("Hujjat kod o'zgarganda yangilanadimi?", ["Ha, avtomatik", "Yo'q, qo'lda yangilash kerak", "Faqat qayta o'rnatganda", "Faqat production'da"],
             "Sxema har safar koddan yasaladi."),
        ],
    },
    # ------------------------------------------------------------------ 3.3
    {
        "id": "3.3",
        "title": "Path, HTTP metodlar va dekorator",
        "body": [
            ("p", "Har bir so'rov ikki narsadan iborat: **qayerga** (path — manzil) va **nima qilish** (HTTP metod). FastAPI'da ular bitta dekoratorda yoziladi."),
            ("h", "Path — manzil"),
            ("p", "`https://shop.uz/products/15` manzilida domendan keyingi qism — `/products/15` — **path** (yo'l) deyiladi. Ba'zan uni *endpoint* yoki *route* (marshrut) ham deyishadi."),
            ("h", "HTTP metodlar — nima qilish"),
            ("table", [
                ["Metod", "Ma'nosi", "Hayotiy misol"],
                ["`GET`", "Ma'lumotni **olish**", "Mahsulotlar ro'yxatini ko'rish"],
                ["`POST`", "Yangi ma'lumot **yaratish**", "Yangi buyurtma berish"],
                ["`PUT`", "Mavjud ma'lumotni **yangilash** (to'liq)", "Profilni tahrirlash"],
                ["`PATCH`", "Qisman yangilash", "Faqat telefon raqamini o'zgartirish"],
                ["`DELETE`", "**O'chirish**", "Buyurtmani bekor qilish"],
            ]),
            ("p", "FastAPI'da metodlarni **operatsiya** deb ham ataydi, `@app.get(...)` esa \"path operatsiya dekoratori\". Bitta path'ga bir nechta metod berish mumkin — har biri o'z funksiyasiga tushadi:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\nvazifalar = ["Dars tayyorlash"]\n\n\n@app.get("/vazifalar")\ndef royxat():\n    return vazifalar\n\n\n@app.post("/vazifalar")\ndef qoshish():\n    vazifalar.append("Yangi vazifa")\n    return {"jami": len(vazifalar)}',
                "http": [("GET", "/vazifalar"), ("POST", "/vazifalar"), ("GET", "/vazifalar"), ("DELETE", "/vazifalar")],
                "out": "→ GET /vazifalar\n← 200\n[\"Dars tayyorlash\"]\n\n→ POST /vazifalar\n← 200\n{\"jami\": 2}\n\n→ GET /vazifalar\n← 200\n[\"Dars tayyorlash\", \"Yangi vazifa\"]\n\n→ DELETE /vazifalar\n← 405\n{\"detail\": \"Method Not Allowed\"}",
                "lines": [(4, "Hozircha ma'lumotni oddiy ro'yxatda saqlaymiz. Server qayta ishga tushsa, u tozalanadi — haqiqiy bazani 42-mavzuda ulaymiz."),
                          (7, "Bir xil path, GET metodi — ro'yxatni qaytaradi."),
                          (12, "Xuddi shu path, lekin POST — boshqa funksiya ishlaydi va yangi element qo'shadi."),
                          (14, "Javob sifatida qo'shilgandan keyingi umumiy sonni qaytaramiz.")],
            }),
            ("p", "Natijaga diqqat qiling: oxirgi so'rov — `DELETE` — uchun funksiya yozilmagan, shuning uchun FastAPI o'zi **405 Method Not Allowed** (\"bu metodga ruxsat yo'q\") javobini qaytardi. "
                  "Path umuman bo'lmasa — **404 Not Found** bo'ladi."),
            ("tip", "Brauzerning manzil qatoriga yozilgan har qanday so'rov — `GET`. `POST`, `PUT`, `DELETE` so'rovlarni sinash uchun `/docs` sahifasi, Postman yoki `curl` kerak."),
            ("h", "Funksiya nima qaytara oladi?"),
            ("p", "Lug'at va ro'yxatdan tashqari matn, son, `None`, Pydantic modeli (6-mavzu) va ular aralashmasini qaytarish mumkin — FastAPI hammasini JSON ga aylantiradi:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/matn")\ndef matn():\n    return "Salom"\n\n\n@app.get("/son")\ndef son():\n    return 42',
                "http": [("GET", "/matn"), ("GET", "/son")],
                "out": "→ GET /matn\n← 200\n\"Salom\"\n\n→ GET /son\n← 200\n42",
                "lines": [(8, "Matn ham JSON qiymat bo'lib ketadi — shuning uchun javobda qo'shtirnoq bilan ko'rinadi."),
                          (13, "Son JSON'da ham son bo'lib qoladi — qo'shtirnoqsiz, shuning uchun mijoz uni darhol hisoblashda ishlata oladi.")],
            }),
            ("h", "def yoki async def?"),
            ("p", "Ikkalasi ham ishlaydi. Qoidani 2-mavzuda batafsil ko'rdik: funksiya ichida `await` bilan chaqiriladigan kutubxona ishlatsangiz — `async def`; "
                  "oddiy (bloklovchi) kutubxonalar, masalan oddiy fayl o'qish yoki sinxron baza drayveri bo'lsa — oddiy `def`. Shubha bo'lsa — `def` xavfsizroq: FastAPI uni alohida oqimda bajaradi."),
            ("summary", [
                "Path — domendan keyingi manzil (`/vazifalar`); HTTP metod — nima qilish (GET, POST, PUT, PATCH, DELETE).",
                "`@app.get(\"/yol\")` — path operatsiya dekoratori; bitta path'ga har xil metodlar alohida funksiyalar bilan.",
                "Path bor, metod yo'q — 405; path umuman yo'q — 404.",
                "Funksiya lug'at, ro'yxat, matn, son yoki model qaytarishi mumkin — hammasi JSON bo'ladi.",
            ]),
        ],
        "exercises": [
            ("Yangi ma'lumot yaratish uchun odatda qaysi HTTP metod ishlatiladi?", ["POST"]),
            ("Path mavjud, lekin metod uchun funksiya yo'q bo'lsa, qaysi status kod qaytadi?", ["405"]),
            ("Natija nima? (status kodni yozing)\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`print(TestClient(app).get(\"/yoq\").status_code)`", ["404"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\nprint(TestClient(app).get("/yoq").status_code)'),
        ],
        "quiz": [
            ("`https://shop.uz/products/15` manzilining path qismi?", ["`/products/15`", "`shop.uz`", "`https`", "`15`"], "Domendan keyingi qism."),
            ("Ma'lumotni o'chirish uchun qaysi metod?", ["DELETE", "GET", "POST", "PUT"], "DELETE — o'chirish."),
            ("Brauzer manzil qatoridan qaysi so'rov yuboriladi?", ["GET", "POST", "DELETE", "PUT"], "Boshqa metodlar uchun /docs, Postman yoki curl kerak."),
            ("Bir path'ga GET va POST yozilgan, DELETE yozilmagan. DELETE so'rovi nima qaytaradi?", ["405 Method Not Allowed", "404 Not Found", "200", "500"],
             "Path bor, lekin metodga ruxsat yo'q."),
            ("`@app.post(\"/x\")` nima?", ["Path operatsiya dekoratori", "Oddiy izoh", "Import", "Klass"], "Path va metodni funksiyaga bog'laydi."),
            ("Funksiya `\"Salom\"` qaytarsa, JSON javob qanday ko'rinadi?", ["`\"Salom\"` (qo'shtirnoq bilan)", "`Salom`", "`{\"Salom\"}`", "Xato"], "Matn JSON qiymat sifatida yuboriladi."),
            ("Mavjud ma'lumotni qisman (bitta maydonini) yangilash uchun odatiy metod?", ["PATCH", "PUT", "POST", "GET"], "PUT — to'liq almashtirish."),
        ],
    },
    # ------------------------------------------------------------------ 3.4
    {
        "id": "3.4",
        "title": "Birinchi xatolar — diagnostika",
        "body": [
            ("p", "Boshlovchi FastAPI dasturchilari deyarli har doim bir xil xatolarga duch keladi. Ularni oldindan bilib olsangiz, ko'p vaqt tejaysiz. "
                  "Har bir xatoda avval **terminalni** o'qing — sabab deyarli doim o'sha yerda yozilgan bo'ladi."),
            ("table", [
                ["Belgi (terminal yoki brauzerda)", "Sababi", "Yechim"],
                ["`ModuleNotFoundError: No module named 'fastapi'`", "FastAPI boshqa muhitga o'rnatilgan yoki virtual muhit faol emas", "Satr boshida `(.venv)` bormi? Yo'q bo'lsa — faollashtiring va qayta o'rnating"],
                ["`'fastapi' is not recognized` / `fastapi` buyrug'i topilmadi", "`fastapi[standard]` emas, faqat `fastapi` o'rnatilgan", "`pip install \"fastapi[standard]\"`"],
                ["`Address already in use` / port band", "8000-port boshqa server tomonidan band (masalan, oldingi terminalda ochiq qolgan)", "Eski serverni Ctrl + C bilan to'xtating yoki `--port 8001`"],
                ["`Error loading ASGI app` / `Attribute \"app\" not found`", "`uvicorn main:app` dagi fayl yoki o'zgaruvchi nomi noto'g'ri", "Fayl nomi va `app = FastAPI()` qatorini tekshiring"],
                ["Brauzerda `{\"detail\":\"Not Found\"}`", "Bunday path yo'q (404) — ko'pincha imlo yoki oxirgi `/` farqi", "`/docs` dan mavjud path'larni ko'ring"],
                ["`{\"detail\":\"Method Not Allowed\"}`", "Path bor, lekin bu metod uchun funksiya yo'q (405)", "Metodni tekshiring (GET/POST)"],
                ["O'zgarishlar ko'rinmayapti", "Server `dev`/`--reload` siz ishga tushirilgan yoki fayl saqlanmagan", "Faylni saqlang; `fastapi dev` ishlating"],
            ]),
            ("h", "Ichki xato: 500"),
            ("p", "Agar funksiyangiz ichida Python xatosi chiqsa, mijoz **500 Internal Server Error** oladi, terminalda esa to'liq xato xabari (traceback) chiqadi:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/ortacha")\ndef ortacha():\n    ballar = []\n    return {"ortacha": sum(ballar) / len(ballar)}',
                "http": [("GET", "/ortacha")],
                "error": "ZeroDivisionError: division by zero",
                "lines": [(8, "Bo'sh ro'yxat — uzunligi 0."),
                          (9, "Nolga bo'lish. Server ishga tushirilganda mijoz `500 Internal Server Error` matnini oladi, terminalda esa aynan shu `ZeroDivisionError` xabari ko'rinadi. "
                              "Bu darsda sinov vositasi xatoni to'g'ridan-to'g'ri ko'rsatadi.")],
            }),
            ("warn", "500 xatosi — har doim **sizning kodingizdagi** muammo. Mijozga \"nimadir buzildi\" degan tushunarsiz javob ketmasligi uchun kutilgan xatolarni o'zingiz to'g'ri status kodi bilan qaytarishni 26-mavzuda (`HTTPException`) o'rganamiz."),
            ("h", "Oxirgi / (slash) haqida"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/kitoblar/")\ndef kitoblar():\n    return []',
                "http": [("GET", "/kitoblar/"), ("GET", "/kitoblar", {"follow_redirects": False})],
                "out": "→ GET /kitoblar/\n← 200\n[]\n\n→ GET /kitoblar\n← 307",
                "lines": [(6, "Path oxirida `/` bilan e'lon qilingan."),
                          (8, "Ikkinchi so'rov oxirgi `/` siz yuborildi — FastAPI uni **307** (vaqtinchalik yo'naltirish) bilan to'g'ri manzilga jo'natadi. Brauzer buni o'zi bajaradi, "
                              "lekin ba'zi mijozlar (masalan, POST so'rovlarda) bunda adashishi mumkin. Shuning uchun path'larni bir xil uslubda yozing.")],
            }),
            ("summary", [
                "Xatoni topishda avval terminalni o'qing.",
                "`ModuleNotFoundError` — virtual muhit faol emas; `fastapi` buyrug'i yo'q — `fastapi[standard]` o'rnatilmagan.",
                "Port band — eski serverni to'xtating yoki boshqa port.",
                "404 — path yo'q, 405 — metod yo'q, 500 — kodingiz ichida xato.",
                "Oxirgi `/` farqi 307 yo'naltirishga olib keladi — path'larni bir xil yozing.",
            ]),
        ],
        "exercises": [
            ("Funksiya ichida Python xatosi chiqsa, mijoz qaysi status kodini oladi?", ["500"]),
            ("Serverni boshqa portda ishga tushirish uchun qo'shiladigan parametr: `--____ 8001`", ["port"]),
            ("`ModuleNotFoundError: No module named 'fastapi'` ko'rsangiz, satr boshida nima borligini tekshirish kerak? (qavslari bilan)", ["(.venv)"]),
        ],
        "quiz": [
            ("`Address already in use` xatosi nimani bildiradi?", ["Port boshqa jarayon tomonidan band", "FastAPI o'rnatilmagan", "Kodda sintaksis xatosi", "Internet yo'q"],
             "Ko'pincha oldingi server ochiq qolgan."),
            ("Brauzerda `{\"detail\":\"Not Found\"}` chiqdi. Eng ehtimoliy sabab?", ["Bunday path yo'q", "Server o'chiq", "Metod noto'g'ri", "Baza ishlamayapti"], "404 — path topilmadi."),
            ("500 xatosi kimning muammosi?", ["Server kodining", "Mijozning", "Brauzerning", "Internetning"], "Ichki xato — kodingizni tekshiring."),
            ("Kod o'zgarishlari serverda ko'rinmayapti. Birinchi tekshiruv?", ["Fayl saqlanganmi va server `dev` rejimidami", "Kompyuterni o'chirish", "FastAPI'ni qayta o'rnatish", "Brauzerni almashtirish"],
             "dev rejimi saqlangan faylni avtomatik qayta yuklaydi."),
            ("`/kitoblar/` deb e'lon qilingan path'ga `/kitoblar` so'rovi nima qaytaradi?", ["307 yo'naltirish", "404", "500", "200 to'g'ridan-to'g'ri"],
             "FastAPI oxirgi `/` farqini yo'naltirish bilan hal qiladi."),
            ("`Attribute \"app\" not found` xatosi qachon chiqadi?", ["Buyruqdagi o'zgaruvchi nomi fayldagisiga mos kelmaganda", "Port band bo'lganda", "Internet yo'qligida", "JSON xato bo'lganda"],
             "`uvicorn main:app` — fayldagi `app` nomi bilan bir xil bo'lishi kerak."),
        ],
    },
]

HOMEWORK = [
    "1) Yangi papkada virtual muhit yarating, `fastapi[standard]` ni o'rnating va `main.py` ga uchta endpoint yozing: `GET /` (salomlashish), `GET /men` (ismingiz va kasbingiz lug'ati), `GET /fanlar` (sevimli fanlaringiz ro'yxati).",
    "2) `/docs` sahifasini oching va har bir endpoint'ni \"Try it out\" orqali sinab ko'ring. `FastAPI(title=..., version=...)` va funksiyalarga docstring qo'shib, hujjat qanday o'zgarishini kuzating.",
    "3) Ataylab xatolar qiling va terminaldagi xabarni o'qing: virtual muhitni o'chirib ishga tushiring, ikkita server oching, funksiyada nolga bo'ling. Har birining sababini bir gap bilan yozib chiqing.",
]

EXTRA = [
    ("`app = FastAPI()` qatoridagi `app` nima?", ["Ilova obyekti — server uni shu nom orqali topadi", "Funksiya", "Modul nomi", "Port raqami"], "`fastapi dev main.py` yoki `uvicorn main:app` shu obyektni ishga tushiradi."),
    ("Ma'lumotni olish uchun qaysi metod?", ["GET", "POST", "DELETE", "PATCH"], "GET — olish."),
    ("Interaktiv hujjat manzili?", ["/docs", "/help", "/swagger.py", "/api"], "Swagger UI."),
    ("FastAPI lug'at qaytarganda javob qaysi formatda bo'ladi?", ["JSON", "XML", "HTML", "CSV"], "Avtomatik JSON."),
    ("405 status kodi nimani bildiradi?", ["Metodga ruxsat yo'q", "Path topilmadi", "Server xatosi", "Muvaffaqiyat"], "Path bor, metod uchun funksiya yo'q."),
]
