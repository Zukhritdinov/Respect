"""6-mavzu: Shart operatorlari.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 12-bobi bilan solishtirilgan.
Qo'shilgan: `if X:` — rost/yolg'onlik testi (9-bob); match'da `case ... as nom`, `case nom:` (qolgan hammasini nomga olish),
case nomlari match'dan keyin ham mavjudligi; ko'p tarmoqli tanlovning lug'at bilan muqobili.
"""

STYLE = 2

TOPIC = {
    "id": 6,
    "group": "1-daraja: Asoslar",
    "title": "Shart operatorlari",
    "emoji": "🔀",
    "description": "if, else, elif, ichma-ich shartlar, qisqa shartli ifoda va match-case.",
}

LESSONS = [
    # ------------------------------------------------------------------ 6.1
    {
        "id": "6.1",
        "title": "if va else — dastur qaror qabul qiladi",
        "body": [
            ("p", "Hozirgacha dasturlarimiz har safar bir xil yo'ldan yurardi: yuqoridan pastga, barcha qatorlar. Haqiqiy dasturlar esa **vaziyatga qarab** turlicha ish qiladi: "
                  "parol to'g'ri bo'lsa — kiritadi, noto'g'ri bo'lsa — rad etadi."),
            ("life", "Svetofor: yashil bo'lsa — yurasiz, aks holda — to'xtaysiz. Python'da \"agar\" — `if`, \"aks holda\" — `else`."),
            ("h", "if tuzilishi"),
            ("code", {
                "code": 'yosh = 20\nif yosh >= 18:\n    print("Siz voyaga yetgansiz")\n    print("Ovoz berishingiz mumkin")\nprint("Dastur tugadi")',
                "out": "Siz voyaga yetgansiz\nOvoz berishingiz mumkin\nDastur tugadi",
                "lines": [(2, "`if` dan keyin shart, oxirida **ikki nuqta**. Python shartni hisoblaydi: 20 ≥ 18 — rost, demak ostidagi blok bajariladi."),
                          (3, "Blokka tegishli qatorlar bir xil miqdorda (odatda 4 ta bo'sh joy) surilib yoziladi. Shu surilish \"bu qatorlar `if` ga tegishli\" degani."),
                          (4, "Bu ham blok ichida — u ham faqat shart rost bo'lganda bajariladi."),
                          (5, "Surilmagan qator — blokdan tashqarida. U shartdan qat'i nazar har doim bajariladi.")],
            }),
            ("html", '<div class="flow"><div class="st">yosh &gt;= 18 ?</div><div class="ar">→ rost →</div>'
                     '<div class="st hot">Blok bajariladi</div><div class="ar">→</div><div class="st">Dastur davom etadi</div></div>'),
            ("tip", "Ko'p tillarda blok `{ }` qavslar bilan belgilanadi. Python'da esa faqat bo'sh joy bilan — shuning uchun Python kodi doim tekis va o'qishga oson ko'rinadi. "
                    "VS Code'da `Tab` tugmasi o'zi 4 ta bo'sh joy qo'yadi."),
            ("h", "else — aks holda"),
            ("code", {
                "code": 'son = int(input("Son kiriting: "))\nif son % 2 == 0:\n    print(son, "— juft son")\nelse:\n    print(son, "— toq son")',
                "stdin": ["7"],
                "out": "Son kiriting: 7\n7 — toq son",
                "hide": False,
                "lines": [(2, "`7 % 2` = 1, ya'ni 1 == 0 yolg'on — shart bajarilmadi."),
                          (3, "Shuning uchun bu qator o'tkazib yuboriladi."),
                          (4, "`else` — \"shart yolg'on bo'lsa\". U ham `:` bilan tugaydi va `if` bilan aynan bir xil darajada yoziladi."),
                          (5, "Shart yolg'on bo'lgani uchun aynan shu blok bajarildi.")],
            }),
            ("p", "`if` va `else` bloklaridan har doim **aynan bittasi** bajariladi — hech qachon ikkalasi birga ham, hech biri ham emas."),
            ("h", "Ko'p uchraydigan xatolar"),
            ("code", {
                "title": "Ikki nuqta unutilgan",
                "code": 'if 5 > 3\n    print("ha")',
                "syntax": "SyntaxError: expected ':'",
                "out": "    if 5 > 3\n            ^\nSyntaxError: expected ':'",
                "lines": [(1, "Qator oxirida `:` yo'q. Python aynan shuni aytadi: \"`:` kutilgan edi\".")],
            }),
            ("code", {
                "title": "Blok surilmagan",
                "code": 'if 5 > 3:\nprint("ha")',
                "syntax": "IndentationError: expected an indented block",
                "out": "    print(\"ha\")\n    ^^^^^\nIndentationError: expected an indented block after 'if' statement on line 1",
                "lines": [(2, "`if` dan keyin kamida bitta surilgan qator bo'lishi shart. Bu qator surilmagani uchun Python `if` ning blokini topa olmadi.")],
            }),
            ("warn", "`if x = 5:` deb yozmang — `=` qiymat bog'laydi. Tekshirish uchun `if x == 5:`."),
            ("h", "Shart sifatida istalgan qiymat"),
            ("p", "4.2-darsda har qanday qiymat rost yoki yolg'on ekanini o'rgandik. Shuning uchun shart sifatida taqqoslash emas, qiymatning o'zini yozish mumkin. "
                  "`if ism:` — \"ism bo'sh emasmi?\" degani va `if ism != \"\":` bilan bir xil, lekin qisqaroq:"),
            ("code", {
                "code": 'ism = input("Ismingiz: ")\nif ism:\n    print(f"Salom, {ism}!")\nelse:\n    print("Ism kiritilmadi")',
                "stdin": [""],
                "out": "Ismingiz: \nIsm kiritilmadi",
                "hide": False,
                "lines": [(1, "Foydalanuvchi hech narsa yozmay Enter bosdi."),
                          (2, "Bo'sh matn yolg'on hisoblanadi, shuning uchun shart bajarilmaydi va `else` bloki ishlaydi.")],
            }),
            ("summary", [
                "`if shart:` — shart rost bo'lsa, ostidagi blok bajariladi.",
                "`else:` — shart yolg'on bo'lganda; ikkalasidan aynan biri ishlaydi.",
                "Blok — bir xil surilgan qatorlar (odatda 4 bo'sh joy); `:` majburiy.",
                "`:` yo'q — `SyntaxError`, surilmagan blok — `IndentationError`.",
                "`if ism:` — matn bo'sh emasligini tekshiradi.",
            ]),
        ],
        "exercises": [
            ("`if` qatori qaysi belgi bilan tugaydi?", [":"]),
            ("Natija nima?\n`x = 4`\n`if x > 5:`\n`    print(\"katta\")`\n`else:`\n`    print(\"kichik\")`", ["kichik"],
             'x = 4\nif x > 5:\n    print("katta")\nelse:\n    print("kichik")'),
            ("Natija nima?\n`if \"\":`\n`    print(\"A\")`\n`else:`\n`    print(\"B\")`", ["B"], 'if "":\n    print("A")\nelse:\n    print("B")'),
            ("Standart bo'yicha blok necha bo'sh joy bilan suriladi? (raqam)", ["4"]),
        ],
        "quiz": [
            ("`if` bloki qachon bajariladi?", ["Shart rost bo'lganda", "Har doim", "Shart yolg'on bo'lganda", "Dastur oxirida"], "Shart rost bo'lsagina blok ishlaydi."),
            ("Python'da kod bloki nima bilan belgilanadi?", ["Bo'sh joy (surilish) bilan", "`{ }` qavslar bilan", "`begin`/`end` so'zlari bilan", "Nuqtali vergul bilan"],
             "Python blokni qator boshidagi bo'sh joyga qarab aniqlaydi."),
            ("`if 5 > 3` (ikki nuqtasiz) nima beradi?", ["SyntaxError", "True", "Hech narsa", "IndentationError"], "`:` majburiy."),
            ("`if` va `else` bloklaridan nechtasi bajariladi?", ["Aynan bittasi", "Ikkalasi ham", "Hech biri", "Shartga qarab ikkalasi"], "Shart yo rost, yo yolg'on."),
            ("`if 0:` bloki bajariladimi?", ["Yo'q, 0 yolg'on hisoblanadi", "Ha", "Xato beradi", "Faqat bir marta"], "Nol — yolg'on qiymat."),
            ("Qaysi shart to'g'ri yozilgan?", ["`if ball == 100:`", "`if ball = 100:`", "`if (ball == 100)`", "`if ball == 100`"], "Tekshirish `==` bilan va oxirida `:`."),
            ("Blokdan keyingi surilmagan qator qachon bajariladi?", ["Har doim", "Faqat shart rost bo'lsa", "Faqat shart yolg'on bo'lsa", "Hech qachon"], "U blokka tegishli emas."),
        ],
    },
    # ------------------------------------------------------------------ 6.2
    {
        "id": "6.2",
        "title": "elif va murakkab shartlar",
        "body": [
            ("p", "Variantlar ikkitadan ko'p bo'lsa, `elif` (\"else if\" — \"aks holda, agar\") ishlatiladi. Python shartlarni **yuqoridan pastga** tekshiradi va "
                  "**birinchi** rost chiqqan shartning blokini bajaradi — qolganlariga umuman qaramaydi."),
            ("code", {
                "title": "Baho qo'yish",
                "code": 'ball = 78\nif ball >= 86:\n    baho = 5\nelif ball >= 71:\n    baho = 4\nelif ball >= 56:\n    baho = 3\nelse:\n    baho = 2\nprint("Baho:", baho)',
                "out": "Baho: 4",
                "lines": [(2, "78 ≥ 86? Yo'q — keyingi shartga o'tamiz."),
                          (4, "78 ≥ 71? Ha! Shu blok bajariladi."),
                          (5, "Shu shart rost chiqqani uchun `baho` 4 ga teng bo'ldi."),
                          (6, "Oldingi shart bajarilgani uchun bu shart **tekshirilmaydi ham**: zanjirda faqat bitta blok ishlaydi."),
                          (8, "`else` — yuqoridagilarning hech biri rost bo'lmaganda. Bu safar u ham o'tkazib yuboriladi.")],
            }),
            ("warn", "Shartlar **tartibi** muhim! Agar `ball >= 56` birinchi tursa, 95 ball ham 3 baho olardi — chunki birinchi rost shart g'olib bo'ladi."),
            ("code", {
                "title": "Noto'g'ri tartib",
                "code": 'ball = 95\nif ball >= 56:\n    print("3")\nelif ball >= 86:\n    print("5")',
                "out": "3",
                "lines": [(2, "95 ≥ 56 — rost, birinchi shart g'olib bo'ldi va zanjir shu yerda tugadi."),
                          (4, "Bu shart ham rost edi, lekin unga navbat kelmadi. Qoida: kattaroq chegaralardan kichigiga qarab yozing.")],
            }),
            ("h", "and / or bilan shartlar"),
            ("code", {
                "code": 'yosh = 15\nboy = 145\nif yosh >= 12 and boy >= 140:\n    print("Attraksionga kirish mumkin")\nelse:\n    print("Kechirasiz, mumkin emas")',
                "out": "Attraksionga kirish mumkin",
                "lines": [(3, "Ikkala talab ham bajarilishi kerak — shuning uchun `and` (3.2-dars). 15 ≥ 12 va 145 ≥ 140 — ikkalasi rost.")],
            }),
            ("code", {
                "code": 'kun = "shanba"\nif kun == "shanba" or kun == "yakshanba":\n    print("Dam olish kuni")\nif kun in ("shanba", "yakshanba"):\n    print("Xuddi shu, qisqaroq")',
                "out": "Dam olish kuni\nXuddi shu, qisqaroq",
                "lines": [(2, "Ikki variantdan biri bo'lsa yetarli — `or`."),
                          (4, "Bir nechta qiymatdan biri ekanini tekshirishning qisqa usuli: `in` va qavs ichidagi variantlar ro'yxati. Variantlar ko'p bo'lsa, ayniqsa qulay.")],
            }),
            ("warn", "`if kun == \"shanba\" or \"yakshanba\":` — XATO mantiq! Python buni `(kun == \"shanba\") or \"yakshanba\"` deb o'qiydi, `\"yakshanba\"` esa bo'sh bo'lmagan matn — doim rost. "
                     "Natijada shart **har doim** bajariladi. Har bir solishtirishni to'liq yozing yoki `in` ishlating."),
            ("h", "Ichma-ich shartlar"),
            ("code", {
                "code": 'login = "admin"\nparol = "12345"\nif login == "admin":\n    if parol == "12345":\n        print("Xush kelibsiz!")\n    else:\n        print("Parol noto\'g\'ri")\nelse:\n    print("Bunday foydalanuvchi yo\'q")',
                "out": "Xush kelibsiz!",
                "lines": [(3, "Tashqi shart: avval login tekshiriladi."),
                          (4, "Ichki shart tashqi blok ichida — 4 ta bo'sh joy bilan. U faqat login to'g'ri bo'lganda tekshiriladi."),
                          (5, "Ikki daraja ichkarida — 8 ta bo'sh joy."),
                          (6, "Bu `else` ichki `if` ga tegishli — chunki u bilan bir xil surilgan."),
                          (8, "Bu `else` esa tashqi `if` ga tegishli. Qaysi `else` qaysi `if` niki ekanini faqat surilish belgilaydi.")],
            }),
            ("idea", "3–4 darajadan chuqur ichma-ich shartlar o'qishni qiyinlashtiradi. Ko'pincha ularni `and` yoki `elif` bilan tekislash mumkin."),
            ("h", "Ko'p variantli tanlov uchun lug'at"),
            ("p", "Agar har bir variant shunchaki bitta qiymatga mos kelsa, uzun `if`/`elif` zanjiri o'rniga **lug'at** (11-mavzu) ishlatish qulay. Hozircha bu usulni tanib qo'ying:"),
            ("code", {
                "code": 'oy = 3\nnomlar = {1: "yanvar", 2: "fevral", 3: "mart"}\nprint(nomlar.get(oy, "noma\'lum oy"))',
                "out": "mart",
                "lines": [(2, "Lug'at — \"kalit: qiymat\" juftliklari: har bir oy raqamiga uning nomi mos keladi."),
                          (3, "`get` kalit bo'yicha qiymatni topadi; topilmasa — ikkinchi argumentni qaytaradi. Bu bir qator 4 ta `if`/`elif`/`else` o'rnini bosdi.")],
            }),
            ("summary", [
                "`elif` — qo'shimcha shart; birinchi rost shartning bloki bajariladi, qolganlari tekshirilmaydi.",
                "Shartlar tartibi natijani o'zgartiradi — kattasidan kichigiga yozing.",
                "Bir nechta qiymat: `x in (\"a\", \"b\")`; `x == \"a\" or \"b\"` — xato mantiq, har doim rost.",
                "Ichma-ich `if` — har daraja yana 4 ta bo'sh joy; `else` qaysi `if` niki ekanini surilish belgilaydi.",
                "Oddiy \"qiymat → natija\" tanlovida lug'at qulay muqobil.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`t = 25`\n`if t > 30:`\n`    print(\"issiq\")`\n`elif t > 15:`\n`    print(\"iliq\")`\n`else:`\n`    print(\"sovuq\")`", ["iliq"],
             't = 25\nif t > 30:\n    print("issiq")\nelif t > 15:\n    print("iliq")\nelse:\n    print("sovuq")'),
            ("Natija nima?\n`x = 0`\n`if x > 0:`\n`    print(\"musbat\")`\n`elif x < 0:`\n`    print(\"manfiy\")`\n`else:`\n`    print(\"nol\")`", ["nol"],
             'x = 0\nif x > 0:\n    print("musbat")\nelif x < 0:\n    print("manfiy")\nelse:\n    print("nol")'),
            ("`else if` ning Python'dagi qisqa yozuvi qanday?", ["elif"]),
        ],
        "quiz": [
            ("`ball = 90` bo'lsa, baho kodida (86 → 5, 71 → 4, ...) nima chiqadi?", ["5", "4", "3", "2"], "90 ≥ 86 — birinchi shart rost."),
            ("Bir nechta `elif` rost bo'lsa nima bo'ladi?", ["Faqat birinchi rost shartning bloki bajariladi", "Hammasi bajariladi", "Oxirgisi bajariladi", "Xato beradi"],
             "Python birinchi rost shartdan keyin qolganlarini tekshirmaydi."),
            ("`kun == \"shanba\" or \"yakshanba\"` sharti qachon rost?", ["Har doim", "Faqat shanba kuni", "Faqat yakshanba", "Hech qachon"], "`\"yakshanba\"` — bo'sh bo'lmagan matn, doim rost."),
            ("Bir nechta qiymatdan biri ekanini tekshirishning qisqa usuli?", ["`x in (\"a\", \"b\", \"c\")`", "`x == \"a\", \"b\", \"c\"`", "`x = (\"a\", \"b\")`", "`x.find(\"a\", \"b\")`"],
             "`in` to'plam ichida bor-yo'qligini tekshiradi."),
            ("`else` bloki qachon bajariladi?", ["Undan oldingi barcha shartlar yolg'on bo'lsa", "Har doim", "Birinchi shart rost bo'lsa", "Faqat `elif` bo'lmasa"],
             "`else` — \"qolgan barcha hollarda\"."),
            ("Ichma-ich `if` da qaysi `else` qaysi `if` ga tegishli ekanini nima belgilaydi?", ["Surilish (bo'sh joy) darajasi", "Yozilish tartibi", "Qavslar", "Izohlar"],
             "Bir xil surilgan `if` va `else` juftlik bo'ladi."),
            ("`yosh >= 12 and boy >= 140` — yosh 15, bo'y 130. Natija?", ["False", "True", "Xato", "None"], "Ikkinchi shart bajarilmadi."),
        ],
    },
    # ------------------------------------------------------------------ 6.3
    {
        "id": "6.3",
        "title": "Qisqa shart va match-case",
        "body": [
            ("h", "Qisqa shartli ifoda"),
            ("p", "Ko'pincha shart faqat **ikki qiymatdan birini tanlash** uchun kerak bo'ladi. Buning uchun bir qatorli yozuv bor: `A if shart else B` — "
                  "\"shart rost bo'lsa A, aks holda B\". U ifoda, ya'ni qiymat qaytaradi — shuning uchun uni nomga bog'lash yoki to'g'ridan-to'g'ri `print` ichida ishlatish mumkin:"),
            ("code", {
                "code": 'son = 7\nturi = "juft" if son % 2 == 0 else "toq"\nprint(turi)\nyosh = 16\nprint("kattalar" if yosh >= 18 else "bolalar", "chiptasi")',
                "out": "toq\nbolalar chiptasi",
                "lines": [(2, "Shart yolg'on, shuning uchun `else` dan keyingi qiymat — `\"toq\"` — tanlanadi va `turi` ga bog'lanadi."),
                          (5, "Qisqa shart `print` ichida: tanlangan so'z gapning bir qismiga aylanadi.")],
            }),
            ("p", "Xuddi shu ish oddiy `if`/`else` bilan to'rt qator bo'lardi:"),
            ("code", {
                "code": 'son = 7\nif son % 2 == 0:\n    turi = "juft"\nelse:\n    turi = "toq"\nprint(turi)',
                "out": "toq",
                "lines": [(2, "Natija bir xil, lekin ikkala tarmoqda ham `turi = ...` takrorlanyapti. Qisqa shart aynan shunday \"bitta qiymat tanlash\" holatlari uchun.")],
            }),
            ("idea", "Qisqa shartni faqat **oddiy** tanlov uchun ishlating. Ichma-ich qisqa shartlar (`A if x else B if y else C`) o'qishni qiyinlashtiradi — bunday holda `if`/`elif` yaxshiroq."),
            ("h", "match-case (Python 3.10+)"),
            ("p", "Bitta qiymatni ko'p variantlar bilan solishtirish kerak bo'lsa, `match` qulay. U \"shu qiymat qaysi `case` ga mos keladi?\" degan savolga javob beradi:"),
            ("code", {
                "code": 'buyruq = "stop"\nmatch buyruq:\n    case "start":\n        print("Ishga tushdi")\n    case "stop":\n        print("To\'xtadi")\n    case _:\n        print("Noma\'lum buyruq")',
                "out": "To'xtadi",
                "lines": [(2, "`match` dan keyin solishtiriladigan qiymat."),
                          (3, "`case` lar yuqoridan pastga tekshiriladi: `\"start\"` ga tengmi? Yo'q."),
                          (5, "`\"stop\"` ga tengmi? Ha — shu blok bajariladi va butun `match` tugaydi."),
                          (7, "`_` — \"istalgan qiymat\": yuqoridagilarning hech biri mos kelmasa ishlaydi (`else` kabi). U eng oxirida turishi kerak.")],
            }),
            ("h", "Bir nechta qiymat, as va umumiy nom"),
            ("code", {
                "code": 'buyruq = "halt"\nmatch buyruq:\n    case "go" | "start":\n        print("Yuramiz")\n    case "stop" | "halt" as qaysi:\n        print("To\'xtaymiz, buyruq:", qaysi)\n    case boshqa:\n        print("Noma\'lum:", boshqa)',
                "out": "To'xtaymiz, buyruq: halt",
                "lines": [(3, "`|` — \"yoki\": ikki qiymatdan biri bo'lsa mos keladi."),
                          (5, "`as qaysi` — mos kelgan aniq qiymat `qaysi` nomiga bog'lanadi. Bir nechta variantdan qaysi biri kelganini bilish kerak bo'lganda qulay."),
                          (7, "Oddiy nom (`boshqa`) — `_` kabi har qanday qiymatga mos keladi, lekin qiymatni nomga ham bog'laydi.")],
            }),
            ("code", {
                "title": "Oylar va fasllar",
                "code": 'oy = 7\nmatch oy:\n    case 12 | 1 | 2:\n        fasl = "qish"\n    case 3 | 4 | 5:\n        fasl = "bahor"\n    case 6 | 7 | 8:\n        fasl = "yoz"\n    case 9 | 10 | 11:\n        fasl = "kuz"\n    case _:\n        fasl = "noto\'g\'ri oy"\nprint(fasl)',
                "out": "yoz",
                "lines": [(7, "7 shu qatordagi variantlardan biriga teng — `fasl` \"yoz\" bo'ldi."),
                          (11, "1–12 dan tashqari har qanday son uchun xato xabari."),
                          (13, "E'tibor bering: `case` ichida bog'langan nomlar (`fasl`) `match` tugagandan keyin ham ishlatilishi mumkin.")],
            }),
            ("code", {
                "title": "Qo'shimcha shart (guard)",
                "code": 'ball = 92\nmatch ball:\n    case b if b >= 86:\n        print("A\'lo")\n    case b if b >= 56:\n        print("Qoniqarli")\n    case _:\n        print("Qoniqarsiz")',
                "out": "A'lo",
                "lines": [(3, "Qiymat `b` nomiga olinadi va `if` bilan qo'shimcha shart tekshiriladi. Shart rost bo'lsagina `case` mos hisoblanadi.")],
            }),
            ("warn", "`match` faqat Python **3.10** va undan yangi versiyalarda ishlaydi. Oraliqlar (`>=`) bilan ishlashda odatda oddiy `if`/`elif` soddaroq — `match` aniq qiymatlar bilan solishtirishda chiroyli."),
            ("tip", "`match` aslida bundan ham kuchli — u ro'yxat va lug'atlarning **tuzilishini** solishtira oladi (\"structural pattern matching\"). Bu murakkab mavzu, kerak bo'lganda unga qaytamiz."),
            ("summary", [
                "`A if shart else B` — ikki qiymatdan birini tanlovchi ifoda; oddiy holatlar uchun.",
                "`match qiymat:` + `case ...:` — qiymatni variantlar bilan solishtirish (3.10+); faqat birinchi mos `case` ishlaydi.",
                "`case 1 | 2:` — bir nechta qiymat; `case ... as nom:` — mos kelgan qiymatni nomga olish.",
                "`case _:` — qolgan hammasi; `case nom:` — qolgan hammasi va qiymatni nomga olish.",
                "`case x if shart:` — qo'shimcha shart (guard).",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"ha\" if 3 > 5 else \"yo'q\")`", ["yo'q"], "print(\"ha\" if 3 > 5 else \"yo'q\")"),
            ("Natija nima? `x = 10` keyin `print(x * 2 if x > 5 else x)`", ["20"], "x = 10\nprint(x * 2 if x > 5 else x)"),
            ("`match` da \"qolgan barcha holatlar\" qaysi belgi bilan yoziladi? (`case ...:`)", ["_"]),
            ("Natija nima?\n`k = 2`\n`match k:`\n`    case 1 | 2:`\n`        print(\"kam\")`\n`    case _:`\n`        print(\"ko'p\")`", ["kam"],
             'k = 2\nmatch k:\n    case 1 | 2:\n        print("kam")\n    case _:\n        print("ko\'p")'),
        ],
        "quiz": [
            ("`\"A\" if True else \"B\"` natijasi?", ["\"A\"", "\"B\"", "True", "Xato"], "Shart rost — birinchi qiymat."),
            ("`x = -3; y = x if x > 0 else -x` dan keyin `y`?", ["3", "-3", "0", "Xato"], "Shart yolg'on — `-x` = 3 olinadi."),
            ("`match` qaysi Python versiyasidan boshlab bor?", ["3.10", "3.6", "2.7", "3.0"], "Python 3.10 da qo'shilgan."),
            ("`case _:` nimani bildiradi?", ["Qolgan barcha holatlar", "Bo'sh qiymat", "Xato", "Pastki chiziq belgisi"], "`else` ga o'xshash \"istalgan qiymat\"."),
            ("`case \"stop\" | \"halt\" as qaysi:` da `qaysi` nima?", ["Mos kelgan aniq qiymat (\"stop\" yoki \"halt\")", "Har doim \"stop\"", "True", "Xato"],
             "`as` mos kelgan qiymatni nomga bog'laydi."),
            ("Birinchi mos `case` topilgach nima bo'ladi?", ["Uning bloki bajariladi va match tugaydi", "Keyingi case lar ham tekshiriladi", "Dastur to'xtaydi", "case _ ham bajariladi"],
             "Faqat bitta `case` bajariladi."),
            ("Qaysi holatda qisqa shart eng mos?", ["Ikki qiymatdan birini tanlashda", "5 ta variantni solishtirishda", "Uzun bloklarni bajarishda", "Hech qachon"],
             "Ko'p variant uchun `if`/`elif` yoki `match`."),
        ],
    },
]

HOMEWORK = [
    "1) `kalkulyator2.py`: foydalanuvchi ikki son va amal belgisini (`+`, `-`, `*`, `/`) kiritadi. `match` yordamida natijani chiqaring; "
    "nolga bo'lishda va noma'lum belgida tushunarli xabar bersin.",
    "2) Kiritilgan yil kabisa yilimi? Qoida: 4 ga bo'linsa kabisa, lekin 100 ga bo'linsa — kabisa emas, ammo 400 ga bo'linsa — yana kabisa. "
    "`and`/`or` bilan bitta shart yozing va 2000, 1900, 2024, 2026 yillarida tekshiring.",
    "3) BMI (tana massasi indeksi) kalkulyatori: vazn (kg) va bo'y (m) so'rang, `bmi = vazn / boy ** 2` ni hisoblang va "
    "`elif` bilan toifani chiqaring: < 18.5 — kam vazn, < 25 — normal, < 30 — ortiqcha, aks holda — semizlik.",
]

EXTRA = [
    ("Qaysi kod `IndentationError` beradi?", ["`if x:` dan keyingi qator surilmagan", "`if x:` dan keyin 4 bo'sh joyli qator", "`else:` `if` bilan bir xil darajada",
                                              "Blokdan keyin bo'sh joysiz qator"],
     "`if` dan keyin kamida bitta surilgan qator bo'lishi shart."),
    ("`x = 5` bo'lsa: `if x > 3: print(\"A\")` keyin alohida `if x > 1: print(\"B\")`. Nima chiqadi?", ["A va B", "Faqat A", "Faqat B", "Hech narsa"],
     "Bu ikki alohida `if` — ikkalasi ham tekshiriladi (`elif` emas)."),
    ("`x = 5` bo'lsa: `if x > 3: print(\"A\")` `elif x > 1: print(\"B\")`. Nima chiqadi?", ["Faqat A", "A va B", "Faqat B", "Hech narsa"],
     "`elif` faqat oldingi shart yolg'on bo'lsa tekshiriladi."),
    ("`\"ok\" if \"\" else \"bo'sh\"` natijasi?", ["\"bo'sh\"", "\"ok\"", "\"\"", "Xato"], "Bo'sh matn yolg'on."),
    ("2000-yil kabisa yilimi (4 ga bo'linadi, 100 ga bo'linadi, 400 ga bo'linadi)?", ["Ha", "Yo'q", "Aniqlab bo'lmaydi", "Faqat Python 2 da"], "400 ga bo'lingan yillar kabisa."),
    ("`if not ism:` qachon rost?", ["`ism` bo'sh matn yoki None bo'lsa", "`ism` da biror matn bo'lsa", "Har doim", "Hech qachon"], "`not` yolg'on qiymatni rostga aylantiradi."),
]
