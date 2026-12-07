"""3-mavzu: ORDER BY va LIMIT.

STYLE = 2. Manbalar: PostgreSQL 18 hujjati (7.5 ORDER BY, 7.6 LIMIT va OFFSET, SELECT: FETCH FIRST).
"""

STYLE = 2

TOPIC = {
    "id": 3,
    "group": "1-qism: So'rov asoslari",
    "title": "ORDER BY va LIMIT: saralash va sahifalash",
    "emoji": "↕️",
    "description": "Natijani bir yoki bir nechta ustun bo'yicha saralash, ASC va DESC, LIMIT va OFFSET bilan «eng yaxshi N ta» va sahifalash.",
}

LESSONS = [
    {
        "id": "3.1",
        "title": "Saralash va eng yaxshi N ta",
        "body": [
            ("p", "SQL natijadagi qatorlar tartibini **kafolatlamaydi**: `ORDER BY` yozilmasa, baza ularni o'zi qulay tartibda beradi. Tartib kerak bo'lsa — `ORDER BY` yozing."),
            ("sql", {
                "code": "SELECT familiya, maosh\nFROM oqituvchilar\nORDER BY maosh;",
                "lines": [(3, "Maosh bo'yicha o'sish tartibida (kichikdan kattaga). Bu odatiy tartib — `ASC` yozish shart emas.")],
                "rows": 9,
            }),
            ("sql", {
                "code": "SELECT familiya, maosh\nFROM oqituvchilar\nORDER BY maosh DESC;",
                "lines": [(3, "`DESC` (descending) — kamayish tartibi: eng katta maosh birinchi chiqadi.")],
                "rows": 9,
            }),
            ("h", "Bir nechta ustun bo'yicha"),
            ("p", "Birinchi ustunda qiymatlar teng bo'lsa, ikkinchi ustun hal qiladi. Har ustunga o'z yo'nalishini berish mumkin."),
            ("sql", {
                "code": "SELECT shahar, familiya, ism\nFROM oquvchilar\nWHERE sinf_id = 4\nORDER BY shahar, familiya DESC;",
                "lines": [
                    (3, "Faqat 7-A sinf (`id = 4`) o'quvchilari — natija qisqa bo'lsin."),
                    (4, "Avval shahar bo'yicha A→Z; bitta shahar ichida familiya bo'yicha Z→A (`DESC` faqat `familiya` ga tegishli)."),
                ],
                "rows": 7,
            }),
            ("tip", "`ORDER BY` da taxallus va ifoda ham ishlatsa bo'ladi: `ORDER BY maosh * 12 DESC` yoki `SELECT maosh * 12 AS yillik … ORDER BY yillik`."),
            ("h", "LIMIT va OFFSET"),
            ("p", "`LIMIT n` — ko'pi bilan n ta qator. `ORDER BY` bilan birga u «eng … N ta» savoliga javob beradi."),
            ("sql", {
                "code": "SELECT familiya, maosh\nFROM oqituvchilar\nORDER BY maosh DESC\nLIMIT 3;",
                "lines": [
                    (3, "Avval maosh bo'yicha kamayish tartibida saralanadi — eng katta maoshlar tepaga chiqadi."),
                    (4, "Keyin birinchi uchtasi olinadi: eng ko'p maosh oladigan 3 o'qituvchi."),
                ],
                "rows": 3,
            }),
            ("p", "`OFFSET k` — boshidan k ta qatorni tashlab o'tadi. Saytlardagi **sahifalash** shunday ishlaydi: har sahifada 5 ta bo'lsa, 2-sahifa — `LIMIT 5 OFFSET 5`."),
            ("sql", {
                "code": "SELECT id, ism, familiya\nFROM oquvchilar\nORDER BY id\nLIMIT 5 OFFSET 5;",
                "lines": [(4, "Birinchi 5 tasi (1–5) tashlab o'tiladi, keyingi 5 tasi (6–10) olinadi — bu «2-sahifa».")],
                "rows": 5,
            }),
            ("warn", "`ORDER BY` siz `LIMIT` — «qaysidir 3 ta qator». Har safar har xil chiqishi mumkin. Sahifalashda ham albatta `ORDER BY` yozing, aks holda bir qator ikki sahifada chiqishi yoki umuman chiqmasligi mumkin."),
            ("h", "NULL qayerga tushadi?"),
            ("p", "PostgreSQL NULL ni «eng katta qiymat» deb hisoblaydi: o'sish tartibida NULL **oxirida**, kamayish (`DESC`) tartibida esa **boshida** turadi."),
            ("sql", {
                "code": "SELECT nomi, rahbar_id\nFROM sinflar\nORDER BY rahbar_id DESC;",
                "lines": [(3, "Kamayish tartibi: rahbari yo'q (`NULL`) 5-B sinfi eng **tepaga** chiqib qoldi — ko'pincha bu kutilmagan natija.")],
                "rows": 6,
            }),
            ("p", "NULL qayerda turishini o'zingiz belgilang: `NULLS FIRST` yoki `NULLS LAST`."),
            ("sql", {
                "code": "SELECT nomi, rahbar_id\nFROM sinflar\nORDER BY rahbar_id DESC NULLS LAST;",
                "lines": [(3, "Kamayish tartibida ham NULL eng oxirga tushadi — hisobotlarda odatda shunday kerak.")],
                "rows": 6,
            }),
            ("tip", "`LIMIT` PostgreSQL'da (MySQL va SQLite'da ham) ishlaydi, lekin standart SQL'dagi yozuvi boshqacha: `FETCH FIRST 3 ROWS ONLY`. PostgreSQL ikkalasini ham tushunadi."),
            ("summary", [
                "Tartib kerak bo'lsa — faqat `ORDER BY`.",
                "`ASC` (odatiy) va `DESC`; bir nechta ustun — vergul bilan.",
                "`LIMIT n OFFSET k` — eng yaxshi N ta va sahifalash.",
                "PostgreSQL'da NULL — eng katta: ASC da oxirida, DESC da boshida; `NULLS FIRST/LAST` bilan boshqariladi.",
            ]),
        ],
        "exercises": [
            {"vazifa": "Fanlar nomini alifbo tartibida (A→Z) chiqaring.", "sql": "SELECT nomi FROM fanlar ORDER BY nomi", "ordered": True},
            {"vazifa": "Eng kech ishga kirgan 2 o'qituvchining familiyasi va ishga kirgan sanasini chiqaring (eng kechi birinchi).", "sql": "SELECT familiya, ishga_kirgan FROM oqituvchilar ORDER BY ishga_kirgan DESC LIMIT 2", "ordered": True},
            {"vazifa": "Eng yosh 3 o'quvchining ismi va tug'ilgan sanasini chiqaring (eng yoshi birinchi).", "sql": "SELECT ism, tugilgan_sana FROM oquvchilar ORDER BY tugilgan_sana DESC LIMIT 3", "ordered": True},
            {"vazifa": "Sahifada 10 ta o'quvchi. `id` tartibida **3-sahifadagi** o'quvchilarning `id` va ismini chiqaring.", "sql": "SELECT id, ism FROM oquvchilar ORDER BY id LIMIT 10 OFFSET 20", "ordered": True},
        ],
        "quiz": [
            ("`ORDER BY` siz natija tartibi?", ["Kafolatlanmagan", "id bo'yicha", "Alifbo bo'yicha", "Qo'shilgan vaqti bo'yicha"], "Tartib — faqat ORDER BY bilan."),
            ("Odatiy saralash yo'nalishi?", ["ASC (o'sish)", "DESC", "Tasodifiy", "Yo'q"], "ASC yozilmasa ham."),
            ("`ORDER BY shahar, familiya DESC` da DESC nimaga tegishli?", ["Faqat familiyaga", "Ikkalasiga", "Faqat shaharga", "Xato"], "Har ustun o'z yo'nalishi bilan."),
            ("4-sahifa, har sahifada 10 ta: OFFSET?", ["30", "40", "4", "10"], "(4 − 1) × 10."),
            ("`LIMIT 3` ni `ORDER BY` siz ishlatish?", ["Qaysidir 3 qator — har safar boshqacha bo'lishi mumkin", "Birinchi 3 qator kafolatli", "Xato", "Oxirgi 3 qator"], "Tartib yo'q."),
            ("PostgreSQL'da `ORDER BY x` (ASC) da NULL qayerda?", ["Oxirida", "Boshida", "Tushib qoladi", "O'rtada"], "NULL — eng katta."),
            ("`ORDER BY x DESC` da NULL qayerda?", ["Boshida", "Oxirida", "Tushib qoladi", "Xato"], "NULLS LAST bilan tuzatiladi."),
            ("Eng arzon 5 mahsulot uchun?", ["ORDER BY narx LIMIT 5", "ORDER BY narx DESC LIMIT 5", "LIMIT 5", "WHERE narx < 5"], "O'sish tartibi."),
        ],
    },
]

