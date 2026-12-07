"""4-mavzu: Path parametrlari (FastAPI hujjati: Path Parameters).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Path Parameters), Lubanovich 3- va 8-boblari.
Har bir ilova misoli TestClient orqali haqiqatan ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 4,
    "group": "1-qism: Asoslar",
    "title": "Path parametrlari",
    "emoji": "🧭",
    "description": "URL ichidagi o'zgaruvchi qismlar, tur bo'yicha o'girish va tekshirish, 422 xatosini o'qish, marshrutlar tartibi, Enum va path ichidagi yo'l.",
}

LESSONS = [
    # ------------------------------------------------------------------ 4.1
    {
        "id": "4.1",
        "title": "Path parametrlari va turlar",
        "body": [
            ("p", "Do'kondagi har bir mahsulot uchun alohida funksiya yozib bo'lmaydi: `/products/1`, `/products/2`, ... minglab manzil. "
                  "Buning o'rniga path'ning **o'zgaruvchi qismi** e'lon qilinadi — u **path parametri** deyiladi."),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/mahsulotlar/{mahsulot_id}")\ndef mahsulot(mahsulot_id):\n    return {"mahsulot_id": mahsulot_id}',
                "http": [("GET", "/mahsulotlar/15"), ("GET", "/mahsulotlar/olma")],
                "out": "→ GET /mahsulotlar/15\n← 200\n{\"mahsulot_id\": \"15\"}\n\n→ GET /mahsulotlar/olma\n← 200\n{\"mahsulot_id\": \"olma\"}",
                "lines": [(6, "Jingalak qavs ichidagi `mahsulot_id` — path parametri: URL'ning shu qismiga nima yozilsa, u o'zgaruvchiga tushadi."),
                          (7, "Funksiya parametrining nomi path'dagi nom bilan **aynan bir xil** bo'lishi kerak — FastAPI ularni nom bo'yicha bog'laydi.")],
            }),
            ("p", "Natijaga qarang: `15` qo'shtirnoqda qaytdi, ya'ni u **matn**. URL'dagi hamma narsa aslida matn. Va `olma` ham hech qanday e'tirozsiz qabul qilindi — bu bizga kerak emas."),
            ("h", "Tur izohi — o'girish va tekshirish"),
            ("p", "Parametrga tur izohi yozsak, FastAPI ikki ish qiladi: qiymatni shu turga **o'giradi** va o'girib bo'lmasa, so'rovni **rad etadi**:"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/mahsulotlar/{mahsulot_id}")\ndef mahsulot(mahsulot_id: int):\n    return {"mahsulot_id": mahsulot_id, "keyingisi": mahsulot_id + 1}',
                "http": [("GET", "/mahsulotlar/15"), ("GET", "/mahsulotlar/olma")],
                "out": "→ GET /mahsulotlar/15\n← 200\n{\"mahsulot_id\": 15, \"keyingisi\": 16}\n\n→ GET /mahsulotlar/olma\n← 422\n{\"detail\": [{\"type\": \"int_parsing\", \"loc\": [\"path\", \"mahsulot_id\"], \"msg\": \"Input should be a valid integer, unable to parse string as an integer\", \"input\": \"olma\"}]}",
                "lines": [(7, "`: int` — bitta tur izohi. Endi `mahsulot_id` funksiyaga allaqachon **son** bo'lib keladi."),
                          (8, "Shuning uchun u bilan hisoblash mumkin: 15 + 1 = 16. Tur izohisiz bu qator `TypeError` berardi (matnga son qo'shib bo'lmaydi).")],
            }),
            ("h", "422 xatosini o'qish"),
            ("p", "`olma` so'roviga FastAPI funksiyani umuman chaqirmadi — **422 Unprocessable Entity** (\"ma'lumotni qayta ishlab bo'lmaydi\") qaytardi. Javob tuzilishi doim bir xil:"),
            ("table", [
                ["Maydon", "Ma'nosi", "Bizning misolda"],
                ["`type`", "Xato turi (mashina uchun)", "`int_parsing` — butun songa o'girib bo'lmadi"],
                ["`loc`", "Xato **qayerda**: manba va maydon nomi", "`[\"path\", \"mahsulot_id\"]` — path'dagi `mahsulot_id`"],
                ["`msg`", "Odam uchun tushuntirish", "\"Input should be a valid integer...\""],
                ["`input`", "Mijoz aslida nima yubordi", "`\"olma\"`"],
            ]),
            ("tip", "Bu tekshiruvni **Pydantic** bajaradi (1.7-dars). Siz bitta `int` yozdingiz — tekshirish, xato xabari va hujjatdagi \"integer\" belgisi avtomatik paydo bo'ldi. Kasr son (`4.2`) ham `int` uchun rad etiladi."),
            ("p", "Boshqa turlar ham xuddi shunday ishlaydi: `float`, `str`, `bool`, `UUID`, `date` va boshqalar (14-mavzu)."),
            ("summary", [
                "Path parametri: `@app.get(\"/mahsulotlar/{mahsulot_id}\")` + funksiyada xuddi shu nomli parametr.",
                "URL'dagi qiymat aslida matn; tur izohi (`: int`) uni o'giradi.",
                "O'girib bo'lmasa — funksiya chaqirilmaydi, mijoz 422 oladi.",
                "422 javobida `loc` — xato qayerda, `msg` — nima uchun, `input` — nima yuborilgan.",
            ]),
        ],
        "exercises": [
            ("Path parametri path ichida qanday qavslar bilan yoziladi? (masalan `/x/{id}` dagi qavs belgilari)", ["{}", "{ }"]),
            ("`mahsulot_id: int` bo'lsa, `/mahsulotlar/abc` so'rovi qaysi status kodini oladi?", ["422"]),
            ("422 javobidagi qaysi maydon xato **qayerda** ekanini ko'rsatadi?", ["loc"]),
        ],
        "quiz": [
            ("Tur izohisiz path parametri funksiyaga qaysi turda keladi?", ["str", "int", "float", "bool"], "URL'dagi hamma narsa matn."),
            ("`item_id: int` va so'rov `/items/7` — funksiyaga nima keladi?", ["`7` (son)", "`\"7\"` (matn)", "None", "Xato"], "FastAPI matnni songa o'giradi."),
            ("`item_id: int` va so'rov `/items/4.5` — natija?", ["422", "200, item_id=4", "200, item_id=4.5", "500"], "Kasr son butun songa o'tmaydi."),
            ("422 xatosida funksiya chaqiriladimi?", ["Yo'q, FastAPI so'rovni oldinroq rad etadi", "Ha", "Faqat bir marta", "Ikki marta"], "Tekshiruv funksiyadan oldin bajariladi."),
            ("Funksiya parametri nomi path'dagi nomdan farq qilsa nima bo'ladi?", ["FastAPI ularni bog'lay olmaydi — parametr query sifatida kutiladi", "Hammasi ishlaydi",
                                                                                    "Nom avtomatik moslashadi", "Server ishga tushmaydi"],
             "Path parametri nom bo'yicha bog'lanadi; mos kelmagan parametrni FastAPI query parametri deb hisoblaydi (5-mavzu)."),
            ("Tekshiruvni FastAPI ichida qaysi kutubxona bajaradi?", ["Pydantic", "Starlette", "Uvicorn", "SQLAlchemy"], "Pydantic — ma'lumot tekshiruvi."),
        ],
    },
    # ------------------------------------------------------------------ 4.2
    {
        "id": "4.2",
        "title": "Marshrutlar tartibi muhim",
        "body": [
            ("p", "So'rov kelganda FastAPI path'larni **yozilgan tartibda, yuqoridan pastga** tekshiradi va **birinchi mos kelgan** funksiyani chaqiradi. "
                  "Bu oddiy qoida bitta mashhur xatoga sabab bo'ladi."),
            ("code", {
                "title": "Noto'g'ri tartib",
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/foydalanuvchilar/{ism}")\ndef foydalanuvchi(ism: str):\n    return {"ism": ism}\n\n\n@app.get("/foydalanuvchilar/men")\ndef men():\n    return {"ism": "joriy foydalanuvchi"}',
                "http": [("GET", "/foydalanuvchilar/men")],
                "out": "→ GET /foydalanuvchilar/men\n← 200\n{\"ism\": \"men\"}",
                "lines": [(6, "Bu path `/foydalanuvchilar/` dan keyin **istalgan** matnga mos keladi — `men` ga ham."),
                          (11, "Bu funksiya hech qachon chaqirilmaydi: `/foydalanuvchilar/men` so'rovi yuqoridagi umumiy path'ga allaqachon \"ushlanib qoldi\".")],
            }),
            ("p", "Yechim — **aniq** path'larni **umumiy** (parametrli) path'lardan **oldin** yozish:"),
            ("code", {
                "title": "To'g'ri tartib",
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/foydalanuvchilar/men")\ndef men():\n    return {"ism": "joriy foydalanuvchi"}\n\n\n@app.get("/foydalanuvchilar/{ism}")\ndef foydalanuvchi(ism: str):\n    return {"ism": ism}',
                "http": [("GET", "/foydalanuvchilar/men"), ("GET", "/foydalanuvchilar/aziz")],
                "out": "→ GET /foydalanuvchilar/men\n← 200\n{\"ism\": \"joriy foydalanuvchi\"}\n\n→ GET /foydalanuvchilar/aziz\n← 200\n{\"ism\": \"aziz\"}",
                "lines": [(6, "Aniq path birinchi — `men` so'rovi shu yerda ushlanadi."),
                          (11, "Qolgan hamma ismlar uchun umumiy path ishlaydi.")],
            }),
            ("tip", "Tartib muammosi tur izohi bo'lsa ham saqlanadi. Masalan, `/kitoblar/{kitob_id}` (`kitob_id: int`) yuqorida tursa, `/kitoblar/top` so'rovi unga tushib, 422 qaytaradi — chunki \"top\" son emas. "
                    "Bu xato kodda emas, tartibda ekanini tushunish qiyin bo'lishi mumkin."),
            ("h", "Bir xil path ikki marta"),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/salom")\ndef birinchi():\n    return "birinchi"\n\n\n@app.get("/salom")\ndef ikkinchi():\n    return "ikkinchi"',
                "http": [("GET", "/salom")],
                "out": "→ GET /salom\n← 200\n\"birinchi\"",
                "lines": [(11, "Xuddi shu path va metod yana e'lon qilindi. FastAPI xato bermaydi, lekin bu funksiya hech qachon ishlamaydi — birinchisi doim g'olib. Bunday takrorlardan ehtiyot bo'ling.")],
            }),
            ("summary", [
                "FastAPI path'larni yozilgan tartibda tekshiradi; birinchi mos kelgan funksiya chaqiriladi.",
                "Aniq path'lar (`/foydalanuvchilar/men`) parametrli path'lardan oldin yoziladi.",
                "Tartib xatosi 422 ko'rinishida ham namoyon bo'lishi mumkin.",
                "Bir xil path va metod ikki marta yozilsa, faqat birinchisi ishlaydi.",
            ]),
        ],
        "exercises": [
            ("FastAPI path'larni qaysi tartibda tekshiradi? (bir so'z: yuqoridan ... )", ["pastga", "yuqoridan pastga"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/a/{x}\")`\n`def f(x: str): return \"umumiy\"`\n`@app.get(\"/a/b\")`\n`def g(): return \"aniq\"`\n`print(TestClient(app).get(\"/a/b\").json())`", ["umumiy"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/a/{x}")\ndef f(x: str): return "umumiy"\n@app.get("/a/b")\ndef g(): return "aniq"\nprint(TestClient(app).get("/a/b").json())'),
        ],
        "quiz": [
            ("`/users/{id}` va `/users/me` — qaysi biri oldin yozilishi kerak?", ["`/users/me`", "`/users/{id}`", "Farqi yo'q", "Ikkalasini birlashtirish kerak"], "Aniq path — oldin."),
            ("`/kitoblar/{kitob_id}` (`int`) yuqorida, `/kitoblar/top` pastda. `/kitoblar/top` so'rovi nima qaytaradi?", ["422", "top ro'yxati", "404", "405"],
             "Birinchi path ushlaydi va \"top\" ni songa o'gira olmaydi."),
            ("Bir xil path va metod ikki marta e'lon qilinsa?", ["Birinchisi ishlaydi, ikkinchisi hech qachon", "Ikkinchisi ishlaydi", "Server ishga tushmaydi", "Ikkalasi navbatma-navbat"],
             "Birinchi mos kelgan g'olib."),
            ("FastAPI qaysi funksiyani chaqiradi?", ["Yozilgan tartibda birinchi mos kelganini", "Eng aniq mos kelganini", "Oxirgisini", "Tasodifiysini"],
             "Tartib — muhim."),
            ("Tartib xatosini topishda nima yordam beradi?", ["`/docs` dagi path'lar ro'yxati va kod tartibi", "Brauzerni yangilash", "Portni almashtirish", "Python versiyasi"],
             "Path'lar hujjatda e'lon qilingan tartibda ko'rinadi."),
        ],
    },
    # ------------------------------------------------------------------ 4.3
    {
        "id": "4.3",
        "title": "Ruxsat etilgan qiymatlar: Enum",
        "body": [
            ("p", "Ba'zan path parametri faqat bir nechta aniq qiymatdan birini olishi kerak. Masalan, kurslar katalogida yo'nalish faqat `backend`, `frontend` yoki `mobil` bo'lishi mumkin. "
                  "Buning uchun **Enum** ishlatiladi (Python kursi, 25.3-dars)."),
            ("code", {
                "code": 'from enum import Enum\n\nfrom fastapi import FastAPI\n\napp = FastAPI()\n\n\nclass Yonalish(str, Enum):\n    backend = "backend"\n    frontend = "frontend"\n    mobil = "mobil"\n\n\n@app.get("/kurslar/{yonalish}")\ndef kurslar(yonalish: Yonalish):\n    if yonalish is Yonalish.backend:\n        return {"yonalish": yonalish, "kurslar": ["Python", "FastAPI"]}\n    if yonalish.value == "frontend":\n        return {"yonalish": yonalish, "kurslar": ["HTML", "React"]}\n    return {"yonalish": yonalish, "kurslar": ["Flutter"]}',
                "http": [("GET", "/kurslar/backend"), ("GET", "/kurslar/mobil"), ("GET", "/kurslar/dizayn")],
                "out": "→ GET /kurslar/backend\n← 200\n{\"yonalish\": \"backend\", \"kurslar\": [\"Python\", \"FastAPI\"]}\n\n→ GET /kurslar/mobil\n← 200\n{\"yonalish\": \"mobil\", \"kurslar\": [\"Flutter\"]}\n\n→ GET /kurslar/dizayn\n← 422\n{\"detail\": [{\"type\": \"enum\", \"loc\": [\"path\", \"yonalish\"], \"msg\": \"Input should be 'backend', 'frontend' or 'mobil'\", \"input\": \"dizayn\", \"ctx\": {\"expected\": \"'backend', 'frontend' or 'mobil'\"}}]}",
                "lines": [(8, "`str` va `Enum` dan meros: a'zolar matn sifatida ham ishlaydi — JSON'ga oddiy matn bo'lib chiqadi va hujjatda \"string\" turi ko'rsatiladi."),
                          (15, "Parametr turi — bizning Enum. Endi FastAPI faqat uchta qiymatni qabul qiladi va `/docs` da ular ochiladigan ro'yxat bo'lib ko'rinadi."),
                          (16, "Enum a'zosi bilan solishtirish — `is` (Enum a'zolari yagona obyektlar)."),
                          (18, "`.value` — a'zoning matn qiymati; u bilan oddiy matndek solishtirish ham mumkin."),
                          (19, "Enum a'zosini qaytarsak ham, FastAPI uni qiymati — `\"frontend\"` — ko'rinishida JSON'ga yozadi.")],
            }),
            ("p", "Ro'yxatda yo'q `dizayn` qiymati uchun xato xabari aynan qaysi qiymatlar ruxsat etilganini aytadi. Mijoz dasturchiga bundan yaxshiroq tushuntirish kerak emas."),
            ("tip", "Python 3.11+ da `class Yonalish(StrEnum):` deb yozish ham mumkin — natija bir xil. FastAPI hujjatida `(str, Enum)` ko'rinishi ishlatiladi, chunki u eski versiyalarda ham ishlaydi."),
            ("warn", "`class Yonalish(Enum):` (faqat `Enum`, `str` siz) yozsangiz ham tekshiruv ishlaydi, lekin a'zolarni oddiy matn bilan solishtirish (`yonalish == \"backend\"`) `False` beradi. `(str, Enum)` ishlatish xavfsizroq."),
            ("summary", [
                "Faqat aniq qiymatlar ruxsat etilsa — `class Nom(str, Enum)` va parametr turi sifatida shu Enum.",
                "Ro'yxatda yo'q qiymat — 422, xabarda ruxsat etilgan qiymatlar sanab o'tiladi.",
                "`/docs` da Enum qiymatlari ochiladigan ro'yxat bo'lib ko'rinadi.",
                "Solishtirish: `x is Nom.a` yoki `x.value == \"a\"`; javobda a'zo o'z qiymati bilan chiqadi.",
            ]),
        ],
        "exercises": [
            ("Path parametri uchun Enum klassi qaysi ikki klassdan meros oladi? (vergul bilan: ..., Enum)", ["str, Enum", "str,Enum"]),
            ("Enum a'zosining matn qiymatini olish uchun qaysi atribut ishlatiladi? (nuqtasiz)", ["value"]),
            ("Natija nima? (status kod)\n`from enum import Enum`\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`class R(str, Enum):`\n`    a = \"a\"`\n`app = FastAPI()`\n`@app.get(\"/r/{r}\")`\n`def f(r: R): return r`\n`print(TestClient(app).get(\"/r/b\").status_code)`", ["422"],
             'from enum import Enum\nfrom fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nclass R(str, Enum):\n    a = "a"\napp = FastAPI()\n@app.get("/r/{r}")\ndef f(r: R): return r\nprint(TestClient(app).get("/r/b").status_code)'),
        ],
        "quiz": [
            ("Path parametri faqat 3 ta aniq qiymat olishi kerak. Eng yaxshi usul?", ["Enum turi", "`str` va qo'lda `if` tekshiruv", "`int`", "Bir nechta funksiya"],
             "Enum tekshiruvni ham, hujjatni ham avtomatik beradi."),
            ("Enum'da yo'q qiymat yuborilsa?", ["422 va ruxsat etilgan qiymatlar ro'yxati", "404", "200 va None", "500"], "Pydantic Enum tekshiruvi."),
            ("Nega `class Y(str, Enum)` — `str` bilan?", ["A'zolar matn sifatida ham ishlaydi va hujjatda \"string\" ko'rinadi", "Majburiy sintaksis", "Tezlik uchun", "Farqi yo'q"],
             "Faqat `Enum` bo'lsa, oddiy matn bilan solishtirish ishlamaydi."),
            ("Enum a'zosi JSON javobda qanday chiqadi?", ["Uning qiymati (masalan \"backend\")", "`Yonalish.backend`", "Raqam", "Xato"], "FastAPI qiymatni yozadi."),
            ("`/docs` da Enum parametri qanday ko'rinadi?", ["Ochiladigan ro'yxat (variantlar bilan)", "Oddiy matn maydoni", "Ko'rinmaydi", "Son maydoni"],
             "Sxemada variantlar sanab o'tiladi."),
        ],
    },
    # ------------------------------------------------------------------ 4.4
    {
        "id": "4.4",
        "title": "Path ichidagi yo'l va mavzu xulosasi",
        "body": [
            ("p", "Oddiy path parametri `/` belgisigacha bo'lgan bitta bo'lakni oladi. Ba'zan esa parametr o'zi ham yo'l bo'ladi: masalan, `/fayllar/hujjatlar/2026/hisobot.pdf` — "
                  "bu yerda `hujjatlar/2026/hisobot.pdf` butunligicha bitta parametr bo'lishi kerak."),
            ("code", {
                "code": 'from fastapi import FastAPI\n\napp = FastAPI()\n\n\n@app.get("/fayllar/{yol:path}")\ndef fayl(yol: str):\n    return {"yol": yol, "bolaklar": yol.split("/")}',
                "http": [("GET", "/fayllar/hujjatlar/2026/hisobot.pdf"), ("GET", "/fayllar/rasm.png")],
                "out": "→ GET /fayllar/hujjatlar/2026/hisobot.pdf\n← 200\n{\"yol\": \"hujjatlar/2026/hisobot.pdf\", \"bolaklar\": [\"hujjatlar\", \"2026\", \"hisobot.pdf\"]}\n\n→ GET /fayllar/rasm.png\n← 200\n{\"yol\": \"rasm.png\", \"bolaklar\": [\"rasm.png\"]}",
                "lines": [(6, "`:path` qo'shimchasi — \"bu parametr `/` belgilarini ham o'z ichiga olishi mumkin\" degani. Bu Starlette'ning imkoniyati, FastAPI uni to'g'ridan-to'g'ri qo'llab-quvvatlaydi."),
                          (8, "Parametr oddiy matn — uni `split(\"/\")` bilan bo'laklarga ajratish mumkin.")],
            }),
            ("warn", "Bunday parametrni foydalanuvchi fayllarini o'qishda ehtiyotkorlik bilan ishlating: `../../` kabi yo'l bilan ruxsat etilmagan papkalarga chiqishga urinish mumkin. "
                     "Fayllar bilan xavfsiz ishlash 24-mavzuda (Request Files) va 49-mavzuda (Static Files) ko'riladi."),
            ("h", "Hammasi birga: kichik katalog"),
            ("code", {
                "code": 'from enum import Enum\n\nfrom fastapi import FastAPI\n\napp = FastAPI()\n\n\nclass Holat(str, Enum):\n    mavjud = "mavjud"\n    tugagan = "tugagan"\n\n\nKITOBLAR = {1: ("O\'tkan kunlar", "mavjud"), 2: ("Kecha va kunduz", "tugagan")}\n\n\n@app.get("/kitoblar/holat/{holat}")\ndef holat_boyicha(holat: Holat):\n    return [nom for nom, h in KITOBLAR.values() if h == holat.value]\n\n\n@app.get("/kitoblar/{kitob_id}")\ndef bitta(kitob_id: int):\n    nom, h = KITOBLAR.get(kitob_id, ("topilmadi", None))\n    return {"id": kitob_id, "nom": nom, "holat": h}',
                "http": [("GET", "/kitoblar/holat/mavjud"), ("GET", "/kitoblar/2"), ("GET", "/kitoblar/9")],
                "out": "→ GET /kitoblar/holat/mavjud\n← 200\n[\"O'tkan kunlar\"]\n\n→ GET /kitoblar/2\n← 200\n{\"id\": 2, \"nom\": \"Kecha va kunduz\", \"holat\": \"tugagan\"}\n\n→ GET /kitoblar/9\n← 200\n{\"id\": 9, \"nom\": \"topilmadi\", \"holat\": null}",
                "lines": [(8, "Kitob holati — faqat ikki qiymat, shuning uchun Enum."),
                          (13, "Hozircha kitoblarni lug'atda saqlaymiz: kalit — id, qiymat — (nom, holat) juftligi."),
                          (16, "Aniqroq path (`/kitoblar/holat/...`) parametrli `/kitoblar/{kitob_id}` dan oldin — 4.2-darsdagi qoida."),
                          (18, "Holati mos kelgan kitoblar nomlari — comprehension (Python kursi, 12-mavzu)."),
                          (23, "Topilmasa standart qiymat. E'tibor bering: javob 200 — \"topilmadi\" holati uchun to'g'ri status kodi 404 bo'lishi kerak. Buni 26-mavzuda `HTTPException` bilan tuzatamiz.")],
            }),
            ("summary", [
                "`{yol:path}` — `/` belgilarini ham o'z ichiga oladigan path parametri.",
                "Path parametri + tur izohi = avtomatik o'girish, tekshirish va hujjat.",
                "Aniq path'lar parametrli path'lardan oldin; ruxsat etilgan qiymatlar — Enum.",
                "\"Topilmadi\" holati uchun 404 qaytarishni 26-mavzuda o'rganamiz.",
            ]),
        ],
        "exercises": [
            ("`/` belgilarini ham qabul qiladigan path parametri qanday yoziladi? (`{nom:...}` dagi qo'shimcha)", [":path", "path"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`app = FastAPI()`\n`@app.get(\"/f/{p:path}\")`\n`def f(p: str): return len(p.split(\"/\"))`\n`print(TestClient(app).get(\"/f/a/b/c\").json())`", ["3"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\napp = FastAPI()\n@app.get("/f/{p:path}")\ndef f(p: str): return len(p.split("/"))\nprint(TestClient(app).get("/f/a/b/c").json())'),
        ],
        "quiz": [
            ("`@app.get(\"/f/{yol:path}\")` va so'rov `/f/a/b.txt` — `yol` nima?", ["\"a/b.txt\"", "\"a\"", "\"b.txt\"", "422"], "`:path` `/` ni ham oladi."),
            ("Oddiy `{yol}` (path'siz) va so'rov `/f/a/b.txt` — natija?", ["404 (bunday path yo'q)", "yol = \"a/b.txt\"", "yol = \"a\"", "422"],
             "Oddiy parametr faqat bitta bo'lakka mos keladi."),
            ("`:path` parametri bilan foydalanuvchi fayllarini o'qishning xavfi?", ["`../` orqali ruxsatsiz papkalarga chiqish", "Sekinlik", "422 xatosi", "Xavfi yo'q"],
             "Yo'lni tekshirish shart."),
            ("\"Kitob topilmadi\" holati uchun to'g'ri status kodi?", ["404", "200", "422", "500"], "26-mavzuda HTTPException bilan."),
            ("`/kitoblar/holat/{holat}` nima uchun `/kitoblar/{kitob_id}` dan oldin?", ["Aks holda \"holat\" so'zi kitob_id sifatida ushlanadi", "Alifbo tartibi uchun", "Majburiy emas", "Tezlik uchun"],
             "Marshrutlar tartibi qoidasi."),
        ],
    },
]

HOMEWORK = [
    "1) Kutubxona API'si: `GET /kitoblar/{kitob_id}` (`int`), `GET /mualliflar/{ism}` (`str`) va `GET /janrlar/{janr}` (Enum: `roman`, `sheriyat`, `ilmiy`) endpoint'larini yozing. Har birini `/docs` da sinab, ataylab noto'g'ri qiymat yuborib 422 javobini o'qing.",
    "2) `/foydalanuvchilar/men` va `/foydalanuvchilar/{id}` ni ataylab noto'g'ri tartibda yozing, natijani kuzating, keyin tuzating. Nima o'zgarganini bir gap bilan izohlang.",
    "3) `GET /fayllar/{yol:path}` endpoint'i fayl kengaytmasini (`.pdf`, `.png`) va papkalar sonini qaytarsin.",
]

EXTRA = [
    ("`@app.get(\"/u/{uid}\")` va `def f(uid: int)` — `/u/12` so'rovida `uid`?", ["12 (son)", "\"12\"", "None", "422"], "Tur izohi o'giradi."),
    ("422 javobidagi `loc: [\"path\", \"id\"]` nimani bildiradi?", ["Xato path'dagi id parametrida", "Server xatosi", "Fayl topilmadi", "Ruxsat yo'q"], "loc — xato joyi."),
    ("Qaysi path birinchi yozilishi kerak?", ["`/items/latest`", "`/items/{item_id}`", "Farqi yo'q", "Ikkalasi bir funksiyada"], "Aniq path — oldin."),
    ("Enum parametrida yo'q qiymat yuborilsa?", ["422", "200", "404", "405"], "Ruxsat etilgan qiymatlar tekshiriladi."),
    ("`{p:path}` nimaga kerak?", ["Parametr `/` belgilarini ham olishi uchun", "Parametrni ixtiyoriy qilish uchun", "Son turiga o'girish uchun", "Hujjatdan yashirish uchun"],
     "Fayl yo'llari kabi qiymatlar uchun."),
]
