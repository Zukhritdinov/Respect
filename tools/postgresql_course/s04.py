"""4-mavzu: LIKE, IN, BETWEEN.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (9.7.1 LIKE va ILIKE, 9.2 BETWEEN, 9.24 IN, 9.4 lower).
"""

STYLE = 2

TOPIC = {
    "id": 4,
    "group": "1-qism: So'rov asoslari",
    "title": "LIKE, IN va BETWEEN",
    "emoji": "🧩",
    "description": "Matnni andoza bo'yicha qidirish (% va _), ro'yxatdan qiymat tanlash (IN), oraliq (BETWEEN) va ularning NOT shakllari.",
}

LESSONS = [
    {
        "id": "4.1",
        "title": "LIKE — andoza bo'yicha qidirish",
        "body": [
            ("p", "`=` aniq tenglikni tekshiradi. Ko'pincha esa «**A** bilan boshlanadigan», «ichida **ov** bor» kabi qidiruv kerak. Buning uchun `LIKE` va ikki maxsus belgi bor:"),
            ("table", [
                ["Belgi", "Ma'nosi", "Misol", "Mos keladi"],
                ["`%`", "istalgan sondagi belgi (0 ta ham)", "`'Sa%'`", "Sardor, Sabina, Sa"],
                ["`_`", "aynan bitta belgi", "`'_li'`", "Ali (Vali emas — u 4 harf)"],
            ]),
            ("sql", {
                "code": "SELECT ism, familiya\nFROM oquvchilar\nWHERE ism LIKE 'S%';",
                "lines": [(3, "`S` bilan boshlanib, keyin istalgan narsa (`%`) keladigan ismlar: Sardor, Sevara va hokazo.")],
            }),
            ("sql", {
                "code": "SELECT DISTINCT familiya\nFROM oquvchilar\nWHERE familiya LIKE '%ova';",
                "lines": [(3, "`ova` bilan **tugaydigan** familiyalar — bizning bazada bular qizlarning familiyalari.")],
            }),
            ("sql", {
                "code": "SELECT ism\nFROM oquvchilar\nWHERE ism LIKE '_a%';",
                "lines": [(3, "Birinchi harf istalgan bitta belgi (`_`), ikkinchisi albatta `a`: Sardor, Madina, Laylo…")],
            }),
            ("h", "Katta-kichik harf"),
            ("p", "PostgreSQL'da `LIKE` katta-kichik harfni **farqlaydi**: `'sh%'` Shoxruxni topmaydi."),
            ("sql", {
                "code": "SELECT ism FROM oquvchilar WHERE ism LIKE 'sh%';",
                "lines": [(1, "Kichik `sh` bilan boshlanadigan ism yo'q — hamma ism katta harf bilan yozilgan. Natija bo'sh.")],
                "rows": 0,
            }),
            ("p", "Harfni farqlamaydigan qidiruv uchun PostgreSQL'da **`ILIKE`** bor (I — insensitive):"),
            ("sql", {
                "code": "SELECT ism\nFROM oquvchilar\nWHERE ism ILIKE 'sh%';",
                "lines": [(3, "`ILIKE` — `LIKE` ning katta-kichik harfga e'tibor bermaydigan varianti: Shoxrux, Shahzoda, Sherzod.")],
                "rows": 3,
            }),
            ("p", "`ILIKE` faqat PostgreSQL'da bor. Boshqa bazalarga ham ko'chadigan usul — ikkala tomonni `lower()` bilan kichik harfga keltirish: `WHERE lower(ism) LIKE 'sh%'`."),
            ("h", "Tutuq belgisi va % ni qidirish"),
            ("p", "Familiyasida tutuq belgisi bor o'quvchilar (`Ro'ziyev`): andozada ham tutuq belgisi ikki marta yoziladi."),
            ("sql", {
                "code": "SELECT ism, familiya\nFROM oquvchilar\nWHERE familiya LIKE '%''%';",
                "lines": [(3, "`%` + `''` (bitta tutuq belgisi) + `%` — ichida qayerdadir tutuq belgisi bor familiyalar.")],
            }),
            ("tip", "`%` yoki `_` belgisining o'zini qidirish kerak bo'lsa, `ESCAPE` ishlatiladi: `WHERE izoh LIKE '%50!%%' ESCAPE '!'` — «50%» matnini topadi. Bu kamdan-kam kerak bo'ladi."),
            ("warn", "`LIKE '%ov%'` kabi `%` bilan **boshlanadigan** qidiruv indeksdan foydalana olmaydi: katta jadvalda baza har qatorni ko'rib chiqadi. Kichik jadvalda farqi sezilmaydi (indekslarni keyingi mavzularda ko'ramiz)."),
            ("summary", [
                "`%` — istalgan sondagi belgi, `_` — bitta belgi.",
                "`NOT LIKE` — andozaga mos kelmaydiganlar.",
                "`LIKE` harfni farqlaydi, `ILIKE` — farqlamaydi; boshqa bazalar uchun — `lower()`.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Ismi `M` harfi bilan boshlanadigan o'quvchilarning ismi va familiyasini chiqaring.", "sql": "SELECT ism, familiya FROM oquvchilar WHERE ism LIKE 'M%'"},
            {"vazifa": "Ismi `a` harfi bilan **tugaydigan** o'quvchilarning ismini chiqaring.", "sql": "SELECT ism FROM oquvchilar WHERE ism LIKE '%a'"},
            {"vazifa": "Nomida `tili` so'zi bor fanlarni chiqaring (`nomi` ustuni).", "sql": "SELECT nomi FROM fanlar WHERE nomi LIKE '%tili%'"},
            {"vazifa": "Familiyasi `ov` bilan **tugamaydigan** o'quvchilarning familiyasini chiqaring (`NOT LIKE`).", "sql": "SELECT familiya FROM oquvchilar WHERE familiya NOT LIKE '%ov'"},
            {"vazifa": "Ismida `z` yoki `Z` harfi bor o'quvchilarning ismini chiqaring (harfni farqlamaydigan qidiruv).", "sql": "SELECT ism FROM oquvchilar WHERE ism ILIKE '%z%'"},
        ],
        "quiz": [
            ("`LIKE 'A%'` nimani topadi?", ["A bilan boshlanadiganlarni", "A bilan tugaydiganlarni", "Faqat 'A' ni", "Ichida A borlarni"], "% — keyin istalgan narsa."),
            ("`_` belgisi nechta belgini bildiradi?", ["Aynan bitta", "Istalgan son", "Nol yoki bitta", "Ikkita"], "% esa istalgan son."),
            ("`'_li'` andozasiga mos ism?", ["Ali", "Vali", "Alisher", "li"], "Uch harf, oxiri li."),
            ("Katta-kichik harfni farqlamaydigan LIKE?", ["ILIKE", "LIKE", "NLIKE", "SIMILAR"], "PostgreSQL'ga xos."),
            ("`WHERE ism LIKE 'sh%'` Shoxruxni topadimi?", ["Yo'q, LIKE harfni farqlaydi", "Ha", "Faqat ILIKE bilan birga", "Xato"], "ILIKE yoki lower() kerak."),
            ("Ichida qayerdadir `ov` bor familiyalar?", ["LIKE '%ov%'", "LIKE 'ov%'", "LIKE '%ov'", "LIKE '_ov_'"], "Ikkala tomonda %."),
        ],
    },
    {
        "id": "4.2",
        "title": "IN va BETWEEN",
        "body": [
            ("p", "Bir ustunni ko'p qiymat bilan solishtirish uchun `OR` zanjiri uzun bo'lib ketadi. `IN` — qisqa yo'l: «qiymat shu ro'yxatda bormi?»"),
            ("sql", {
                "code": "SELECT ism, shahar\nFROM oquvchilar\nWHERE shahar IN ('Buxoro', 'Namangan', 'Andijon');",
                "lines": [(3, "`shahar = 'Buxoro' OR shahar = 'Namangan' OR shahar = 'Andijon'` bilan bir xil, lekin qisqa va o'qishli.")],
            }),
            ("sql", {
                "code": "SELECT nomi\nFROM fanlar\nWHERE id NOT IN (1, 2, 3);",
                "lines": [(3, "`NOT IN` — ro'yxatda **yo'q** qiymatlar: matematika, ona tili va ingliz tilidan boshqa fanlar.")],
                "rows": 5,
            }),
            ("p", "`IN` ichiga ro'yxat o'rniga butun so'rov ham yozish mumkin (bunga **ichki so'rov** deyiladi, 12-mavzuda batafsil):"),
            ("sql", {
                "code": "SELECT ism, familiya\nFROM oquvchilar\nWHERE sinf_id IN (SELECT id FROM sinflar WHERE nomi LIKE '9%');",
                "lines": [(3, "Ichki so'rov 9-sinflarning `id` larini qaytaradi, tashqi so'rov shu sinflardagi o'quvchilarni oladi.")],
                "rows": 7,
            }),
            ("h", "BETWEEN — oraliq"),
            ("p", "`x BETWEEN a AND b` — bu `x >= a AND x <= b` degani. **Ikkala chegara ham kiradi.**"),
            ("sql", {
                "code": "SELECT familiya, maosh\nFROM oqituvchilar\nWHERE maosh BETWEEN 5000000 AND 6000000\nORDER BY maosh;",
                "lines": [(3, "5 mln dan 6 mln gacha (ikkalasi ham kiradi) maosh oladigan o'qituvchilar.")],
                "rows": 3,
            }),
            ("p", "Sanalar bilan ham ishlaydi — masalan, oktabr oyidagi baholar soni:"),
            ("sql", {
                "code": "SELECT count(*) AS oktabr_baholari\nFROM baholar\nWHERE sana BETWEEN '2025-10-01' AND '2025-10-31';",
                "lines": [(3, "Oktabrning birinchi va oxirgi kuni ham kiradi. `sana` ustuni `date` turida, matn avtomatik sanaga aylanadi.")],
            }),
            ("warn", "Sana **va vaqt** saqlangan ustunda (`'2025-10-31 14:30'`) `BETWEEN '2025-10-01' AND '2025-10-31'` oxirgi kunning soatlarini tashlab ketadi: `'2025-10-31 14:30'` matni `'2025-10-31'` dan katta. Bunday holda `sana >= '2025-10-01' AND sana < '2025-11-01'` yozing."),
            ("summary", [
                "`IN (a, b, c)` — ro'yxatdagi qiymatlar; `NOT IN` — yo'qlari.",
                "`IN (SELECT …)` — ro'yxatni boshqa so'rov beradi.",
                "`BETWEEN a AND b` — chegaralar bilan birga.",
                "Vaqtli sanalarda `>= boshi AND < keyingi_kun` xavfsizroq.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Samarqand yoki Farg'onadan bo'lgan o'quvchilarning ismi va shahrini chiqaring (`IN` bilan).", "sql": "SELECT ism, shahar FROM oquvchilar WHERE shahar IN ('Samarqand', 'Farg''ona')"},
            {"vazifa": "Haftalik soati 3 dan 5 gacha (chegaralar bilan) bo'lgan fanlarning nomini chiqaring.", "sql": "SELECT nomi FROM fanlar WHERE soat BETWEEN 3 AND 5"},
            {"vazifa": "2011-yilda tug'ilgan o'quvchilarning ismi va tug'ilgan sanasini chiqaring.", "sql": "SELECT ism, tugilgan_sana FROM oquvchilar WHERE tugilgan_sana BETWEEN '2011-01-01' AND '2011-12-31'"},
            {"vazifa": "1, 2 va 3-sinflarda (`sinf_id`) **o'qimaydigan** o'quvchilarning ismini chiqaring. (Diqqat: sinfi yo'q o'quvchi ham bor — u natijaga tushadimi? Natijani ko'rib, 5-mavzuda javobini bilib olasiz.)", "sql": "SELECT ism FROM oquvchilar WHERE sinf_id NOT IN (1, 2, 3)"},
        ],
        "quiz": [
            ("`x IN (1, 2, 3)` nimaga teng?", ["x = 1 OR x = 2 OR x = 3", "x = 1 AND x = 2 AND x = 3", "x BETWEEN 1 AND 3 (har doim)", "x > 3"], "OR zanjiri."),
            ("`BETWEEN 5 AND 10` 10 ni o'z ichiga oladimi?", ["Ha", "Yo'q", "Faqat butun sonlarda", "Bazaga bog'liq"], "Ikkala chegara kiradi."),
            ("`BETWEEN 10 AND 5` (teskari tartib) nima qaytaradi?", ["Hech narsa", "5 dan 10 gacha", "Xato", "Hammasi"], "x >= 10 AND x <= 5."),
            ("`IN` ichiga nima yozish mumkin?", ["Qiymatlar ro'yxati yoki SELECT", "Faqat sonlar", "Faqat bitta qiymat", "Jadval nomi"], "Ichki so'rov ham."),
            ("Vaqtli sanalar uchun oy oralig'i eng xavfsiz yozuvi?", [">= '2025-10-01' AND < '2025-11-01'", "BETWEEN '2025-10-01' AND '2025-10-31'", "LIKE '2025-10'", "= '2025-10'"], "Oxirgi kun soatlari ham kiradi."),
            ("`NOT IN (1, 2)` nimani qaytaradi?", ["1 va 2 dan boshqa qiymatlarni", "Faqat 1 va 2 ni", "Xato", "1 dan kichiklarni"], "Ro'yxatda yo'qlar."),
        ],
    },
]

HOMEWORK = [
    "1) Ismida ikkita `a` harfi bor o'quvchilarni toping (`'%a%a%'`).",
    "2) Kuzgi chorak (sentabr–oktabr) baholarini va ulardan faqat 2 va 3 baholarni chiqaring.",
    "3) 4.2-dagi oxirgi mashq natijasini tekshiring: sinfi yo'q o'quvchi `NOT IN` natijasida bormi? Nima deb o'ylaysiz, nega?",
]

EXTRA = [
    ("`LIKE '%'` qaysi qatorlarni topadi?", ["NULL bo'lmagan barcha qiymatlarni", "Faqat bo'sh matnni", "Hech narsa", "Faqat % belgisini"], "% bo'sh matnga ham mos."),
    ("`'S__'` andozasi nechta harfli so'zlarga mos?", ["3", "2", "Istalgan", "4"], "S + ikkita _."),
    ("`IN ()` bo'sh ro'yxat?", ["Xato yoki hech narsa — ishlatmang", "Hammasi", "NULL", "Birinchi qator"], "Bazalar har xil munosabatda."),
    ("`BETWEEN` matnlar uchun ishlaydimi?", ["Ha, alifbo tartibida", "Yo'q", "Faqat PostgreSQL'da", "Faqat sonlar"], "'A' dan 'D' gacha."),
    ("Familiyasi 'ov' yoki 'ova' bilan tugaydiganlar?", ["LIKE '%ov' OR LIKE '%ova'", "LIKE '%ov%' har doim", "IN ('ov', 'ova')", "= '%ov'"], "Ikki andoza."),
]
