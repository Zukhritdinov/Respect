"""7-mavzu: GROUP BY va HAVING.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (7.2.3 GROUP BY va HAVING, 2.7 Aggregate Functions).
"""

STYLE = 2

TOPIC = {
    "id": 7,
    "group": "2-qism: Guruhlash va hisobot",
    "title": "GROUP BY va HAVING",
    "emoji": "🗂️",
    "description": "Qatorlarni guruhlarga bo'lib, har guruh uchun agregat hisoblash; bir nechta ustun bo'yicha guruhlash; HAVING bilan guruhlarni filtrlash va so'rovning bajarilish tartibi.",
}

LESSONS = [
    {
        "id": "7.1",
        "title": "GROUP BY — har guruh uchun hisob",
        "body": [
            ("p", "6-mavzuda agregat butun jadvalni bitta qatorga siqdi. Ko'pincha esa har **guruh** uchun alohida javob kerak: har shaharda nechta o'quvchi, har fan bo'yicha o'rtacha baho."),
            ("life", "Sinf rahbari o'quvchilarni shahar bo'yicha qatorlarga turg'izadi, keyin har qatorni sanaydi — `GROUP BY shahar` va `count(*)` xuddi shu."),
            ("sql", {
                "code": "SELECT shahar, count(*) AS soni\nFROM oquvchilar\nGROUP BY shahar\nORDER BY soni DESC, shahar;",
                "lines": [
                    (1, "Guruhlash ustuni (`shahar`) va har guruhdagi qatorlar soni — natijada har shahar uchun bitta qator."),
                    (3, "Bir xil `shahar` qiymatli qatorlar bitta guruhga yig'iladi."),
                    (4, "Eng ko'p o'quvchili shahar tepada; soni teng bo'lsa — shahar nomi bo'yicha, tartib doim bir xil bo'lsin."),
                ],
                "rows": 6,
            }),
            ("p", "Har fan bo'yicha baholar soni va o'rtacha baho:"),
            ("sql", {
                "code": "SELECT fan_id,\n       count(*) AS soni,\n       round(avg(baho), 2) AS ortacha\nFROM baholar\nGROUP BY fan_id\nORDER BY ortacha DESC, fan_id;",
                "lines": [
                    (5, "Har `fan_id` — alohida guruh. Biologiyaning bahosi yo'q, shuning uchun u natijada umuman ko'rinmaydi."),
                    (6, "O'rtachasi eng yuqori fan birinchi. Fan nomini ko'rsatish uchun `fanlar` bilan bog'lash kerak — 9-mavzu."),
                ],
                "rows": 7,
            }),
            ("h", "Qoida: SELECT da faqat guruh ustunlari va agregatlar"),
            ("p", "Guruhda bir nechta qator bor. `SELECT` da guruhlanmagan oddiy ustun yozilsa — qaysi qatorniki olinadi? Shuning uchun standart qoida: `SELECT` da faqat `GROUP BY` dagi ustunlar va agregat funksiyalar bo'ladi."),
            ("sql", {
                "code": "SELECT shahar, ism, count(*)\nFROM oquvchilar\nGROUP BY shahar;",
                "lines": [(1, "`ism` guruhlanmagan: Toshkent guruhida 19 ta ism bor — qaysi birini ko'rsatsin? PostgreSQL xato beradi.")],
                "error": "GROUP BY da bo'lishi",
                "live": False,
            }),
            ("tip", "Istisno: `GROUP BY` da jadvalning **asosiy kaliti** (`id`) bo'lsa, PostgreSQL shu jadvalning qolgan ustunlarini ham `SELECT` da ruxsat beradi — chunki kalit bo'yicha guruhda bitta qator bo'ladi. Bu JOIN bilan ishlaganda qulay (9-mavzu)."),
            ("h", "Bir nechta ustun bo'yicha"),
            ("sql", {
                "code": "SELECT sinf_id, jins, count(*) AS soni\nFROM oquvchilar\nWHERE sinf_id IS NOT NULL\nGROUP BY sinf_id, jins\nORDER BY sinf_id, jins;",
                "lines": [
                    (3, "Sinfsiz o'quvchini olib tashlaymiz — aks holda NULL ham alohida guruh bo'lib chiqadi."),
                    (4, "Guruh — (sinf, jins) **juftligi**: har sinfda qizlar va o'g'il bolalar alohida sanaladi."),
                ],
                "rows": 10,
            }),
            ("tip", "`GROUP BY` da NULL qiymatlar bitta guruhga tushadi (guruhlashda «noma'lum = noma'lum» deb hisoblanadi — `WHERE` dagi qoidadan farqli)."),
            ("summary", [
                "`GROUP BY ustun` — bir xil qiymatli qatorlar bitta guruh, har guruhga bitta natija qatori.",
                "SELECT da: guruh ustunlari + agregatlar.",
                "Bir nechta ustun — juftlik (uchlik…) bo'yicha guruh.",
                "NULL lar bitta guruhga tushadi.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Har jins bo'yicha o'quvchilar sonini chiqaring (`jins` va son).", "sql": "SELECT jins, count(*) FROM oquvchilar GROUP BY jins"},
            {"vazifa": "Har baho (2, 3, 4, 5) necha marta qo'yilganini chiqaring.", "sql": "SELECT baho, count(*) FROM baholar GROUP BY baho"},
            {"vazifa": "Har o'quvchining (`oquvchi_id`) o'rtacha bahosini 2 xona aniqlikda chiqaring.", "sql": "SELECT oquvchi_id, round(avg(baho), 2) FROM baholar GROUP BY oquvchi_id"},
            {"vazifa": "Har fan (`fan_id`) bo'yicha nechta o'qituvchi borligini chiqaring (fani biriktirilmagan o'qituvchi ham NULL guruhi bo'lib chiqsin).", "sql": "SELECT fan_id, count(*) FROM oqituvchilar GROUP BY fan_id"},
        ],
        "quiz": [
            ("`GROUP BY shahar` natijasida nechta qator?", ["Har xil shaharlar soncha", "Jadvaldagi qatorlar soncha", "Bitta", "Ikkita"], "Har guruhga bitta."),
            ("GROUP BY li SELECT da nimalar bo'lishi mumkin?", ["Guruh ustunlari va agregatlar", "Istalgan ustun", "Faqat agregatlar", "Faqat guruh ustuni"], "Standart qoida."),
            ("`SELECT shahar, ism, count(*) … GROUP BY shahar` PostgreSQL'da?", ["Xato", "Ishlaydi", "ism NULL bo'ladi", "Birinchi ism olinadi"], "ism guruhlanmagan."),
            ("`GROUP BY sinf_id, jins` da guruh nima?", ["(sinf, jins) juftligi", "Avval sinf, jins e'tiborsiz", "Faqat jins", "Xato"], "Har kombinatsiya."),
            ("NULL qiymatlar GROUP BY da?", ["Bitta guruhga tushadi", "Har biri alohida guruh", "Tushib qoladi", "Xato"], "Guruhlashda NULL lar birlashadi."),
            ("Bahosi yo'q fan `GROUP BY fan_id` natijasida chiqadimi (baholar jadvalida)?", ["Yo'q — unda qator yo'q", "Ha, 0 bilan", "Ha, NULL bilan", "Xato"], "Bo'sh guruh bo'lmaydi; buning uchun LEFT JOIN kerak."),
        ],
    },
    {
        "id": "7.2",
        "title": "HAVING va bajarilish tartibi",
        "body": [
            ("p", "`WHERE` qatorlarni filtrlaydi — guruhlashdan **oldin**. Guruhlarni (agregat natijasi bo'yicha) filtrlash uchun `HAVING` bor — u guruhlashdan **keyin** ishlaydi."),
            ("p", "Savol: qaysi shaharlarda 4 tadan ko'p o'quvchi bor? `WHERE count(*) > 4` yozib bo'lmaydi — `WHERE` paytida guruhlar hali yo'q:"),
            ("sql", {
                "code": "SELECT shahar, count(*) AS soni\nFROM oquvchilar\nWHERE count(*) > 4\nGROUP BY shahar;",
                "lines": [(3, "Xato: agregat `WHERE` ichida. Baza hali guruhlamagan — sanaydigan narsa yo'q.")],
                "error": "Agregat funksiyani WHERE ichida",
                "live": False,
            }),
            ("sql", {
                "code": "SELECT shahar, count(*) AS soni\nFROM oquvchilar\nGROUP BY shahar\nHAVING count(*) > 4;",
                "lines": [(4, "`HAVING` guruhlar tayyor bo'lgach ishlaydi: o'quvchisi 4 tadan ko'p shaharlar qoladi.")],
            }),
            ("h", "WHERE va HAVING birga"),
            ("p", "Vazifa: 4 va 5 baholar hisobga olinsin; shunday baholarni **10 tadan ko'p** olgan o'quvchilar va ularning soni."),
            ("sql", {
                "code": "SELECT oquvchi_id, count(*) AS yaxshi_baholar\nFROM baholar\nWHERE baho >= 4\nGROUP BY oquvchi_id\nHAVING count(*) > 10\nORDER BY yaxshi_baholar DESC, oquvchi_id;",
                "lines": [
                    (3, "Avval qatorlar filtri: faqat 4 va 5 baholar guruhlashga kiradi."),
                    (4, "Qolgan baholar o'quvchi bo'yicha guruhlanadi va har o'quvchida sanaladi."),
                    (5, "Endi guruh filtri: 10 tadan ko'p yaxshi baho olganlar qoladi."),
                    (6, "Teng bo'lsa — `oquvchi_id` bo'yicha: tartib doim bir xil bo'lsin."),
                ],
            }),
            ("h", "So'rov qanday tartibda bajariladi"),
            ("p", "Biz `SELECT` ni birinchi yozamiz, lekin baza uni deyarli oxirida bajaradi. Bu tartibni bilish ko'p xatoning oldini oladi:"),
            ("steps", [
                "`FROM` — qaysi jadval(lar)dan.",
                "`WHERE` — qatorlarni filtrlash.",
                "`GROUP BY` — guruhlarga bo'lish.",
                "`HAVING` — guruhlarni filtrlash.",
                "`SELECT` — ustunlar va ifodalarni hisoblash (taxalluslar shu yerda paydo bo'ladi).",
                "`ORDER BY` — saralash (shuning uchun u yerda taxallus ishlaydi).",
                "`LIMIT` / `OFFSET` — kerakli qismini olish.",
            ]),
            ("p", "Shuning uchun `WHERE` da taxallusni ishlatib bo'lmaydi (u hali yo'q), `ORDER BY` da esa bo'ladi."),
            ("p", "Xuddi shu sababdan `HAVING` da ham taxallusni ishlatib bo'lmaydi — u `SELECT` dan oldin bajariladi:"),
            ("sql", {
                "code": "SELECT shahar, count(*) AS soni\nFROM oquvchilar\nGROUP BY shahar\nHAVING soni > 4;",
                "lines": [(4, "`soni` taxallusi hali yo'q — PostgreSQL uni ustun deb qidiradi. To'g'risi: `HAVING count(*) > 4`.")],
                "error": "Bunday ustun yo'q: soni",
                "live": False,
            }),
            ("tip", "Ba'zi bazalar (MySQL, SQLite) `HAVING` da taxallusni qabul qiladi, PostgreSQL esa yo'q. Agregatni `HAVING` da to'liq yozish — hamma joyda ishlaydigan usul."),
            ("summary", [
                "`WHERE` — qatorlar (guruhlashdan oldin), `HAVING` — guruhlar (keyin).",
                "Agregat sharti faqat `HAVING` da.",
                "Tartib: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Kamida 7 ta o'quvchi bor shaharlarni va o'quvchilar sonini chiqaring.", "sql": "SELECT shahar, count(*) FROM oquvchilar GROUP BY shahar HAVING count(*) >= 7"},
            {"vazifa": "O'rtacha bahosi 4 dan yuqori bo'lgan fanlarning `fan_id` va o'rtacha bahosini (2 xona) chiqaring.", "sql": "SELECT fan_id, round(avg(baho), 2) FROM baholar GROUP BY fan_id HAVING avg(baho) > 4"},
            {"vazifa": "Kamida bitta **2** baho olgan o'quvchilarning `oquvchi_id` va ikkilar sonini chiqaring.", "sql": "SELECT oquvchi_id, count(*) FROM baholar WHERE baho = 2 GROUP BY oquvchi_id"},
            {"vazifa": "Faqat matematika (`fan_id = 1`) baholari bo'yicha: o'rtachasi 4,5 va undan yuqori o'quvchilarning `oquvchi_id` sini chiqaring.", "sql": "SELECT oquvchi_id FROM baholar WHERE fan_id = 1 GROUP BY oquvchi_id HAVING avg(baho) >= 4.5"},
        ],
        "quiz": [
            ("`HAVING` qachon ishlaydi?", ["Guruhlashdan keyin", "Guruhlashdan oldin", "FROM dan oldin", "ORDER BY dan keyin"], "Guruhlarni filtrlaydi."),
            ("`WHERE count(*) > 4` nega xato?", ["WHERE paytida guruhlar hali yo'q", "count yozilishi xato", "4 noto'g'ri", "Xato emas"], "Agregat — HAVING da."),
            ("Bajarilish tartibida SELECT qayerda?", ["HAVING dan keyin, ORDER BY dan oldin", "Birinchi", "Oxirgi", "WHERE dan oldin"], "Shuning uchun WHERE taxallusni bilmaydi."),
            ("PostgreSQL'da taxallusni qayerda ishlatish mumkin?", ["ORDER BY", "WHERE", "HAVING", "Hech qayerda"], "SELECT dan keyin bajariladi."),
            ("4–5 baholarni sanab, 10 tadan ko'pini olish uchun `baho >= 4` qayerga yoziladi?", ["WHERE", "HAVING", "SELECT", "ORDER BY"], "Qator sharti."),
            ("`HAVING` siz `GROUP BY` mumkinmi?", ["Ha", "Yo'q", "Faqat PostgreSQL'da", "Faqat ORDER BY bilan"], "HAVING ixtiyoriy."),
            ("`HAVING` `GROUP BY` siz yozilsa?", ["Butun jadval bitta guruh deb olinadi", "Har doim xato", "WHERE kabi ishlaydi", "E'tiborsiz qoladi"], "Masalan: HAVING count(*) > 100."),
        ],
    },
]

HOMEWORK = [
    "1) Har sinf (`sinf_id`) bo'yicha o'quvchilar soni va eng katta (eng erta tug'ilgan) o'quvchining tug'ilgan sanasi.",
    "2) Har o'quvchi uchun: baholar soni, o'rtacha baho, ikkilar soni (`count(*) FILTER (WHERE baho = 2)`). Faqat o'rtachasi 3,8 dan past o'quvchilarni qoldiring.",
    "3) Oy bo'yicha baholar soni (yordam: `to_char(sana, 'YYYY-MM')` — `'2025-10'`). Qaysi oyda eng ko'p baho qo'yilgan?",
]

EXTRA = [
    ("`GROUP BY` bilan `DISTINCT` ning o'xshashligi?", ["SELECT shahar FROM … GROUP BY shahar = SELECT DISTINCT shahar", "Hech qanday", "DISTINCT sanaydi", "GROUP BY saralaydi"], "Agregatsiz guruhlash takrorlarni olib tashlaydi."),
    ("GROUP BY natijasi avtomatik saralanadimi?", ["Kafolatlanmagan — ORDER BY yozing", "Ha, doim", "Faqat sonlar", "Teskari tartibda"], "Tartib — faqat ORDER BY."),
    ("`HAVING avg(baho) > 4` va `WHERE baho > 4` farqi?", ["Biri guruh o'rtachasi, biri har baho", "Farqi yo'q", "Ikkalasi xato", "WHERE sekinroq"], "Turli savollar."),
    ("Bitta so'rovda WHERE, GROUP BY va HAVING bo'lishi mumkinmi?", ["Ha", "Yo'q", "Faqat ikkitasi", "Faqat PostgreSQL'da"], "Ko'p uchraydi."),
    ("Bajarilish tartibida birinchi?", ["FROM", "SELECT", "WHERE", "ORDER BY"], "Avval manba."),
]