HOMEWORK = [
    "1) O'quvchilarni sinf bo'yicha, sinf ichida familiya, familiya bir xil bo'lsa ism bo'yicha saralang.",
    "2) Eng ko'p soat o'tiladigan fanni bitta so'rov bilan toping. Agar soatlar teng bo'lsa nima bo'ladi? Tartibni qanday barqaror qilasiz?",
    "3) Telefoni bor o'quvchilarni 7 tadan sahifalaydigan uchta so'rov yozing (1-, 2-, 3-sahifa).",
]

EXTRA = [
    ("`ORDER BY 2` nimani bildiradi?", ["SELECT dagi 2-ustun bo'yicha", "2 qator", "2 marta saralash", "Xato"], "Ustun raqami — qisqa, lekin o'qish qiyin."),
    ("`LIMIT 0` nima qaytaradi?", ["Hech qanday qator", "Hammasi", "Birinchi qator", "Xato"], "Ko'pi bilan 0."),
    ("Teng maoshli o'qituvchilar tartibi `ORDER BY maosh` da?", ["Kafolatlanmagan", "id bo'yicha", "Familiya bo'yicha", "Xato"], "Ikkinchi ustun qo'shing."),
    ("Kamayish tartibi kalit so'zi?", ["DESC", "DOWN", "REVERSE", "MINUS"], "descending."),
    ("`LIMIT 3` ning standart SQL'dagi yozuvi?", ["FETCH FIRST 3 ROWS ONLY", "TOP 3", "ROWNUM <= 3", "FIRST 3"], "TOP — SQL Server, ROWNUM — Oracle."),
]
