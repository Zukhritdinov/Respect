"""6-mavzu: Agregat funksiyalar.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (9.21 Aggregate Functions, 4.2.7 FILTER).
"""

STYLE = 2

TOPIC = {
    "id": 6,
    "group": "2-qism: Guruhlash va hisobot",
    "title": "Agregat funksiyalar: COUNT, SUM, AVG, MIN, MAX",
    "emoji": "🧮",
    "description": "Ko'p qatordan bitta natija: sanash, yig'indi, o'rtacha, eng kichik va eng katta; COUNT(*) va COUNT(ustun) farqi, DISTINCT, FILTER, NULL, numeric va yaxlitlash.",
}

LESSONS = [
    {
        "id": "6.1",
        "title": "Ko'p qatordan bitta javob",
        "body": [
            ("p", "Hozirgacha so'rovlar har qator uchun alohida natija berdi. **Agregat** (yig'uvchi) funksiyalar esa ko'p qatorni bitta qiymatga «siqadi»: nechta, jami qancha, o'rtacha qancha, eng katta qaysi."),
            ("table", [
                ["Funksiya", "Nima qaytaradi"],
                ["`count(*)`", "qatorlar soni"],
                ["`count(ustun)`", "shu ustunda NULL **bo'lmagan** qiymatlar soni"],
                ["`sum(ustun)`", "yig'indi"],
                ["`avg(ustun)`", "o'rtacha qiymat"],
                ["`min(ustun)` / `max(ustun)`", "eng kichik / eng katta"],
            ]),
            ("sql", {
                "code": "SELECT count(*)   AS soni,\n       sum(maosh) AS jami,\n       avg(maosh) AS ortacha,\n       min(maosh) AS eng_kam,\n       max(maosh) AS eng_kop\nFROM oqituvchilar;",
                "lines": [
                    (1, "9 ta o'qituvchi qatori bitta natija qatoriga aylanadi — bu agregat funksiyalarning asosiy xususiyati."),
                    (3, "`avg` — yig'indi bo'lingan soni. Butun ustun uchun ham `numeric` qaytaradi — shuning uchun uzun kasr."),
                ],
                "rows": 1,
            }),
            ("p", "Agregatlar `WHERE` dan **keyin** ishlaydi: avval qatorlar filtrlanadi, keyin qolganlari sanaladi."),
            ("sql", {
                "code": "SELECT count(*) AS beshlar_soni, round(avg(baho), 2) AS ortacha\nFROM baholar\nWHERE fan_id = 1;",
                "lines": [
                    (1, "`round(x, 2)` — 2 xonagacha yaxlitlash; o'rtacha baho uzun kasr bo'lib chiqmasin."),
                    (3, "Faqat matematika baholari qoladi, sanash va o'rtacha shular bo'yicha hisoblanadi."),
                ],
            }),
            ("p", "Diqqat: yuqoridagi birinchi ustun nomi xato tanlangan — u beshlarni emas, **barcha** matematika baholarini sanaydi. Nom aldashi mumkin, natijani doim tekshiring!"),
            ("h", "count(*) va count(ustun)"),
            ("sql", {
                "code": "SELECT count(*)            AS hammasi,\n       count(telefon)      AS telefoni_bor,\n       count(DISTINCT shahar) AS shaharlar\nFROM oquvchilar;",
                "lines": [
                    (1, "`count(*)` — barcha qatorlar, ichida nima borligidan qat'i nazar."),
                    (2, "`count(telefon)` NULL larni hisobga olmaydi: telefoni yo'q o'quvchilar sanalmaydi."),
                    (3, "`count(DISTINCT …)` — har xil qiymatlar soni: nechta turli shahar."),
                ],
                "rows": 1,
            }),
            ("tip", "`sum`, `avg`, `min`, `max` ham NULL larni **e'tiborsiz qoldiradi**. Masalan, `avg` NULL qiymatli qatorlarni na yig'indiga, na soniga qo'shadi."),
            ("h", "Bo'sh to'plam"),
            ("p", "Filtrdan hech narsa o'tmasa: `count` — 0, qolganlari — NULL qaytaradi."),
            ("sql", {
                "code": "SELECT count(*) AS soni, sum(baho) AS yigindi, max(baho) AS eng_katta\nFROM baholar\nWHERE fan_id = 8;",
                "lines": [(3, "Biologiya (`id = 8`) dan hali birorta baho qo'yilmagan — bo'sh to'plam ustida agregat.")],
                "rows": 1,
            }),
            ("h", "Butun sonli o'rtacha"),
            ("p", "PostgreSQL'da `avg(butun_ustun)` aniq o'nlik son (`numeric`) beradi. Lekin `sum(baho) / count(*)` yozsangiz — ikkalasi butun son (`bigint`), **butun bo'lish** bo'ladi va kasr qismi yo'qoladi:"),
            ("sql", {
                "code": "SELECT avg(baho) AS avg_funksiya,\n       sum(baho) / count(*) AS butun_bolish,\n       sum(baho) * 1.0 / count(*) AS togri\nFROM baholar;",
                "lines": [
                    (2, "Ikki butun sonni bo'lish — natija ham butun: kasr qismi tashlab yuboriladi."),
                    (3, "`* 1.0` sonni numeric ga aylantiradi, keyin bo'lish to'g'ri bajariladi (`::numeric` ham bo'ladi)."),
                ],
                "rows": 1,
            }),
            ("h", "FILTER — shartli agregat"),
            ("p", "Bitta so'rovda bir nechta shartli sanash kerak bo'lsa (masalan, nechta qiz va nechta o'g'il), PostgreSQL'da `FILTER (WHERE …)` qo'shiladi:"),
            ("sql", {
                "code": "SELECT count(*) AS hammasi,\n       count(*) FILTER (WHERE jins = 'A') AS qizlar,\n       count(*) FILTER (WHERE jins = 'E') AS ogil_bolalar\nFROM oquvchilar;",
                "lines": [
                    (2, "`FILTER` faqat shu agregatga tegishli: qolgan ustunlarga ta'sir qilmaydi — hammasi bitta o'tishda sanaladi."),
                ],
                "rows": 1,
            }),
            ("warn", "Agregat va oddiy ustunni aralashtirib bo'lmaydi: PostgreSQL qaysi o'qituvchining familiyasini ko'rsatishni bilmaydi va xato beradi."),
            ("sql", {
                "code": "SELECT familiya, max(maosh) FROM oqituvchilar;",
                "lines": [(1, "9 ta familiya bor, `max` esa bitta qiymat — ularni bitta qatorga sig'dirib bo'lmaydi.")],
                "error": "GROUP BY da bo'lishi",
                "live": False,
            }),
            ("p", "Eng ko'p maosh oladiganni topish uchun `ORDER BY maosh DESC LIMIT 1` yozing; guruhlashni esa keyingi mavzuda o'rganamiz."),
            ("summary", [
                "Agregat: ko'p qator → bitta qiymat.",
                "`count(*)` — qatorlar, `count(ustun)` — NULL bo'lmaganlar, `count(DISTINCT …)` — har xillar.",
                "NULL lar hisobga olinmaydi; bo'sh to'plamda `count` = 0, qolganlari NULL.",
                "`avg` — numeric; butun / butun — ehtiyot bo'ling; `round(x, 2)`.",
                "`count(*) FILTER (WHERE …)` — shartli sanash.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Bazada nechta o'quvchi bor? (bitta son)", "sql": "SELECT count(*) FROM oquvchilar"},
            {"vazifa": "Telefoni bor o'qituvchilar sonini toping.", "sql": "SELECT count(telefon) FROM oqituvchilar"},
            {"vazifa": "Barcha fanlarning haftalik soatlari yig'indisini toping.", "sql": "SELECT sum(soat) FROM fanlar"},
            {"vazifa": "Eng birinchi va eng oxirgi qo'yilgan baho sanasini (ikki ustun) toping.", "sql": "SELECT min(sana), max(sana) FROM baholar"},
            {"vazifa": "Ingliz tili (`fan_id = 3`) bo'yicha o'rtacha bahoni 2 xona aniqlikda toping.", "sql": "SELECT round(avg(baho), 2) FROM baholar WHERE fan_id = 3"},
        ],
        "quiz": [
            ("`count(*)` va `count(telefon)` farqi?", ["count(telefon) NULL larni sanamaydi", "Farqi yo'q", "count(*) NULL larni sanamaydi", "count(telefon) xato"], "Yulduzcha — qatorlar."),
            ("Bo'sh to'plamda `sum(x)`?", ["NULL", "0", "Xato", "1"], "count esa 0."),
            ("`avg` NULL qiymatlarni?", ["E'tiborsiz qoldiradi", "0 deb hisoblaydi", "Xato beradi", "NULL qaytaradi"], "Na yig'indi, na son."),
            ("Har xil shaharlar soni?", ["count(DISTINCT shahar)", "DISTINCT count(shahar)", "count(shahar)", "sum(DISTINCT shahar)"], "DISTINCT qavs ichida."),
            ("`7 / 2` va `7 * 1.0 / 2` natijalari?", ["3 va 3.5", "3.5 va 3.5", "3 va 3", "4 va 3.5"], "Butun bo'lish."),
            ("Agregat WHERE dan oldin yoki keyin hisoblanadi?", ["Keyin", "Oldin", "Bir vaqtda", "WHERE bilan ishlamaydi"], "Avval filtr."),
            ("Faqat qizlarni sanaydigan agregat?", ["count(*) FILTER (WHERE jins = 'A')", "count(jins = 'A')", "sum(jins)", "count(WHERE jins = 'A')"], "count(jins = 'A') hammasini sanaydi — false ham NULL emas."),
            ("`round(4.567, 1)`?", ["4.6", "4.5", "5", "4.56"], "Yaxlitlash."),
        ],
    },
]

HOMEWORK = [
    "1) Bitta so'rov bilan: baholar soni, beshlar, to'rtlar va ikkilar soni (`FILTER` bilan).",
    "2) O'qituvchilarning oylik maosh fondi va o'rtacha maoshini million so'mda, 1 xona aniqlikda chiqaring.",
    "3) Eng yaxshi va eng yomon matematika bahosi, hamda matematikadan nechta 2 baho qo'yilganini toping.",
]

EXTRA = [
    ("`min('Ali', 'Vali')` kabi matnlar uchun min ishlaydimi?", ["Ha, alifbo bo'yicha", "Yo'q", "Faqat sonlar", "Xato"], "min/max matn va sanada ham."),
    ("`count(1)` nimani sanaydi?", ["Barcha qatorlarni (count(*) kabi)", "Faqat 1 larni", "Birinchi ustunni", "Xato"], "1 hech qachon NULL emas."),
    ("Agregatli SELECT necha qator qaytaradi (GROUP BY siz)?", ["Bitta", "Jadvaldagi qatorlar soni", "Nol", "Ikki"], "Hammasi bitta guruh."),
    ("`sum(baho)` va `count(baho)` dan o'rtacha?", ["sum(baho) * 1.0 / count(baho)", "sum(baho) / count(baho) har doim to'g'ri", "avg(count)", "sum / 2"], "Kasr uchun 1.0."),
    ("`max(sana)` `date` ustunida nima qaytaradi?", ["Eng kech sana", "Eng erta sana", "Xato beradi", "Sanalar soni"], "min/max sanada ham ishlaydi."),
]
