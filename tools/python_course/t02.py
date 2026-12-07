"""2-mavzu: O'zgaruvchilar va ma'lumot turlari.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 4–6-boblari bilan solishtirilgan.
Asosiy tuzatish: o'zgaruvchi — "quti" emas, obyektga bog'langan NOM; tur nomda emas, obyektda saqlanadi (6-bob);
o'zlashtirishning uch bosqichi; eski obyektni Python o'zi tozalashi (garbage collection).
"""

STYLE = 2

TOPIC = {
    "id": 2,
    "group": "1-daraja: Asoslar",
    "title": "O'zgaruvchilar va ma'lumot turlari",
    "emoji": "🏷️",
    "description": "O'zgaruvchi nima (nom va obyekt), nomlash qoidalari, int, float, str, bool, None va type().",
}

LESSONS = [
    # ------------------------------------------------------------------ 2.1
    {
        "id": "2.1",
        "title": "O'zgaruvchi nima?",
        "body": [
            ("p", "1-mavzuda `ism = input(...)` deb yozib, kiritilgan matnni `ism` degan nomga saqladik. Endi bu \"nom\" aslida nima ekanini tushunib olamiz — "
                  "bu butun kurs davomida asqotadigan bilim."),
            ("life", "Garderobda paltongizni topshirsangiz, sizga raqamli **bilet** berishadi. Palto ilgichda osilib turadi, bilet esa sizning qo'lingizda — u paltoni **ko'rsatib turadi**. "
                     "Paltoni olish uchun biletni ko'rsatasiz. Python'da ham shunday: qiymat (palto) xotirada alohida turadi, o'zgaruvchi esa unga yopishtirilgan **nom** (bilet)."),
            ("h", "Nom berish: = belgisi"),
            ("code", {
                "code": 'ism = "Dilnoza"\nyosh = 14\nprint(ism)\nprint(yosh)',
                "out": "Dilnoza\n14",
                "lines": [(1, "Python `\"Dilnoza\"` matnini xotirada yaratadi va unga `ism` degan nomni bog'laydi."),
                          (3, "Nom yozilganda Python unga bog'langan qiymatni oladi. Diqqat: `print(\"ism\")` emas — qo'shtirnoqsiz, aks holda `ism` so'zining o'zi chiqardi.")],
            }),
            ("p", "`yosh = 14` qatorini bajarganda Python aslida **uch ish** qiladi:"),
            ("steps", [
                "Xotirada `14` qiymatini ifodalovchi **obyekt** yaratadi.",
                "Agar hali bo'lmasa, `yosh` degan **nom** yaratadi.",
                "Nomni obyektga **bog'laydi** (havola qiladi).",
            ]),
            ("html", '<div class="flow"><div class="st">nom<br><b>yosh</b></div><div class="ar">→</div><div class="st hot">obyekt<br><b>14</b> (int)</div></div>'),
            ("warn", "`=` matematikadagi \"teng\" emas. Python'da u \"o'ng tarafdagi qiymatni chapdagi nomga bog'la\" degani. Ikki narsa tengligini tekshirish uchun `==` ishlatiladi (3-mavzuda)."),
            ("h", "Nomni boshqa qiymatga bog'lash"),
            ("p", "\"O'zgaruvchi\" deyilishiga sabab — nomni istalgan payt boshqa qiymatga bog'lash mumkin:"),
            ("code", {
                "code": 'ball = 10\nprint(ball)\nball = 25\nprint(ball)\nball = ball + 5\nprint(ball)',
                "out": "10\n25\n30",
                "lines": [(3, "`ball` endi 25 ni ko'rsatadi. 10 ni hech kim ko'rsatmay qoldi — Python uni xotiradan o'zi tozalab tashlaydi (buni \"axlat yig'ish\" — garbage collection deyiladi)."),
                          (5, "Avval **o'ng** taraf hisoblanadi: `ball` hozir 25, demak 25 + 5 = 30. Keyin natija yana `ball` nomiga bog'lanadi.")],
            }),
            ("tip", "`ball = ball + 5` dasturlashda juda ko'p uchraydi. Uning qisqa yozuvi `ball += 5` — 3-mavzuda o'rganamiz."),
            ("h", "Ikki nom — bitta qiymat"),
            ("p", "Muhim nozik joy: nom har doim **qiymatga** bog'lanadi, boshqa nomga emas. Buni misolda ko'ramiz:"),
            ("code", {
                "code": 'a = 3\nb = a\na = 10\nprint(a, b)',
                "out": "10 3",
                "lines": [(2, "`b = a` — `b` nomi ham `a` ko'rsatib turgan 3 ga bog'lanadi. Endi 3 ni ikki nom ko'rsatib turibdi."),
                          (3, "`a` boshqa qiymatga — 10 ga bog'landi. `b` esa hamon 3 ni ko'rsatadi, chunki u `a` ga emas, 3 ga bog'langan edi.")],
            }),
            ("h", "Bir qatorda bir nechta nom"),
            ("code", {
                "code": 'x, y, z = 1, 2, 3\nprint(x, y, z)\nmin_ball = max_ball = 0\nprint(min_ball, max_ball)',
                "out": "1 2 3\n0 0",
                "lines": [(1, "Chapdagi nomlar o'ngdagi qiymatlarga tartib bilan bog'lanadi: `x` — 1, `y` — 2, `z` — 3."),
                          (3, "Ikki nom bitta qiymatga bog'lanadi — boshlang'ich qiymat berishda qulay.")],
            }),
            ("code", {
                "title": "Ikki qiymatni almashtirish",
                "code": 'a = "olma"\nb = "nok"\na, b = b, a\nprint(a, b)',
                "out": "nok olma",
                "lines": [(3, "Avval o'ng taraf to'liq olinadi — (`\"nok\"`, `\"olma\"`), keyin chapdagi nomlarga tartib bilan bog'lanadi. "
                              "Boshqa ko'p tillarda buning uchun uchinchi, vaqtinchalik o'zgaruvchi kerak bo'ladi.")],
            }),
            ("h", "Yaratilmagan nomni ishlatish"),
            ("p", "Nom birinchi marta qiymat berilganda yaratiladi. Undan oldin uni ishlatib bo'lmaydi:"),
            ("code", {
                "code": 'print(narx)',
                "error": "NameError: name 'narx' is not defined",
                "lines": [(1, "`narx` hech qachon qiymat olmagan, Python bunday nomni bilmaydi va `NameError` (\"nom xatosi\") beradi.")],
            }),
            ("idea", "`NameError` ko'rsangiz, avval nom to'g'ri yozilganini tekshiring: `Narx` va `narx` — ikki xil nom. Ko'pincha sabab oddiy imlo xatosi bo'ladi."),
            ("summary", [
                "O'zgaruvchi — qiymatga (obyektga) bog'langan nom: `nom = qiymat`.",
                "`=` — bog'lash, `==` — tenglikni tekshirish.",
                "Nom boshqa qiymatga bog'lansa, eski qiymat (hech kim ko'rsatmasa) avtomatik tozalanadi.",
                "`b = a` dan keyin `a` ni o'zgartirish `b` ga ta'sir qilmaydi — `b` qiymatga bog'langan.",
                "`a, b = b, a` — ikki qiymatni almashtiradi; yaratilmagan nom — `NameError`.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `x = 5` keyin `x = x * 2` keyin `print(x)`", ["10"], "x = 5\nx = x * 2\nprint(x)"),
            ("Natija nima? `a = 7` keyin `b = a` keyin `a = 1` keyin `print(b)`", ["7"], "a = 7\nb = a\na = 1\nprint(b)"),
            ("Yaratilmagan o'zgaruvchini ishlatganda qaysi xato chiqadi?", ["NameError"], "print(yoq_nom)"),
        ],
        "quiz": [
            ("Python'da `=` belgisi nimani bildiradi?", ["O'ngdagi qiymatni chapdagi nomga bog'lash", "Ikki qiymat tengligini tekshirish", "Qo'shish", "Izoh"],
             "Tenglikni tekshirish uchun `==` ishlatiladi."),
            ("`son = 4`, keyin `son = 9`. `print(son)` nima chiqaradi?", ["9", "4", "4 9", "13"], "Nom endi 9 ga bog'langan."),
            ("`k = 3` va `k = k + 1` dan keyin `k` nechaga teng?", ["4", "3", "1", "Xato"], "Avval o'ng taraf hisoblanadi: 3 + 1 = 4."),
            ("`a = 3; b = a; a = 10` dan keyin `b`?", ["3", "10", "13", "Xato"], "`b` 3 ga bog'langan edi; `a` ning yangi qiymati unga ta'sir qilmaydi."),
            ("`print(shahar)` — `shahar` hech qachon yaratilmagan. Natija?", ["NameError", "shahar", "None", "Bo'sh qator"], "Python tanimagan nom uchun `NameError` beradi."),
            ("`x = 99` dan keyin `x = \"salom\"` qilinsa, 99 qiymati nima bo'ladi?", ["Hech kim ko'rsatmasa, Python uni avtomatik tozalaydi", "x da ikkalasi saqlanadi",
                                                                                 "Xato beradi", "Faylga yoziladi"],
             "Bu axlat yig'ish (garbage collection)."),
        ],
    },
    # ------------------------------------------------------------------ 2.2
    {
        "id": "2.2",
        "title": "O'zgaruvchilarni nomlash qoidalari",
        "body": [
            ("p", "Nom tanlashda ikki xil qoida bor: **majburiy** (buzilsa, Python dasturni ishga tushirmaydi) va **tavsiya** (buzilsa ishlaydi, lekin kodni o'qish qiyinlashadi)."),
            ("h", "Majburiy qoidalar"),
            ("list", [
                "Nom **harf** yoki **pastki chiziq** `_` bilan boshlanadi.",
                "Keyin harf, raqam yoki `_` kelishi mumkin.",
                "Nom ichida **bo'sh joy** va `-`, `!`, `@`, `'` kabi belgilar bo'lmaydi.",
                "Python'ning **kalit so'zlari** nom bo'la olmaydi.",
            ]),
            ("table", [
                ["Nom", "To'g'rimi?", "Sababi"],
                ["`ism`", "✅", "Oddiy harflar"],
                ["`talaba_1`", "✅", "Harf, `_` va raqam"],
                ["`_yashirin`", "✅", "`_` bilan boshlanishi mumkin"],
                ["`1talaba`", "❌", "Raqam bilan boshlangan"],
                ["`talaba ismi`", "❌", "Bo'sh joy bor"],
                ["`talaba-ismi`", "❌", "`-` ayirish belgisi deb tushuniladi"],
                ["`o'quvchi`", "❌", "Apostrof matn boshlanishi deb tushuniladi"],
                ["`class`", "❌", "Kalit so'z"],
            ]),
            ("code", {
                "code": '1talaba = "Ali"',
                "syntax": "SyntaxError: invalid decimal literal",
                "out": "    1talaba = \"Ali\"\n    ^\nSyntaxError: invalid decimal literal",
                "lines": [(1, "Python `1` ni ko'rib, bu son deb o'qishni boshlaydi, keyin harfga duch keladi va \"noto'g'ri son yozuvi\" xatosini beradi.")],
            }),
            ("h", "Katta-kichik harf farqlanadi"),
            ("code", {
                "code": 'yosh = 15\nYosh = 40\nprint(yosh, Yosh)',
                "out": "15 40",
                "lines": [(2, "`Yosh` — `yosh` dan butunlay boshqa nom. Ular ikki xil qiymatni ko'rsatadi. Bunday o'xshash nomlar chalkashlik tug'diradi — ulardan qoching.")],
            }),
            ("h", "Kalit so'zlar"),
            ("p", "Kalit so'zlar — Python o'zi uchun band qilgan so'zlar: `if`, `for`, `def`, `class`, `True`, `None` va boshqalar. Ularning to'liq ro'yxatini Python'ning o'zidan so'rash mumkin:"),
            ("code", {
                "code": 'import keyword\nprint(len(keyword.kwlist))\nprint(keyword.iskeyword("for"))\nprint(keyword.iskeyword("ism"))',
                "out": "35\nTrue\nFalse",
                "lines": [(1, "`keyword` — Python bilan birga keladigan modul. `import` uni dasturga ulaydi (modullar 18-mavzuda)."),
                          (2, "Hozirgi Python'da 35 ta kalit so'z bor."),
                          (3, "`for` — kalit so'z, uni o'zgaruvchi nomi qilib bo'lmaydi.")],
            }),
            ("tip", "Yana to'rtta \"yumshoq\" kalit so'z bor: `match`, `case`, `type`, `_`. Ular faqat ma'lum joylarda maxsus ma'noga ega, boshqa joyda nom bo'la oladi — lekin chalkashmaslik uchun ularni ham nom qilmagan ma'qul."),
            ("warn", "`print`, `input`, `list`, `str`, `sum` kabi tayyor (built-in) funksiya nomlari kalit so'z emas, shuning uchun ularni o'zgaruvchi qilsangiz Python xato bermaydi. "
                     "Lekin asl funksiya shu nom ostida \"yo'qoladi\":"),
            ("code", {
                "title": "Tayyor funksiya nomini band qilish",
                "code": 'input = "Ali"\nism = input("Ismingiz: ")',
                "error": "TypeError: 'str' object is not callable",
                "lines": [(1, "Endi `input` nomi funksiyani emas, `\"Ali\"` matnini ko'rsatadi."),
                          (2, "Matnni funksiya kabi \"chaqirib\" bo'lmaydi — `TypeError`. Dasturni qayta ishga tushirmaguncha `input` ishlamaydi.")],
            }),
            ("h", "Tavsiyalar: tushunarli nom"),
            ("p", "Python jamoasida kelishilgan uslub qoidalari bor — **PEP 8**. Unga ko'ra o'zgaruvchi nomlari kichik harflarda yoziladi va so'zlar pastki chiziq bilan ajratiladi — buni `snake_case` deyiladi."),
            ("table", [
                ["Yomon", "Yaxshi", "Nega"],
                ["`a`", "`narx`", "Nima saqlanayotgani darrov ko'rinadi"],
                ["`tY`", "`tugilgan_yil`", "Qisqartmani boshqalar tushunmaydi"],
                ["`TalabaSoni`", "`talaba_soni`", "O'zgaruvchilar uchun snake_case"],
                ["`umumiynarxbilansoliq`", "`umumiy_narx`", "Juda uzun va o'qilmaydi"],
            ]),
            ("idea", "Nomni o'zbekcha yoki inglizcha yozish mumkin — muhimi bitta loyihada bir xil uslubda bo'lsin. Faqat lotin harflari va apostrofsiz: `oquvchi` yoki `talaba`."),
            ("summary", [
                "Nom harf yoki `_` bilan boshlanadi; bo'sh joy, `-` va apostrof bo'lmaydi.",
                "`yosh` va `Yosh` — har xil nomlar.",
                "35 ta kalit so'z nom bo'la olmaydi (`keyword.kwlist`).",
                "Built-in nomlarni (`print`, `input`, `list`) o'zgaruvchi qilmang.",
                "Uslub (PEP 8): `snake_case`, ma'noli nomlar.",
            ]),
        ],
        "exercises": [
            ("`talaba ismi` nomini snake_case uslubida to'g'ri yozing:", ["talaba_ismi"]),
            ("Python'da nechta kalit so'z bor? (`keyword.kwlist` bo'yicha, raqam bilan)", ["35"], "import keyword\nprint(len(keyword.kwlist))"),
            ("Natija nima? `import keyword` keyin `print(keyword.iskeyword(\"if\"))`", ["True"], 'import keyword\nprint(keyword.iskeyword("if"))'),
        ],
        "quiz": [
            ("Qaysi nom to'g'ri?", ["`yil_2026`", "`2026_yil`", "`yil 2026`", "`yil-2026`"], "Raqam bilan boshlanmaydi, bo'sh joy va `-` bo'lmaydi."),
            ("`Ism` va `ism` haqida qaysi gap to'g'ri?", ["Ikki xil o'zgaruvchi", "Bitta o'zgaruvchi", "Ikkalasi ham xato", "Faqat `Ism` to'g'ri"],
             "Python katta-kichik harfni farqlaydi."),
            ("Qaysi biri o'zgaruvchi nomi bo'la OLMAYDI?", ["`for`", "`format`", "`forma`", "`_for`"], "`for` — kalit so'z; qolganlari oddiy nomlar."),
            ("`print = 10` dan keyin `print(\"Salom\")` nima beradi?", ["TypeError", "Salom", "10", "SyntaxError"], "`print` endi son; sonni funksiya kabi chaqirib bo'lmaydi."),
            ("PEP 8 bo'yicha o'zgaruvchi nomi qanday yoziladi?", ["`kitob_narxi`", "`KitobNarxi`", "`KITOBNARXI`", "`kitobNarxi`"], "O'zgaruvchilar uchun snake_case."),
            ("`o'quvchi = \"Ali\"` nima uchun xato?", ["Apostrof matn boshlanishi deb tushuniladi", "Nom juda uzun", "Kalit so'z", "Xato emas"],
             "Nomda faqat harf, raqam va `_`."),
        ],
    },
    # ------------------------------------------------------------------ 2.3
    {
        "id": "2.3",
        "title": "Sonlar: int va float",
        "body": [
            ("p", "Python'da har bir qiymatning **turi** bor. Tur qiymat bilan nima qilish mumkinligini belgilaydi: sonlarni qo'shish mumkin, matnni katta harflarga o'tkazish mumkin. "
                  "Qiymat turini `type()` funksiyasi ko'rsatadi. Eng ko'p ishlatiladigan ikki son turidan boshlaymiz."),
            ("h", "int — butun sonlar"),
            ("code", {
                "code": 'a = 42\nb = -7\nc = 2 ** 100\nprint(type(a))\nprint(c)',
                "out": "<class 'int'>\n1267650600228229401496703205376",
                "lines": [(3, "`**` — darajaga ko'tarish: 2 ning 100-darajasi. Juda katta son."),
                          (4, "Tur nomi — `int` (inglizcha *integer*, butun son)."),
                          (5, "Ko'p tillarda butun sonlarning chegarasi bor. Python'da yo'q: butun son xotira yetguncha katta bo'la oladi.")],
            }),
            ("tip", "Katta sonlarni o'qish oson bo'lishi uchun ularga `_` qo'yish mumkin: `aholi = 37_000_000`. Python pastki chiziqlarni e'tiborsiz qoldiradi."),
            ("h", "float — kasr sonlar"),
            ("p", "Kasr qismi bor sonlar `float` turida bo'ladi (inglizcha *floating point* — \"suzuvchi nuqta\"). Kasr qism **nuqta** bilan yoziladi, vergul bilan emas:"),
            ("code", {
                "code": 'narx = 12.5\nharorat = -3.8\nprint(type(narx))\nprint(7 / 2)\nprint(10 / 5)',
                "out": "<class 'float'>\n3.5\n2.0",
                "lines": [(4, "`/` bo'lish har doim `float` beradi."),
                          (5, "Hatto natija butun bo'lsa ham `2.0` chiqadi — bu `/` ning qoidasi: u doim kasr son qaytaradi.")],
            }),
            ("warn", "`narx = 12,5` deb yozmang! Vergul bilan Python bitta son emas, ikkita qiymatdan iborat juftlik — `(12, 5)` yaratadi (bunday juftliklar 9-mavzuda)."),
            ("h", "float'ning \"sirli\" xatosi"),
            ("code", {
                "code": 'print(0.1 + 0.2)\nprint(0.1 + 0.2 == 0.3)\nprint(round(0.1 + 0.2, 2))',
                "out": "0.30000000000000004\nFalse\n0.3",
                "lines": [(1, "Kutilgan 0.3 emas! Kompyuter kasr sonlarni ikkilik tizimda, cheklangan miqdordagi bitlarda saqlaydi. 0.1 ni ikkilik tizimda aniq yozib bo'lmaydi "
                              "(xuddi 1/3 ni o'nli kasrda 0.333... deb aniq yozib bo'lmagani kabi)."),
                          (2, "Shuning uchun aniq taqqoslash `False` beradi."),
                          (3, "`round(son, 2)` — 2 xonagacha yaxlitlaydi. Natijani ko'rsatishda shu yordam beradi.")],
            }),
            ("tip", "Bu Python'ning xatosi emas — deyarli barcha dasturlash tillarida shunday. Bu bilan qanday ishlashni (pul hisobi, aniq taqqoslash) 4.3-darsda ko'ramiz."),
            ("h", "int va float aralashsa"),
            ("code", {
                "code": 'print(3 + 2.0)\nprint(int(7.9))\nprint(float(4))',
                "out": "5.0\n7\n4.0",
                "lines": [(1, "`int` va `float` qo'shilsa, natija \"murakkabroq\" tur — `float` bo'ladi. Python ma'lumot yo'qotmaslik uchun shunday qiladi."),
                          (2, "`int()` kasr qismni shunchaki **tashlab yuboradi** — yaxlitlamaydi: 7.9 → 7."),
                          (3, "`float()` butun sonni kasr ko'rinishiga o'tkazadi: 4 → 4.0.")],
            }),
            ("h", "round() bilan yaxlitlash"),
            ("code", {
                "code": 'print(round(3.14159, 2))\nprint(round(7.6))\nprint(round(2.5), round(3.5))',
                "out": "3.14\n8\n2 4",
                "lines": [(1, "Ikkinchi argument — nechta kasr xona qoldirish."),
                          (2, "Xona ko'rsatilmasa — eng yaqin butun songa."),
                          (3, "Diqqat: 2.5 → 2, 3.5 → 4. O'rtadagi qiymat (aynan .5) **juft** tomonga yaxlitlanadi. "
                              "Bu \"bankir yaxlitlashi\" deyiladi: ko'p yaxlitlashlarda xatolar bir tomonga to'planib qolmasligi uchun.")],
            }),
            ("h", "complex — kompleks sonlar"),
            ("p", "Python'da matematika va muhandislikda ishlatiladigan `3 + 4j` ko'rinishidagi kompleks sonlar ham bor (turi — `complex`). Oddiy dasturlarda kam uchraydi, "
                  "shuning uchun hozircha bunday tur borligini bilish yetarli."),
            ("summary", [
                "`int` — butun son, chegarasi yo'q; katta sonlarda `_` ishlatsa bo'ladi.",
                "`float` — kasr son, nuqta bilan yoziladi; `/` doim `float` qaytaradi.",
                "`0.1 + 0.2` aniq 0.3 emas — kasr sonlar ikkilik tizimda taxminiy saqlanadi.",
                "`int` + `float` → `float`; `int(7.9)` → 7 (kesadi), `round(7.9)` → 8.",
                "`round` o'rtadagi qiymatni juft tomonga yaxlitlaydi: `round(2.5)` → 2.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(9 / 3)`", ["3.0"], "print(9 / 3)"),
            ("Natija nima? `print(int(5.99))`", ["5"], "print(int(5.99))"),
            ("Natija nima? `print(round(4.567, 1))`", ["4.6"], "print(round(4.567, 1))"),
            ("`print(type(3.0))` qaysi turni ko'rsatadi? Faqat tur nomini yozing.", ["float"], "print(type(3.0).__name__)"),
        ],
        "quiz": [
            ("`type(10)` natijasi?", ["`<class 'int'>`", "`<class 'float'>`", "`<class 'str'>`", "`10`"], "10 — butun son."),
            ("`8 / 2` natijasi?", ["4.0", "4", "8/2", "Xato"], "`/` bo'lish har doim `float` qaytaradi."),
            ("`int(9.8)` natijasi?", ["9", "10", "9.8", "Xato"], "`int()` kasr qismni kesadi, yaxlitlamaydi."),
            ("`0.1 + 0.2 == 0.3` nima uchun `False`?", ["Kasr sonlar ikkilik tizimda taxminiy saqlanadi", "Python'da xato bor", "`==` sonlar uchun ishlamaydi", "0.3 — matn"],
             "0.1 ni ikkilik tizimda aniq yozib bo'lmaydi."),
            ("`narx = 12,5` nima yaratadi?", ["Ikki qiymatli juftlik `(12, 5)`", "12.5 sonini", "Xato beradi", "125 sonini"],
             "Vergul qiymatlarni ajratadi; kasr qism nuqta bilan yoziladi."),
            ("`round(2.5)` natijasi?", ["2", "3", "2.5", "Xato"], "O'rtadagi qiymat juft songa yaxlitlanadi."),
            ("`5 + 1.0` natijasining turi?", ["float", "int", "str", "complex"], "`int` va `float` aralashsa, natija `float`."),
            ("Python'da eng katta butun son qancha?", ["Cheklanmagan (xotira yetguncha)", "2147483647", "1 000 000", "255"], "Python `int` lari o'zi kattalashib boradi."),
        ],
    },
    # ------------------------------------------------------------------ 2.4
    {
        "id": "2.4",
        "title": "Matn (str), mantiqiy tur (bool) va None",
        "body": [
            ("h", "str — matn"),
            ("p", "Matn (inglizcha *string*, qisqacha `str`) qo'shtirnoq ichida yoziladi. Bitta `'...'` yoki qo'sh `\"...\"` qo'shtirnoqning farqi yo'q — qaysi biri qulay bo'lsa, shuni ishlating. "
                  "Bir necha qatorli matn uchun uch qo'shtirnoq `\"\"\"...\"\"\"` bor:"),
            ("code", {
                "code": 'a = "Salom"\nb = \'Salom\'\nc = """Birinchi qator\nIkkinchi qator"""\nprint(a == b)\nprint(c)',
                "out": "True\nBirinchi qator\nIkkinchi qator",
                "lines": [(2, "Bitta qo'shtirnoq — xuddi shu matn."),
                          (3, "Uch qo'shtirnoq bilan boshlangan matn keyingi qatorga ham davom etadi va uch qo'shtirnoq bilan yopiladi."),
                          (5, "`a` va `b` bir xil matn, shuning uchun `True`.")],
            }),
            ("p", "O'zbek tilida apostrof ko'p uchraydi. Matn ichida apostrof bo'lsa, tashqarida qo'sh qo'shtirnoq ishlating:"),
            ("code", {
                "code": 'gap = "O\'zbekiston go\'zal"\nprint(gap)\nprint(len(gap))',
                "out": "O'zbekiston go'zal\n18",
                "lines": [(1, "Qo'sh qo'shtirnoq ichida apostrof oddiy belgi bo'lib qoladi. Agar tashqarida bitta qo'shtirnoq bo'lganda, Python matn apostrofda tugadi deb o'ylardi."),
                          (3, "`len()` — matndagi belgilar soni. Bo'sh joy va apostroflar ham belgi hisoblanadi.")],
            }),
            ("h", "Matnlarni birlashtirish va takrorlash"),
            ("code", {
                "code": 'ism = "Ali"\nprint("Salom, " + ism + "!")\nprint("-" * 10)\nprint(f"{ism} 15 yoshda")',
                "out": "Salom, Ali!\n----------\nAli 15 yoshda",
                "lines": [(2, "`+` matnlarni yopishtiradi. Bo'sh joyni o'zingiz qo'yishingiz kerak — shuning uchun `\"Salom, \"` oxirida bo'sh joy bor."),
                          (3, "`*` matnni takrorlaydi: 10 ta chiziqcha."),
                          (4, "**f-string**: qo'shtirnoq oldidagi `f` harfi \"bu matnga qiymatlar qo'yiladi\" degani. `{}` ichidagi nom o'rniga uning qiymati qo'yiladi. Bu eng qulay usul.")],
            }),
            ("warn", "Matn va sonni `+` bilan qo'shib bo'lmaydi: `\"Yosh: \" + 15` → `TypeError`. Python \"yopishtiraymi yoki qo'shaymi?\" degan savolni o'zi hal qilmaydi. f-string ishlating yoki sonni `str(15)` bilan matnga aylantiring."),
            ("code", {
                "code": 'yosh = 15\nprint("Yosh: " + yosh)',
                "error": 'TypeError: can only concatenate str (not "int") to str',
                "lines": [(2, "Xabar aynan muammoni aytadi: \"matnga faqat matn qo'shish mumkin, son (`int`) emas\".")],
            }),
            ("h", "bool — rost yoki yolg'on"),
            ("p", "`bool` turida faqat ikkita qiymat bor: `True` (rost) va `False` (yolg'on). Ular odatda savolga javob sifatida paydo bo'ladi — masalan, ikki sonni solishtirganda:"),
            ("code", {
                "code": 'katta = 10 > 3\nprint(katta)\nprint(type(katta))\nprint(5 == 6)',
                "out": "True\n<class 'bool'>\nFalse",
                "lines": [(1, "\"10 3 dan kattami?\" degan savolning javobi — `True` — `katta` nomiga bog'lanadi."),
                          (4, "\"5 6 ga tengmi?\" — yo'q, `False`.")],
            }),
            ("warn", "`True` va `False` bosh harf bilan yoziladi. `true` deb yozsangiz, Python uni noma'lum nom deb tushunib `NameError` beradi."),
            ("h", "None — \"qiymat yo'q\""),
            ("p", "`None` — \"hozircha hech qanday qiymat yo'q\" degan ma'noni bildiruvchi maxsus qiymat. Masalan, foydalanuvchi telefon raqamini hali kiritmagan bo'lsa:"),
            ("code", {
                "code": 'telefon = None\nprint(telefon)\nprint(type(telefon))\nprint(telefon is None)',
                "out": "None\n<class 'NoneType'>\nTrue",
                "lines": [(3, "`None` ning o'z turi bor — `NoneType`. Bu turda faqat bitta qiymat bor: `None`."),
                          (4, "`None` ni tekshirishning to'g'ri usuli — `is None`. Nega aynan `is` ekanini 3.4-darsda tushuntiramiz.")],
            }),
            ("tip", "`None`, `0` va `\"\"` (bo'sh matn) — uch xil narsa: `0` — son, `\"\"` — uzunligi nolga teng matn, `None` esa umuman qiymat yo'qligini bildiradi."),
            ("summary", [
                "`str` — matn: `'...'`, `\"...\"` yoki ko'p qatorli `\"\"\"...\"\"\"`.",
                "Apostrofli matnni qo'sh qo'shtirnoqqa oling: `\"go'zal\"`.",
                "`len()` — belgilar soni; `+` — yopishtirish; `*` — takrorlash.",
                "f-string: `f\"{ism} salom\"`; matn + son → `TypeError`.",
                "`bool` — faqat `True` yoki `False` (bosh harf bilan); `None` — qiymat yo'q.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(len(\"Python\"))`", ["6"], 'print(len("Python"))'),
            ("Natija nima? `print(\"ab\" * 3)`", ["ababab"], 'print("ab" * 3)'),
            ("Natija nima? `ism = \"Vali\"` keyin `print(f\"Salom {ism}\")`", ["Salom Vali"], 'ism = "Vali"\nprint(f"Salom {ism}")'),
            ("Natija nima? `print(7 > 9)`", ["False"], "print(7 > 9)"),
        ],
        "quiz": [
            ("`\"Salom\"` va `'Salom'` farqi?", ["Farqi yo'q, ikkalasi ham bir xil matn", "Birinchisi matn, ikkinchisi belgi", "Ikkinchisi xato", "Birinchisi tezroq"],
             "Bitta va qo'sh qo'shtirnoq bir xil ishlaydi."),
            ("`len(\"Toshkent\")` natijasi?", ["8", "7", "9", "Toshkent"], "T-o-s-h-k-e-n-t — 8 ta belgi."),
            ("`\"Yosh: \" + 20` nima beradi?", ["TypeError", "Yosh: 20", "Yosh: + 20", "20"], "Matnga son qo'shib bo'lmaydi; `f\"Yosh: {20}\"` yoki `str(20)` kerak."),
            ("`ism = \"Ali\"` bo'lsa, `f\"{ism}!\"` nima?", ["Ali!", "{ism}!", "ism!", "f Ali!"], "f-string `{}` o'rniga qiymatni qo'yadi."),
            ("Qaysi biri to'g'ri bool qiymat?", ["`True`", "`true`", "`TRUE`", "`\"True\"`"], "Bosh harf bilan; qo'shtirnoq ichidagi esa matn."),
            ("`type(None)` natijasi?", ["`<class 'NoneType'>`", "`<class 'None'>`", "`<class 'bool'>`", "`None`"], "`None` ning o'z turi bor — `NoneType`."),
            ("O'zbekcha `go'zal` so'zini matnga qanday yozish qulay?", ['`"go\'zal"`', "`'go'zal'`", "`go'zal`", "`(go'zal)`"],
             "Qo'sh qo'shtirnoq ichida apostrof muammosiz yoziladi."),
        ],
    },
    # ------------------------------------------------------------------ 2.5
    {
        "id": "2.5",
        "title": "Dinamik tiplash, type() va isinstance()",
        "body": [
            ("p", "Ba'zi tillarda o'zgaruvchi yaratishda uning turini oldindan e'lon qilish shart: masalan, Java'da `int x = 5;`. Python'da bunday e'lon yo'q. "
                  "Sababi 2.1-darsdagi modelda: **tur nomga emas, obyektga tegishli**. Nom shunchaki u yoki bu obyektni ko'rsatib turadi. Buni **dinamik tiplash** deyiladi."),
            ("code", {
                "code": 'x = 5\nprint(type(x))\nx = "besh"\nprint(type(x))\nx = 5.0\nprint(type(x))',
                "out": "<class 'int'>\n<class 'str'>\n<class 'float'>",
                "lines": [(1, "`x` nomi `int` turidagi 5 obyektiga bog'landi."),
                          (3, "Nomning turi o'zgarmadi — nomning umuman turi yo'q. U shunchaki boshqa obyektga — matnga bog'landi."),
                          (5, "Endi `x` kasr son obyektini ko'rsatadi.")],
            }),
            ("warn", "Bu erkinlik qulay, lekin xavfli ham bo'lishi mumkin: nom qaysi turdagi qiymatni ko'rsatayotganini unutsangiz, kutilmagan xato chiqadi. "
                     "Yaxshi odat — bitta nomni bitta ma'noda (va odatda bitta turdagi qiymat uchun) ishlatish."),
            ("h", "Asosiy turlar jadvali"),
            ("table", [
                ["Tur", "Misol", "Ma'nosi"],
                ["`int`", "`42`, `-7`", "Butun son"],
                ["`float`", "`3.14`, `2.0`", "Kasr son"],
                ["`complex`", "`3 + 4j`", "Kompleks son"],
                ["`str`", "`\"salom\"`", "Matn"],
                ["`bool`", "`True`, `False`", "Mantiqiy qiymat"],
                ["`NoneType`", "`None`", "Qiymat yo'q"],
                ["`list`, `tuple`, `dict`, `set`", "`[1, 2]`, `(1, 2)`, `{\"a\": 1}`, `{1, 2}`", "To'plamlar — 8–11-mavzularda"],
            ]),
            ("h", "isinstance() — \"shu turdami?\" savoli"),
            ("p", "`type(x) == int` deb tekshirish mumkin, lekin odatda `isinstance(x, int)` ishlatiladi: u o'qishga oson, bir nechta turni birdan tekshira oladi va keyinchalik "
                  "(OOP mavzusida) \"tur va uning turlari\" bilan to'g'ri ishlaydi:"),
            ("code", {
                "code": 'yosh = 15\nprint(isinstance(yosh, int))\nprint(isinstance(yosh, str))\nprint(isinstance(3.5, (int, float)))',
                "out": "True\nFalse\nTrue",
                "lines": [(2, "`yosh` ko'rsatayotgan qiymat `int` turidami? Ha."),
                          (4, "Qavs ichida bir nechta tur: qiymat `int` **yoki** `float` bo'lsa `True`. \"Bu sonmi?\" deb tekshirishda qulay.")],
            }),
            ("h", "Qiziq fakt: bool — aslida son"),
            ("code", {
                "code": 'print(True + True)\nprint(isinstance(True, int))\nprint(int(False))',
                "out": "2\nTrue\n0",
                "lines": [(1, "`True` 1 ga, `False` 0 ga teng ishlaydi, shuning uchun 1 + 1 = 2."),
                          (2, "Python'da `bool` — `int` ning maxsus turi. `True` va `False` — aslida 1 va 0 ning \"chiroyli nomli\" ko'rinishi.")],
            }),
            ("tip", "Bu xususiyat amalda foydali: rost javoblarni sanash uchun ularni shunchaki qo'shish kifoya. Buni keyingi mavzularda qo'llaymiz."),
            ("h", "Tur izohlari (type hints) — oldindan tanishuv"),
            ("p", "Kodni o'qiydigan odamga yordam berish uchun nomdan keyin turni izoh sifatida yozish mumkin. Python ishga tushirishda bu izohlarni **tekshirmaydi** — "
                  "lekin VS Code va `mypy` kabi vositalar ular yordamida xatoni oldindan ko'rsatadi:"),
            ("code", {
                "code": 'ism: str = "Lola"\nyosh: int = 13\nyosh = "o\'n uch"\nprint(yosh)',
                "out": "o'n uch",
                "lines": [(1, "`: str` — \"bu nom matn uchun mo'ljallangan\" degan izoh."),
                          (3, "Izohga zid qiymat. Python xato bermaydi — izoh faqat odamlar va tekshiruvchi vositalar uchun. Muharrir esa bu qatorni ogohlantirish bilan belgilaydi.")],
            }),
            ("idea", "Tur izohlari FastAPI kursida juda ko'p ishlatiladi — u yerda ular kiruvchi ma'lumotni avtomatik tekshirish uchun xizmat qiladi. Batafsil 28-mavzuda."),
            ("summary", [
                "Python'da tur obyektga tegishli; nomning turi yo'q, u istalgan obyektni ko'rsata oladi.",
                "`type(x)` — qiymat turini ko'rsatadi.",
                "`isinstance(x, int)` — shu turdami? Bir nechta tur: `isinstance(x, (int, float))`.",
                "`bool` — `int` ning maxsus turi: `True` = 1, `False` = 0.",
                "`yosh: int = 13` — tur izohi; Python uni tekshirmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(isinstance(\"5\", int))`", ["False"], 'print(isinstance("5", int))'),
            ("Natija nima? `print(True + 5)`", ["6"], "print(True + 5)"),
            ("`x = 7` keyin `x = \"yetti\"`. `type(x)` qaysi tur? Faqat nomini yozing.", ["str"], 'x = 7\nx = "yetti"\nprint(type(x).__name__)'),
        ],
        "quiz": [
            ("\"Dinamik tiplash\" nimani bildiradi?", ["Tur obyektga tegishli, nom istalgan turdagi obyektni ko'rsata oladi", "Tur har doim e'lon qilinishi shart",
                                                     "Faqat sonlar bilan ishlash", "Kod tezroq ishlaydi"],
             "Python'da o'zgaruvchi e'lon qilishda tur yozish shart emas."),
            ("`isinstance(2.5, (int, float))` natijasi?", ["True", "False", "2.5", "Xato"], "2.5 — `float`, ro'yxatda `float` bor."),
            ("`True + True + False` natijasi?", ["2", "1", "3", "TrueTrueFalse"], "True = 1, False = 0."),
            ("`yosh: int = 13` dan keyin `yosh = \"o'n uch\"` nima bo'ladi?", ["Python xato bermaydi", "TypeError", "SyntaxError", "yosh 13 bo'lib qoladi"],
             "Tur izohi faqat yordamchi; Python uni majburlamaydi."),
            ("`type(\"3.14\")` natijasi?", ["`<class 'str'>`", "`<class 'float'>`", "`<class 'int'>`", "`3.14`"], "Qo'shtirnoq ichida — matn."),
            ("`isinstance(True, int)` nima uchun `True`?", ["`bool` — `int` ning maxsus turi", "Bu xato natija", "`True` — matn", "Hamma narsa `int`"],
             "True va False — 1 va 0 ning maxsus ko'rinishi."),
        ],
    },
]

HOMEWORK = [
    "1) `profil.py` dasturini yozing: foydalanuvchidan ismi, yoshi (int) va bo'yi (float, metrda) so'ralsin. "
    "So'ng f-string bilan bitta gap chiqarilsin, masalan: `Aziz 14 yoshda, bo'yi 1.62 m.`",
    "2) Har bir kiritilgan qiymat uchun `type()` ni ham chiqaring. `input()` dan kelgan qiymat avval qaysi turda bo'lganini va nima uchun ekanini izohda yozing.",
    "3) Qog'ozda chizing: `a = 5`, `b = a`, `a = 8` qatorlaridan keyin qaysi nom qaysi qiymatni ko'rsatadi? Keyin kod bilan tekshiring.",
]

EXTRA = [
    ("Qaysi nom to'g'ri VA PEP 8 ga mos?", ["`umumiy_ball`", "`UmumiyBall`", "`umumiy-ball`", "`1umumiy_ball`"], "snake_case, harf bilan boshlangan, `-` yo'q."),
    ("`a = 3` keyin `b = a` keyin `a = 10`. `b` nechaga teng?", ["3", "10", "13", "Xato"],
     "`b` 3 ga bog'langan; `a` boshqa qiymatga bog'langani `b` ga ta'sir qilmaydi."),
    ("`print(type(10 / 2))` natijasi?", ["`<class 'float'>`", "`<class 'int'>`", "`5`", "`5.0`"], "`/` doim `float` qaytaradi."),
    ("`print(\"5\" * 3)` natijasi?", ["555", "15", "Xato", "5 5 5"], "Matn songa ko'paytirilsa takrorlanadi."),
    ("Qaysi qiymat \"qiymat yo'q\" ma'nosini bildiradi?", ["`None`", "`0`", "`\"\"`", "`False`"], "`0`, `\"\"` va `False` — haqiqiy qiymatlar; `None` — qiymatning yo'qligi."),
    ("Python'da turi kimga tegishli?", ["Obyektga (qiymatga)", "O'zgaruvchi nomiga", "Faylga", "Funksiyaga"], "Nomning turi yo'q."),
]
