"""1-mavzu: Ma'lumotlar bazasi va SELECT.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (1-qism Tutorial, SELECT, 8-bob ma'lumot turlari), sql-practice.com o'quv bo'limi tuzilishi
(mavzular tartibi uchun; matn o'z so'zimiz bilan). Har misol haqiqiy PostgreSQL 18 dagi "maktab" bazasida bajariladi.
"""

STYLE = 2

TOPIC = {
    "id": 1,
    "group": "1-qism: So'rov asoslari",
    "title": "PostgreSQL, baza va SELECT",
    "emoji": "🗄️",
    "description": "PostgreSQL nima; baza, jadval, qator va ustun; psql va pgAdmin; maktab bazasi bilan tanishuv; SELECT, ustun tanlash, AS, hisoblangan ustun, numeric va DISTINCT.",
}

LESSONS = [
    {
        "id": "1.1",
        "title": "Baza, jadval va birinchi so'rov",
        "body": [
            ("p", "**Ma'lumotlar bazasi** — tartibli saqlangan ma'lumotlar to'plami. Maktab, do'kon, bank — hammasi o'z ma'lumotini bazada saqlaydi. Bazaga savol berish tili — **SQL** (Structured Query Language, «tuzilmali so'rovlar tili»)."),
            ("p", "**PostgreSQL** — eng mashhur ochiq (bepul) relyatsion ma'lumotlar bazasi tizimi. 1986-yildan beri rivojlanib kelmoqda; Instagram, Spotify, ko'plab banklar va davlat tizimlari undan foydalanadi. Bu kursda **PostgreSQL 18** bilan ishlaymiz."),
            ("life", "Sinf jurnalini eslang: har sahifa — bitta **jadval**, har satr — bitta o'quvchi (**qator**), har katakcha sarlavhasi — ism, familiya, tug'ilgan sana (**ustun**)."),
            ("table", [
                ["Tushuncha", "Inglizcha", "Jurnaldagi o'xshashi"],
                ["Jadval", "table", "Jurnal sahifasi"],
                ["Qator", "row", "Bitta o'quvchi haqidagi satr"],
                ["Ustun", "column", "«Ism», «Sinf» kabi sarlavha"],
                ["Kalit (`id`)", "primary key", "Tartib raqami — har qatorda boshqacha"],
            ]),
            ("h", "PostgreSQL bilan qanday ishlanadi"),
            ("p", "PostgreSQL — **server** dastur: u fonda ishlaydi va so'rovlarni kutadi. Unga ulanish uchun **mijoz** kerak:"),
            ("list", [
                "`psql` — PostgreSQL bilan birga keladigan terminal dasturi. Professionallar ko'pincha shundan foydalanadi.",
                "**pgAdmin** — grafik oyna: jadvallarni ko'rish, so'rov yozish. O'rnatuvchi uni ham qo'yib beradi.",
                "Dasturlar (Python, Node.js…) — kutubxona orqali ulanadi. Buni FastAPI kursida ko'rasiz.",
            ]),
            ("shell", "psql -U postgres -d maktab\nmaktab=# SELECT * FROM fanlar;\nmaktab=# \\dt            -- jadvallar ro'yxati\nmaktab=# \\d oquvchilar   -- jadval tuzilishi\nmaktab=# \\q             -- chiqish"),
            ("tip", "Bu kursda hech narsa o'rnatish shart emas: har misol ostidagi tugma so'rovni serverimizdagi haqiqiy PostgreSQL'ga yuboradi. `\\dt` kabi teskari chiziqli buyruqlar faqat `psql` ning o'zida ishlaydi — ular SQL emas."),
            ("h", "Bizning o'quv bazamiz — «maktab»"),
            ("p", "Kurs davomida bitta baza bilan ishlaymiz. Unda 5 ta jadval bor. Har ustunning **turi** ham ko'rsatilgan: `integer` — butun son, `character varying(40)` — 40 belgigacha matn, `date` — sana, `smallint` — kichik butun son (turlarni keyinroq batafsil o'rganamiz):"),
            ("schema", []),
            ("list", [
                "`oquvchilar` — o'quvchilar: ism, familiya, jins (`E` — erkak, `A` — ayol), tug'ilgan sana, sinfi, shahri, telefoni.",
                "`sinflar` — sinflar: nomi (`7-A`), sinf rahbari, xona raqami.",
                "`oqituvchilar` — o'qituvchilar: qaysi fandan dars beradi, maoshi, ishga kirgan sanasi.",
                "`fanlar` — fanlar va haftalik soati.",
                "`baholar` — qaysi o'quvchi qaysi fandan qachon qanday baho olgani.",
            ]),
            ("h", "Birinchi so'rov"),
            ("p", "Jadvaldagi hamma narsani ko'rish uchun `SELECT * FROM jadval` yoziladi. `*` — «hamma ustunlar» degani."),
            ("sql", {
                "code": "SELECT * FROM fanlar;",
                "lines": [(1, "`fanlar` jadvalidagi barcha ustun va barcha qatorlarni olib ber, degan buyruq.")],
                "rows": 8,
            }),
            ("p", "So'rov ostidagi **▶ Ishga tushirish** tugmasini bosing — so'rov serverdagi PostgreSQL'da bajariladi. **✏️ Kodni o'zgartirish** bilan o'zingiz yozib ko'ring: masalan, `fanlar` o'rniga `sinflar` deb yozing."),
            ("tip", "SQL kalit so'zlarining katta-kichik harfi farq qilmaydi: `select * from fanlar` ham ishlaydi. PostgreSQL jadval va ustun nomlarini ham kichik harfga o'tkazadi: `FROM Fanlar` — `fanlar` bilan bir xil. Odatda kalit so'zlar KATTA, nomlar kichik yoziladi."),
            ("h", "Nuqtali vergul va bir nechta buyruq"),
            ("p", "Har buyruq `;` bilan tugaydi. Bitta oynada bir nechta buyruq yozsangiz, hammasi ketma-ket bajariladi va har birining natijasi chiqadi."),
            ("sql", {
                "code": "SELECT * FROM sinflar;\nSELECT * FROM fanlar WHERE soat >= 4;",
                "lines": [
                    (1, "Birinchi buyruq: barcha sinflar. `rahbar_id` — sinf rahbari bo'lgan o'qituvchining raqami."),
                    (2, "Ikkinchi buyruq: haftasiga 4 soat va undan ko'p o'tiladigan fanlar (`WHERE` ni keyingi mavzuda o'rganamiz)."),
                ],
            }),
            ("p", "`5-B` sinfining `rahbar_id` katagida **NULL** turibdi — bu «qiymat yo'q» degani: sinf yangi ochilgan, rahbari hali tayinlanmagan. NULL bilan ishlashni 5-mavzuda batafsil ko'ramiz."),
            ("warn", "Matn qiymatlari **bitta** tirnoqda yoziladi: `'Toshkent'`. Qo'sh tirnoq `\"...\"` ustun yoki jadval nomi uchun ishlatiladi — `\"Toshkent\"` desangiz, PostgreSQL bunday ustunni qidiradi va xato beradi."),
            ("sql", {
                "code": "SELECT * FROM sinflar WHERE nomi = \"7-A\";",
                "lines": [(1, "Qo'sh tirnoqdagi `\"7-A\"` — ustun nomi deb tushuniladi. Bunday ustun yo'q, shuning uchun xato.")],
                "error": "Bunday ustun yo'q: 7-A",
            }),
            ("summary", [
                "Baza → jadvallar → qatorlar va ustunlar.",
                "`SELECT * FROM jadval;` — jadvaldagi hamma narsa.",
                "Kalit so'zlar katta-kichik harfga sezgir emas; buyruq `;` bilan tugaydi.",
                "NULL — «qiymat yo'q»; matn — `'bitta tirnoqda'`.",
            ]),
        ],
        "exercises": [
            {"vazifa": "`oqituvchilar` jadvalidagi hamma ma'lumotni chiqaring.", "sql": "SELECT * FROM oqituvchilar"},
            {"vazifa": "`sinflar` jadvalidagi hamma ma'lumotni chiqaring.", "sql": "SELECT * FROM sinflar"},
        ],
        "quiz": [
            ("Jadvaldagi bitta yozuv (masalan, bitta o'quvchi) nima deyiladi?", ["Qator", "Ustun", "Baza", "Kalit so'z"], "Qator — bitta obyekt haqidagi ma'lumot."),
            ("`SELECT *` dagi `*` nimani bildiradi?", ["Barcha ustunlarni", "Barcha jadvallarni", "Ko'paytirishni", "Birinchi qatorni"], "Yulduzcha — hamma ustunlar."),
            ("SQL'da matn qanday yoziladi?", ["'Toshkent'", "\"Toshkent\"", "Toshkent", "(Toshkent)"], "Qo'sh tirnoq — nomlar uchun."),
            ("`select * from fanlar` kichik harflarda ishlaydimi?", ["Ha, kalit so'zlar sezgir emas", "Yo'q, xato", "Faqat psql da", "Faqat birinchi so'z katta bo'lsa"], "Odatiy uslub — KATTA kalit so'zlar."),
            ("`psql` nima?", ["PostgreSQL'ning terminal mijozi", "Alohida baza", "SQL ning yangi versiyasi", "Grafik dastur"], "Grafik mijoz — pgAdmin."),
            ("NULL nimani bildiradi?", ["Qiymat yo'qligini", "Nol sonini", "Bo'sh matnni ''", "Xatoni"], "NULL — 0 ham, '' ham emas."),
            ("Har bir qatorni boshqalaridan ajratib turadigan ustun?", ["Kalit (id)", "Ism", "Shahar", "Telefon"], "Asosiy kalit takrorlanmaydi."),
            ("Bir oynada ikkita buyruq yozish uchun ular orasiga?", [";", ",", ".", "|"], "Nuqtali vergul."),
        ],
    },
    {
        "id": "1.2",
        "title": "Ustun tanlash, AS va hisoblash",
        "body": [
            ("p", "Ko'pincha hamma ustun kerak emas. `SELECT` dan keyin kerakli ustunlarni vergul bilan sanab yozamiz — natijada faqat ular, o'sha tartibda chiqadi."),
            ("sql", {
                "code": "SELECT familiya, ism, shahar\nFROM oquvchilar\nLIMIT 5;",
                "lines": [
                    (1, "Uchta ustun: avval familiya, keyin ism — jadvaldagi tartibdan farqli, biz so'ragan tartibda."),
                    (2, "Ma'lumot qaysi jadvaldan olinishi. Uzun so'rovni qatorlarga bo'lib yozish odat — o'qish oson."),
                    (3, "Faqat birinchi 5 qator (36 tasi hammasi chiqmasin). LIMIT ni 3-mavzuda batafsil ko'ramiz."),
                ],
                "rows": 5,
            }),
            ("tip", "Amaliyotda `SELECT *` dan ko'ra ustunlarni aniq yozgan ma'qul: keraksiz ma'lumot tashilmaydi, jadvalga yangi ustun qo'shilsa ham so'rov natijasi o'zgarmaydi."),
            ("h", "AS — ustunga yangi nom"),
            ("p", "`AS` natijadagi ustun sarlavhasini o'zgartiradi (jadvalning o'zi o'zgarmaydi). Bunga **taxallus** (alias) deyiladi. Nomda bo'sh joy bo'lsa, qo'sh tirnoqqa olinadi."),
            ("sql", {
                "code": "SELECT nomi AS fan, soat AS \"haftalik soat\"\nFROM fanlar\nLIMIT 3;",
                "lines": [
                    (1, "`nomi` ustuni natijada `fan` bo'lib chiqadi; ikkinchi nomda bo'sh joy bor — shuning uchun qo'sh tirnoq."),
                ],
            }),
            ("h", "Hisoblangan ustunlar"),
            ("p", "`SELECT` da faqat ustun emas, **ifoda** ham yozish mumkin: arifmetika (`+ - * /`), matnni ulash (`||`), funksiyalar. Natija har qator uchun alohida hisoblanadi."),
            ("sql", {
                "code": "SELECT ism || ' ' || familiya AS toliq_ism,\n       maosh,\n       maosh * 12 AS yillik,\n       round(maosh / 1000000.0, 1) AS mln\nFROM oqituvchilar;",
                "lines": [
                    (1, "`||` — matnlarni ulash: ism, bo'sh joy va familiya bitta ustunga birlashadi."),
                    (3, "Har o'qituvchining oylik maoshini 12 ga ko'paytirib, yillik daromadni hisoblaymiz."),
                    (4, "`1000000.0` — kasr son, natija ham kasr; `round(…, 1)` uni 1 xonagacha yaxlitlaydi (pastda nega kerakligini ko'rasiz)."),
                ],
                "rows": 9,
            }),
            ("warn", "Ikkita butun sonni bo'lsangiz, natija ham **butun** bo'ladi: `SELECT 7 / 2` → `3`. Kasr kerak bo'lsa, sonlardan birini kasr qiling: `7 / 2.0`."),
            ("sql", {
                "code": "SELECT 7 / 2 AS butun, 7 / 2.0 AS kasr, 7 % 2 AS qoldiq;",
                "lines": [(1, "`FROM` siz SELECT ham bo'ladi — oddiy kalkulyator. `%` — bo'linmaning qoldig'i.")],
                "rows": 1,
            }),
            ("p", "`3.5000000000000000` — bu **`numeric`** turi: PostgreSQL kasr sonlarni aniq o'nlik ko'rinishda hisoblaydi (pul uchun juda muhim — yaxlitlash xatosi bo'lmaydi). Ortiqcha nollarni `round(x, n)` yoki `::numeric(10, 2)` bilan olib tashlaymiz."),
            ("sql", {
                "code": "SELECT round(7 / 2.0, 2) AS round_bilan,\n       (7 / 2.0)::numeric(10, 1) AS tur_bilan,\n       7::numeric / 2 AS aylantirib;",
                "lines": [
                    (1, "`round(x, 2)` — aynan 2 xona verguldan keyin: `3.50`. Pul summalari uchun qulay."),
                    (2, "`::numeric(10, 1)` — turga aylantirish (cast): jami 10 raqam, 1 tasi verguldan keyin."),
                    (3, "`7::numeric` — butun sonni avval numeric ga aylantirib, keyin bo'lamiz: butun bo'lish bo'lmaydi."),
                ],
                "rows": 1,
            }),
            ("tip", "`::tur` — PostgreSQL'ning qisqa yozuvi. Standart SQL'da xuddi shu ish `CAST(7 AS numeric)` deb yoziladi; ikkalasi ham ishlaydi."),
            ("h", "DISTINCT — takrorlarsiz"),
            ("p", "O'quvchilar qaysi shaharlardan kelgan? `SELECT shahar` 36 qator qaytaradi — ko'pi takror. `DISTINCT` har xil qiymatni bir martadan qoldiradi."),
            ("sql", {
                "code": "SELECT DISTINCT shahar FROM oquvchilar ORDER BY shahar;",
                "lines": [(1, "`DISTINCT` takrorlarni olib tashlaydi: har shahar bir marta chiqadi. `ORDER BY` — alifbo tartibida (3-mavzu).")],
                "rows": 6,
            }),
            ("p", "Diqqat: `Farg'ona` so'zidagi tutuq belgisi. SQL matnida uni yozish uchun ikkita tirnoq qo'yiladi: `'Farg''ona'`. Buni keyingi mavzuda ishlatamiz."),
            ("sql", {
                "code": "SELECT DISTINCT jins, shahar FROM oquvchilar ORDER BY shahar, jins LIMIT 6;",
                "lines": [(1, "Bir nechta ustunda DISTINCT **juftlik** bo'yicha ishlaydi: (A, Andijon) va (E, Andijon) — ikki xil qator, Buxorodan esa faqat qiz bola bor.")],
                "rows": 6,
            }),
            ("summary", [
                "`SELECT ustun1, ustun2` — kerakli ustunlar, xohlagan tartibda.",
                "`AS` — natijadagi nom; bo'sh joyli nom `\"qo'sh tirnoqda\"`.",
                "Ifodalar: `+ - * / %`, matn ulash `||`; butun / butun = butun.",
                "Kasr — `numeric`; `round(x, n)`, `::tur` — turga aylantirish.",
                "`DISTINCT` — takrorlarsiz natija.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `SELECT 9 / 2;`", ["4"]),
            {"vazifa": "Fanlarning faqat nomini chiqaring (`fanlar` jadvali, `nomi` ustuni).", "sql": "SELECT nomi FROM fanlar"},
            {"vazifa": "O'qituvchilarning familiyasi va oylik maoshini chiqaring; maosh ustuni natijada `oylik` deb nomlansin.", "sql": "SELECT familiya, maosh AS oylik FROM oqituvchilar"},
            {"vazifa": "Har fan nomi va uning **oylik** soatini chiqaring (haftalik `soat` × 4).", "sql": "SELECT nomi, soat * 4 FROM fanlar"},
            {"vazifa": "Sinflar qaysi xonalarda joylashgan? `sinflar` jadvalidan xona raqamlarini takrorlarsiz chiqaring.", "sql": "SELECT DISTINCT xona FROM sinflar"},
        ],
        "quiz": [
            ("`SELECT ism, familiya FROM oquvchilar` natijasida nechta ustun?", ["2", "Hammasi", "1", "36"], "Faqat sanalganlari."),
            ("`AS` nimani o'zgartiradi?", ["Natijadagi ustun nomini", "Jadvaldagi ustun nomini", "Qiymatni", "Jadval nomini"], "Jadval o'zgarmaydi."),
            ("`SELECT 7 / 2` natijasi?", ["3", "3.5", "4", "Xato"], "Butun bo'lish."),
            ("Matnlarni ulash operatori (standart SQL)?", ["||", "+", "&", "."], "PostgreSQL'da concat() funksiyasi ham bor."),
            ("`7::numeric` nima qiladi?", ["7 ni numeric turiga aylantiradi", "7 ni ikkiga bo'ladi", "Izoh", "Xato"], "`CAST(7 AS numeric)` bilan bir xil."),
            ("`DISTINCT` nima qiladi?", ["Takror qatorlarni olib tashlaydi", "Saralaydi", "Sanaydi", "NULL larni yashiradi"], "Har xil qiymat bir martadan."),
            ("Bo'sh joyli taxallus qanday yoziladi?", ["AS \"haftalik soat\"", "AS 'haftalik soat'", "AS haftalik soat", "AS [haftalik] soat"], "Standart — qo'sh tirnoq."),
            ("Nega `SELECT *` o'rniga ustunlarni yozgan ma'qul?", ["Keraksiz ma'lumot tashilmaydi", "Tezroq yoziladi", "Aks holda xato", "NULL chiqmaydi"], "Natija ham barqaror."),
        ],
    },
]

HOMEWORK = [
    "1) Har jadvalni `SELECT *` bilan ko'rib chiqing va daftarga yozing: qaysi ustun nimani bildiradi, qayerda NULL bor.",
    "2) O'qituvchilar uchun «Familiya I.» ko'rinishidagi ustun hosil qiling (yordam: `substr(ism, 1, 1)` — ismning birinchi harfi).",
    "3) Har o'qituvchining maoshidan 12% soliq va qo'lga tegadigan summani hisoblaydigan so'rov yozing.",
]

EXTRA = [
    ("`SELECT DISTINCT shahar, jins` qanday takrorlarni olib tashlaydi?", ["Ikkala ustuni bir xil qatorlarni", "Faqat shahar takrorini", "Faqat jins takrorini", "Hech qanday"], "Juftlik bo'yicha."),
    ("`SELECT 7 % 3` natijasi?", ["1", "2", "2.33", "0"], "Qoldiq."),
    ("SQL nimaning qisqartmasi?", ["Structured Query Language", "Simple Query Logic", "System Quick Language", "Standard Question List"], "Tuzilmali so'rovlar tili."),
    ("`FROM` siz `SELECT 2 + 3` ishlaydimi?", ["Ha, 5 qaytaradi", "Yo'q, jadval shart", "Faqat psql da", "0 qaytaradi"], "Kalkulyator sifatida."),
    ("`SELECT 1 / 3.0` PostgreSQL'da qaysi turda?", ["numeric", "integer", "text", "boolean"], "Kasr literal — numeric."),
    ("Ustun nomini qo'sh tirnoqda yozish mumkinmi: `SELECT \"ism\" FROM oquvchilar`?", ["Ha, bu ustun nomi", "Yo'q, xato", "Bu matn 'ism'", "Faqat jadval uchun"], "Qo'sh tirnoq — nom."),
]
