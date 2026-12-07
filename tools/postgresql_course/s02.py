"""2-mavzu: WHERE — qatorlarni filtrlash.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (7.2.2 WHERE, 9.1–9.2 mantiqiy va taqqoslash operatorlari, 8.5 sana turlari).
"""

STYLE = 2

TOPIC = {
    "id": 2,
    "group": "1-qism: So'rov asoslari",
    "title": "WHERE: qatorlarni filtrlash",
    "emoji": "🔎",
    "description": "Shart bo'yicha qatorlarni tanlash: taqqoslash operatorlari, matn va sana bilan solishtirish, AND, OR, NOT va qavslar.",
}

LESSONS = [
    {
        "id": "2.1",
        "title": "WHERE va taqqoslash operatorlari",
        "body": [
            ("p", "`WHERE` — elak: jadvaldagi har qator shartdan o'tkaziladi, shart **rost** bo'lgan qatorlargina natijaga tushadi."),
            ("life", "Sinf rahbari: «Toshkentdan bo'lganlar qo'l ko'tarsin!» — qolganlar ro'yxatga kirmaydi. `WHERE shahar = 'Toshkent'` xuddi shu."),
            ("sql", {
                "code": "SELECT ism, familiya, shahar\nFROM oquvchilar\nWHERE shahar = 'Samarqand';",
                "lines": [
                    (3, "Faqat `shahar` ustuni aynan `'Samarqand'` ga teng qatorlar qoladi. Matn — bitta tirnoqda."),
                ],
            }),
            ("h", "Taqqoslash operatorlari"),
            ("table", [
                ["Operator", "Ma'nosi", "Misol"],
                ["`=`", "teng", "`soat = 2`"],
                ["`<>` yoki `!=`", "teng emas", "`shahar <> 'Toshkent'`"],
                ["`<`  `>`", "kichik, katta", "`maosh > 6000000`"],
                ["`<=`  `>=`", "kichik yoki teng, katta yoki teng", "`baho >= 4`"],
            ]),
            ("sql", {
                "code": "SELECT familiya, maosh\nFROM oqituvchilar\nWHERE maosh >= 6500000;",
                "lines": [(3, "Maoshi 6,5 million so'm va undan ko'p bo'lgan o'qituvchilar — `>=` chegarani ham qo'shadi.")],
                "rows": 4,
            }),
            ("tip", "Standart SQL'da «teng emas» — `<>`. PostgreSQL `!=` ni ham qabul qiladi (uni `<>` ga aylantiradi), lekin `<>` ni o'rganib qo'ygan ma'qul."),
            ("h", "Matn va sanani solishtirish"),
            ("p", "Matn alifbo tartibida solishtiriladi. `ishga_kirgan` ustuni esa **`date`** turida — haqiqiy sana. Biz `'2019-01-01'` matnini yozsak, PostgreSQL uni ustun turiga (sanaga) o'zi aylantiradi. Aniqroq yozuv — `DATE '2019-01-01'`."),
            ("sql", {
                "code": "SELECT ism, familiya, ishga_kirgan\nFROM oqituvchilar\nWHERE ishga_kirgan >= '2019-01-01';",
                "lines": [(3, "2019-yil 1-yanvardan keyin ishga kirgan o'qituvchilar. Sana `YYYY-MM-DD` (yil-oy-kun) shaklida yoziladi.")],
                "rows": 4,
            }),
            ("sql", {
                "code": "SELECT ism, ishga_kirgan FROM oqituvchilar WHERE ishga_kirgan > '2019-02-30';",
                "lines": [(1, "Fevralda 30-kun yo'q: `date` turi noto'g'ri sanani qabul qilmaydi — matn ustunida bunday xato sezilmasdi.")],
                "error": "date/time field value out of range",
            }),
            ("warn", "Matn solishtirishda katta-kichik harf muhim: `'toshkent'` va `'Toshkent'` — har xil qiymat. `WHERE shahar = 'toshkent'` hech narsa topmaydi. (Katta-kichik harfga e'tibor bermaslikni 4-mavzuda `ILIKE` va `lower()` bilan ko'ramiz.)"),
            ("sql", {
                "code": "SELECT count(*) AS soni FROM oquvchilar WHERE shahar = 'toshkent';\nSELECT count(*) AS soni FROM oquvchilar WHERE shahar = 'Toshkent';",
                "lines": [
                    (1, "Kichik harf bilan yozilgan `'toshkent'` — bazada bunday qiymat yo'q, natija 0 bo'ladi."),
                    (2, "To'g'ri yozilganda topiladi. `count(*)` — qatorlarni sanash (6-mavzuda batafsil)."),
                ],
            }),
            ("h", "Tutuq belgili matn"),
            ("p", "`Farg'ona` so'zida tutuq belgisi bor, u esa matnni tugatuvchi tirnoq bilan bir xil. Yechim — uni **ikki marta** yozish: `'Farg''ona'`."),
            ("sql", {
                "code": "SELECT ism, familiya FROM oquvchilar WHERE shahar = 'Farg''ona';",
                "lines": [(1, "`''` — matn ichidagi bitta tutuq belgisi. Bitta yozilsa, SQL matnni `'Farg'` da tugadi deb o'ylaydi.")],
            }),
            ("summary", [
                "`WHERE shart` — faqat shart rost bo'lgan qatorlar.",
                "`=  <>  <  >  <=  >=`; matn va sana ham solishtiriladi.",
                "Matnda katta-kichik harf muhim.",
                "Matn ichidagi tutuq belgisi — `''`.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Buxorodan bo'lgan o'quvchilarning ismi va familiyasini chiqaring.", "sql": "SELECT ism, familiya FROM oquvchilar WHERE shahar = 'Buxoro'"},
            {"vazifa": "Maoshi 6 000 000 so'mdan **kam** bo'lgan o'qituvchilarning familiyasi va maoshini chiqaring.", "sql": "SELECT familiya, maosh FROM oqituvchilar WHERE maosh < 6000000"},
            {"vazifa": "Faqat 5 baholarni chiqaring: `baholar` jadvalidan `oquvchi_id`, `fan_id` va `sana`.", "sql": "SELECT oquvchi_id, fan_id, sana FROM baholar WHERE baho = 5"},
            {"vazifa": "Toshkentdan **bo'lmagan** o'quvchilarning ismi va shahrini chiqaring.", "sql": "SELECT ism, shahar FROM oquvchilar WHERE shahar <> 'Toshkent'"},
        ],
        "quiz": [
            ("`WHERE` qaysi qatorlarni qoldiradi?", ["Shart rost bo'lganlarni", "Shart yolg'on bo'lganlarni", "Birinchi qatorni", "Hammasini"], "Elak."),
            ("Standart SQL'da «teng emas»?", ["<>", "=!", "><", "~="], "`!=` ham keng ishlaydi."),
            ("`WHERE shahar = 'toshkent'` bazadagi 'Toshkent' ni topadimi?", ["Yo'q, harf katta-kichikligi muhim", "Ha", "Faqat PostgreSQL'da", "Xato beradi"], "Qiymatlar farq qiladi."),
            ("Farg'ona so'zi SQL'da qanday yoziladi?", ["'Farg''ona'", "'Farg'ona'", "\"Farg'ona\"", "'Farg\\ona'"], "Tutuq ikki marta."),
            ("`maosh >= 6500000` 6 500 000 ni o'z ichiga oladimi?", ["Ha", "Yo'q", "Faqat butun bo'lsa", "Xato"], "`>=` — chegara bilan."),
            ("`WHERE ishga_kirgan >= '2019-01-01'` da matn qanday ishlaydi?", ["PostgreSQL uni ustun turiga (date) aylantiradi", "Matn sifatida solishtiriladi", "Xato beradi", "Faqat yilni oladi"], "Aniq yozuv: DATE '2019-01-01'."),
            ("`date` ustuniga `'2025-02-30'` ni solishtirsa?", ["Xato: bunday sana yo'q", "1-mart deb oladi", "NULL", "Jimgina o'tadi"], "Tur himoya qiladi."),
        ],
    },
    {
        "id": "2.2",
        "title": "AND, OR, NOT va qavslar",
        "body": [
            ("p", "Bir nechta shartni mantiqiy operatorlar bilan bog'laymiz:"),
            ("table", [
                ["Operator", "Natija rost bo'ladi, agar…"],
                ["`A AND B`", "ikkala shart ham rost bo'lsa"],
                ["`A OR B`", "kamida bittasi rost bo'lsa"],
                ["`NOT A`", "A yolg'on bo'lsa"],
            ]),
            ("sql", {
                "code": "SELECT ism, familiya, shahar\nFROM oquvchilar\nWHERE jins = 'A' AND shahar = 'Toshkent';",
                "lines": [(3, "Ikkala shart bir vaqtda: qiz bola **va** Toshkentdan. Birortasi bajarilmasa, qator tushib qoladi.")],
            }),
            ("sql", {
                "code": "SELECT ism, shahar\nFROM oquvchilar\nWHERE shahar = 'Buxoro' OR shahar = 'Namangan';",
                "lines": [(3, "Kamida bittasi: Buxorodan **yoki** Namangandan bo'lganlar (bir o'quvchi ikkalasidan bo'la olmaydi).")],
            }),
            ("h", "AND OR dan oldin bajariladi"),
            ("p", "Matematikada ko'paytirish qo'shishdan oldin bajarilgani kabi, SQL'da `AND` `OR` dan oldin bajariladi. Bu ko'p uchraydigan xato manbai."),
            ("p", "Vazifa: **Samarqand yoki Andijondan** bo'lgan **qiz bolalar**. Qavssiz yozsak:"),
            ("sql", {
                "code": "SELECT ism, jins, shahar\nFROM oquvchilar\nWHERE shahar = 'Samarqand' OR shahar = 'Andijon' AND jins = 'A';",
                "lines": [(3, "Aslida bunday o'qiladi: `Samarqand OR (Andijon AND qiz)` — samarqandlik o'g'il bolalar ham kirib qoladi!")],
            }),
            ("p", "Natijada `E` (o'g'il) bolalar ham bor. To'g'risi — qavs bilan:"),
            ("sql", {
                "code": "SELECT ism, jins, shahar\nFROM oquvchilar\nWHERE (shahar = 'Samarqand' OR shahar = 'Andijon') AND jins = 'A';",
                "lines": [(3, "Qavs ichidagi shahar sharti avval hisoblanadi, keyin natija `jins = 'A'` bilan birlashtiriladi.")],
            }),
            ("idea", "`AND` va `OR` aralashgan joyda har doim qavs qo'ying — hatto kerak bo'lmasa ham. O'qigan odam (va bir oydan keyingi o'zingiz) adashmaydi."),
            ("h", "NOT — inkor"),
            ("sql", {
                "code": "SELECT nomi, soat\nFROM fanlar\nWHERE NOT (soat = 2);",
                "lines": [(3, "`NOT` shart natijasini teskarisiga aylantiradi: soati 2 **bo'lmagan** fanlar qoladi.")],
                "rows": 3,
            }),
            ("p", "`NOT (soat = 2)` va `soat <> 2` bir xil natija beradi. `NOT` asosan murakkab shartlarda (`NOT IN`, `NOT LIKE`, `NOT EXISTS`) foydali — ularni keyingi mavzularda ko'ramiz."),
            ("summary", [
                "`AND` — hammasi, `OR` — kamida bittasi, `NOT` — teskarisi.",
                "`AND` `OR` dan oldin bajariladi.",
                "Aralash shartlarda doim qavs qo'ying.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Toshkentdan bo'lgan **o'g'il** bolalarning ismi va familiyasini chiqaring (`jins = 'E'`).", "sql": "SELECT ism, familiya FROM oquvchilar WHERE shahar = 'Toshkent' AND jins = 'E'"},
            {"vazifa": "Matematika (`fan_id = 1`) yoki Fizika (`fan_id = 4`) dan dars beradigan o'qituvchilarning familiyasini chiqaring.", "sql": "SELECT familiya FROM oqituvchilar WHERE fan_id = 1 OR fan_id = 4"},
            {"vazifa": "Matematika (`fan_id = 1`) dan olingan 2 yoki 3 baholarni chiqaring: `oquvchi_id` va `baho`.", "sql": "SELECT oquvchi_id, baho FROM baholar WHERE fan_id = 1 AND (baho = 2 OR baho = 3)"},
        ],
        "quiz": [
            ("`A AND B` qachon rost?", ["Ikkalasi rost bo'lsa", "Bittasi rost bo'lsa", "Ikkalasi yolg'on bo'lsa", "Hech qachon"], "Hammasi."),
            ("Qaysi biri avval bajariladi?", ["AND", "OR", "Yozilish tartibida", "Tasodifiy"], "Ko'paytirishga o'xshab."),
            ("`a OR b AND c` qanday o'qiladi?", ["a OR (b AND c)", "(a OR b) AND c", "Xato", "a AND b AND c"], "AND kuchliroq."),
            ("`NOT (soat = 2)` ga teng shart?", ["soat <> 2", "soat = NOT 2", "soat < 2", "soat > 2"], "Teskarisi."),
            ("AND va OR aralashganda eng yaxshi odat?", ["Qavs qo'yish", "OR ni oldin yozish", "Ikki so'rovga bo'lish", "NOT qo'shish"], "Aniq va xavfsiz."),
            ("`shahar = 'Buxoro' AND shahar = 'Namangan'` nechta qator qaytaradi?", ["0", "Ikkala shahar o'quvchilari", "Hammasi", "Xato"], "Bitta qiymat ikki xil bo'la olmaydi."),
        ],
    },
]

HOMEWORK = [
    "1) 2010–2012-yillarda tug'ilgan o'quvchilarni toping (sana bilan `>=` va `<` ishlating).",
    "2) Maoshi 5,5 mln dan ko'p, lekin 7 mln dan kam bo'lgan va 2015-yildan keyin ishga kirgan o'qituvchilar.",
    "3) Qavssiz va qavsli ikki so'rov yozing, natijasi farq qiladigan misol toping va farqini daftarga tushuntiring.",
]

EXTRA = [
    ("`WHERE baho > 3` qaysi baholarni qoldiradi?", ["4 va 5", "3, 4, 5", "2 va 3", "Faqat 5"], "Qat'iy katta."),
    ("`WHERE 1 = 1` nima qaytaradi?", ["Barcha qatorlar", "Hech narsa", "Birinchi qator", "Xato"], "Shart doim rost."),
    ("`WHERE jins = 'A' OR jins = 'E'` bizning bazada?", ["Barcha o'quvchilar", "Hech kim", "Faqat qizlar", "Xato"], "Jins faqat shu ikki qiymat."),
    ("Sanani saqlash uchun eng to'g'ri tur?", ["date", "varchar", "integer", "text"], "Noto'g'ri sanani qabul qilmaydi, sana funksiyalari ishlaydi."),
    ("`NOT NOT (baho = 5)` nimaga teng?", ["baho = 5", "baho <> 5", "Xato", "Hech narsa"], "Ikki inkor."),
]
