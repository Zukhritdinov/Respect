"""5-mavzu: Satrlar (str).

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 7-bobi bilan solishtirilgan.
Qo'shilgan: satr — o'zgarmas ketma-ketlik; "C:\\new" muammosi va 3.12+ dagi ogohlantirish;
raw satr teskari chiziq bilan tugay olmasligi; metodlar yangi satr qaytarishi; f-string — asosiy formatlash usuli.
"""

STYLE = 2

TOPIC = {
    "id": 5,
    "group": "1-daraja: Asoslar",
    "title": "Satrlar (str)",
    "emoji": "🔤",
    "description": "Indeks va kesish, satr metodlari, qidirish, split/join, tekshiruv metodlari va f-string formatlash.",
}

LESSONS = [
    # ------------------------------------------------------------------ 5.1
    {
        "id": "5.1",
        "title": "Indeks va kesish (slicing)",
        "body": [
            ("p", "Satr — bu belgilarning **tartiblangan ketma-ketligi**: har bir belgining o'z o'rni bor. Shu o'rin raqami bo'yicha istalgan belgini yoki satrning bir qismini olish mumkin."),
            ("life", "Poyezd vagonlari raqamlangan, va siz \"5-vagon\" deb aniq joyni topasiz. Satrdagi belgilar ham raqamlangan — faqat raqamlash **0 dan** boshlanadi."),
            ("h", "Indeks: bitta belgini olish"),
            ("html", '<table><tr><th>Belgi</th><td><b>P</b></td><td><b>y</b></td><td><b>t</b></td><td><b>h</b></td><td><b>o</b></td><td><b>n</b></td></tr>'
                     '<tr><th>Indeks</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>'
                     '<tr><th>Manfiy indeks</th><td>-6</td><td>-5</td><td>-4</td><td>-3</td><td>-2</td><td>-1</td></tr></table>'),
            ("code", {
                "code": 's = "Python"\nprint(s[0])\nprint(s[3])\nprint(s[-1])\nprint(len(s))',
                "out": "P\nh\nn\n6",
                "lines": [(2, "Birinchi belgi 0-indeksda turadi. Indeks — \"boshidan necha qadam\" degani, birinchi belgigacha esa 0 qadam."),
                          (4, "Manfiy indeks oxiridan sanaydi: −1 — oxirgi belgi. Uzunligini bilmasak ham oxirgi belgini olish mumkin."),
                          (5, "Uzunligi 6, demak oxirgi musbat indeks 5 (= 6 − 1).")],
            }),
            ("code", {
                "code": 's = "Python"\nprint(s[6])',
                "error": "IndexError: string index out of range",
                "lines": [(2, "6-indeks yo'q (0 dan 5 gacha bor) — `IndexError` (\"indeks chegaradan tashqarida\").")],
            }),
            ("h", "Kesish: s[boshi:oxiri]"),
            ("p", "Satrning bir qismini olish uchun `s[boshi:oxiri]` yoziladi. Muhim qoida: **boshi kiradi, oxiri kirmaydi**. "
                  "Buni \"indekslar belgilar *orasida* turadi\" deb tasavvur qilish oson: `s[0:2]` — 0-chiziqdan 2-chiziqqacha bo'lgan qism. "
                  "Boshi tashlab ketilsa — satr boshidan, oxiri tashlab ketilsa — oxirigacha olinadi:"),
            ("code", {
                "code": 's = "Python"\nprint(s[0:2])\nprint(s[2:5])\nprint(s[:3])\nprint(s[3:])\nprint(s[-3:])',
                "out": "Py\ntho\nPyt\nhon\nhon",
                "lines": [(2, "0 va 1-indekslar; 2-indeks (t) kirmaydi."),
                          (4, "Boshidan 3 ta belgi — `s[0:3]` ning qisqa yozuvi."),
                          (5, "Oxiri yozilmagan — 3-indeksdan satr oxirigacha olinadi."),
                          (6, "Oxirgi 3 ta belgi: −3 dan oxirigacha.")],
            }),
            ("tip", "`s[:n]` — birinchi `n` ta belgi, `s[-n:]` — oxirgi `n` ta belgi. Bu ikki yozuvni yodlab oling — ular juda tez-tez kerak bo'ladi."),
            ("h", "Qadam: s[boshi:oxiri:qadam]"),
            ("code", {
                "code": 's = "Python"\nprint(s[::2])\nprint(s[::-1])\nraqam = "998901234567"\nprint("***" + raqam[-4:])',
                "out": "Pto\nnohtyP\n***4567",
                "lines": [(2, "Uchinchi qiymat — qadam: har 2-belgi olinadi (P, t, o)."),
                          (3, "Manfiy qadam oxiridan boshiga qarab yuradi — satr teskari aylanadi. Python'da matnni teskari qilishning eng qisqa usuli."),
                          (5, "Telefon yoki karta raqamining faqat oxirgi 4 raqamini ko'rsatish — kesishning hayotiy qo'llanilishi.")],
            }),
            ("tip", "Kesishda chegaradan chiqish xato bermaydi: `\"abc\"[1:100]` → `\"bc\"`. Faqat bitta belgini olishda (`s[100]`) xato chiqadi."),
            ("h", "Satrni o'zgartirib bo'lmaydi"),
            ("p", "Satr — **o'zgarmas** (immutable) tur: yaratilgandan keyin uning ichidagi belgini almashtirib bo'lmaydi. \"O'zgartirish\" kerak bo'lsa, yangi satr yasab, uni o'sha nomga bog'laymiz:"),
            ("code", {
                "code": 's = "olma"\ns = "O" + s[1:]\nprint(s)\ns[0] = "o"',
                "out": "Olma",
                "error": "TypeError: 'str' object does not support item assignment",
                "lines": [(2, "Yangi satr yasaymiz: `\"O\"` + `\"lma\"`. Eski `\"olma\"` o'zgarmadi — `s` nomi shunchaki yangi satrga bog'landi (2.1-dars)."),
                          (4, "Satr ichidagi belgini to'g'ridan-to'g'ri almashtirish — `TypeError`.")],
            }),
            ("summary", [
                "Satr — tartiblangan belgilar ketma-ketligi; indeks 0 dan, `s[-1]` — oxirgi belgi.",
                "`s[a:b]` — a dan b gacha (b kirmaydi); `s[:n]` — boshidan n ta, `s[-n:]` — oxiridan n ta.",
                "`s[::-1]` — teskari satr.",
                "Mavjud bo'lmagan indeks — `IndexError`; kesishda esa xato bo'lmaydi.",
                "Satr o'zgarmas: `s[0] = ...` mumkin emas, yangi satr yasaladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"Toshkent\"[0])`", ["T"], 'print("Toshkent"[0])'),
            ("Natija nima? `print(\"Toshkent\"[-1])`", ["t"], 'print("Toshkent"[-1])'),
            ("Natija nima? `print(\"Toshkent\"[:4])`", ["Tosh"], 'print("Toshkent"[:4])'),
            ("Natija nima? `print(\"abc\"[::-1])`", ["cba"], 'print("abc"[::-1])'),
        ],
        "quiz": [
            ("`\"Salom\"[1]` natijasi?", ["a", "S", "l", "Xato"], "Indeks 0 dan boshlanadi: S=0, a=1."),
            ("`\"Salom\"[-2]` natijasi?", ["o", "m", "l", "a"], "−1 — m, −2 — o."),
            ("`\"Salom\"[1:3]` natijasi?", ["al", "alo", "Sa", "lo"], "1 va 2-indekslar; 3 kirmaydi."),
            ("`\"abc\"[5]` nima beradi?", ["IndexError", "Bo'sh matn", "c", "None"], "Bunday indeks yo'q."),
            ("`\"abc\"[1:10]` nima beradi?", ["\"bc\"", "IndexError", "\"abc\"", "\"\""], "Kesishda chegaradan chiqish xato emas."),
            ("Matnni teskari aylantirish usuli?", ["`s[::-1]`", "`s[-1]`", "`s[-1:]`", "`s.reverse()`"], "Qadam −1 bilan kesish; satrlarda `reverse()` metodi yo'q."),
            ("`s = \"kit\"; s[0] = \"K\"` nima beradi?", ["TypeError", "\"Kit\"", "\"K\"", "Hech narsa"], "Satr o'zgarmas tur."),
            ("Matnning oxirgi 3 belgisini olish?", ["`s[-3:]`", "`s[:-3]`", "`s[3:]`", "`s[-3]`"], "`s[-3]` — faqat bitta belgi."),
        ],
    },
    # ------------------------------------------------------------------ 5.2
    {
        "id": "5.2",
        "title": "Harf registri va tozalash metodlari",
        "body": [
            ("p", "**Metod** — ma'lum bir turga tegishli funksiya. U qiymatdan keyin nuqta qo'yib chaqiriladi: `matn.upper()`. Satrlarda o'nlab metod bor. "
                  "Esda tuting: satr o'zgarmas bo'lgani uchun satr metodlari asl matnni **o'zgartirmaydi** — ular doim **yangi satr qaytaradi**."),
            ("h", "Harflarni katta-kichik qilish"),
            ("table", [
                ["Metod", "Vazifasi", "`\"salom DUNYO\"` uchun natija"],
                ["`upper()`", "Hammasi katta", "`\"SALOM DUNYO\"`"],
                ["`lower()`", "Hammasi kichik", "`\"salom dunyo\"`"],
                ["`capitalize()`", "Faqat birinchi harf katta, qolgani kichik", "`\"Salom dunyo\"`"],
                ["`title()`", "Har so'zning bosh harfi katta", "`\"Salom Dunyo\"`"],
                ["`swapcase()`", "Katta↔kichik almashadi", "`\"SALOM dunyo\"`"],
            ]),
            ("code", {
                "code": 'ism = "ali valiyev"\nprint(ism.title())\nprint(ism)\nism = ism.title()\nprint(ism)',
                "out": "Ali Valiyev\nali valiyev\nAli Valiyev",
                "lines": [(2, "`title()` yangi satr qaytaradi va biz uni darhol chiqaramiz."),
                          (3, "Asl `ism` o'zgarmagan! Yangi satr hech qayerga saqlanmadi."),
                          (4, "O'zgarish kerak bo'lsa — natijani qaytadan o'sha nomga bog'laymiz.")],
            }),
            ("warn", "`ism.upper()` deb yozib, natijani hech qayerga saqlamasangiz — hech narsa o'zgarmaydi. Bu yangi boshlovchilarning eng ko'p uchraydigan xatolaridan biri."),
            ("h", "Katta-kichik harfni hisobga olmay solishtirish"),
            ("p", "Foydalanuvchi \"Ha\", \"HA\" yoki \"ha\" deb yozishi mumkin. Ularni bir xil deb hisoblash uchun ikkala tomonni bir xil registrga keltirib solishtiramiz:"),
            ("code", {
                "code": 'javob = "HA"\nprint(javob == "ha")\nprint(javob.lower() == "ha")\nprint("Straße".casefold() == "STRASSE".casefold())',
                "out": "False\nTrue\nTrue",
                "lines": [(2, "To'g'ridan-to'g'ri solishtirish — `False`, chunki \"H\" va \"h\" har xil belgilar."),
                          (3, "Avval kichik harfga keltiramiz, keyin solishtiramiz — endi `True`."),
                          (4, "`casefold()` — `lower()` ning kuchliroq varianti: ba'zi tillardagi maxsus harflarni ham to'g'ri keltiradi (nemischa ß → ss). Solishtirish uchun eng ishonchli tanlov.")],
            }),
            ("h", "Bo'sh joylarni tozalash"),
            ("p", "Foydalanuvchi ko'pincha bexosdan matn boshida yoki oxirida bo'sh joy qoldiradi — natijada `\"ali@mail.uz \"` va `\"ali@mail.uz\"` har xil bo'lib qoladi. `strip()` ularni olib tashlaydi:"),
            ("code", {
                "code": 'kirish = "   ali@mail.uz  "\nprint("[" + kirish.strip() + "]")\nprint("[" + kirish.lstrip() + "]")\nprint("[" + kirish.rstrip() + "]")\nprint("***narx***".strip("*"))',
                "out": "[ali@mail.uz]\n[ali@mail.uz  ]\n[   ali@mail.uz]\nnarx",
                "lines": [(2, "`strip()` ikkala tomondan tozalaydi. Kvadrat qavslar bo'sh joylar qayerda qolganini ko'rish uchun qo'yilgan."),
                          (3, "`lstrip()` — faqat chapdan (inglizcha *left*)."),
                          (4, "`rstrip()` — faqat o'ngdan (*right*)."),
                          (5, "Qavs ichida qaysi belgilarni olib tashlashni ko'rsatish mumkin — bu yerda yulduzchalar.")],
            }),
            ("tip", "`strip()` faqat **chetlardagi** bo'sh joylarni oladi, o'rtadagilar qoladi: `\"  a  b  \".strip()` → `\"a  b\"`. O'rtadagilarni tozalash usulini 5.4-darsda ko'ramiz."),
            ("h", "Metodlarni zanjir qilish"),
            ("code", {
                "code": 'email = "  Ali.Valiyev@Mail.UZ "\ntoza = email.strip().lower()\nprint(toza)',
                "out": "ali.valiyev@mail.uz",
                "lines": [(2, "Chapdan o'ngga bajariladi: avval `strip()` yangi satr qaytaradi, keyin o'sha yangi satrga `lower()` qo'llanadi. Natija — bir xil ko'rinishdagi toza email, uni bazada saqlash yoki solishtirish mumkin.")],
            }),
            ("summary", [
                "Satr metodlari yangi satr qaytaradi; asl satr o'zgarmaydi — natijani saqlang.",
                "`upper`, `lower`, `capitalize`, `title`, `swapcase`; solishtirish uchun `casefold`.",
                "`strip`, `lstrip`, `rstrip` — chetdagi bo'sh joy yoki ko'rsatilgan belgilarni oladi.",
                "Zanjir: `s.strip().lower()` — chapdan o'ngga bajariladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"python\".upper())`", ["PYTHON"], 'print("python".upper())'),
            ("Natija nima? `print(\"samarqand shahri\".title())`", ["Samarqand Shahri"], 'print("samarqand shahri".title())'),
            ("Natija nima? `print(\"--ok--\".strip(\"-\"))`", ["ok"], 'print("--ok--".strip("-"))'),
            ("Natija nima? `print(\"AbC\".swapcase())`", ["aBc"], 'print("AbC".swapcase())'),
        ],
        "quiz": [
            ("`\"salom\".capitalize()` natijasi?", ["\"Salom\"", "\"SALOM\"", "\"salom\"", "\"SaLoM\""], "Faqat birinchi harf katta bo'ladi."),
            ("`s = \"ok\"; s.upper(); print(s)` nima chiqaradi?", ["ok", "OK", "Xato", "None"], "Natija saqlanmadi; asl satr o'zgarmaydi."),
            ("`\"  a b  \".strip()` natijasi?", ["\"a b\"", "\"ab\"", "\"a b  \"", "\"  a b\""], "O'rtadagi bo'sh joy qoladi."),
            ("Foydalanuvchi `Ha`, `HA` yoki `ha` yozishi mumkin. Qanday tekshiramiz?", ["`javob.lower() == \"ha\"`", "`javob == \"ha\"`", "`javob.title() == \"ha\"`", "`javob.strip() == \"HA\"`"],
             "Avval bir xil registrga keltiramiz."),
            ("`\"xx5xx\".strip(\"x\")` natijasi?", ["\"5\"", "\"xx5\"", "\"5xx\"", "\"xx5xx\""], "Ikkala chetdan `x` lar olib tashlanadi."),
            ("`email.strip().lower()` qanday tartibda bajariladi?", ["Avval strip, keyin uning natijasiga lower", "Avval lower, keyin strip", "Bir vaqtda", "Faqat oxirgisi"],
             "Zanjir chapdan o'ngga."),
            ("`\"  X \".lstrip()` natijasi?", ["\"X \"", "\"  X\"", "\"X\"", "\" X \""], "Faqat chap tomon tozalanadi."),
        ],
    },
    # ------------------------------------------------------------------ 5.3
    {
        "id": "5.3",
        "title": "Qidirish va almashtirish",
        "body": [
            ("p", "Matn bilan ishlashda eng ko'p beriladigan savollar: \"falon so'z bormi?\", \"qayerda?\", \"necha marta?\" va \"buni bunga almashtir\". Har biri uchun tayyor vosita bor."),
            ("h", "Bormi? — in"),
            ("code", {
                "code": 'gap = "Men Python o\'rganyapman"\nprint("Python" in gap)\nprint("python" in gap)',
                "out": "True\nFalse",
                "lines": [(2, "`in` operatori (3.4-dars) satr ichida bo'lakni qidiradi."),
                          (3, "Topilmadi, chunki \"p\" va \"P\" har xil. Registrsiz qidirish uchun: `\"python\" in gap.lower()`.")],
            }),
            ("h", "Qayerda? — find() va index()"),
            ("code", {
                "code": 'manzil = "Toshkent, Chilonzor"\nprint(manzil.find(","))\nprint(manzil.find("Samarqand"))\nprint(manzil.index("C"))',
                "out": "8\n-1\n10",
                "lines": [(2, "Vergul birinchi marta 8-indeksda uchraydi — `find` shu indeksni qaytaradi."),
                          (3, "Topilmasa `find()` **−1** qaytaradi. Xato bermaydi, shuning uchun natijani tekshirish sizning vazifangiz."),
                          (4, "`index()` ham joyini topadi — farqi topilmaganda bilinadi.")],
            }),
            ("code", {
                "code": 'manzil = "Toshkent"\nprint(manzil.index("x"))',
                "error": "ValueError: substring not found",
                "lines": [(2, "`index()` topa olmasa `ValueError` beradi. Qaysi birini tanlash kerak? Bo'lak bo'lmasligi ham odatiy holat bo'lsa — `find`; albatta bo'lishi kerak bo'lsa — `index` (xato muammoni darhol ko'rsatadi).")],
            }),
            ("tip", "`rfind()` va `rindex()` — xuddi shunday, lekin **oxiridan** qidiradi va oxirgi uchragan joyni qaytaradi. Masalan, fayl kengaytmasini topishda: `nom.rfind(\".\")`."),
            ("h", "Necha marta? — count()"),
            ("code", {
                "code": 'soz = "banana"\nprint(soz.count("a"))\nprint(soz.count("an"))\nprint(soz.count("x"))',
                "out": "3\n2\n0",
                "lines": [(3, "Bo'laklar ham sanaladi: \"b-**an**-**an**-a\" — 2 marta."),
                          (4, "Umuman yo'q bo'lsa — xato emas, 0.")],
            }),
            ("h", "Boshlanadimi / tugaydimi?"),
            ("code", {
                "code": 'fayl = "rasm.png"\nprint(fayl.endswith(".png"))\nprint(fayl.startswith("rasm"))\ntel = "+998901234567"\nprint(tel.startswith("+998"))\nprint(fayl.endswith((".png", ".jpg")))',
                "out": "True\nTrue\nTrue\nTrue",
                "lines": [(2, "Fayl `.png` bilan tugaydimi? Ha — demak bu rasm fayli."),
                          (5, "Telefon O'zbekiston kodi bilan boshlanadimi?"),
                          (6, "Qavs ichida bir nechta variant berish mumkin: `.png` **yoki** `.jpg` bilan tugaydimi?")],
            }),
            ("h", "Almashtirish — replace()"),
            ("code", {
                "code": 'matn = "Men olma yeyman. Olma foydali."\nprint(matn.replace("olma", "nok"))\nprint("3,75".replace(",", "."))\nprint("a-a-a".replace("-", "", 1))',
                "out": "Men nok yeyman. Olma foydali.\n3.75\naa-a",
                "lines": [(2, "Barcha `\"olma\"` lar almashadi. Lekin `\"Olma\"` (bosh harf bilan) almashmadi — registr farq qiladi."),
                          (3, "Amaliy holat: vergul bilan yozilgan kasr sonni Python tushunadigan ko'rinishga keltirish (4.1-dars)."),
                          (4, "Uchinchi argument — nechta almashtirish kerak: faqat birinchisi almashdi.")],
            }),
            ("code", {
                "title": "Amaliy misol: vergul bilan kiritilgan son",
                "code": 'kirish = input("Narx: ")\nnarx = float(kirish.replace(",", "."))\nprint(f"QQS bilan: {narx * 1.12:.2f}")',
                "stdin": ["12,5"],
                "out": "Narx: 12,5\nQQS bilan: 14.00",
                "hide": False,
                "lines": [(1, "Foydalanuvchi o'zbekcha uslubda `12,5` deb yozdi."),
                          (2, "Avval vergulni nuqtaga almashtiramiz, keyin songa aylantiramiz. Agar nuqta bilan yozilganda ham `replace` hech narsani buzmaydi."),
                          (3, "12% QQS qo'shib, 2 xonali ko'rinishda chiqaramiz.")],
            }),
            ("summary", [
                "`\"x\" in s` — bormi? Registrsiz: `\"x\" in s.lower()`.",
                "`find()` topilmasa −1, `index()` topilmasa `ValueError`; `rfind`/`rindex` — oxiridan.",
                "`count()` — necha marta (yo'q bo'lsa 0).",
                "`startswith()` / `endswith()` — boshi/oxiri; bir nechta variant tuple bilan.",
                "`replace(eski, yangi, [soni])` — yangi satr qaytaradi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"kitob\".find(\"t\"))`", ["2"], 'print("kitob".find("t"))'),
            ("Natija nima? `print(\"kitob\".find(\"z\"))`", ["-1"], 'print("kitob".find("z"))'),
            ("Natija nima? `print(\"assalom\".count(\"s\"))`", ["2"], 'print("assalom".count("s"))'),
            ("Natija nima? `print(\"1.000.000\".replace(\".\", \"\"))`", ["1000000"], 'print("1.000.000".replace(".", ""))'),
        ],
        "quiz": [
            ("`\"olma\".find(\"m\")` natijasi?", ["2", "3", "1", "-1"], "o=0, l=1, m=2."),
            ("Topilmasa xato beradigan metod?", ["`index()`", "`find()`", "`count()`", "`in`"], "`find()` −1 qaytaradi, `index()` xato beradi."),
            ("`\"aaa\".count(\"aa\")` natijasi?", ["1", "2", "3", "0"], "`count` ustma-ust tushmaydigan bo'laklarni sanaydi."),
            ("`\"rasm.JPG\".endswith(\".jpg\")` natijasi?", ["False", "True", "Xato", "None"], "Registr farq qiladi; avval `.lower()` qilish kerak."),
            ("`\"2,5\".replace(\",\", \".\")` natijasi?", ["\"2.5\"", "2.5", "\"25\"", "Xato"], "Natija — matn; songa aylantirish uchun `float()` kerak."),
            ("`\"ha-ha-ha\".replace(\"ha\", \"yo\", 2)` natijasi?", ["\"yo-yo-ha\"", "\"yo-yo-yo\"", "\"yo-ha-ha\"", "\"ha-ha-yo\""], "Faqat birinchi 2 tasi almashtiriladi."),
            ("Fayl `.png` yoki `.jpg` ekanini bitta chaqiruvda tekshirish?", ["`f.endswith((\".png\", \".jpg\"))`", "`f.endswith(\".png\", \".jpg\")`", "`f.endswith(\".png\" or \".jpg\")`",
                                                                           "`\".png\" in f and \".jpg\" in f`"],
             "Variantlar tuple ko'rinishida beriladi."),
        ],
    },
    # ------------------------------------------------------------------ 5.4
    {
        "id": "5.4",
        "title": "split(), join() va tekshiruv metodlari",
        "body": [
            ("h", "split() — matnni bo'laklarga ajratish"),
            ("p", "`split()` matnni bo'laklarga bo'lib, **ro'yxat** (list) qaytaradi. Ro'yxatlarni 8-mavzuda batafsil o'rganamiz; hozircha bu — kvadrat qavs ichidagi qiymatlar to'plami ekanini bilish yetarli:"),
            ("code", {
                "code": 'gap = "Python juda qulay til"\nprint(gap.split())\nsana = "07.11.2026"\nprint(sana.split("."))\nprint(len(gap.split()))',
                "out": "['Python', 'juda', 'qulay', 'til']\n['07', '11', '2026']\n4",
                "lines": [(2, "Argumentsiz `split()` bo'sh joylar (va tab, yangi qator) bo'yicha ajratadi."),
                          (4, "Argument bilan — ko'rsatilgan belgi bo'yicha: kun, oy, yil alohida bo'ldi. Bo'laklar hamon matn, son emas."),
                          (5, "So'zlar sonini sanashning eng oson usuli.")],
            }),
            ("tip", "Argumentsiz `split()` ketma-ket kelgan bir nechta bo'sh joyni bitta deb hisoblaydi: `\"a   b\".split()` → `['a', 'b']`. "
                    "`split(\" \")` esa har bir bo'sh joyda bo'ladi va bo'sh bo'laklar qoldiradi."),
            ("h", "Ajratib, nomlarga bog'lash"),
            ("code", {
                "code": 'kun, oy, yil = "07.11.2026".split(".")\nprint(yil, oy, kun)\nism, familiya = input("Ism va familiya: ").split()\nprint(familiya.upper(), ism)',
                "stdin": ["Lola Karimova"],
                "out": "2026 11 07\nIsm va familiya: Lola Karimova\nKARIMOVA Lola",
                "hide": False,
                "lines": [(1, "`split` uchta bo'lak qaytaradi va ular chapdagi uchta nomga tartib bilan bog'lanadi (2.1-dars)."),
                          (3, "Foydalanuvchi ikki so'z yozadi — ular ikki nomga bo'linadi.")],
            }),
            ("warn", "Bo'laklar soni nomlar soniga teng bo'lmasa — `ValueError`. Masalan, foydalanuvchi faqat ismini yozsa, `ism, familiya = ...split()` xato beradi. "
                     "Bunday holatni qanday ushlashni 17-mavzuda o'rganamiz."),
            ("h", "join() — bo'laklarni birlashtirish"),
            ("p", "`join()` — `split()` ning teskarisi. G'alati ko'rinishi mumkin, lekin u **ajratuvchi** matndan chaqiriladi va bo'laklar ro'yxatini argument sifatida oladi:"),
            ("code", {
                "code": 'sozlar = ["Respect", "School", "Python"]\nprint(" ".join(sozlar))\nprint("-".join(sozlar))\nprint("".join(["2", "0", "2", "6"]))',
                "out": "Respect School Python\nRespect-School-Python\n2026",
                "lines": [(2, "Bo'sh joy ajratuvchi: \"bo'laklarni bo'sh joy bilan birlashtir\"."),
                          (4, "Bo'sh ajratuvchi — bo'laklar yopishtirib yuboriladi.")],
            }),
            ("tip", "Ko'p bo'lakni birlashtirishda `join` sikl ichida `+=` qilishdan ancha tezroq: har bir `+=` yangi satr yaratadi, `join` esa natijani bir marta yasaydi."),
            ("code", {
                "title": "split + join: ortiqcha bo'sh joylarni tozalash",
                "code": 'matn = "  Men    Python   o\'rganyapman  "\ntoza = " ".join(matn.split())\nprint(toza)',
                "out": "Men Python o'rganyapman",
                "lines": [(2, "`split()` so'zlarga ajratadi (barcha bo'sh joylar yo'qoladi), `join` esa ularni bittadan bo'sh joy bilan qayta birlashtiradi. 5.2-darsda va'da qilingan \"o'rtadagi bo'sh joylarni tozalash\" usuli.")],
            }),
            ("h", "Tekshiruv metodlari (is...)"),
            ("p", "Bu metodlar satr ma'lum turdagi belgilardan iboratmi, degan savolga `True` yoki `False` bilan javob beradi:"),
            ("table", [
                ["Metod", "Qachon True", "Misol"],
                ["`isdigit()`", "Faqat raqamlar", "`\"2026\".isdigit()` → `True`"],
                ["`isalpha()`", "Faqat harflar", "`\"Salom\".isalpha()` → `True`"],
                ["`isalnum()`", "Faqat harf va/yoki raqam", "`\"ali99\".isalnum()` → `True`"],
                ["`isspace()`", "Faqat bo'sh joylar", "`\"   \".isspace()` → `True`"],
                ["`isupper()` / `islower()`", "Barcha harflar katta / kichik", "`\"ABC\".isupper()` → `True`"],
            ]),
            ("code", {
                "code": 'print("12".isdigit())\nprint("-12".isdigit())\nprint("12.5".isdigit())\nprint("Ali Vali".isalpha())\nprint("".isdigit())',
                "out": "True\nFalse\nFalse\nFalse\nFalse",
                "lines": [(1, "Satr faqat raqam belgilaridan iborat — `True`."),
                          (2, "Minus belgisi raqam emas, shuning uchun `False`. Ya'ni `isdigit()` bilan manfiy sonlarni tekshirib bo'lmaydi."),
                          (3, "Nuqta ham raqam emas — kasr sonlar uchun ham `False`."),
                          (4, "Ikki so'z orasidagi bo'sh joy harf emas — `False`."),
                          (5, "Bo'sh satr uchun barcha `is...` metodlari `False` qaytaradi.")],
            }),
            ("warn", "`isdigit()` faqat musbat butun sonlarni taniydi. Foydalanuvchi kiritgan son yaroqli ekanini ishonchli tekshirish uchun `int()` ni sinab ko'rib, xatoni ushlash usuli yaxshiroq (17-mavzu)."),
            ("summary", [
                "`s.split()` — bo'sh joylar bo'yicha, `s.split(\",\")` — ko'rsatilgan belgi bo'yicha ajratadi; natija — matnlar ro'yxati.",
                "`a, b = s.split()` — bo'laklar soni nomlar soniga teng bo'lishi kerak.",
                "`\"-\".join(royxat)` — ajratuvchi matndan chaqiriladi; ko'p bo'lak uchun `+=` dan tezroq.",
                "`\" \".join(s.split())` — ortiqcha bo'sh joylarni tozalaydi.",
                "`isdigit()` manfiy va kasr sonlar uchun `False` qaytaradi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(len(\"bir ikki uch\".split()))`", ["3"], 'print(len("bir ikki uch".split()))'),
            ("Natija nima? `print(\"+\".join([\"1\", \"2\", \"3\"]))`", ["1+2+3"], 'print("+".join(["1", "2", "3"]))'),
            ("Natija nima? `print(\"a,b,c\".split(\",\")[1])`", ["b"], 'print("a,b,c".split(",")[1])'),
            ("Natija nima? `print(\"3.5\".isdigit())`", ["False"], 'print("3.5".isdigit())'),
        ],
        "quiz": [
            ("`\"a b c\".split()` natijasi?", ["`['a', 'b', 'c']`", "`\"abc\"`", "`['a b c']`", "`('a', 'b', 'c')`"], "Bo'sh joylar bo'yicha ro'yxatga ajratiladi."),
            ("`\"-\".join([\"x\", \"y\"])` natijasi?", ["\"x-y\"", "\"-x-y-\"", "\"xy-\"", "Xato"], "Ajratuvchi faqat bo'laklar orasiga qo'yiladi."),
            ("`\"-5\".isdigit()` natijasi?", ["False", "True", "-5", "Xato"], "`-` belgisi raqam emas."),
            ("`\"ali99\".isalnum()` natijasi?", ["True", "False", "Xato", "None"], "Harflar va raqamlar — `isalnum` uchun mos."),
            ("`ism, fam = \"Ali\".split()` nima beradi?", ["ValueError", "ism=\"Ali\", fam=\"\"", "ism=\"A\", fam=\"li\"", "Hech narsa"], "Bitta bo'lak ikki nomga yetmaydi."),
            ("`\" \".join(\"  a   b \".split())` natijasi?", ["\"a b\"", "\"  a   b \"", "\"ab\"", "\"a   b\""], "Ortiqcha bo'sh joylar tozalanadi."),
            ("`join` qaysi obyektdan chaqiriladi?", ["Ajratuvchi satrdan", "Ro'yxatdan", "Har bir bo'lakdan", "`str` modulidan"], "`\", \".join(royxat)`."),
        ],
    },
    # ------------------------------------------------------------------ 5.5
    {
        "id": "5.5",
        "title": "f-string bilan formatlash va maxsus belgilar",
        "body": [
            ("p", "Python'da matnni formatlashning bir necha usuli bor, lekin hozirgi va eng qulayi — **f-string**. U bilan 2.4-darsda tanishdik. "
                  "Endi uning ikki kuchli imkoniyatini ko'ramiz: `{}` ichida hisoblash va **format belgilari** — bular chiroyli jadval, chek va hisobotlar uchun kerak."),
            ("h", "{} ichida ifoda"),
            ("code", {
                "code": 'narx = 15000\nsoni = 3\nprint(f"Jami: {narx * soni} so\'m")\nism = "aziza"\nprint(f"Salom, {ism.title()}!")',
                "out": "Jami: 45000 so'm\nSalom, Aziza!",
                "lines": [(3, "`{}` ichida faqat nom emas, istalgan ifoda yozish mumkin — u hisoblanib, natija matnga qo'yiladi."),
                          (5, "Metod chaqiruvi ham ifoda — `title()` natijasi qo'yiladi.")],
            }),
            ("h", "Format belgilari: {qiymat:format}"),
            ("p", "Ikki nuqtadan keyin qiymat **qanday ko'rinishda** chiqishi yoziladi:"),
            ("table", [
                ["Yozuv", "Ma'nosi", "Natija"],
                ["`f\"{3.14159:.2f}\"`", "2 ta kasr xona", "`3.14`"],
                ["`f\"{1500000:,}\"`", "Minglar ajratgichi", "`1,500,000`"],
                ["`f\"{7:03d}\"`", "3 xonali, oldi nol bilan", "`007`"],
                ["`f\"{0.75:.0%}\"`", "Foiz", "`75%`"],
                ["`f\"{'ok':>6}\"`", "6 joyga, o'ngga tekislash", "`'    ok'`"],
                ["`f\"{'ok':<6}\"`", "Chapga tekislash", "`'ok    '`"],
                ["`f\"{'ok':^6}\"`", "Markazga", "`'  ok  '`"],
                ["`f\"{'ok':*^6}\"`", "Markazga, `*` bilan to'ldirib", "`'**ok**'`"],
            ]),
            ("code", {
                "title": "Chek chiqarish",
                "code": 'print(f"{\'Mahsulot\':<10}{\'Narx\':>8}")\nprint("-" * 18)\nprint(f"{\'Non\':<10}{4000:>8,}")\nprint(f"{\'Sut\':<10}{12500:>8,}")\nprint(f"{\'JAMI\':<10}{16500:>8,}")',
                "out": "Mahsulot      Narx\n------------------\nNon          4,000\nSut         12,500\nJAMI        16,500",
                "lines": [(1, "Har bir ustunga aniq kenglik beramiz: nom — 10 joy, chapga; narx — 8 joy, o'ngga tekislangan."),
                          (3, "Kengliklar har qatorda bir xil bo'lgani uchun ustunlar tekis turadi. `>8,` — o'ngga tekislash va minglar ajratgichi birga.")],
            }),
            ("h", "Xato qidirish uchun: {nom=}"),
            ("code", {
                "code": 'x = 7\ny = 3\nprint(f"{x=}, {y=}, {x * y=}")',
                "out": "x=7, y=3, x * y=21",
                "lines": [(3, "Teng belgisi ifodaning o'zini ham, qiymatini ham chiqaradi. Dastur kutilganidek ishlamayotganda qiymatlarni tez ko'rish uchun juda qulay.")],
            }),
            ("h", "Maxsus belgilar va teskari chiziq muammosi"),
            ("p", "1.3-darsda `\\n` va `\\t` bilan tanishdik. Teskari chiziq `\\` matn ichida \"keyingi belgi maxsus\" degan ishora. Bu Windows fayl yo'llarida kutilmagan natija beradi:"),
            ("code", {
                "code": 'print("C:\\new\\test")\nprint("C:\\\\new\\\\test")\nprint(r"C:\\new\\test")',
                "out": "C:\new\test\nC:\\new\\test\nC:\\new\\test",
                "lines": [(1, "`\\n` yangi qatorga, `\\t` tabulyatsiyaga aylandi — yo'l buzildi! Kod xato bermadi, shuning uchun bunday muammoni sezmay qolish oson."),
                          (2, "Yechim 1: `\\\\` — teskari chiziqning o'zini bildiradi."),
                          (3, "Yechim 2: **raw satr** — `r` harfi bilan boshlangan satrda teskari chiziq oddiy belgi. Windows yo'llari uchun eng qulay.")],
            }),
            ("tip", "Python 3.12 dan boshlab `\"C:\\data\"` kabi noma'lum maxsus belgili matn uchun ogohlantirish (SyntaxWarning) chiqadi — bu \"teskari chiziqni tekshiring\" degan ishora. Raw satr ishlatsangiz, ogohlantirish bo'lmaydi."),
            ("code", {
                "code": 'papka = r"C:\\Users\\Ali\\"',
                "syntax": "SyntaxError: unterminated string literal",
                "out": "    papka = r\"C:\\Users\\Ali\\\"\n            ^\nSyntaxError: unterminated string literal",
                "lines": [(1, "Raw satrning bitta nozik joyi: u **toq sondagi teskari chiziq bilan tugay olmaydi** — oxirgi `\\\"` qo'shtirnoqni \"yopuvchi\" emas, matnning bir qismi deb o'qiladi. "
                              "Yechim: oxirgi chiziqni qo'shmang yoki `r\"C:\\Users\\Ali\" + \"\\\\\"` deb alohida qo'shing.")],
            }),
            ("tip", "Boshqa formatlash usullari ham bor: `\"{} yosh\".format(15)` va eski `\"%d yosh\" % 15`. Ularni eski kodlarda uchratasiz, lekin yangi kodda f-string ishlating."),
            ("summary", [
                "f-string `{}` ichida istalgan ifoda ishlaydi.",
                "`:.2f` — kasr xonalar, `:,` — minglar, `:03d` — nollar bilan, `:.0%` — foiz.",
                "`:<10`, `:>10`, `:^10` — tekislash; `:*^10` — to'ldiruvchi belgi bilan.",
                "`f\"{x=}\"` — ifoda va qiymatni birga chiqaradi.",
                "Windows yo'llari uchun `r\"...\"` yoki `\\\\`; raw satr teskari chiziq bilan tugay olmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(f\"{5:03d}\")`", ["005"], 'print(f"{5:03d}")'),
            ("Natija nima? `print(f\"{2.71828:.3f}\")`", ["2.718"], 'print(f"{2.71828:.3f}")'),
            ("Natija nima? `print(f\"{'x':*^5}\")`", ["**x**"], "print(f\"{'x':*^5}\")"),
            ("Natija nima? `a = 4` keyin `print(f\"{a * a}\")`", ["16"], 'a = 4\nprint(f"{a * a}")'),
        ],
        "quiz": [
            ("`f\"{9.876:.1f}\"` natijasi?", ["9.9", "9.8", "9.876", "10"], "Bir xonagacha yaxlitlanadi."),
            ("`f\"{42:05d}\"` natijasi?", ["00042", "42000", "42", "  42"], "5 xonaga, oldi nol bilan to'ldiriladi."),
            ("Matnni 10 joyga o'ngga tekislash?", ["`f\"{s:>10}\"`", "`f\"{s:<10}\"`", "`f\"{s:^10}\"`", "`f\"{s:10f}\"`"], "`>` — o'ngga."),
            ("`x = 5; f\"{x=}\"` natijasi?", ["\"x=5\"", "\"5\"", "\"x\"", "\"=5\""], "`=` ifoda va qiymatni birga chiqaradi."),
            ("`print(\"C:\\new\")` nima uchun yo'lni buzadi?", ["`\\n` yangi qator belgisi bo'lib qoladi", "Python Windows'ni tanimaydi", "Xato beradi", "Buzmaydi"],
             "Raw satr yoki `\\\\` ishlating."),
            ("Raw satr qanday belgi bilan tugay olmaydi?", ["Toq sondagi teskari chiziq", "Raqam", "Bo'sh joy", "Harf"], "Oxirgi `\\` qo'shtirnoqni \"yutib\" yuboradi."),
            ("`f\"{1234567:,}\"` natijasi?", ["1,234,567", "1234567", "1.234.567", "1 234 567"], "Minglar vergul bilan ajratiladi."),
        ],
    },
]

HOMEWORK = [
    "1) `ism_formatlash.py`: foydalanuvchi to'liq ismini tartibsiz kiritadi (masalan `  aLI   valiYEV `). "
    "Dastur uni `Ali Valiyev` ko'rinishiga keltirsin va bosh harflarini (`A.V.`) ham chiqarsin.",
    "2) Kiritilgan gapdagi so'zlar soni, `a` harfi necha marta uchrashi (katta-kichigidan qat'i nazar) va gapning teskari ko'rinishini chiqaring.",
    "3) Telefon raqamini (`+998901234567`) `+998 90 123-45-67` ko'rinishida chiqaring, keyin yashirin ko'rinishda: `+998 ** ***-**-67`. Kesishdan foydalaning.",
]

EXTRA = [
    ("`\"Respect\"[2:5]` natijasi?", ["\"spe\"", "\"esp\"", "\"spec\"", "\"pec\""], "2, 3, 4-indekslar: s, p, e."),
    ("`\"Ali\".lower() == \"ALI\".lower()` natijasi?", ["True", "False", "Xato", "None"], "Ikkalasi `\"ali\"` bo'ladi."),
    ("`\"a,b,,c\".split(\",\")` nechta element qaytaradi?", ["4", "3", "2", "5"], "Ikki vergul orasidagi bo'sh bo'lak ham element: `['a', 'b', '', 'c']`."),
    ("`\"olma\".replace(\"a\", \"\")` natijasi?", ["\"olm\"", "\"olma\"", "\"lma\"", "Xato"], "`a` olib tashlanadi."),
    ("`f\"{3:>3}\"` natijasi?", ["\"  3\"", "\"3  \"", "\"003\"", "\" 3 \""], "3 joyga o'ngga tekislanadi."),
    ("Qaysi metod topilmasa −1 qaytaradi?", ["`find()`", "`index()`", "`count()`", "`split()`"], "`index()` esa `ValueError` beradi."),
    ("Satr metodlari asl satrni o'zgartiradimi?", ["Yo'q, yangi satr qaytaradi", "Ha", "Faqat `upper`", "Faqat `strip`"], "Satr o'zgarmas tur."),
]
