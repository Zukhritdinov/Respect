"""5-mavzu: NULL — qiymat yo'qligi.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (9.2 IS NULL va IS DISTINCT FROM, 9.18 COALESCE/NULLIF, 9.4 concat).
"""

STYLE = 2

TOPIC = {
    "id": 5,
    "group": "1-qism: So'rov asoslari",
    "title": "NULL: qiymat yo'q bo'lsa",
    "emoji": "∅",
    "description": "NULL nima va nega u 0 ham, bo'sh matn ham emas; IS NULL, NULL bilan arifmetika va taqqoslash, COALESCE, NULLIF, concat, IS DISTINCT FROM va NOT IN tuzog'i.",
}

LESSONS = [
    {
        "id": "5.1",
        "title": "IS NULL, COALESCE va NULL tuzoqlari",
        "body": [
            ("p", "**NULL** — «qiymat noma'lum yoki yo'q» degan belgi. U 0 ham, bo'sh matn `''` ham emas. Telefon raqami NULL — «telefoni yo'q yoki bizga noma'lum»."),
            ("life", "So'rovnomada «Telefoningiz?» degan katakni bo'sh qoldirgan odam: uning raqami «0» emas, shunchaki bilmaymiz."),
            ("h", "NULL ni `=` bilan qidirib bo'lmaydi"),
            ("p", "Telefoni yo'q o'quvchilarni topaylik. Birinchi urinish:"),
            ("sql", {
                "code": "SELECT ism, telefon FROM oquvchilar WHERE telefon = NULL;",
                "lines": [(1, "Ko'rinishidan to'g'ri, lekin natija **bo'sh**: NULL bilan har qanday taqqoslash NULL beradi, rost emas.")],
                "rows": 0,
            }),
            ("p", "Qoida: `NULL = NULL` ham rost emas — «noma'lum» narsa boshqa «noma'lum» ga tengmi, bilmaymiz. NULL ni tekshirish uchun maxsus operator bor: `IS NULL` va `IS NOT NULL`."),
            ("sql", {
                "code": "SELECT ism, familiya, telefon\nFROM oquvchilar\nWHERE telefon IS NULL;",
                "lines": [(3, "`IS NULL` — NULL ni topishning yagona to'g'ri usuli: telefoni yo'q o'quvchilar.")],
            }),
            ("sql", {
                "code": "SELECT NULL = NULL AS teng, NULL IS NULL AS ism_null, 5 + NULL AS yigindi, 'Ali' || NULL AS ulash;",
                "lines": [(1, "To'rt holat bir qatorda: taqqoslash, IS NULL, arifmetika va matn ulash. NULL «yuqumli» — ifodani NULL qiladi.")],
                "rows": 1,
            }),
            ("p", "`t` — `true` (rost) ning qisqa ko'rinishi, `f` — `false`. PostgreSQL'da mantiqiy qiymatlar uchun alohida **`boolean`** turi bor va natijada shunday ko'rinadi."),
            ("tip", "SQL'da shart uch xil natija beradi: rost (1), yolg'on (0) va **noma'lum** (NULL). `WHERE` faqat rostlarni o'tkazadi — noma'lum ham tushib qoladi."),
            ("h", "COALESCE — NULL o'rniga boshqa qiymat"),
            ("p", "`coalesce(a, b, c, …)` — chapdan birinchi NULL **bo'lmagan** qiymatni qaytaradi. Hisobot chiroyli chiqishi uchun juda qulay:"),
            ("sql", {
                "code": "SELECT familiya,\n       coalesce(telefon, 'kiritilmagan') AS telefon\nFROM oqituvchilar;",
                "lines": [(2, "Telefon bor bo'lsa — o'zi, NULL bo'lsa — «kiritilmagan» matni. Jadvalning o'zi o'zgarmaydi.")],
                "rows": 9,
            }),
            ("p", "MySQL va SQLite'da `ifnull(a, b)` degan funksiya bor. PostgreSQL'da u **yo'q** — o'rniga standart `coalesce` ishlatiladi:"),
            ("sql", {
                "code": "SELECT familiya, ifnull(telefon, '-') FROM oqituvchilar;",
                "lines": [(1, "Boshqa bazadan ko'chirilgan kod: PostgreSQL `ifnull` ni tanimaydi va xato beradi.")],
                "error": "Bunday funksiya yo'q",
            }),
            ("h", "concat — NULL ni o'tkazib yuboradigan ulash"),
            ("p", "`||` NULL ga duch kelsa, butun natija NULL bo'ladi. `concat()` funksiyasi esa NULL larni shunchaki tashlab ketadi:"),
            ("sql", {
                "code": "SELECT familiya,\n       familiya || ' ' || telefon AS ulash,\n       concat(familiya, ' ', telefon) AS concat_bilan\nFROM oqituvchilar\nWHERE id IN (2, 3);",
                "lines": [
                    (2, "Nazarovaning telefoni NULL — `||` bilan butun qator NULL bo'lib qoladi."),
                    (3, "`concat` NULL ni bo'sh matn deb oladi: familiya baribir chiqadi."),
                ],
                "rows": 2,
            }),
            ("p", "`nullif(a, b)` — teskari ish qiladi: a va b teng bo'lsa NULL, aks holda a. Nolga bo'lishdan saqlaydi: `x / nullif(y, 0)` — y nol bo'lsa natija NULL bo'ladi, xato emas."),
            ("h", "NOT IN tuzog'i"),
            ("p", "4.2-darsdagi savol: sinfi yo'q o'quvchi `sinf_id NOT IN (1, 2, 3)` natijasiga tushadimi? Uning `sinf_id` si NULL, `NULL NOT IN (1, 2, 3)` esa **noma'lum** — demak, tushmaydi."),
            ("sql", {
                "code": "SELECT count(*) AS not_in FROM oquvchilar WHERE sinf_id NOT IN (1, 2, 3);\nSELECT count(*) AS null_bilan FROM oquvchilar WHERE sinf_id NOT IN (1, 2, 3) OR sinf_id IS NULL;",
                "lines": [
                    (1, "NULL li qator sanalmaydi — natija bittaga kam chiqadi."),
                    (2, "Sinfsizlarni ham kiritmoqchi bo'lsak, `OR sinf_id IS NULL` ni aniq yozamiz."),
                ],
            }),
            ("tip", "Ikki qiymatni NULL bo'lishi mumkin bo'lsa ham solishtirish kerak bo'lsa: `a IS DISTINCT FROM b` — «farqlimi?» (NULL va NULL — farqsiz, NULL va 5 — farqli). Teskarisi — `IS NOT DISTINCT FROM`. Bu doim rost yoki yolg'on qaytaradi, hech qachon NULL emas."),
            ("warn", "Yanada xavfli holat: ro'yxatning **ichida** NULL bo'lsa, `x NOT IN (1, NULL)` **hech qachon** rost bo'lmaydi va so'rov umuman hech narsa qaytarmaydi. Ichki so'rov bilan `NOT IN (SELECT …)` yozganda shunga ehtiyot bo'ling — 12-mavzuda `NOT EXISTS` bilan yechimini ko'ramiz."),
            ("sql", {
                "code": "SELECT count(*) AS soni FROM fanlar WHERE id NOT IN (1, NULL);",
                "lines": [(1, "Ro'yxatda NULL bor: har qator uchun shart «noma'lum» chiqadi, natija 0 — garchi 7 ta fanning id si 1 emas.")],
            }),
            ("summary", [
                "NULL — «noma'lum»; u 0 ham, `''` ham emas.",
                "Tekshirish faqat `IS NULL` / `IS NOT NULL` bilan.",
                "NULL bilan arifmetika, ulash va taqqoslash → NULL.",
                "`coalesce(x, zaxira)`; `nullif(y, 0)` — nolga bo'lishdan himoya.",
                "`NOT IN` va NULL — tuzoq.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `SELECT 10 + NULL;` (bitta so'z bilan)", ["NULL"]),
            {"vazifa": "Telefoni **bor** o'qituvchilarning familiyasi va telefonini chiqaring.", "sql": "SELECT familiya, telefon FROM oqituvchilar WHERE telefon IS NOT NULL"},
            {"vazifa": "Hali sinfga biriktirilmagan o'quvchining ismi va familiyasini toping.", "sql": "SELECT ism, familiya FROM oquvchilar WHERE sinf_id IS NULL"},
            {"vazifa": "Har sinf nomi va rahbar raqamini chiqaring; rahbari yo'q bo'lsa raqam o'rniga `0` chiqsin (`coalesce`).", "sql": "SELECT nomi, coalesce(rahbar_id, 0) FROM sinflar"},
        ],
        "quiz": [
            ("NULL nimani bildiradi?", ["Qiymat noma'lum yoki yo'q", "Nol", "Bo'sh matn", "Xato"], "Uchinchi holat."),
            ("Telefoni yo'qlarni to'g'ri topish?", ["WHERE telefon IS NULL", "WHERE telefon = NULL", "WHERE telefon = ''", "WHERE telefon = 0"], "= NULL hech qachon rost emas."),
            ("`5 + NULL` natijasi?", ["NULL", "5", "0", "Xato"], "NULL yuqumli."),
            ("`coalesce(NULL, NULL, 'a', 'b')`?", ["'a'", "'b'", "NULL", "Xato"], "Birinchi NULL emasi."),
            ("PostgreSQL'da `ifnull` bormi?", ["Yo'q — coalesce ishlating", "Ha", "Faqat yangi versiyada", "nvl deb ataladi"], "coalesce standart."),
            ("`concat('Ali', NULL, '!')`?", ["'Ali!'", "NULL", "'AliNULL!'", "Xato"], "concat NULL ni tashlab ketadi."),
            ("`x / nullif(y, 0)` da y = 0 bo'lsa?", ["NULL", "Xato", "0", "x"], "Nolga bo'linmaydi."),
            ("`3 NOT IN (1, NULL)` qiymati?", ["NULL (noma'lum)", "Rost", "Yolg'on", "Xato"], "NULL bilan taqqoslab bo'lmaydi."),
        ],
    },
]

HOMEWORK = [
    "1) Har jadvalda qaysi ustunlarda NULL bor? Har biri uchun `count(*)` va `IS NULL` bilan sanab chiqing.",
    "2) O'quvchilar ro'yxatini chiqaring: telefoni bo'lmasa — «yo'q», sinfi bo'lmasa — «biriktirilmagan» yozilsin.",
    "3) `WHERE telefon <> '+998901112233'` so'rovi telefoni NULL bo'lgan o'qituvchini qaytaradimi? Avval o'ylang, keyin tekshiring.",
]

EXTRA = [
    ("`NULL = NULL` natijasi?", ["NULL", "Rost", "Yolg'on", "Xato"], "Noma'lum."),
    ("`'' IS NULL` (bo'sh matn) PostgreSQL'da?", ["Yolg'on", "Rost", "Xato", "NULL"], "Bo'sh matn — qiymat. (Oracle bundan istisno.)"),
    ("`NULL IS DISTINCT FROM NULL`?", ["false", "true", "NULL", "Xato"], "Ikkalasi bir xil «yo'q»."),
    ("`coalesce(telefon, 'yo''q')` jadvaldagi qiymatni o'zgartiradimi?", ["Yo'q, faqat natijada", "Ha", "Faqat NULL larni", "Xato"], "SELECT o'zgartirmaydi."),
    ("WHERE qaysi qatorlarni o'tkazadi?", ["Faqat shart rost bo'lganlarni", "Rost va NULL ni", "Yolg'on bo'lmaganlarni", "Hammasini"], "Noma'lum ham tushadi."),
    ("`'Ali' || NULL`?", ["NULL", "'Ali'", "'AliNULL'", "Xato"], "concat() esa NULL ni o'tkazib yuboradi."),
]
