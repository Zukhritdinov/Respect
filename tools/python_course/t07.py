"""7-mavzu: Sikllar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 13-bobi bilan solishtirilgan.
Qo'shilgan: while'dagi else; `:=` (nomlab tekshirish); sikl ichida ro'yxatni o'zgartirish tuzog'i; ichma-ich sikldan chiqish;
zip uzunligi va strict=True; zip'dan lug'at; kesma bilan qadamlab yurish.
"""

STYLE = 2

TOPIC = {
    "id": 7,
    "group": "1-daraja: Asoslar",
    "title": "Sikllar (takrorlash)",
    "emoji": "🔁",
    "description": "for va range(), while, break/continue/pass, sikldagi else, ichma-ich sikllar, enumerate, zip va ko'p uchraydigan tuzoqlar.",
}

LESSONS = [
    {
        "id": "7.1",
        "title": "for sikli va range()",
        "body": [
            ("p", "30 o'quvchiga salom berish uchun 30 ta `print` yozmaysiz-ku? Bir xil ishni ko'p marta bajarish uchun **sikl** bor."),
            ("life", "O'qituvchi jurnalni ochib, ro'yxatdagi **har bir** o'quvchining ismini o'qiydi. U har biri uchun alohida qoida yozmaydi: \"har bir o'quvchi uchun — ismini ayt\"."),
            ("h", "for — har bir element uchun"),
            ("code", {
                "code": '''mevalar = ["olma", "anor", "uzum"]
for meva in mevalar:
    print(f"Menga {meva} yoqadi")
print("Tugadi")''',
                "out": '''Menga olma yoqadi
Menga anor yoqadi
Menga uzum yoqadi
Tugadi''',
                "lines": [(1, "Uchta matndan iborat ro'yxat. Ro'yxatlarni 8-mavzuda batafsil o'rganamiz."),
                          (2, "\"`mevalar` dagi har bir `meva` uchun\" deb o'qing. `meva` — biz o'ylab topgan nom: har aylanishda unga navbatdagi element beriladi."),
                          (3, "Sikl tanasi — surilgan qator. Uch element bor, demak u uch marta bajariladi."),
                          (4, "Surilmagan — sikldan tashqarida. Sikl tugagach, bir marta bajariladi.")],
            }),
            ("p", "Har bir aylanish **iteratsiya** deyiladi. `for` ro'yxatdan tashqari matn bo'ylab ham yuradi: `for harf in \"ok\":` — avval `o`, keyin `k`."),
            ("h", "range() — sonlar ketma-ketligi"),
            ("table", [
                ["Yozuv", "Beradigan sonlar", "Qoida"],
                ["`range(5)`", "0, 1, 2, 3, 4", "0 dan boshlanadi, 5 **kirmaydi**"],
                ["`range(2, 6)`", "2, 3, 4, 5", "Boshi kiradi, oxiri kirmaydi"],
                ["`range(1, 10, 2)`", "1, 3, 5, 7, 9", "Uchinchi son — qadam"],
                ["`range(5, 0, -1)`", "5, 4, 3, 2, 1", "Manfiy qadam — orqaga"],
            ]),
            ("code", {
                "code": '''for i in range(3):
    print("Salom", i)
for i in range(10, 0, -3):
    print(i, end=" ")
print()
print(list(range(2, 6)), len(range(100)))''',
                "out": '''Salom 0
Salom 1
Salom 2
10 7 4 1 
[2, 3, 4, 5] 100''',
                "lines": [(1, "`range(3)` — 0, 1, 2. \"3 marta takrorla\" degani ham shu."),
                          (3, "10 dan boshlab 3 tadan kamayadi va 0 ga yetmasdan to'xtaydi."),
                          (4, "`end=\" \"` — yangi qatorga o'tmasdan, bo'sh joy qo'yadi."),
                          (6, "`range` ning ichini ko'rish uchun uni `list` ga aylantiramiz. 100 ta son xotirada turmaydi, kerak bo'lganda hisoblanadi.")],
            }),
            ("warn", "`range(1, 10)` 10 ni o'z ichiga **olmaydi**. 1 dan 10 gacha (10 ham) kerak bo'lsa — `range(1, 11)`."),
            ("h", "Yig'uvchi o'zgaruvchi — eng muhim namuna"),
            ("code", {
                "code": '''jami = 0
for son in range(1, 101):
    jami += son
print("1 dan 100 gacha yig'indi:", jami)''',
                "out": '''1 dan 100 gacha yig'indi: 5050''',
                "lines": [(1, "Yig'uvchi sikldan **oldin** ochiladi. Ichkarida bo'lsa, har aylanishda nolga qaytib ketardi."),
                          (3, "Har sonni yig'uvchiga qo'shamiz: 0+1, 1+2, 3+3, ..."),
                          (4, "Natija sikldan **keyin**, bir marta chiqariladi. Surib qo'yilsa, 100 marta chiqardi.")],
            }),
            ("p", "Xuddi shu namuna bilan eng kattani topish ham mumkin: birinchi elementni \"hozircha eng katta\" deb olamiz va har biri bilan solishtiramiz:"),
            ("code", {
                "code": '''ballar = [72, 95, 88, 61]
eng_katta = ballar[0]
for ball in ballar:
    if ball > eng_katta:
        eng_katta = ball
print(eng_katta, max(ballar))''',
                "out": '''95 95''',
                "lines": [(2, "0 dan boshlamadik: hamma ball manfiy bo'lsa, natija noto'g'ri chiqardi."),
                          (4, "Kattarog'i uchrasa, \"hozircha eng katta\" yangilanadi."),
                          (6, "Python'da tayyor `max` bor. Lekin uning ichida ham shunday sikl ishlaydi — algoritmni bilish foydali.")],
            }),
            ("summary", [
                "`for x in to'plam:` — har bir element uchun surilgan blokni bajaradi.",
                "`range(n)` — 0 dan n−1 gacha; `range(a, b, qadam)`; oxiri kirmaydi.",
                "Yig'uvchi sikldan oldin ochiladi, natija sikldan keyin chiqariladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(list(range(4)))`", ["[0, 1, 2, 3]"], "print(list(range(4)))"),
            ("Natija nima?\n`s = 0`\n`for i in range(1, 5):`\n`    s += i`\n`print(s)`", ["10"], "s = 0\nfor i in range(1, 5):\n    s += i\nprint(s)"),
            ("`range(2, 20, 5)` qaysi sonlarni beradi? Vergul bilan yozing.", ["2, 7, 12, 17"], "print(', '.join(str(x) for x in range(2, 20, 5)))"),
            ("Natija nima?\n`for c in \"abc\":`\n`    print(c * 2, end=\"\")`", ["aabbcc"], 'for c in "abc":\n    print(c * 2, end="")'),
        ],
        "quiz": [
            ("`for i in range(5):` necha marta aylanadi?", ["5", "4", "6", "Cheksiz"], "0, 1, 2, 3, 4 — 5 ta qiymat."),
            ("`range(3, 7)` qaysi sonlarni beradi?", ["3, 4, 5, 6", "3, 4, 5, 6, 7", "4, 5, 6, 7", "3, 7"], "Oxiri kirmaydi."),
            ("`range(10, 0, -2)` ning oxirgi qiymati?", ["2", "0", "1", "-2"], "10, 8, 6, 4, 2 — 0 kirmaydi."),
            ("1 dan 10 gacha (10 ham) sonlar?", ["`range(1, 11)`", "`range(1, 10)`", "`range(10)`", "`range(0, 10)`"], "Oxirgi qiymat kirmagani uchun 11."),
            ("`jami = 0` sikl ichida yozilsa?", ["Har aylanishda nolga qaytadi", "Tezroq ishlaydi", "Xato beradi", "Farqi yo'q"], "Natija noto'g'ri chiqadi."),
            ("`for x in \"\":` tanasi necha marta bajariladi?", ["0", "1", "Cheksiz", "Xato"], "Bo'sh matnda element yo'q."),
            ("`meva` (`for meva in mevalar`) nima?", ["Har aylanishda navbatdagi elementni oladigan nom", "Tayyor buyruq", "Ro'yxat uzunligi", "Indeks"], "Nomni o'zimiz tanlaymiz."),
        ],
    },
    {
        "id": "7.2",
        "title": "while sikli",
        "body": [
            ("p", "`for` necha marta aylanishi ma'lum bo'lganda qulay. Ba'zan esa buni oldindan bilmaymiz: foydalanuvchi parolni nechanchi urinishda topadi? `while` (\"**toki**\") shart rost ekan aylanaveradi."),
            ("code", {
                "code": '''son = 1
while son <= 4:
    print(son)
    son += 1
print("Chiqdik, son =", son)''',
                "out": '''1
2
3
4
Chiqdik, son = 5''',
                "lines": [(2, "Shart **har aylanishdan oldin** tekshiriladi. Boshidayoq yolg'on bo'lsa, tana biror marta ham bajarilmaydi."),
                          (4, "Eng muhim qator: shartga ta'sir qiladigan qiymat o'zgarishi kerak. Bo'lmasa sikl to'xtamaydi."),
                          (5, "`son` 5 ga yetgach shart yolg'on bo'ldi. Siklning qiymati keyin ham saqlanib qoladi.")],
            }),
            ("warn", "`son += 1` unutilsa, **cheksiz sikl** hosil bo'ladi: dastur to'xtamaydi. Bunday paytda terminalda **Ctrl + C** bosing — Python `KeyboardInterrupt` bilan to'xtaydi."),
            ("h", "To'g'ri javob kelguncha so'rash"),
            ("code", {
                "code": '''parol = ""
while parol != "python":
    parol = input("Parol: ")
print("Kirish ruxsat etildi!")''',
                "stdin": ["123", "salom", "python"],
                "out": '''Parol: 123
Parol: salom
Parol: python
Kirish ruxsat etildi!''',
                "hide": False,
                "lines": [(1, "Boshida bo'sh matn: shart rost bo'lib, sikl hech bo'lmasa bir marta aylansin."),
                          (3, "Har aylanishda qayta so'raladi va shart yangi qiymat bilan tekshiriladi.")],
            }),
            ("h", "Nomlab tekshirish: `:=`"),
            ("p", "Yuqorida `parol = \"\"` degan \"yolg'ondakam\" boshlanish kerak bo'ldi. `:=` operatori (laqabi — walrus, \"morj\") qiymatni **shartning ichida** nomlaydi va shu zahoti ishlatadi:"),
            ("code", {
                "code": '''while (javob := input("Son yoki stop: ")) != "stop":
    print("Kvadrati:", int(javob) ** 2)
print("Xayr!")''',
                "stdin": ["4", "7", "stop"],
                "out": '''Son yoki stop: 4
Kvadrati: 16
Son yoki stop: 7
Kvadrati: 49
Son yoki stop: stop
Xayr!''',
                "hide": False,
                "lines": [(1, "Avval `input` bajariladi, natijasi `javob` ga yoziladi, keyin `\"stop\"` bilan solishtiriladi. Qavslar shart, aks holda `!=` oldin bajarilardi."),
                          (2, "`javob` tanada tayyor turibdi — qayta so'rash shart emas.")],
            }),
            ("h", "Sonni raqamlarga ajratish"),
            ("code", {
                "code": '''son = 2026
jami = 0
while son > 0:
    jami += son % 10
    son //= 10
print(jami)''',
                "out": '''10''',
                "lines": [(4, "`% 10` — oxirgi raqam: avval 6, keyin 2, 0, 2."),
                          (5, "`// 10` oxirgi raqamni olib tashlaydi: 2026 → 202 → 20 → 2 → 0. Son 0 bo'lgach sikl tugaydi.")],
            }),
            ("table", [
                ["Vaziyat", "Sikl"],
                ["To'plamdagi har element; aniq N marta", "`for`"],
                ["Shart bajarilguncha, necha marta ekani noma'lum", "`while`"],
            ]),
            ("summary", [
                "`while shart:` — shart rost ekan aylanadi, har safar oldin tekshiradi.",
                "Tana ichida shartga ta'sir qiladigan qiymat o'zgarishi shart.",
                "To'xtamagan dastur — Ctrl + C.",
                "`(x := ifoda)` — qiymatni shart ichida nomlash.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`x = 10`\n`while x > 0:`\n`    x -= 3`\n`print(x)`", ["-2"], "x = 10\nwhile x > 0:\n    x -= 3\nprint(x)"),
            ("Natija nima?\n`n = 1`\n`while n < 50:`\n`    n *= 2`\n`print(n)`", ["64"], "n = 1\nwhile n < 50:\n    n *= 2\nprint(n)"),
            ("Qiymatni shart ichida nomlaydigan operator?", [":="]),
        ],
        "quiz": [
            ("`while` sharti qachon tekshiriladi?", ["Har aylanishdan oldin", "Har aylanishdan keyin", "Faqat boshida", "Faqat oxirida"], "Yolg'on bo'lsa, tana bajarilmaydi."),
            ("`i = 0`, keyin `while i < 3: i += 1`. Sikldan so'ng `i`?", ["3", "2", "4", "0"], "3 da shart yolg'on."),
            ("Cheksiz siklning eng ko'p sababi?", ["Shartdagi qiymat o'zgarmaydi", "`print` yo'q", "`range` xato", "Nom uzun"], "`i += 1` unutilgan."),
            ("`while False:` tanasi necha marta bajariladi?", ["0", "1", "Cheksiz", "Xato"], "Shart darrov yolg'on."),
            ("`(x := 5) > 3` nima qiladi?", ["x ga 5 beradi va solishtiradi", "Xato", "Faqat solishtiradi", "x ni 3 qiladi"], "Nomlab tekshirish."),
            ("`2026 % 10` va `2026 // 10`?", ["6 va 202", "202 va 6", "6 va 202.6", "2 va 026"], "Oxirgi raqam va qolgani."),
            ("Foydalanuvchi \"stop\" yozguncha so'rash uchun?", ["while", "for", "if", "match"], "Soni noma'lum."),
        ],
    },
    {
        "id": "7.3",
        "title": "break, continue, pass va sikldagi else",
        "body": [
            ("p", "Ba'zan siklni muddatidan oldin to'xtatish yoki bitta aylanishni o'tkazib yuborish kerak bo'ladi:"),
            ("table", [
                ["So'z", "Nima qiladi"],
                ["`break`", "Siklni **butunlay** to'xtatadi"],
                ["`continue`", "Shu aylanishning qolganini tashlab, **keyingisiga** o'tadi"],
                ["`pass`", "Hech narsa qilmaydi — bo'sh blok o'rnini egallaydi"],
            ]),
            ("life", "Kitobdan bir so'zni qidiryapsiz. Topdingiz — kitobni yopasiz (`break`). Rasmli sahifa chiqdi — o'qimay varaqlaysiz (`continue`)."),
            ("h", "break va continue"),
            ("code", {
                "code": '''for son in [4, 9, 14, 20]:
    if son % 7 == 0:
        print("Topildi:", son)
        break
    print(son, "mos emas")
for son in range(1, 8):
    if son % 3 == 0:
        continue
    print(son, end=" ")''',
                "out": '''4 mos emas
9 mos emas
Topildi: 14
1 2 4 5 7 ''',
                "lines": [(4, "Topilgach qolganini tekshirish shart emas. 20 ga navbat ham kelmadi."),
                          (8, "3 va 6 uchun pastdagi `print` ga yetmasdan keyingi songa o'tdik, sikl esa davom etdi.")],
            }),
            ("h", "while True + break"),
            ("p", "Chiqish sharti tananing **o'rtasida** aniqlansa, cheksiz sikl ochib, ichida `break` qilish qulay:"),
            ("code", {
                "code": '''jami = 0
while True:
    kirish = input("Son (tugatish — stop): ")
    if kirish == "stop":
        break
    if not kirish.isdigit():
        print("Bu son emas, qaytadan")
        continue
    jami += int(kirish)
print("Jami:", jami)''',
                "stdin": ["5", "olma", "10", "stop"],
                "out": '''Son (tugatish — stop): 5
Son (tugatish — stop): olma
Bu son emas, qaytadan
Son (tugatish — stop): 10
Son (tugatish — stop): stop
Jami: 15''',
                "hide": False,
                "lines": [(2, "Shart doim rost — sikldan faqat `break` chiqaradi."),
                          (6, "`isdigit` — hamma belgi raqammi (5.4). Noto'g'ri kiritilsa, dastur yiqilmaydi."),
                          (8, "`continue` — qo'shishga yetmasdan yana so'rashga qaytamiz.")],
            }),
            ("h", "pass — keyinroq yozaman"),
            ("code", {
                "code": '''for kun in ["dushanba", "yakshanba"]:
    if kun == "yakshanba":
        pass  # dam olish kuni rejasi keyin yoziladi
    else:
        print(kun, "- dars bor")''',
                "out": '''dushanba - dars bor''',
                "lines": [(3, "Python bo'sh blokka ruxsat bermaydi. `pass` — \"bu yerda hozircha hech narsa yo'q\".")],
            }),
            ("h", "Sikldagi else — \"to'xtatilmasdan tugadi\""),
            ("p", "Sikldan keyin `else` yozish mumkin. U sikl **`break` siz**, oxirigacha borganda bajariladi. Nomi chalg'itadi: \"aks holda\" emas, \"`break` bo'lmasa\" deb o'qing. Qidirishda juda qulay:"),
            ("code", {
                "code": '''for son in [29, 30]:
    for i in range(2, son):
        if son % i == 0:
            print(son, "tub emas, bo'luvchisi", i)
            break
    else:
        print(son, "- tub son")''',
                "out": '''29 - tub son
30 tub emas, bo'luvchisi 2''',
                "lines": [(5, "Bo'luvchi topildi — ichki sikl to'xtaydi, uning `else` i bajarilmaydi."),
                          (6, "`else` ichki `for` bilan bir darajada: 29 uchun bo'luvchi topilmadi, sikl oxirigacha bordi.")],
            }),
            ("warn", "Sikldagi `else` `if` ga emas, **siklga** tegishli — surilishiga qarang. `while` da ham xuddi shunday ishlaydi."),
            ("summary", [
                "`break` — sikldan chiqish; `continue` — keyingi aylanish; `pass` — bo'sh blok.",
                "`while True:` ichida `break` — keng tarqalgan usul.",
                "Sikldagi `else` — sikl `break` siz tugaganda bajariladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`for i in range(10):`\n`    if i == 4:`\n`        break`\n`print(i)`", ["4"], "for i in range(10):\n    if i == 4:\n        break\nprint(i)"),
            ("Natija nima?\n`for i in range(5):`\n`    if i == 2:`\n`        continue`\n`    print(i, end=\"\")`", ["0134"], 'for i in range(5):\n    if i == 2:\n        continue\n    print(i, end="")'),
            ("Natija nima?\n`for i in range(3):`\n`    pass`\n`else:`\n`    print(\"tugadi\")`", ["tugadi"], 'for i in range(3):\n    pass\nelse:\n    print("tugadi")'),
            ("Bo'sh blok o'rniga qo'yiladigan so'z?", ["pass"]),
        ],
        "quiz": [
            ("`break` nima qiladi?", ["Siklni to'xtatadi", "Keyingi aylanishga o'tadi", "Hech narsa", "Dasturni o'chiradi"], "Sikldan keyingi qatordan davom etadi."),
            ("`continue` dan keyin sikl?", ["Keyingi aylanishdan davom etadi", "To'xtaydi", "Boshidan boshlanadi", "Xato beradi"], "Faqat joriy aylanish qisqaradi."),
            ("Sikldagi `else` qachon bajariladi?", ["Sikl `break` siz tugasa", "`break` bo'lsa", "Har aylanishda", "Hech qachon"], "\"To'xtatilmadi\"."),
            ("Bo'sh ro'yxat bo'yicha `for` ning `else` i?", ["Bajariladi", "Bajarilmaydi", "Xato", "Cheksiz"], "`break` bo'lmadi-ku."),
            ("`while True:` dan qanday chiqiladi?", ["`break` bilan", "`continue` bilan", "`pass` bilan", "Chiqib bo'lmaydi"], "Shart doim rost."),
            ("`pass` nima uchun kerak?", ["Bo'sh blok bo'lishi mumkin emas", "Siklni tezlatadi", "Xatoni yashiradi", "Chiqish uchun"], "Joy egallaydi."),
            ("Ichki sikldagi `break` nimani to'xtatadi?", ["Faqat ichki siklni", "Ikkala siklni", "Dasturni", "Tashqi siklni"], "7.4 da batafsil."),
        ],
    },
    {
        "id": "7.4",
        "title": "Ichma-ich sikllar, enumerate, zip va tuzoqlar",
        "body": [
            ("h", "Ichma-ich sikllar"),
            ("p", "Sikl ichida sikl bo'lishi mumkin. Tashqi siklning **har bir** aylanishida ichki sikl **to'liq** aylanadi — soat va daqiqa mili kabi:"),
            ("code", {
                "code": '''for qator in range(1, 4):
    for ustun in range(1, 6):
        print(f"{qator * ustun:>3}", end="")
    print()''',
                "out": '''  1  2  3  4  5
  2  4  6  8 10
  3  6  9 12 15''',
                "lines": [(2, "Har qator uchun 5 ta ustun: ichki `print` jami 3 × 5 = 15 marta bajariladi."),
                          (3, "`:>3` — uch xonaga o'ngdan tekislash (5.5), ustunlar chiroyli tursin."),
                          (4, "Bu qator ichki sikldan tashqarida, tashqisining ichida: har qator tugagach yangi qatorga o'tadi.")],
            }),
            ("h", "enumerate — tartib raqami bilan"),
            ("code", {
                "code": '''oquvchilar = ["Ali", "Lola", "Jasur"]
for raqam, ism in enumerate(oquvchilar, start=1):
    print(f"{raqam}. {ism}")''',
                "out": '''1. Ali
2. Lola
3. Jasur''',
                "lines": [(2, "`enumerate` har qadamda ikkita qiymat beradi: raqam va element. `start=1` bo'lmasa, 0 dan sanaydi.")],
            }),
            ("tip", "Boshqa tillardan kelganlar `for i in range(len(oquvchilar)):` deb, keyin `oquvchilar[i]` yozishadi. Ishlaydi, lekin Python'da odatda kerak emas: element kerak bo'lsa — oddiy `for`, raqam ham kerak bo'lsa — `enumerate`."),
            ("h", "zip — bir nechta ro'yxat bo'ylab birga"),
            ("code", {
                "code": '''ismlar = ["Ali", "Lola", "Jasur"]
ballar = [85, 92]
for ism, ball in zip(ismlar, ballar):
    print(f"{ism}: {ball}")
try:
    list(zip(ismlar, ballar, strict=True))
except ValueError as xato:
    print("ValueError:", xato)
print(dict(zip(ismlar, ballar)))''',
                "out": '''Ali: 85
Lola: 92
ValueError: zip() argument 2 is shorter than argument 1
{'Ali': 85, 'Lola': 92}''',
                "lines": [(3, "Har ikki ro'yxatdan bittadan oladi. Eng **qisqasi** tugaganda to'xtaydi: Jasur jimgina tushib qoldi!"),
                          (6, "`strict=True` — uzunliklar teng bo'lmasa xato bersin. Ma'lumot yo'qolmasin desangiz, shuni yozing."),
                          (9, "`zip` natijasidan lug'at yasash — juda ko'p ishlatiladigan usul (11-mavzu).")],
            }),
            ("p", "Yuqoridagi `try`/`except` — xatoni ushlash; uni 17-mavzuda o'rganamiz. Hozircha: xato chiqsa, dastur yiqilmay, xabarini chiqaradi."),
            ("h", "Ichma-ich sikldan chiqish"),
            ("p", "`break` faqat **o'zi turgan** siklni to'xtatadi. Ikkalasidan chiqish uchun tashqi sikl ham tekshirishi kerak:"),
            ("code", {
                "code": '''jadval = [[3, 8], [5, 7], [9, 1]]
topildi = False
for qator in jadval:
    for son in qator:
        if son == 7:
            topildi = True
            break
    if topildi:
        print("7 shu qatorda:", qator)
        break''',
                "out": '''7 shu qatorda: [5, 7]''',
                "lines": [(2, "Bayroq o'zgaruvchi: \"topildimi?\" degan savolning javobi."),
                          (7, "Ichki sikldan chiqdik, lekin tashqisi hali davom etmoqda."),
                          (8, "Bayroqni tekshirib, tashqi sikldan ham chiqamiz. (Funksiya ichida `return` bilan bu yanada oson — 13-mavzu.)")],
            }),
            ("h", "Tuzoq: yurib turib o'chirish"),
            ("code", {
                "code": '''sonlar = [2, 4, 5, 6]
for s in sonlar:
    if s % 2 == 0:
        sonlar.remove(s)
print(sonlar)
sonlar = [2, 4, 5, 6]
for s in sonlar[:]:
    if s % 2 == 0:
        sonlar.remove(s)
print(sonlar)''',
                "out": '''[4, 5]
[5]''',
                "lines": [(4, "Elementlar chapga suriladi, sikl esa keyingi o'ringa o'tadi — 4 **tekshirilmay qoldi**."),
                          (7, "`sonlar[:]` — nusxa. Nusxa bo'ylab yuramiz, aslidan o'chiramiz: hammasi to'g'ri. Bundan ham toza usul 12-mavzuda (comprehension).")],
            }),
            ("summary", [
                "Ichki sikl tashqisining har aylanishida to'liq bajariladi.",
                "`enumerate(r, start=1)` — raqam va element; `zip(a, b)` — juft-juft.",
                "`zip` eng qisqasida to'xtaydi; `strict=True` — xato beradi.",
                "Ro'yxat bo'ylab yurayotganda uni o'zgartirmang — nusxa bo'ylab yuring.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`for i in range(2):`\n`    for j in range(3):`\n`        print(\"*\", end=\"\")`", ["******"], 'for i in range(2):\n    for j in range(3):\n        print("*", end="")'),
            ("Natija nima? `print(list(enumerate(\"ab\")))`", ["[(0, 'a'), (1, 'b')]"], 'print(list(enumerate("ab")))'),
            ("Natija nima? `print(list(zip([1, 2, 3], \"xy\")))`", ["[(1, 'x'), (2, 'y')]"], 'print(list(zip([1, 2, 3], "xy")))'),
        ],
        "quiz": [
            ("Tashqi 4, ichki 5 marta aylansa, ichki tana jami?", ["20", "9", "5", "4"], "4 × 5."),
            ("`enumerate([\"a\", \"b\"], start=1)` birinchi juftligi?", ["(1, \"a\")", "(0, \"a\")", "(\"a\", 1)", "1"], "1 dan sanaydi."),
            ("`zip([1, 2, 3], [\"a\", \"b\"])` nechta juft?", ["2", "3", "5", "Xato"], "Eng qisqasi bo'yicha."),
            ("`zip(..., strict=True)` uzunlik teng bo'lmasa?", ["ValueError", "Qisqasi bo'yicha", "None qo'shadi", "Jim turadi"], "Ma'lumot yo'qolmasin."),
            ("Ro'yxat bo'ylab yurib, undan o'chirish?", ["Elementlar o'tkazib yuborilishi mumkin", "Xavfsiz", "Har doim xato", "Tezroq"], "Nusxa bo'ylab yuring."),
            ("Ichki `break` tashqi siklni to'xtatadimi?", ["Yo'q", "Ha", "Faqat while'da", "Faqat for'da"], "O'zi turgan siklni."),
            ("Raqam va element birga kerak. Eng toza usul?", ["`enumerate`", "`range(len())`", "`while`", "`zip`"], "Aynan shu uchun."),
        ],
    },
]

HOMEWORK = [
    "1) `sonni_top.py`: dastur son \"o'ylaydi\" (`sir = 42`). Foydalanuvchi topguncha so'rasin, har safar \"kattaroq\"/\"kichikroq\" desin, oxirida nechta urinish bo'lganini chiqarsin.",
    "2) 1 dan 50 gacha: 3 ga bo'linsa `Fizz`, 5 ga bo'linsa `Buzz`, ikkalasiga bo'linsa `FizzBuzz`, bo'lmasa sonning o'zi chiqsin.",
    "3) Foydalanuvchi kiritgan `n` uchun shakl (n = 4 da):\n1\n1 2\n1 2 3\n1 2 3 4",
    "4) Ikki ro'yxat bering: mahsulotlar va narxlar. `zip` va `enumerate` bilan raqamlangan narxlar jadvalini chiqaring, oxirida jamini yozing.",
]

EXTRA = [
    ("`for i in range(0, 10, 3)` sonlari?", ["0, 3, 6, 9", "0, 3, 6", "3, 6, 9", "0, 3, 6, 9, 12"], "10 kirmaydi."),
    ("`n = 5; while n > 0: n -= 2` dan keyin `n`?", ["-1", "0", "1", "-2"], "5 → 3 → 1 → -1."),
    ("Sikl `break` bilan tugasa, `else` bloki?", ["Bajarilmaydi", "Bajariladi", "Ikki marta", "Xato"], "Faqat `break` siz."),
    ("`for s in r[:]` da `r[:]` nima uchun?", ["Nusxa bo'ylab yurish uchun", "Tezlik uchun", "Teskari yurish uchun", "Majburiy"], "Aslini o'zgartirsa bo'ladi."),
    ("`sum(range(1, 4))`?", ["6", "10", "3", "4"], "1 + 2 + 3."),
    ("`while (x := f()) > 0:` da `:=`?", ["Natijani nomlab, darrov tekshiradi", "Tenglikni tekshiradi", "Xato", "x ni o'chiradi"], "Walrus."),
]
