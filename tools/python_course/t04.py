"""4-mavzu: Tur o'zgartirish.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 5- va 9-boblari (truth values, None, decimal) bilan solishtirilgan.
"""

STYLE = 2

TOPIC = {
    "id": 4,
    "group": "1-daraja: Asoslar",
    "title": "Tur o'zgartirish",
    "emoji": "🔄",
    "description": "int(), float(), str(), bool(), har bir qiymatning rost/yolg'onligi va kasr sonlar bilan aniq hisoblash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 4.1
    {
        "id": "4.1",
        "title": "Son va matn o'rtasida aylantirish",
        "body": [
            ("life", "Do'kondagi narx yorlig'ida \"12000\" deb yozilgan — bu shunchaki yozuv. Kassir uni kalkulyatorga kiritganda u **songa** aylanadi va u bilan hisoblash mumkin bo'ladi. "
                     "Dasturda ham shunday: `input()` dan kelgan matnni hisoblash uchun songa, sonni esa gapga qo'shish uchun matnga aylantirish kerak bo'ladi."),
            ("p", "Bir turdagi qiymatdan boshqa turdagi qiymat yasash **tur o'zgartirish** deyiladi. Buning uchun tur nomlari bilan bir xil nomli funksiyalar ishlatiladi:"),
            ("table", [
                ["Funksiya", "Nimaga aylantiradi", "Misol", "Natija"],
                ["`int()`", "Butun son", "`int(\"42\")`", "`42`"],
                ["`float()`", "Kasr son", "`float(\"3.5\")`", "`3.5`"],
                ["`str()`", "Matn", "`str(42)`", "`\"42\"`"],
                ["`bool()`", "Rost/yolg'on", "`bool(0)`", "`False`"],
            ]),
            ("tip", "Bu funksiyalar asl qiymatni o'zgartirmaydi — ular **yangi** qiymat yasab qaytaradi. `int(matn)` dan keyin ham `matn` matnligicha qoladi."),
            ("h", "Matndan songa"),
            ("code", {
                "code": 'a = int("25")\nb = float("2.5")\nc = int("  7  ")\nprint(a + 1, b * 2, c)',
                "out": "26 5.0 7",
                "lines": [(1, "`\"25\"` matnidan 25 butun soni yasaldi — endi u bilan hisoblash mumkin: 25 + 1 = 26."),
                          (3, "Matn boshidagi va oxiridagi bo'sh joylar xalaqit bermaydi — `int()` ularni o'zi e'tiborsiz qoldiradi. Foydalanuvchi bexosdan bo'sh joy qo'ysa ham dastur ishlaydi.")],
            }),
            ("h", "Qachon xato beradi?"),
            ("p", "`int()` faqat **butun son** yozilgan matnni tushunadi. Nuqta, vergul yoki harf bo'lsa — `ValueError` (\"noto'g'ri qiymat\"):"),
            ("code", {
                "code": 'print(int("12.5"))',
                "error": "ValueError: invalid literal for int() with base 10: '12.5'",
                "lines": [(1, "Matnda kasr son yozilgan. `int()` \"kasr qismini o'zim tashlab yuboraymi?\" deb taxmin qilmaydi — aniq bo'lmagan holatda xato beradi.")],
            }),
            ("p", "Kasr son yozilgan matndan butun son kerak bo'lsa, ikki qadam qilinadi — avval `float`, keyin `int`:"),
            ("code", {
                "code": 'narx = "12.7"\nbutun = int(float(narx))\nprint(butun)',
                "out": "12",
                "lines": [(2, "Ichkaridan tashqariga o'qiymiz: `float(\"12.7\")` → 12.7, keyin `int(12.7)` → 12. `int()` kasr qismni yaxlitlamaydi, shunchaki kesadi.")],
            }),
            ("warn", "O'zbekistonda kasr qism ko'pincha **vergul** bilan yoziladi: `3,5`. Python esa faqat nuqtani tushunadi, shuning uchun `float(\"3,5\")` xato beradi. "
                     "Foydalanuvchidan kasr son so'rasangiz, avval vergulni nuqtaga almashtiring: `kirish.replace(\",\", \".\")` (bu metod 5.3-darsda)."),
            ("h", "Sondan matnga: str()"),
            ("p", "2.4-darsda ko'rganimizdek, matnga son qo'shib bo'lmaydi. Sonni avval matnga aylantirish yoki f-string ishlatish kerak:"),
            ("code", {
                "code": 'yosh = 15\nxabar = "Men " + str(yosh) + " yoshdaman"\nprint(xabar)\nprint(f"Men {yosh} yoshdaman")',
                "out": "Men 15 yoshdaman\nMen 15 yoshdaman",
                "lines": [(2, "`str(15)` → `\"15\"`. Endi uchala qism ham matn, ularni `+` bilan yopishtirish mumkin."),
                          (4, "Xuddi shu natija f-string bilan — `str()` siz va qisqaroq. Odatda shu usul afzal.")],
            }),
            ("h", "Boshqa sanoq tizimlari"),
            ("p", "`int()` ga ikkinchi argument sifatida sanoq asosini berish mumkin. Bu ikkilik (kompyuter ichki tili) yoki o'n oltilik (masalan, ranglar kodi `#ff0000`) sonlar bilan ishlashda kerak bo'ladi:"),
            ("code", {
                "code": 'print(int("1010", 2))\nprint(int("ff", 16))\nprint(bin(10), hex(255))',
                "out": "10\n255\n0b1010 0xff",
                "lines": [(1, "`\"1010\"` ikkilik tizimda yozilgan deb o'qiladi: 1·8 + 0·4 + 1·2 + 0·1 = 10."),
                          (2, "O'n oltilik tizimda `f` = 15, demak `ff` = 15·16 + 15 = 255."),
                          (3, "Teskari yo'nalish: sondan ikkilik va o'n oltilik yozuvga. `0b` va `0x` — \"bu ikkilik / o'n oltilik son\" degan belgi.")],
            }),
            ("summary", [
                "`int()`, `float()`, `str()`, `bool()` — yangi turdagi qiymat yasaydi, asl qiymat o'zgarmaydi.",
                "`int(\"12.5\")` — xato; `int(float(\"12.5\"))` — 12 (kasr qism kesiladi).",
                "`int()` chetdagi bo'sh joylarni e'tiborsiz qoldiradi, lekin vergulni tushunmaydi.",
                "Son + matn uchun `str()` yoki (afzalroq) f-string.",
                "`int(\"1010\", 2)` — boshqa sanoq tizimidan o'girish.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(int(\"8\") * 2)`", ["16"], 'print(int("8") * 2)'),
            ("Natija nima? `print(str(8) * 2)`", ["88"], "print(str(8) * 2)"),
            ("Natija nima? `print(int(float(\"9.99\")))`", ["9"], 'print(int(float("9.99")))'),
            ("Natija nima? `print(int(\"111\", 2))`", ["7"], 'print(int("111", 2))'),
        ],
        "quiz": [
            ("`int(\"30\") + 5` natijasi?", ["35", "305", "Xato", "\"35\""], "Matn songa aylanib, keyin qo'shiladi."),
            ("`int(\"4.0\")` nima beradi?", ["ValueError", "4", "4.0", "None"], "`int()` nuqtali matnni qabul qilmaydi."),
            ("`float(\"2,5\")` nima beradi?", ["ValueError", "2.5", "25.0", "2"], "Python kasr qismni faqat nuqta bilan tushunadi."),
            ("`str(3.0)` natijasi?", ["`\"3.0\"`", "`\"3\"`", "`3`", "`3.0`"], "Kasr son matnga shundayligicha aylanadi."),
            ("`int(\"  15 \")` natijasi?", ["15", "ValueError", "\"15\"", "0"], "Chetdagi bo'sh joylar e'tiborsiz qoldiriladi."),
            ("Matndagi `\"7.9\"` ni butun 7 ga qanday aylantiramiz?", ["`int(float(\"7.9\"))`", "`int(\"7.9\")`", "`float(int(\"7.9\"))`", "`round(\"7.9\")`"],
             "Avval kasr songa, keyin butun songa."),
            ("`int(\"ff\", 16)` natijasi?", ["255", "15", "ff", "ValueError"], "O'n oltilik tizimda ff = 15·16 + 15 = 255."),
        ],
    },
    # ------------------------------------------------------------------ 4.2
    {
        "id": "4.2",
        "title": "Har qanday qiymat rost yoki yolg'on",
        "body": [
            ("p", "Python'da faqat `True` va `False` emas, **har qanday qiymat** rost yoki yolg'on hisoblanadi. Bu keyingi mavzudagi shartlarda (`if`) juda qulay: "
                  "masalan, \"matn bo'sh emasmi?\" deb alohida solishtirish shart bo'lmaydi."),
            ("h", "Qoida juda sodda"),
            ("list", [
                "**Sonlar**: nol — yolg'on, noldan farqli har qanday son — rost.",
                "**Matn va to'plamlar** (ro'yxat, lug'at va h.k.): bo'sh — yolg'on, ichida biror narsa bo'lsa — rost.",
                "**`None`** — har doim yolg'on.",
            ]),
            ("p", "Yolg'on hisoblanadigan qiymatlarni inglizcha *falsy*, rost hisoblanadiganlarni *truthy* deyishadi. Har qanday qiymatni `bool()` bilan tekshirish mumkin:"),
            ("code", {
                "code": 'print(bool(0), bool(-3))\nprint(bool(""), bool(" "))\nprint(bool("0"), bool("False"))\nprint(bool(None), bool([]))',
                "out": "False True\nFalse True\nTrue True\nFalse False",
                "lines": [(1, "Nol — yolg'on. −3 noldan farqli, shuning uchun rost (ishorasi muhim emas)."),
                          (2, "Bo'sh matn — yolg'on. Bitta bo'sh joy ham belgi, demak matn bo'sh emas — rost."),
                          (3, "Diqqat! `\"0\"` va `\"False\"` — bo'sh bo'lmagan matnlar, shuning uchun rost. Python matn ichida nima yozilganiga qaramaydi, faqat bo'sh-bo'sh emasligiga qaraydi."),
                          (4, "`None` va bo'sh ro'yxat `[]` — yolg'on.")],
            }),
            ("warn", "`bool(\"False\")` — `True`! Foydalanuvchi \"yo'q\" yoki \"False\" deb yozsa ham, bu bo'sh bo'lmagan matn. Javobni tekshirishda matnni aniq solishtiring: `javob == \"ha\"`."),
            ("h", "and va or aslida nima qaytaradi"),
            ("p", "3-mavzuda `and` va `or` ni rost/yolg'on bilan ishlatdik. Aslida ular `True` yoki `False` emas, **operandlardan birining o'zini** qaytaradi:"),
            ("list", [
                "`a or b` — `a` rost bo'lsa `a` ni qaytaradi; aks holda `b` ni (qanday bo'lishidan qat'i nazar).",
                "`a and b` — `a` yolg'on bo'lsa `a` ni qaytaradi; aks holda `b` ni.",
            ]),
            ("code", {
                "code": 'print("" or "Mehmon")\nprint("Ali" or "Mehmon")\nprint(0 and 5)\nprint(3 and 5)',
                "out": "Mehmon\nAli\n0\n5",
                "lines": [(1, "Bo'sh matn yolg'on, shuning uchun `or` ikkinchi qiymatga o'tadi va uni qaytaradi."),
                          (2, "`\"Ali\"` rost — `or` uni darhol qaytaradi, ikkinchisiga qaramaydi ham."),
                          (3, "0 yolg'on — `and` uchun natija shu yerda aniq, shuning uchun 0 ning o'zi qaytadi."),
                          (4, "3 rost — `and` natijani ikkinchi qiymat hal qiladi, demak 5 qaytadi.")],
            }),
            ("h", "Amaliy foydasi: standart qiymat"),
            ("code", {
                "code": 'ism = input("Ismingiz (bo\'sh qoldirsa ham bo\'ladi): ")\nism = ism or "Mehmon"\nprint(f"Xush kelibsiz, {ism}!")',
                "stdin": [""],
                "out": "Ismingiz (bo'sh qoldirsa ham bo'ladi): \nXush kelibsiz, Mehmon!",
                "hide": False,
                "lines": [(1, "Foydalanuvchi hech narsa yozmay Enter bosdi — `ism` bo'sh matn bo'ldi."),
                          (2, "Bo'sh matn yolg'on, shuning uchun `or` `\"Mehmon\"` ni qaytaradi. Agar ism kiritilganida, o'sha ism qolardi.")],
            }),
            ("tip", "Bu usul qisqa, lekin ehtiyot bo'ling: agar `0` ham to'g'ri javob bo'lishi mumkin bo'lsa (masalan, test bali), `ball or 10` nolni ham 10 ga almashtirib yuboradi — chunki 0 yolg'on."),
            ("h", "True va False — aslida 1 va 0"),
            ("code", {
                "code": 'javoblar = True + False + True + True\nprint(javoblar)\nprint(int(True), float(False))',
                "out": "3\n1 0.0",
                "lines": [(1, "2.5-darsdan eslang: `True` 1 ga, `False` 0 ga teng ishlaydi. Shuning uchun rost javoblarni shunchaki qo'shib sanash mumkin."),
                          (3, "Aniq aylantirish: `True` → 1, `False` → 0.0.")],
            }),
            ("summary", [
                "Yolg'on: `0`, `0.0`, `\"\"`, `None`, `False`, bo'sh to'plamlar. Qolgan hamma narsa rost.",
                "`bool(\"0\")` va `bool(\"False\")` — `True`: matnning mazmuni emas, bo'shligi muhim.",
                "`a or b` — birinchi rost qiymatni (yoki oxirgisini), `a and b` — birinchi yolg'on qiymatni (yoki oxirgisini) qaytaradi.",
                "`ism or \"Mehmon\"` — standart qiymat berish usuli; 0 ham to'g'ri javob bo'lsa ehtiyot bo'ling.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(bool(\"\"))`", ["False"], 'print(bool(""))'),
            ("Natija nima? `print(bool(\"0\"))`", ["True"], 'print(bool("0"))'),
            ("Natija nima? `print(None or \"yo'q\")`", ["yo'q"], "print(None or \"yo'q\")"),
            ("Natija nima? `print(7 and 0)`", ["0"], "print(7 and 0)"),
        ],
        "quiz": [
            ("Qaysi qiymat yolg'on hisoblanadi?", ["`0.0`", "`\"0\"`", "`-1`", "`\" \"`"], "Nol (kasr ko'rinishida ham) — yolg'on."),
            ("`bool(\"False\")` natijasi?", ["True", "False", "None", "Xato"], "Bo'sh bo'lmagan har qanday matn — rost."),
            ("`\"\" or \"standart\"` natijasi?", ["\"standart\"", "\"\"", "True", "False"], "Birinchisi yolg'on, shuning uchun ikkinchisi qaytadi."),
            ("`5 and 10` natijasi?", ["10", "5", "True", "15"], "`5` rost — `and` ikkinchi qiymatni qaytaradi."),
            ("`bool([])` natijasi?", ["False", "True", "[]", "Xato"], "Bo'sh ro'yxat — yolg'on."),
            ("`ball = 0` bo'lsa, `ball or 10` natijasi?", ["10", "0", "False", "Xato"], "0 yolg'on, shuning uchun 10 olinadi — bu ba'zan kutilmagan xatoga olib keladi."),
            ("`True + True + True` natijasi?", ["3", "True", "TrueTrueTrue", "1"], "Har bir `True` 1 ga teng."),
        ],
    },
    # ------------------------------------------------------------------ 4.3
    {
        "id": "4.3",
        "title": "Kasr sonlar: yaxlitlash va aniq hisoblash",
        "body": [
            ("p", "2.3-darsda `0.1 + 0.2` aniq 0.3 bermasligini ko'rdik: kasr sonlar kompyuter xotirasida cheklangan miqdordagi bitlarda saqlanadi va ba'zi qiymatlar faqat taxminiy ifodalanadi. "
                  "Endi bu bilan amalda qanday ishlashni o'rganamiz. Uch xil vaziyat bor: natijani chiroyli **ko'rsatish**, **pul** kabi aniq hisob va kasr sonlarni **taqqoslash**."),
            ("h", "1. Ko'rsatish: f-string formati"),
            ("p", "Ko'p hollarda qiymatni o'zgartirish shart emas — uni faqat chiroyli ko'rsatish kerak. f-string'da `{}` ichida ikki nuqtadan keyin format yoziladi: `:.2f` — \"2 ta kasr xona bilan\":"),
            ("code", {
                "code": 'narx = 1234.5678\nprint(f"{narx:.2f}")\nprint(f"{narx:.0f}")\nprint(f"{narx:,.2f}")\nprint(f"{0.256:.1%}")',
                "out": "1234.57\n1235\n1,234.57\n25.6%",
                "lines": [(2, "2 xonagacha yaxlitlab ko'rsatadi. `narx` ning o'zi o'zgarmaydi — f-string yangi matn yasaydi."),
                          (3, "`.0f` — kasr xonasiz, butun songacha yaxlitlab."),
                          (4, "Vergul — minglar orasiga ajratgich qo'yadi, katta summalarni o'qish oson bo'ladi."),
                          (5, "`%` — sonni 100 ga ko'paytirib, foiz belgisi bilan ko'rsatadi.")],
            }),
            ("h", "round() ning nozik joylari"),
            ("code", {
                "code": 'print(round(2.5), round(3.5))\nprint(round(2.675, 2))',
                "out": "2 4\n2.67",
                "lines": [(1, "Aynan o'rtadagi qiymatlar juft tomonga yaxlitlanadi (2.3-dars): 2.5 → 2, 3.5 → 4."),
                          (2, "Kutilgan 2.68 emas! Sababi — 2.675 xotirada aslida 2.67499999... bo'lib saqlanadi, ya'ni o'rtadan biroz kichik. Bu `round` xatosi emas, kasr sonlarning tabiati.")],
            }),
            ("h", "2. Pul: float'ga ishonmang"),
            ("p", "Bir marta 0.0000000001 xato sezilmaydi. Lekin minglab to'lovlarda bunday xatolar yig'ilib, so'mlarga aylanishi mumkin. Shuning uchun pul bilan ishlashda ikki ishonchli usul bor."),
            ("h3", "Usul A: tiyinlarda butun son"),
            ("code", {
                "code": 'narx_tiyin = 1990\nsoni = 3\njami = narx_tiyin * soni\nprint(jami // 100, "so\'m", jami % 100, "tiyin")',
                "out": "59 so'm 70 tiyin",
                "lines": [(1, "19 so'm 90 tiyinni butun son — 1990 tiyin sifatida saqlaymiz. Butun sonlar xotirada doim aniq."),
                          (3, "Butun sonlarni ko'paytirish hech qachon taxminiy natija bermaydi."),
                          (4, "Faqat ko'rsatishda `//` va `%` yordamida so'm va tiyinga ajratamiz (3.1-dars).")],
            }),
            ("h3", "Usul B: decimal moduli"),
            ("p", "`decimal` — Python bilan birga keladigan modul. U o'nli kasrlarni xuddi qog'ozda hisoblagandek aniq hisoblaydi:"),
            ("code", {
                "code": 'from decimal import Decimal\na = Decimal("0.1")\nb = Decimal("0.2")\nprint(a + b)\nprint(a + b == Decimal("0.3"))',
                "out": "0.3\nTrue",
                "lines": [(1, "`decimal` modulidan `Decimal` turini olamiz (import 18-mavzuda batafsil)."),
                          (2, "Qiymat **matn** ko'rinishida beriladi — shunda u kiritilganidek aniq saqlanadi."),
                          (4, "Natija aniq 0.3 — Decimal sonlarni ikkilik emas, o'nli ko'rinishda saqlaydi."),
                          (5, "Shuning uchun taqqoslash ham kutilganidek `True` beradi.")],
            }),
            ("warn", "`Decimal(0.1)` (qo'shtirnoqsiz) yozmang: bunda avval taxminiy `float` 0.1 yaratiladi va uning barcha \"dumlari\" bilan Decimal'ga ko'chadi. Doim `Decimal(\"0.1\")`."),
            ("tip", "Yana bir modul bor — `fractions`. U oddiy kasrlarni aniq saqlaydi: `Fraction(1, 3)` — aynan uchdan bir. Matematik masalalarda qulay."),
            ("h", "3. Kasr sonlarni taqqoslash"),
            ("p", "Agar `float` bilan ishlash shart bo'lsa, ikki sonni `==` bilan emas, \"bir-biriga juda yaqinmi?\" deb solishtiring:"),
            ("code", {
                "code": 'import math\nx = 0.1 + 0.2\nprint(x == 0.3)\nprint(math.isclose(x, 0.3))\nprint(round(x, 2) == 0.3)',
                "out": "False\nTrue\nTrue",
                "lines": [(1, "`math` — matematik funksiyalar moduli."),
                          (3, "To'g'ridan-to'g'ri taqqoslash — `False`."),
                          (4, "`math.isclose` — ikki son juda kichik farq bilan teng bo'lsa `True` qaytaradi. Kasr sonlarni solishtirishning eng to'g'ri usuli."),
                          (5, "Yana bir yo'l — ikkalasini bir xil xonagacha yaxlitlab solishtirish.")],
            }),
            ("summary", [
                "Ko'rsatish uchun: `f\"{x:.2f}\"`, minglar uchun `f\"{x:,.2f}\"`, foiz uchun `f\"{x:.1%}\"` — asl qiymat o'zgarmaydi.",
                "`round()` o'rtadagi qiymatni juft tomonga yaxlitlaydi; kasr sonlar tabiati tufayli kutilmagan natija bo'lishi mumkin.",
                "Pul uchun: tiyinlarda `int` yoki `Decimal(\"...\")` (matn bilan!).",
                "Kasr sonlarni `math.isclose()` bilan taqqoslang.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(f\"{3.14159:.2f}\")`", ["3.14"], 'print(f"{3.14159:.2f}")'),
            ("Natija nima? `print(f\"{1500000:,}\")`", ["1,500,000"], 'print(f"{1500000:,}")'),
            ("Natija nima? `print(f\"{0.5:.0%}\")`", ["50%"], 'print(f"{0.5:.0%}")'),
            ("O'nli kasrlarni aniq hisoblash uchun qaysi moduldan foydalaniladi?", ["decimal"]),
        ],
        "quiz": [
            ("`f\"{7.456:.1f}\"` natijasi?", ["7.5", "7.4", "7.456", "7"], "Bir xonagacha yaxlitlanadi: 7.456 → 7.5."),
            ("`round(2.5)` natijasi?", ["2", "3", "2.5", "Xato"], "O'rtadagi qiymat juft songa yaxlitlanadi."),
            ("Pul hisobida eng ishonchli usul?", ["Tiyinlarda `int` yoki `Decimal(\"...\")`", "Oddiy `float`", "`round()` ni ko'p ishlatish", "Matn sifatida saqlab qo'shish"],
             "`float` kichik xatolarni to'playdi."),
            ("`Decimal(\"0.1\") + Decimal(\"0.2\")` natijasi?", ["0.3", "0.30000000000000004", "Xato", "0.12"], "Decimal o'nli kasrlarni aniq hisoblaydi."),
            ("`f\"{x:.2f}\"` dan keyin `x` o'zgaradimi?", ["Yo'q, faqat yangi matn yasaladi", "Ha, 2 xonaga yaxlitlanadi", "Ha, butun songa aylanadi", "x o'chib ketadi"],
             "f-string asl qiymatni o'zgartirmaydi."),
            ("Ikki `float` ni taqqoslashning xavfsiz usuli?", ["`math.isclose(a, b)`", "`a == b`", "`a is b`", "`str(a) == str(b)`"], "Kasr sonlar aniq teng bo'lmasligi mumkin."),
            ("Nega `Decimal(0.1)` emas, `Decimal(\"0.1\")` yoziladi?", ["Aks holda taxminiy float qiymat ko'chadi", "Qo'shtirnoqsiz SyntaxError", "Tezroq ishlaydi", "Farqi yo'q"],
             "Matn kiritilganidek aniq saqlanadi."),
        ],
    },
]

HOMEWORK = [
    "1) `kalkulyator.py`: foydalanuvchi ikki kasr son kiritadi (vergul bilan yozsa ham ishlashi uchun avval `.replace(\",\", \".\")` qiling). "
    "Yig'indi, ayirma, ko'paytma va bo'linmani 2 xonali aniqlikda (`:.2f`) chiqaring.",
    "2) Quyidagi qiymatlarning har biri rost yoki yolg'onligini oldin qog'ozda taxmin qiling, keyin `bool()` bilan tekshiring: "
    "`0`, `\"0\"`, `\"\"`, `\" \"`, `None`, `[]`, `[None]`, `0.0001`. Qaysilarida adashdingiz va nima uchun?",
    "3) Mahsulot narxi 19 990 so'm, soni 7 ta, chegirma 15%. Jami summani avval `float` bilan, keyin tiyinlarda `int` bilan hisoblang va ikkala natijani solishtiring.",
]

EXTRA = [
    ("`int(\"7\") + float(\"0.5\")` natijasi?", ["7.5", "70.5", "\"70.5\"", "Xato"], "Ikkalasi songa aylanib qo'shiladi."),
    ("Qaysi qiymat rost hisoblanadi?", ["`\"False\"`", "`0`", "`None`", "`\"\"`"], "Bo'sh bo'lmagan matn — rost."),
    ("`int(9.99)` natijasi?", ["9", "10", "9.99", "Xato"], "`int()` kasr qismni kesadi."),
    ("`f\"{2/3:.3f}\"` natijasi?", ["0.667", "0.666", "0.67", "2/3"], "Uch xonagacha yaxlitlanadi."),
    ("`None or 0 or \"x\"` natijasi?", ["\"x\"", "None", "0", "False"], "`or` birinchi rost qiymatni qaytaradi."),
    ("`str(10) + str(5)` natijasi?", ["\"105\"", "15", "\"15\"", "Xato"], "Ikki matn yopishtiriladi."),
]
