"""3-mavzu: Operatorlar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 5–6-boblari bilan solishtirilgan.
Tuzatilgan/qo'shilgan: `/` — haqiqiy bo'lish, `//` — pastga yaxlitlovchi bo'lish (natija turi operandlarga bog'liq: 7.0 // 2 = 3.0);
zanjirli taqqoslash (1 == 2 < 3); `is` nega sonlar uchun ishonchsiz (Python kichik sonlar va matnlarni qayta ishlatadi);
bitwise operatorlar ustuvorligi aniq tartibda.
"""

STYLE = 2

TOPIC = {
    "id": 3,
    "group": "1-daraja: Asoslar",
    "title": "Operatorlar",
    "emoji": "➗",
    "description": "Arifmetik, taqqoslash, mantiqiy, biriktirish, in/is va bitwise operatorlar hamda ularning ustuvorligi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 3.1
    {
        "id": "3.1",
        "title": "Arifmetik operatorlar",
        "body": [
            ("p", "**Operator** — qiymatlar ustida amal bajaradigan belgi. Amal bajariladigan qiymatlar **operandlar** deyiladi: `3 + 4` ifodasida `+` — operator, 3 va 4 — operandlar. "
                  "Arifmetik operatorlarning ko'pi maktabdan tanish, faqat ikkitasi yangi bo'lishi mumkin: `//` va `%`."),
            ("table", [
                ["Operator", "Nomi", "Misol", "Natija"],
                ["`+`", "Qo'shish", "`7 + 2`", "`9`"],
                ["`-`", "Ayirish", "`7 - 2`", "`5`"],
                ["`*`", "Ko'paytirish", "`7 * 2`", "`14`"],
                ["`/`", "Bo'lish", "`7 / 2`", "`3.5`"],
                ["`//`", "Pastga yaxlitlab bo'lish", "`7 // 2`", "`3`"],
                ["`%`", "Qoldiq", "`7 % 2`", "`1`"],
                ["`**`", "Darajaga ko'tarish", "`7 ** 2`", "`49`"],
            ]),
            ("h", "Ikki xil bo'lish: / va //"),
            ("p", "`/` — **haqiqiy bo'lish**: natija doim kasr son (`float`), qoldiq yo'qolmaydi. `//` esa natijani **pastga — eng yaqin kichik butun songa** yaxlitlaydi. "
                  "Ingliz tilida u *floor division* deyiladi (*floor* — \"pol\", ya'ni pastga)."),
            ("life", "17 ta konfetni 5 bolaga teng bo'lamiz. Har biriga **3 tadan** tegadi — bu `17 // 5`. **2 ta** ortib qoladi — bu `17 % 5`."),
            ("code", {
                "code": 'konfet = 17\nbola = 5\nprint(konfet / bola)\nprint(konfet // bola)\nprint(konfet % bola)\nprint(divmod(konfet, bola))',
                "out": "3.4\n3\n2\n(3, 2)",
                "lines": [(3, "Haqiqiy bo'lish: 3.4. Konfetni bo'laklab bo'lmaydi, shuning uchun bu javob bizga to'g'ri kelmaydi."),
                          (4, "Har biriga nechtadan butun konfet tegadi."),
                          (5, "Bo'linmay ortib qolganlari — qoldiq."),
                          (6, "`divmod` ikkala javobni birdan, juftlik ko'rinishida qaytaradi.")],
            }),
            ("p", "Bitta nozik joy bor: `//` natijasining turi operandlarga bog'liq. Ikkala operand butun bo'lsa — butun son, biri kasr bo'lsa — kasr ko'rinishidagi butun son:"),
            ("code", {
                "code": 'print(7 // 2)\nprint(7.0 // 2)\nprint(7.5 // 2)',
                "out": "3\n3.0\n3.0",
                "lines": [(2, "Qiymati yana 3, lekin operandlardan biri `float` bo'lgani uchun natija ham `float` — `3.0`."),
                          (3, "7.5 / 2 = 3.75, pastga yaxlitlansa — 3.0.")],
            }),
            ("h", "% ning eng mashhur ishlatilishi"),
            ("p", "Qoldiq juda ko'p masalada kerak bo'ladi. Ikki misol: son juftmi yoki toq, va sonning oxirgi raqami qaysi:"),
            ("code", {
                "code": 'son = 14\nprint(son % 2)\nprint(son % 2 == 0)\nprint(2026 % 10)',
                "out": "0\nTrue\n6",
                "lines": [(2, "2 ga bo'lganda qoldiq 0 — demak son juft. Toq sonlarda qoldiq 1 bo'ladi."),
                          (3, "Juftlikni `True`/`False` ko'rinishida olish — keyinchalik shartlarda shunday yozamiz."),
                          (4, "10 ga bo'lgandagi qoldiq — sonning oxirgi raqami.")],
            }),
            ("h", "Manfiy sonlar bilan ehtiyot bo'ling"),
            ("code", {
                "code": 'print(-7 // 2)\nprint(-7 % 3)\nprint(int(-7 / 2))',
                "out": "-4\n2\n-3",
                "lines": [(1, "-7 / 2 = -3.5. \"Pastga\" degani sonlar o'qida chapga, ya'ni kichik tomonga: -3.5 dan kichik eng yaqin butun son — **-4** (−3 emas!)."),
                          (2, "Qoldiq shunga moslashadi: (−7) = 3 × (−3) + 2, shuning uchun qoldiq 2."),
                          (3, "`int()` esa kasr qismni shunchaki kesadi, ya'ni nol tomonga yaqinlashtiradi: −3.5 → −3. Musbat sonlarda `//` va `int()` bir xil natija beradi, manfiylarda — yo'q.")],
            }),
            ("h", "Darajaga ko'tarish"),
            ("code", {
                "code": 'print(2 ** 10)\nprint(9 ** 0.5)\nprint(-2 ** 2)\nprint((-2) ** 2)',
                "out": "1024\n3.0\n-4\n4",
                "lines": [(2, "0.5-daraja — kvadrat ildiz: √9 = 3.0."),
                          (3, "Kutilmagan natija! `**` minus belgisidan **kuchliroq** bog'lanadi, shuning uchun Python buni `-(2 ** 2)` deb o'qiydi = −4."),
                          (4, "Manfiy sonni darajaga ko'tarish uchun uni qavsga oling.")],
            }),
            ("h", "Matnlar bilan + va *"),
            ("p", "Ba'zi operatorlar matnlarda ham ishlaydi, lekin boshqacha ma'noda: `+` yopishtiradi, `*` takrorlaydi. `-` va `/` esa matnlar uchun ma'noga ega emas:"),
            ("code", {
                "code": 'print("Res" + "pect")\nprint("ha" * 3)\nprint("abc" - "c")',
                "out": "Respect\nhahaha",
                "error": "TypeError: unsupported operand type(s) for -: 'str' and 'str'",
                "lines": [(3, "Matndan matnni ayirish amali yo'q. Xabar aynan shuni aytadi: \"`-` operatori ikki `str` uchun qo'llab-quvvatlanmaydi\".")],
            }),
            ("warn", "Nolga bo'lish mumkin emas: `5 / 0`, `5 // 0` va `5 % 0` — barchasi `ZeroDivisionError` beradi."),
            ("summary", [
                "`/` — haqiqiy bo'lish (doim `float`), `//` — pastga yaxlitlab bo'lish, `%` — qoldiq.",
                "`//` natijasining turi operandlarga bog'liq: `7 // 2` → 3, `7.0 // 2` → 3.0.",
                "`son % 2 == 0` — juft son tekshiruvi; `son % 10` — oxirgi raqam.",
                "Manfiy sonlarda `//` kichik tomonga yaxlitlaydi: `-7 // 2` → −4.",
                "`-2 ** 2` → −4, `(-2) ** 2` → 4; nolga bo'lish — `ZeroDivisionError`.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(23 // 4)`", ["5"], "print(23 // 4)"),
            ("Natija nima? `print(23 % 4)`", ["3"], "print(23 % 4)"),
            ("Natija nima? `print(9.0 // 2)`", ["4.0"], "print(9.0 // 2)"),
            ("Natija nima? `print(-9 // 2)`", ["-5"], "print(-9 // 2)"),
        ],
        "quiz": [
            ("`20 // 6` natijasi?", ["3", "3.33", "2", "4"], "20 da 6 to'liq uch marta bor."),
            ("`20 % 6` natijasi?", ["2", "3", "0", "6"], "6 × 3 = 18, qoldiq 2."),
            ("Son juft ekanini qanday tekshiramiz?", ["`son % 2 == 0`", "`son / 2 == 0`", "`son // 2 == 1`", "`son ** 2 == 0`"],
             "Juft sonning 2 ga bo'lgandagi qoldig'i 0."),
            ("`-7 // 2` natijasi?", ["-4", "-3", "-3.5", "3"], "`//` pastga (kichik tomonga) yaxlitlaydi."),
            ("`7.0 // 2` natijasi?", ["3.0", "3", "3.5", "4.0"], "Operandlardan biri `float` — natija ham `float`."),
            ("`2 ** 3 ** 2` natijasi?", ["512", "64", "36", "12"], "`**` o'ngdan chapga bajariladi: 3 ** 2 = 9, keyin 2 ** 9 = 512."),
            ("`10 / 0` nima beradi?", ["ZeroDivisionError", "0", "Cheksizlik (inf)", "None"], "Nolga bo'lish taqiqlangan."),
            ("`\"=\" * 5` natijasi?", ["=====", "=5", "Xato", "5"], "Matnni songa ko'paytirish — takrorlash."),
        ],
    },
    # ------------------------------------------------------------------ 3.2
    {
        "id": "3.2",
        "title": "Taqqoslash va mantiqiy operatorlar",
        "body": [
            ("p", "Dasturlar doim nimanidir solishtiradi: \"foydalanuvchi 18 yoshdan kattami?\", \"parol to'g'rimi?\". Taqqoslash natijasi doim `True` yoki `False` bo'ladi — "
                  "va aynan shu qiymatlar keyingi mavzudagi shartlarda dasturning qaysi yo'ldan borishini hal qiladi."),
            ("h", "Taqqoslash operatorlari"),
            ("table", [
                ["Operator", "Ma'nosi", "Misol", "Natija"],
                ["`==`", "teng", "`5 == 5`", "`True`"],
                ["`!=`", "teng emas", "`5 != 3`", "`True`"],
                ["`>`", "katta", "`5 > 8`", "`False`"],
                ["`<`", "kichik", "`5 < 8`", "`True`"],
                ["`>=`", "katta yoki teng", "`5 >= 5`", "`True`"],
                ["`<=`", "kichik yoki teng", "`4 <= 3`", "`False`"],
            ]),
            ("code", {
                "code": 'yosh = 16\nprint(yosh >= 18)\nprint(yosh == 16)\nprint(13 <= yosh < 18)',
                "out": "False\nTrue\nTrue",
                "lines": [(2, "Voyaga yetganmi degan savol: 16 ≥ 18 emas, shuning uchun javob `False`."),
                          (4, "**Zanjirli taqqoslash**: matematikadagidek \"13 dan 18 gacha\" deb yozish mumkin. Python buni `13 <= yosh and yosh < 18` deb tushunadi.")],
            }),
            ("p", "Zanjir har doim \"qo'shni juftliklar\" bo'yicha tekshiriladi. Shuning uchun ba'zan natija kutilmagan bo'ladi:"),
            ("code", {
                "code": 'print(1 == 2 < 3)\nprint((1 == 2) < 3)',
                "out": "False\nTrue",
                "lines": [(1, "Bu `1 == 2 and 2 < 3` degani. Birinchi qism yolg'on — demak butun ifoda `False`."),
                          (2, "Qavs qo'yilsa, avval `1 == 2` → `False` (ya'ni 0) hisoblanadi, keyin `0 < 3` → `True`. Qavs ma'noni butunlay o'zgartirdi.")],
            }),
            ("warn", "`=` va `==` ni adashtirmang. `=` — qiymatni nomga bog'laydi, `==` — tenglikni tekshiradi. Shart ichida `=` yozsangiz, Python `SyntaxError` beradi."),
            ("h", "Matnlarni taqqoslash"),
            ("code", {
                "code": 'print("olma" == "olma")\nprint("Olma" == "olma")\nprint("anor" < "banan")\nprint("Zebra" < "anor")',
                "out": "True\nFalse\nTrue\nTrue",
                "lines": [(2, "Katta-kichik harf farq qiladi, shuning uchun bu ikki matn teng emas."),
                          (3, "Matnlar lug'atdagidek, harfma-harf solishtiriladi: `a` `b` dan oldin keladi."),
                          (4, "Qiziq: \"Z\" \"a\" dan oldin! Python harflarni ularning kodlari bo'yicha solishtiradi va barcha katta harflarning kodi kichik harflarnikidan kichik.")],
            }),
            ("h", "Mantiqiy operatorlar: and, or, not"),
            ("p", "Bir nechta shartni birlashtirish kerak bo'lsa, mantiqiy operatorlar ishlatiladi:"),
            ("table", [
                ["Operator", "Qachon True?", "Hayotiy misol"],
                ["`and`", "Ikkala shart ham rost bo'lsa", "Kinoga kirish: chipta bor **va** 12 yoshdan katta"],
                ["`or`", "Kamida bittasi rost bo'lsa", "Chegirma: talaba **yoki** pensioner"],
                ["`not`", "Shartni teskarisiga aylantiradi", "Hisob **bloklanmagan**"],
            ]),
            ("code", {
                "code": 'yosh = 14\nchipta_bor = True\nprint(chipta_bor and yosh >= 12)\ntalaba = False\npensioner = True\nprint(talaba or pensioner)\nprint(not chipta_bor)',
                "out": "True\nTrue\nFalse",
                "lines": [(3, "Chipta bor (rost) **va** 14 ≥ 12 (rost) — ikkalasi rost bo'lgani uchun `True`."),
                          (6, "Talaba emas, lekin pensioner — kamida bittasi rost, shuning uchun `True`."),
                          (7, "`not` rostni yolg'onga aylantiradi.")],
            }),
            ("h", "Haqiqat jadvali"),
            ("table", [
                ["A", "B", "A and B", "A or B", "not A"],
                ["True", "True", "True", "True", "False"],
                ["True", "False", "False", "True", "False"],
                ["False", "True", "False", "True", "True"],
                ["False", "False", "False", "False", "True"],
            ]),
            ("h", "Qisqa tutashuv (short-circuit)"),
            ("p", "Python ortiqcha ish qilmaydi. `and` da birinchi shart yolg'on bo'lsa, ikkinchisi **umuman tekshirilmaydi** — chunki natija baribir yolg'on. "
                  "`or` da esa birinchisi rost bo'lsa, ikkinchisi tekshirilmaydi. Bu xususiyatdan xatolarning oldini olishda foydalaniladi:"),
            ("code", {
                "code": 'x = 0\nprint(x != 0 and 10 / x > 1)\nprint(x == 0 or 10 / x > 1)',
                "out": "False\nTrue",
                "lines": [(2, "`x != 0` yolg'on, shuning uchun `10 / x` umuman bajarilmaydi — nolga bo'lish xatosi ham chiqmaydi."),
                          (3, "`x == 0` rost — `or` ikkinchi qismga qaramaydi.")],
            }),
            ("tip", "`and` va `or` aslida `True`/`False` emas, operandlardan birini qaytaradi: `\"\" or \"Mehmon\"` → `\"Mehmon\"`. Bu \"standart qiymat\" berishning qulay usuli. Batafsil — 4.2-darsda."),
            ("summary", [
                "Taqqoslash: `==`, `!=`, `>`, `<`, `>=`, `<=` — natija `True` yoki `False`.",
                "Zanjir: `13 <= yosh < 18` = `13 <= yosh and yosh < 18`.",
                "Matnlar harf kodlari bo'yicha solishtiriladi: katta harflar kichiklardan oldin.",
                "`and` — hammasi rost, `or` — kamida bittasi rost, `not` — teskarisi.",
                "Short-circuit: natija aniq bo'lsa, qolgan qism bajarilmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(10 != 10)`", ["False"], "print(10 != 10)"),
            ("Natija nima? `print(5 > 3 and 2 > 4)`", ["False"], "print(5 > 3 and 2 > 4)"),
            ("Natija nima? `print(5 > 3 or 2 > 4)`", ["True"], "print(5 > 3 or 2 > 4)"),
            ("Natija nima? `print(1 < 5 < 3)`", ["False"], "print(1 < 5 < 3)"),
        ],
        "quiz": [
            ("`7 >= 7` natijasi?", ["True", "False", "7", "Xato"], "\"Katta yoki teng\" — teng bo'lgani uchun `True`."),
            ("`True and False` natijasi?", ["False", "True", "None", "Xato"], "`and` uchun ikkalasi ham rost bo'lishi kerak."),
            ("`False or True` natijasi?", ["True", "False", "None", "Xato"], "`or` uchun bittasi rost bo'lsa yetarli."),
            ("`1 < 5 < 3` natijasi?", ["False", "True", "Xato", "3"], "Bu `1 < 5 and 5 < 3` degani; ikkinchisi yolg'on."),
            ("`\"Zebra\" < \"anor\"` natijasi?", ["True", "False", "Xato", "None"], "Katta harflar kodlari kichik harflarnikidan kichik."),
            ("`x = 0` bo'lsa, `x != 0 and 5 / x > 1` nima beradi?", ["False", "ZeroDivisionError", "True", "None"],
             "Birinchi shart yolg'on — ikkinchisi bajarilmaydi (short-circuit)."),
            ("12 yoshdan katta VA bo'yi 140 sm dan baland bo'lishi kerak. To'g'ri yozuv?",
             ["`yosh > 12 and boy > 140`", "`yosh > 12 or boy > 140`", "`yosh and boy > 12, 140`", "`not yosh > 12`"], "Ikkala shart ham bajarilishi kerak — `and`."),
        ],
    },
    # ------------------------------------------------------------------ 3.3
    {
        "id": "3.3",
        "title": "Biriktirish operatorlari",
        "body": [
            ("p", "Dasturlashda \"qiymatni biroz o'zgartirib, yana o'sha nomga bog'lash\" juda ko'p uchraydi: ballni oshirish, balansdan ayirish, hisoblagichni bittaga ko'paytirish. "
                  "Buni qisqa yozish uchun **biriktirish operatorlari** bor:"),
            ("table", [
                ["Qisqa yozuv", "To'liq ma'nosi", "x = 10 bo'lsa natija"],
                ["`x += 3`", "`x = x + 3`", "`13`"],
                ["`x -= 3`", "`x = x - 3`", "`7`"],
                ["`x *= 3`", "`x = x * 3`", "`30`"],
                ["`x /= 4`", "`x = x / 4`", "`2.5`"],
                ["`x //= 4`", "`x = x // 4`", "`2`"],
                ["`x %= 4`", "`x = x % 4`", "`2`"],
                ["`x **= 2`", "`x = x ** 2`", "`100`"],
            ]),
            ("code", {
                "title": "O'yin hisobi",
                "code": 'ball = 0\nball += 10\nball += 25\nball -= 5\nball *= 2\nprint("Yakuniy ball:", ball)',
                "out": "Yakuniy ball: 60",
                "lines": [(2, "Tanga yig'di: 0 + 10 = 10. Bu `ball = ball + 10` ning qisqa yozuvi."),
                          (4, "Xato qilgani uchun ball kamayadi: 35 − 5 = 30. Bu `ball = ball - 5` ning qisqa yozuvi."),
                          (5, "Bonus — ikki baravar: 30 × 2 = 60.")],
            }),
            ("h", "Matnlar bilan ham ishlaydi"),
            ("code", {
                "code": 'xabar = "Salom"\nxabar += ", dunyo"\nxabar += "!"\nprint(xabar)\nchiziq = "-"\nchiziq *= 8\nprint(chiziq)',
                "out": "Salom, dunyo!\n--------",
                "lines": [(2, "Matnning oxiriga yangi qism yopishtiriladi va natija yana `xabar` ga bog'lanadi."),
                          (6, "Matn 8 marta takrorlanadi.")],
            }),
            ("warn", "Python'da `x++` va `x--` **yo'q** (C, Java, JavaScript'dagidek). Ularning o'rniga `x += 1` va `x -= 1` yoziladi."),
            ("code", {
                "code": 'x = 5\nx++',
                "syntax": "SyntaxError: invalid syntax",
                "out": "    x++\n       ^\nSyntaxError: invalid syntax",
                "lines": [(2, "Python bunday operatorni bilmaydi va kodni umuman ishga tushirmaydi.")],
            }),
            ("tip", "`x /= 2` dan keyin `x` doim `float` bo'ladi, hatto u avval butun son bo'lsa ham — chunki `/` doim kasr son qaytaradi."),
            ("h", "Avval nom bo'lishi kerak"),
            ("code", {
                "code": 'jami += 5',
                "error": "NameError: name 'jami' is not defined",
                "lines": [(1, "`jami += 5` aslida `jami = jami + 5` degani: avval `jami` ning hozirgi qiymatini olish kerak. Lekin `jami` hali yo'q — qo'shadigan narsa yo'q. "
                              "Shuning uchun hisoblagichlarga doim oldindan boshlang'ich qiymat beriladi: `jami = 0`.")],
            }),
            ("summary", [
                "`x += n` — `x = x + n` ning qisqa yozuvi; shunga o'xshash `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.",
                "Matnlarda `+=` oxiriga qo'shadi, `*=` takrorlaydi.",
                "`x++` Python'da yo'q — `x += 1` yozing.",
                "Biriktirishdan oldin nom boshlang'ich qiymat olgan bo'lishi kerak.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `x = 7` keyin `x += 3` keyin `print(x)`", ["10"], "x = 7\nx += 3\nprint(x)"),
            ("Natija nima? `x = 20` keyin `x //= 6` keyin `print(x)`", ["3"], "x = 20\nx //= 6\nprint(x)"),
            ("Natija nima? `x = 9` keyin `x /= 3` keyin `print(x)`", ["3.0"], "x = 9\nx /= 3\nprint(x)"),
            ("`hisob` ni 1 ga oshiradigan qisqa yozuvni yozing:", ["hisob += 1", "hisob+=1"]),
        ],
        "quiz": [
            ("`x = 4; x *= 3` dan keyin `x`?", ["12", "7", "43", "1"], "`x = x * 3` = 12."),
            ("`x += 1` ning to'liq ko'rinishi?", ["`x = x + 1`", "`x = 1`", "`x == x + 1`", "`x + 1 = x`"], "Hisobla va yana o'sha nomga bog'la."),
            ("`x = 10; x %= 3` dan keyin `x`?", ["1", "3", "3.33", "0"], "10 ni 3 ga bo'lganda qoldiq 1."),
            ("`x++` Python'da nima beradi?", ["SyntaxError", "x ni 1 ga oshiradi", "x ni 2 ga oshiradi", "Hech narsa"], "Python'da bunday operator yo'q."),
            ("`s = \"ab\"; s *= 2` dan keyin `s`?", ["abab", "ab2", "Xato", "aabb"], "Matn takrorlanadi."),
            ("`x = 8; x /= 2` dan keyin `type(x)`?", ["float", "int", "str", "bool"], "`/` har doim `float` beradi: 4.0."),
            ("`summa += 100` xato berdi: `NameError`. Sababi?", ["`summa` oldin yaratilmagan", "100 juda katta son", "`+=` matnlar uchun", "Bo'sh joy noto'g'ri"],
             "Avval `summa = 0` kabi boshlang'ich qiymat berish kerak."),
        ],
    },
    # ------------------------------------------------------------------ 3.4
    {
        "id": "3.4",
        "title": "in, is, bitwise va ustuvorlik",
        "body": [
            ("h", "in va not in — \"ichida bormi?\""),
            ("code", {
                "code": 'gap = "Python juda qiziq"\nprint("juda" in gap)\nprint("Java" in gap)\nprint("x" not in gap)',
                "out": "True\nFalse\nTrue",
                "lines": [(2, "\"juda\" degan bo'lak shu matn ichida bormi? Ha."),
                          (4, "`not in` — teskari savol: \"ichida yo'qmi?\". \"x\" harfi yo'q, demak `True`.")],
            }),
            ("tip", "`in` ro'yxatlar, lug'atlar va boshqa to'plamlarda ham ishlaydi — keyingi mavzularda tez-tez ishlatamiz."),
            ("h", "is va == farqi"),
            ("p", "`==` — **qiymatlar** tengmi? `is` — bu **aynan bitta obyekt**mi? 2.1-darsdagi modelni eslang: nomlar obyektlarni ko'rsatadi. "
                  "Ikki nom bir xil qiymatli ikki **alohida** obyektni ko'rsatishi ham, **bitta** obyektni ko'rsatishi ham mumkin."),
            ("life", "Ikki bir xil telefon — `==` (bir xil), lekin ular ikki alohida telefon. Bitta telefonning o'zi — `is`."),
            ("code", {
                "code": 'a = [1, 2, 3]\nb = [1, 2, 3]\nc = a\nprint(a == b)\nprint(a is b)\nprint(a is c)',
                "out": "True\nFalse\nTrue",
                "lines": [(1, "`[1, 2, 3]` — ro'yxat (8-mavzuda batafsil). Bu yerda u alohida obyekt yaratilishini ko'rsatish uchun."),
                          (2, "Xuddi shunday qiymatli, lekin **yangi**, alohida yaratilgan ro'yxat."),
                          (3, "`c` yangi ro'yxat emas — `a` ko'rsatayotgan obyektning ikkinchi nomi."),
                          (5, "Qiymatlari teng, lekin ular ikki alohida obyekt — `False`.")],
            }),
            ("warn", "Sonlar va matnlarni `is` bilan solishtirmang. Python tejamkorlik uchun kichik sonlar va ba'zi matnlarni xotirada **qayta ishlatadi**, "
                     "shuning uchun `is` ba'zan `True`, ba'zan `False` beradi — natija Python'ning ichki qaroriga bog'liq. Qiymatlarni doim `==` bilan solishtiring, "
                     "`is` ni esa deyarli faqat `None` uchun ishlating: `if x is None:`."),
            ("code", {
                "code": 'javob = None\nprint(javob is None)\nprint(javob is not None)',
                "out": "True\nFalse",
                "lines": [(2, "`None` — butun dasturda yagona obyekt, shuning uchun uni `is` bilan tekshirish to'g'ri va ishonchli."),
                          (3, "Teskari savol — `is not`: \"bu None emasmi?\". Javob bor-yo'qligini tekshirishda ko'p ishlatiladi.")],
            }),
            ("h", "Bitwise operatorlar (qisqacha)"),
            ("p", "Bu operatorlar sonlarning **ikkilik (bit)** ko'rinishi ustida ishlaydi. Boshlang'ich dasturlarda kam kerak bo'ladi, lekin ularni uchratganda tanib olishingiz uchun qisqacha ko'rib chiqamiz. "
                  "`bin()` sonning ikkilik ko'rinishini ko'rsatadi: `bin(5)` → `'0b101'`."),
            ("table", [
                ["Operator", "Nomi", "Misol (5 = 101, 3 = 011)", "Natija"],
                ["`&`", "VA (AND)", "`5 & 3`", "`1` (001)"],
                ["`|`", "YOKI (OR)", "`5 | 3`", "`7` (111)"],
                ["`^`", "Istisno YOKI (XOR)", "`5 ^ 3`", "`6` (110)"],
                ["`~`", "Inkor (NOT)", "`~5`", "`-6`"],
                ["`<<`", "Chapga surish", "`5 << 1`", "`10`"],
                ["`>>`", "O'ngga surish", "`5 >> 1`", "`2`"],
            ]),
            ("code", {
                "code": 'print(5 & 3, 5 | 3, 5 ^ 3)\nprint(~5)\nprint(5 << 1, 5 >> 1)\nprint(bin(5))',
                "out": "1 7 6\n-6\n10 2\n0b101",
                "lines": [(2, "`~x` har doim `-(x + 1)` ga teng — buni yodlab qo'yish oson."),
                          (3, "Chapga 1 bit surish — 2 ga ko'paytirish, o'ngga 1 bit — 2 ga butun bo'lish.")],
            }),
            ("warn", "`and` va `&` ni adashtirmang. Shartlarni birlashtirishda doim `and`/`or` yozing: `yosh > 12 and boy > 140`."),
            ("h", "Ustuvorlik — qaysi amal birinchi bajariladi?"),
            ("p", "Matematikadagidek: ko'paytirish qo'shishdan oldin bajariladi. Python'ning to'liq tartibi (yuqoridagisi — birinchi):"),
            ("table", [
                ["Daraja", "Operatorlar"],
                ["1", "`()` qavslar"],
                ["2", "`**`"],
                ["3", "`-x` (unar minus), `~x`"],
                ["4", "`*`, `/`, `//`, `%`"],
                ["5", "`+`, `-`"],
                ["6", "`<<`, `>>`"],
                ["7", "`&`"],
                ["8", "`^`"],
                ["9", "`|`"],
                ["10", "`==`, `!=`, `<`, `>`, `<=`, `>=`, `in`, `not in`, `is`, `is not`"],
                ["11", "`not`"],
                ["12", "`and`"],
                ["13", "`or`"],
            ]),
            ("code", {
                "code": 'print(2 + 3 * 4)\nprint((2 + 3) * 4)\nprint(10 - 4 - 3)\nprint(True or False and False)',
                "out": "14\n20\n3\nTrue",
                "lines": [(1, "Avval `3 * 4 = 12`, keyin `2 + 12 = 14`."),
                          (2, "Qavs ichidagi birinchi: `5 * 4 = 20`."),
                          (3, "Bir xil darajadagi operatorlar chapdan o'ngga bajariladi: `(10 − 4) − 3 = 3`. Faqat `**` bundan mustasno — u o'ngdan chapga."),
                          (4, "`and` `or` dan oldin: avval `False and False` = `False`, keyin `True or False` = `True`.")],
            }),
            ("idea", "Jadvalni yodlash shart emas. Shubha bo'lsa — **qavs qo'ying**. Qavs kodni o'qiydigan odamga ham niyatingizni aniq ko'rsatadi."),
            ("summary", [
                "`in` / `not in` — ichida bor-yo'qligini tekshiradi.",
                "`==` — qiymat tengligi, `is` — aynan bitta obyekt; `is` ni deyarli faqat `None` uchun ishlating.",
                "Python kichik sonlar va matnlarni qayta ishlatgani uchun ular bilan `is` ishonchsiz.",
                "Bitwise: `&`, `|`, `^`, `~`, `<<`, `>>` — sonlarning bitlari ustida.",
                "Ustuvorlik: `**` → `*` `/` → `+` `-` → taqqoslash → `not` → `and` → `or`; shubha bo'lsa — qavs.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"ol\" in \"olma\")`", ["True"], 'print("ol" in "olma")'),
            ("Natija nima? `print(2 + 2 * 2)`", ["6"], "print(2 + 2 * 2)"),
            ("Natija nima? `print(6 & 3)`", ["2"], "print(6 & 3)"),
            ("`x` ning `None` ekanini tekshiradigan ifodani yozing:", ["x is None"]),
        ],
        "quiz": [
            ("`\"py\" in \"python\"` natijasi?", ["True", "False", "Xato", "py"], "\"python\" ichida \"py\" bor."),
            ("`x` None ekanini tekshirishning tavsiya etilgan usuli?", ["`x is None`", "`x == \"None\"`", "`x = None`", "`None in x`"],
             "`None` yagona obyekt — `is` bilan tekshiriladi; `=` esa bog'lash."),
            ("`a = [1]; b = [1]`. `a is b` natijasi?", ["False", "True", "Xato", "[1]"], "Qiymatlari teng, lekin ikki alohida obyekt."),
            ("Nima uchun sonlarni `is` bilan solishtirmaslik kerak?", ["Python ba'zi sonlarni qayta ishlatadi, natija ishonchsiz", "`is` faqat matnlar uchun",
                                                                       "`is` sekin ishlaydi", "Sintaksis xato"],
             "Qiymatlarni `==` bilan solishtiring."),
            ("`3 + 2 * 5` natijasi?", ["13", "25", "30", "10"], "Ko'paytirish birinchi: 10 + 3."),
            ("`not True or True` natijasi?", ["True", "False", "None", "Xato"], "`not` birinchi: `False or True` → `True`."),
            ("Shartlarni birlashtirish uchun qaysi biri to'g'ri?", ["`and`", "`&`", "`&&`", "`+`"], "`&` — bitwise operator; Python'da `&&` yo'q."),
        ],
    },
]

HOMEWORK = [
    "1) `soat.py`: foydalanuvchi sekundlar sonini kiritadi (masalan 3725). Dastur uni soat, daqiqa va sekundga ajratsin: "
    "`1 soat 2 daqiqa 5 sekund`. `//` va `%` dan foydalaning.",
    "2) Kiritilgan son juft yoki toqligini `True`/`False` ko'rinishida chiqaring, so'ng uning oxirgi raqamini ham chiqaring. Manfiy son kiritib ham sinab ko'ring — natijani tushuntiring.",
    "3) Kinoteatr shartini yozing: yosh 12 dan katta **va** chipta bor **yoki** ota-onasi bilan. Avval qavssiz, keyin qavsli variantni yozib, natijalar qachon farq qilishini toping.",
]

EXTRA = [
    ("`17 // 5 + 17 % 5` natijasi?", ["5", "3", "2", "6.4"], "17 // 5 = 3, 17 % 5 = 2, jami 5."),
    ("`x = 3; x **= 2; x -= 1` dan keyin `x`?", ["8", "5", "9", "4"], "3² = 9, keyin 9 − 1 = 8."),
    ("`not (5 > 3 and 2 > 1)` natijasi?", ["False", "True", "None", "Xato"], "Qavs ichida `True`, `not` uni `False` qiladi."),
    ("`\"Ali\" != \"ali\"` natijasi?", ["True", "False", "Xato", "None"], "Katta-kichik harf farqi tufayli teng emas."),
    ("`10 - 2 ** 3` natijasi?", ["2", "512", "64", "16"], "Daraja birinchi: 2³ = 8, 10 − 8 = 2."),
    ("Qaysi ifoda `True` beradi?", ["`7 % 2 == 1`", "`7 // 2 == 3.5`", "`7 / 2 == 3`", "`7 ** 0 == 0`"], "7 toq son; 7 // 2 = 3; 7 / 2 = 3.5; 7⁰ = 1."),
    ("`0 or \"standart\"` natijasi?", ["\"standart\"", "0", "True", "False"], "`or` birinchi rost operandni qaytaradi; 0 yolg'on hisoblanadi."),
]
