"""1-mavzu: Python bilan tanishuv.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 1–3-boblari bilan solishtirilgan.
Tuzatilgan: "interpretator qatorma-qator bajaradi" degan noaniq gap o'rniga kompilyatsiya (baytkod) + PVM modeli;
Windows'da `py` buyrug'i; REPL'dan chiqish (Ctrl+Z, Enter).
"""

STYLE = 2

TOPIC = {
    "id": 1,
    "group": "1-daraja: Asoslar",
    "title": "Python bilan tanishuv",
    "emoji": "🐍",
    "description": "Dastur nima, Python kodingizni qanday bajaradi, o'rnatish, print(), izohlar va input().",
}

LESSONS = [
    # ------------------------------------------------------------------ 1.1
    {
        "id": "1.1",
        "title": "Dastur nima va Python uni qanday bajaradi?",
        "body": [
            ("p", "Keling, eng boshidan boshlaymiz: dasturlash aslida nima?"),
            ("life", "Oshpaz retsept bo'yicha ovqat pishiradi: \"piyozni to'g'ra\", \"yog'ni qizdir\", \"10 daqiqa qovur\". U har bir qadamni tartib bilan bajaradi. "
                     "Retseptni yozgan odam oshxonada bo'lmasa ham, ovqat tayyor bo'ladi. **Dastur** ham aynan shunday retsept — faqat oshpaz o'rnida kompyuter turadi."),
            ("p", "Demak, dastur — bu kompyuter tartib bilan bajaradigan **buyruqlar ketma-ketligi**. Dasturlash esa shu buyruqlarni yozish."),
            ("h", "Nega maxsus til kerak?"),
            ("p", "Kompyuterning \"miyasi\" — protsessor — faqat juda oddiy, raqamlar bilan ifodalangan buyruqlarni tushunadi. Odam uchun bunday buyruqlarni yozish nihoyatda qiyin. "
                  "Shuning uchun odamga yaqin so'zlardan iborat **dasturlash tillari** o'ylab topilgan. Python — shulardan biri. Siz `print(\"Salom\")` deb yozasiz, "
                  "qolgan \"tarjima\" ishini Python o'zi bajaradi."),
            ("h", "Python kodingizni qanday bajaradi?"),
            ("p", "Python o'rnatilganda kompyuteringizda **interpretator** degan dastur paydo bo'ladi. Uning vazifasi — siz yozgan dasturni o'qib, bajarish. "
                  "U buni ikki bosqichda qiladi:"),
            ("steps", [
                "**Kompilyatsiya.** Avval butun faylingizni ko'rib chiqadi: hamma narsa to'g'ri yozilganmi? To'g'ri bo'lsa, kodni o'zi tez bajara oladigan oraliq ko'rinishga — **baytkodga** — o'giradi.",
                "**Bajarish.** Keyin baytkodni **Python virtual mashinasi** (PVM) degan qism buyruqma-buyruq bajaradi — yuqoridan pastga, tartib bilan.",
            ]),
            ("html", '<div class="flow"><div class="st">Siz yozgan kod<br><code>salom.py</code></div><div class="ar">→</div>'
                     '<div class="st">1. Tekshirish va baytkodga o\'girish</div><div class="ar">→</div>'
                     '<div class="st hot">2. PVM bajaradi</div><div class="ar">→</div><div class="st">Natija ekranda</div></div>'),
            ("p", "Bu bosqichlar sizdan yashirin va bir zumda o'tadi — siz shunchaki dasturni ishga tushirasiz. Lekin bitta muhim natijasini hozirdan bilib qo'ying: "
                  "agar faylning **istalgan joyida** yozuv xatosi bo'lsa (masalan, qavs yopilmagan), Python birinchi bosqichdayoq to'xtaydi va **birorta qator ham bajarilmaydi**. "
                  "Buni 1.3-darsda o'z ko'zingiz bilan ko'rasiz."),
            ("tip", "Python faylingiz yonida `__pycache__` papkasi paydo bo'lsa, xavotir olmang — Python baytkodni keyingi safar tezroq ishga tushirish uchun shu yerda saqlaydi. Uni o'chirsangiz ham hech narsa buzilmaydi."),
            ("h", "Birinchi dastur"),
            ("p", "Mana eng kichik Python dasturi. U ekranga bitta gap chiqaradi:"),
            ("code", {
                "code": 'print("Salom, dunyo!")',
                "out": "Salom, dunyo!",
                "lines": [(1, "`print` — inglizcha \"chop et\" degani. U qavs ichida berilgan narsani ekranga chiqaradi. "
                              "Matn qo'shtirnoq ichida yoziladi — shunda Python uni buyruq emas, oddiy matn ekanini biladi.")],
            }),
            ("p", "Ko'p tillarda xuddi shu ish uchun bir necha qator \"tayyorgarlik\" kodi kerak. Python'da esa bitta qator yetadi. Python'ning asosiy kuchi ham shunda — **sodda va o'qishga oson**."),
            ("h", "Python nima uchun bunchalik mashhur?"),
            ("list", [
                "**O'qish oson.** Kod deyarli oddiy ingliz tilidagi gaplarga o'xshaydi, shuning uchun uni yozish ham, keyin tushunish ham oson.",
                "**Ko'p sohada ishlatiladi.** Veb-saytlarning server qismi (FastAPI, Django), Telegram botlar (aiogram), ma'lumotlar tahlili, sun'iy intellekt, zerikarli ishlarni avtomatlashtirish.",
                "**Tayyor kutubxonalar juda ko'p.** Ko'p ishni noldan yozish shart emas — kimdir allaqachon yozib, bepul ulashgan.",
                "**Bepul** va Windows, macOS, Linux'da bir xil ishlaydi.",
            ]),
            ("p", "Kamchiligi ham bor, uni halol aytish kerak: Python dasturlari C yoki C++ da yozilgan dasturlarga qaraganda odatda **sekinroq** ishlaydi — "
                  "chunki ular protsessorda to'g'ridan-to'g'ri emas, PVM orqali bajariladi. Lekin ko'pchilik vazifalarda bu farq sezilmaydi, yozish tezligi esa ancha katta afzallik."),
            ("h", "Python 2 va Python 3"),
            ("p", "Hozir faqat **Python 3** ishlatiladi (3.12, 3.13, 3.14 kabi versiyalar). Eski **Python 2** ni qo'llab-quvvatlash 2020-yilda butunlay to'xtatilgan. "
                  "Internetda `print \"Salom\"` (qavssiz) ko'rinishidagi kodni uchratsangiz, bu Python 2 kodi — u Python 3 da ishlamaydi."),
            ("tip", "Bu kursdagi barcha misollar Python 3.12 va undan yangi versiyalar uchun yozilgan va haqiqatan ishga tushirib tekshirilgan."),
            ("warn", "Python katta va kichik harflarni farqlaydi: `print` — to'g'ri, `Print` yoki `PRINT` — xato. Bu qoida butun kurs davomida amal qiladi."),
            ("summary", [
                "Dastur — kompyuter tartib bilan bajaradigan buyruqlar ketma-ketligi.",
                "Python avval butun faylni tekshirib baytkodga o'giradi, keyin PVM uni yuqoridan pastga bajaradi.",
                "Faylda yozuv xatosi bo'lsa, birorta qator ham bajarilmaydi.",
                "`print(...)` qavs ichidagini ekranga chiqaradi; matn qo'shtirnoqda yoziladi.",
                "Faqat Python 3 ni o'rganamiz; katta-kichik harf muhim.",
            ]),
        ],
        "exercises": [
            ("Ekranga matn chiqaradigan funksiya nomini yozing: ____", ["print"]),
            ("Python kodini o'qib bajaradigan dastur nima deb ataladi? (bir so'z)", ["interpretator", "interpreter"]),
            ("Python kodni bajarishdan oldin qanday oraliq ko'rinishga o'giradi? (bir so'z)", ["baytkod", "bytecode", "bayt-kod"]),
        ],
        "quiz": [
            ("Dastur nima?", ["Kompyuter tartib bilan bajaradigan buyruqlar ketma-ketligi", "Kompyuterning ekrani", "Faqat o'yinlar",
                              "Internet sahifasi"], "Xuddi retsept kabi — qadamlar ketma-ket bajariladi."),
            ("Python faylni ishga tushirganda birinchi navbatda nima qiladi?", ["Butun faylni tekshirib, baytkodga o'giradi", "Birinchi qatorni darhol bajaradi",
                                                                               "Faylni internetga yuboradi", "Faylni nusxalaydi"],
             "Avval kompilyatsiya (baytkod), keyin bajarish."),
            ("Faylning 10-qatorida qavs yopilmagan bo'lsa, 1–9-qatorlar bajariladimi?", ["Yo'q, birorta qator bajarilmaydi", "Ha, 9-qatorgacha bajariladi",
                                                                                         "Faqat birinchi qator bajariladi", "Ha, xato qatori o'tkazib yuboriladi"],
             "Yozuv xatosi birinchi (tekshirish) bosqichida topiladi."),
            ("`print(\"Salom\")` nima qiladi?", ["Ekranga Salom chiqaradi", "Printerdan qog'oz chiqaradi", "Faylni o'chiradi", "Hech narsa qilmaydi"],
             "`print` — ekranga chiqarish buyrug'i."),
            ("Qaysi yozuv Python 3 da to'g'ri?", ['`print("Salom")`', '`Print("Salom")`', '`PRINT("Salom")`', '`print "Salom"`'],
             "Katta-kichik harf muhim; qavssiz yozuv — Python 2 dan qolgan."),
            ("Python'ning halol tan olinadigan kamchiligi?", ["C/C++ ga nisbatan sekinroq ishlashi", "Bepul emasligi", "Faqat Windows'da ishlashi", "O'qish qiyinligi"],
             "Kod PVM orqali bajarilgani uchun; ko'p vazifalarda bu sezilmaydi."),
        ],
    },
    # ------------------------------------------------------------------ 1.2
    {
        "id": "1.2",
        "title": "Python'ni o'rnatish va ishga tushirish",
        "body": [
            ("p", "Python'da kod yozish uchun avval uni kompyuterga o'rnatish kerak. Quyida Windows uchun qadamlar — har birini shoshmasdan bajaring."),
            ("h", "1-qadam. O'rnatish"),
            ("steps", [
                "**python.org/downloads** saytiga kiring va eng so'nggi Python 3 ni yuklab oling.",
                "Yuklangan faylni oching. Agar oynada **Add python.exe to PATH** degan katakcha bo'lsa — uni belgilang.",
                "**Install Now** tugmasini bosing va o'rnatish tugashini kuting.",
            ]),
            ("p", "**PATH** nima degani? Bu — terminal buyruqlarni qidiradigan papkalar ro'yxati. Python shu ro'yxatga qo'shilsa, terminalda istalgan papkadan `python` deb yozib uni chaqira olasiz."),
            ("h", "2-qadam. O'rnatilganini tekshirish"),
            ("p", "**PowerShell** ni oching (Start menyusida \"PowerShell\" deb qidiring) va quyidagini yozib, Enter bosing:"),
            ("shell", "PS> py --version\nPython 3.14.0"),
            ("p", "Versiya raqami chiqsa — hammasi joyida (raqam sizda boshqacha bo'lishi mumkin, muhimi 3 bilan boshlansin). "
                  "`py` — Windows uchun maxsus ishga tushirgich, u python.org'dan o'rnatilgan Python bilan birga keladi va PATH sozlanmagan bo'lsa ham ishlaydi. "
                  "Shuning uchun Windows'da `py` buyrug'i eng ishonchli tanlov. `python --version` ham ishlasa — yanada yaxshi, ikkalasidan foydalanish mumkin."),
            ("warn", "Agar `python` yozganingizda Microsoft Store ochilsa, bu Windows'ning \"o'rnatib qo'yaymi?\" degan taklifi. Uni yoping va `py` dan foydalaning — u python.org'dan o'rnatgan Python'ingizni ishga tushiradi."),
            ("h", "3-qadam. Interaktiv rejim (REPL)"),
            ("p", "Terminalda faqat `py` deb yozsangiz, `>>>` belgisi chiqadi. Bu **REPL** (o'qi–bajar–chiqar sikli): siz bitta buyruq yozasiz, Python uni darhol bajarib, natijani ko'rsatadi. "
                  "Biror narsani tez sinab ko'rish uchun juda qulay:"),
            ("shell", '>>> 2 + 3\n5\n>>> print("Salom")\nSalom'),
            ("p", "REPL'dan chiqish uchun `exit()` yozing yoki **Ctrl + Z**, keyin **Enter** bosing (macOS va Linux'da — Ctrl + D)."),
            ("tip", "E'tibor bering: REPL'da `2 + 3` yozishning o'zi yetarli — natija avtomatik ko'rinadi. Faylda esa natijani ko'rish uchun `print()` kerak. Buning sababini 4-qadamda ko'ramiz."),
            ("h", "4-qadam. Dastur faylini yozish"),
            ("p", "REPL'da yozilgan narsa oyna yopilishi bilan yo'qoladi. Haqiqiy dasturlar `.py` kengaytmali faylga yoziladi — ularni saqlash, tahrirlash va xohlagancha qayta ishga tushirish mumkin. "
                  "Kod yozish uchun qulay muharrir — bepul **VS Code**; unga **Python** kengaytmasini o'rnating."),
            ("steps", [
                "Yangi papka oching, masalan `D:\\python-darslar`.",
                "Unda `salom.py` faylini yarating va ichiga quyidagi kodni yozing.",
                "Terminalda shu papkaga o'ting va faylni ishga tushiring.",
            ]),
            ("code", {
                "title": "salom.py",
                "code": 'print("Salom!")\nprint("Bu mening birinchi dasturim.")\n2 + 3',
                "out": "Salom!\nBu mening birinchi dasturim.",
                "lines": [(1, "Birinchi `print` — birinchi qatorni chiqaradi."),
                          (2, "Python fayldagi buyruqlarni yuqoridan pastga bajaradi, shuning uchun bu gap ikkinchi bo'lib, yangi qatordan chiqadi."),
                          (3, "Bu ifoda hisoblanadi (natija 5), lekin faylda natijalar o'z-o'zidan ekranga chiqmaydi. Ko'rish uchun `print(2 + 3)` yozish kerak edi.")],
            }),
            ("shell", "PS> cd D:\\python-darslar\nPS> py salom.py\nSalom!\nBu mening birinchi dasturim."),
            ("warn", "`py salom.py` — terminal buyrug'i. Uni `>>>` belgisidan keyin (REPL ichida) yozsangiz, Python uni tushunmaydi va xato beradi. Avval REPL'dan chiqing."),
            ("summary", [
                "Python'ni python.org'dan o'rnating; Windows'da `py --version` bilan tekshiring.",
                "`py` — Windows'da Python'ni ishga tushirishning eng ishonchli usuli.",
                "`>>>` — REPL: buyruqlar darhol bajariladi; chiqish — `exit()` yoki Ctrl+Z, Enter.",
                "Dasturlar `.py` faylga yoziladi va `py fayl.py` bilan ishga tushiriladi.",
                "Faylda natijani ko'rish uchun `print()` kerak.",
            ]),
        ],
        "exercises": [
            ("Windows'da Python versiyasini ko'rish buyrug'ini yozing: `py ____`", ["--version", "-V"]),
            ("Python dastur fayllari qaysi kengaytma bilan tugaydi? (nuqta bilan)", [".py"]),
            ("REPL'dan chiqish uchun nima yoziladi? (qavslari bilan)", ["exit()", "quit()"]),
        ],
        "quiz": [
            ("Windows'da Python'ni ishga tushirishning eng ishonchli buyrug'i?", ["`py`", "`run`", "`start python`", "`python.exe --run`"],
             "`py` ishga tushirgich PATH sozlanmagan bo'lsa ham ishlaydi."),
            ("`>>>` belgisi nimani bildiradi?", ["Python REPL'i buyruq kutyapti", "Xato yuz berdi", "Fayl saqlandi", "Internet uzildi"],
             "REPL — yozgan buyrug'ingizni darhol bajaradigan rejim."),
            ("`salom.py` faylini qanday ishga tushiramiz?", ["`py salom.py`", "`run salom`", "`open salom.py`", "`salom.exe`"],
             "Terminalda ishga tushirgich va fayl nomi yoziladi."),
            ("REPL'da `2 + 3` yozsak nima chiqadi?", ["5", "2 + 3", "23", "Xato"], "REPL ifoda natijasini darhol ko'rsatadi."),
            ("`.py` faylda faqat `2 + 3` deb yozib ishga tushirsak ekranga nima chiqadi?", ["Hech narsa", "5", "2 + 3", "Xato"],
             "Natija hisoblanadi, lekin `print()` bo'lmasa ekranga chiqmaydi."),
            ("PATH nima?", ["Terminal buyruqlarni qidiradigan papkalar ro'yxati", "Python'ning yangi versiyasi", "Fayl kengaytmasi", "Xato turi"],
             "Python PATH'da bo'lsa, `python` buyrug'i istalgan papkadan ishlaydi."),
        ],
    },
    # ------------------------------------------------------------------ 1.3
    {
        "id": "1.3",
        "title": "print(), izohlar va kod tuzilishi",
        "body": [
            ("p", "`print()` bilan tanishdik. Endi uning imkoniyatlarini to'liqroq ko'ramiz — bu funksiyani deyarli har bir dasturda ishlatasiz."),
            ("h", "Bir nechta qiymatni chiqarish"),
            ("p", "`print` ga vergul bilan bir nechta qiymat berish mumkin. U ularni orasiga **bitta bo'sh joy** qo'yib, bitta qatorga chiqaradi:"),
            ("code", {
                "code": 'print("Ism:", "Ali")\nprint("Yosh:", 15)\nprint(10, 20, 30)',
                "out": "Ism: Ali\nYosh: 15\n10 20 30",
                "lines": [(2, "Matn va son birga chiqishi mumkin. Son qo'shtirnoqsiz yoziladi — shunda Python uni matn emas, son deb tushunadi."),
                          (3, "Qiymatlar nechta bo'lsa ham, orasiga bittadan bo'sh joy qo'yiladi.")],
            }),
            ("h", "sep va end — chiqarishni sozlash"),
            ("p", "`print` ning ikkita foydali sozlamasi bor. `sep` (separator — ajratuvchi) qiymatlar **orasiga** nima qo'yilishini, `end` esa eng **oxiriga** nima qo'yilishini belgilaydi. "
                  "Agar ularni yozmasangiz, `sep` — bo'sh joy, `end` — yangi qatorga o'tish belgisi bo'ladi. Aynan shu sababli har bir `print` yangi qatordan boshlanadi."),
            ("code", {
                "code": 'print("2026", "11", "07", sep="-")\nprint("Yuklanmoqda", end="...")\nprint("tayyor!")',
                "out": "2026-11-07\nYuklanmoqda...tayyor!",
                "lines": [(1, "`sep=\"-\"` — qiymatlar orasiga bo'sh joy o'rniga chiziqcha qo'yiladi, natijada sana ko'rinishi hosil bo'ladi."),
                          (2, "`end=\"...\"` — oxirida yangi qatorga o'tish o'rniga uch nuqta qo'yiladi, ya'ni keyingi chiqish shu qatorda davom etadi."),
                          (3, "Shuning uchun bu so'z oldingi qatorning davomiga yozildi.")],
            }),
            ("h", "Maxsus belgilar: \\n va \\t"),
            ("p", "Matn ichida teskari chiziq `\\` bilan boshlanadigan maxsus belgilar bor. Eng ko'p ishlatiladiganlari ikkita: `\\n` — yangi qatorga o'tish, `\\t` — tabulyatsiya (katta bo'sh joy):"),
            ("code", {
                "code": 'print("1-qator\\n2-qator")\nprint("Ism:\\tAli")\nprint("Yosh:\\t15")',
                "out": "1-qator\n2-qator\nIsm:\tAli\nYosh:\t15",
                "lines": [(1, "Bitta `print`, lekin `\\n` dan keyingi qism yangi qatordan boshlanadi."),
                          (2, "`\\t` keyingi matnni ma'lum ustunga suradi — bir nechta qatorni ustun-ustun tekislashda qulay.")],
            }),
            ("h", "Izohlar"),
            ("p", "Kodga o'zingiz yoki boshqalar uchun tushuntirish yozish mumkin. `#` belgisidan keyin qator oxirigacha yozilgan hamma narsa **izoh** deyiladi — Python uni butunlay e'tiborsiz qoldiradi:"),
            ("code", {
                "code": '# Bu dastur foydalanuvchini kutib oladi\nprint("Xush kelibsiz!")  # ekranga salom\n# print("Bu qator ishlamaydi")',
                "out": "Xush kelibsiz!",
                "lines": [(1, "Butun qator — izoh. U faqat kodni o'qiydigan odam uchun."),
                          (2, "Avval buyruq, keyin izoh — Python `#` gacha bo'lgan qismni bajaradi, qolganini o'tkazib yuboradi."),
                          (3, "Kod oldiga `#` qo'yib, uni vaqtincha \"o'chirib\" qo'yish mumkin. Dasturchilar buni tez-tez qiladi.")],
            }),
            ("idea", "Yaxshi izoh kod **nima uchun** shunday yozilganini tushuntiradi. `x = 5  # x ga 5 beramiz` kabi kodning o'zidan ko'rinib turgan narsani takrorlash shart emas."),
            ("h", "Qator boshidagi bo'sh joy muhim"),
            ("p", "Ko'p tillarda qator boshidagi bo'sh joy hech narsani anglatmaydi. Python'da esa u **ma'noga ega**: keyingi mavzularda (`if`, `for`) bo'sh joy yordamida kod bloklarini ajratamiz. "
                  "Hozircha qoida oddiy — oddiy buyruqlar qator boshidan, bo'sh joysiz yoziladi. Sababsiz bo'sh joy qo'ysangiz, Python xato beradi:"),
            ("code", {
                "code": 'print("Birinchi")\n    print("Ikkinchi")',
                "syntax": "IndentationError: unexpected indent",
                "out": "  File \"salom.py\", line 2\n    print(\"Ikkinchi\")\nIndentationError: unexpected indent",
                "lines": [(2, "Bu qator sababsiz surilgan. E'tibor bering: xato 2-qatorda, lekin 1-qator ham bajarilmadi. "
                              "1.1-darsda aytganimizdek, Python avval butun faylni tekshiradi va xato topsa, hech narsani bajarmaydi.")],
            }),
            ("h", "Xato xabarini o'qishni o'rganing"),
            ("p", "Xato xabarlari qo'rqinchli ko'rinadi, aslida ular sizga yordam beradi. Mana qo'shtirnoq yopilmay qolgan misol:"),
            ("code", {
                "code": 'print("Salom)',
                "syntax": "SyntaxError: unterminated string literal",
                "out": "  File \"salom.py\", line 1\n    print(\"Salom)\n          ^\nSyntaxError: unterminated string literal",
                "lines": [(1, "Matn ochilgan, lekin yopilmagan. Python qaysi fayl, qaysi qator ekanini aytadi va `^` belgisi bilan muammo boshlangan joyni ko'rsatadi.")],
            }),
            ("tip", "Xato xabarini **pastdan yuqoriga** o'qing. Eng oxirgi qatorda xato turi (`SyntaxError`) va qisqacha sababi yoziladi; undan yuqorida — qaysi fayl va qaysi qator. "
                    "`unterminated string literal` — \"matn yopilmagan\" degani."),
            ("summary", [
                "`print(a, b)` qiymatlarni bo'sh joy bilan, bitta qatorga chiqaradi.",
                "`sep` — qiymatlar orasiga, `end` — oxiriga qo'yiladigan narsa.",
                "`\\n` — yangi qator, `\\t` — tabulyatsiya.",
                "`#` — izoh; Python uni bajarmaydi.",
                "Sababsiz bo'sh joy — `IndentationError`; har qanday yozuv xatosida butun dastur bajarilmaydi.",
                "Xato xabarini pastdan o'qing: oxirgi qatorda turi va sababi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(\"a\", \"b\", \"c\", sep=\"\")`", ["abc"], 'print("a", "b", "c", sep="")'),
            ("Natija nima? `print(1, 2, sep=\"+\")`", ["1+2"], 'print(1, 2, sep="+")'),
            ("Izoh qaysi belgi bilan boshlanadi?", ["#"]),
            ("Matn ichida yangi qatorga o'tish uchun qaysi belgilar ishlatiladi? (2 belgi)", ["\\n"]),
        ],
        "quiz": [
            ("`print(\"A\", \"B\")` natijasi?", ["A B", "AB", "A,B", "A va B alohida qatorlarda"],
             "Vergul bilan berilgan qiymatlar orasiga standart holatda bitta bo'sh joy qo'yiladi."),
            ("`print(\"x\", end=\"!\")` dan keyin nima bo'ladi?",
             ["`x!` chiqadi va keyingi chiqish shu qatorda davom etadi", "`x` va yangi qator", "`!x` chiqadi", "Xato"],
             "`end` oxirgi belgini almashtiradi; yangi qatorga o'tilmaydi."),
            ("Python izohni qanday bajaradi?", ["Umuman bajarmaydi", "Ekranga chiqaradi", "Xato beradi", "Faqat bir marta bajaradi"],
             "Izoh odamlar uchun; Python uni o'tkazib yuboradi."),
            ("Faylning 2-qatorida `IndentationError` bor. 1-qatordagi `print` bajariladimi?",
             ["Yo'q, dastur umuman bajarilmaydi", "Ha, 1-qator bajariladi", "Faqat 2-qator bajarilmaydi", "Ikki marta bajariladi"],
             "Python avval butun faylni tekshiradi."),
            ("`print(\"a\\tb\")` da `\\t` nima?", ["Tabulyatsiya (katta bo'sh joy)", "t harfi", "Yangi qator", "Izoh"],
             "`\\t` — tabulyatsiya belgisi."),
            ("Xato xabarining qaysi qismida xato turi yoziladi?", ["Eng oxirgi qatorida", "Birinchi qatorida", "Hech qayerda", "Faqat fayl nomida"],
             "Masalan: `SyntaxError: unterminated string literal`."),
            ("`print(\"2026\", \"11\", sep=\"/\")` natijasi?", ["2026/11", "2026 11", "2026/ 11", "202611"],
             "`sep` qiymatlar orasiga qo'yiladi."),
        ],
    },
    # ------------------------------------------------------------------ 1.4
    {
        "id": "1.4",
        "title": "input() — foydalanuvchi bilan muloqot",
        "body": [
            ("life", "Bankomat avval PIN-kodingizni so'raydi, keyin javob beradi. Ko'p dasturlar ham shunday ishlaydi: foydalanuvchidan nimadir so'raydi va javobga qarab ish qiladi. "
                     "Python'da so'rash uchun `input()` funksiyasi bor."),
            ("h", "input() qanday ishlaydi"),
            ("p", "`input(\"savol\")` uch ishni bajaradi: savolni ekranga chiqaradi, foydalanuvchi biror narsa yozib **Enter** bosguncha **kutadi**, "
                  "so'ng yozilgan matnni **qaytaradi**. \"Qaytaradi\" degani — natijani `=` belgisi yordamida biror nomga saqlab qo'yish mumkin:"),
            ("code", {
                "code": 'ism = input("Ismingiz nima? ")\nprint("Salom,", ism)',
                "stdin": ["Malika"],
                "out": "Ismingiz nima? Malika\nSalom, Malika",
                "hide": False,
                "lines": [(1, "Savol chiqadi va dastur to'xtab kutadi. Foydalanuvchi `Malika` deb yozib Enter bosgach, shu matn `ism` degan nomga saqlanadi."),
                          (2, "Endi `ism` nomi orqali kiritilgan matnni ishlatamiz. Bunday nomlar **o'zgaruvchi** deyiladi — ular haqida keyingi mavzuda batafsil gaplashamiz.")],
            }),
            ("tip", "Savol oxiriga bo'sh joy qo'ying: `\"Ismingiz nima? \"`. Aks holda foydalanuvchi yozgan matn savolga yopishib qoladi: `Ismingiz nima?Malika`."),
            ("h", "Eng muhim qoida: input() har doim MATN qaytaradi"),
            ("p", "Yangi boshlovchilar eng ko'p shu yerda adashadi. Foydalanuvchi `5` yozsa ham, Python uni son emas, `\"5\"` degan **matn** sifatida oladi. "
                  "Matnlarni `+` bilan qo'shsangiz, ular qo'shilmaydi — bir-biriga **yopishtiriladi**:"),
            ("code", {
                "code": 'a = input("Birinchi son: ")\nb = input("Ikkinchi son: ")\nprint("Yig\'indi:", a + b)',
                "stdin": ["2", "3"],
                "out": "Birinchi son: 2\nIkkinchi son: 3\nYig'indi: 23",
                "hide": False,
                "lines": [(1, "Foydalanuvchi `2` yozdi, lekin `a` ga `\"2\"` matni saqlandi."),
                          (3, "Ikki matn `+` bilan yopishtirildi: `\"2\" + \"3\"` → `\"23\"`. Biz 5 kutgandik!")],
            }),
            ("p", "Yechim — kiritilgan matnni songa aylantirish. Butun son uchun `int()` funksiyasi bor (inglizcha *integer* — butun son):"),
            ("code", {
                "code": 'a = int(input("Birinchi son: "))\nb = int(input("Ikkinchi son: "))\nprint("Yig\'indi:", a + b)',
                "stdin": ["2", "3"],
                "out": "Birinchi son: 2\nIkkinchi son: 3\nYig'indi: 5",
                "hide": False,
                "lines": [(1, "Ichkaridan tashqariga o'qing: avval `input` matn qaytaradi, keyin `int(...)` uni butun songa aylantiradi va natija `a` ga saqlanadi."),
                          (3, "Endi `a` va `b` — sonlar, shuning uchun `+` ularni haqiqatan qo'shadi: 2 + 3 = 5.")],
            }),
            ("warn", "Foydalanuvchi son o'rniga so'z yozsa, `int()` uni aylantira olmaydi va dastur xato bilan to'xtaydi. Bunday holatlarni \"ushlash\" usulini 17-mavzuda o'rganamiz."),
            ("code", {
                "title": "Noto'g'ri kiritilsa nima bo'ladi",
                "code": 'yosh = int(input("Yoshingiz: "))',
                "stdin": ["o'n besh"],
                "out": "Yoshingiz: o'n besh",
                "error": "ValueError: invalid literal for int() with base 10",
                "lines": [(1, "`int()` so'z bilan yozilgan sonni tushunmaydi va `ValueError` (\"noto'g'ri qiymat\") xatosini beradi.")],
            }),
            ("h", "Kichik dastur: yoshni hisoblash"),
            ("p", "O'rganganlarimizni birlashtiramiz: ism (matn) va tug'ilgan yil (son) so'raymiz, keyin hisoblaymiz:"),
            ("code", {
                "code": 'ism = input("Ismingiz: ")\ntugilgan = int(input("Tug\'ilgan yilingiz: "))\nyosh = 2026 - tugilgan\nprint(ism, "bu yil", yosh, "yoshga to\'ladi.")',
                "stdin": ["Jasur", "2010"],
                "out": "Ismingiz: Jasur\nTug'ilgan yilingiz: 2010\nJasur bu yil 16 yoshga to'ladi.",
                "hide": False,
                "lines": [(1, "Ism — matn bo'lib qolaveradi: u bilan hisob-kitob qilmaymiz, shuning uchun `int()` kerak emas."),
                          (2, "Yildan ayirmoqchimiz, demak u son bo'lishi shart — `int()` bilan aylantiramiz."),
                          (3, "Ayirish natijasi `yosh` degan yangi nomga saqlanadi."),
                          (4, "`print` matnlar va sonni vergul bilan bitta gapga birlashtiradi.")],
            }),
            ("summary", [
                "`input(\"savol\")` savol beradi, kutadi va yozilgan matnni qaytaradi.",
                "`input()` doim **matn** qaytaradi — foydalanuvchi raqam yozsa ham.",
                "Son kerak bo'lsa: `int(input(...))`.",
                "`\"2\" + \"3\"` → `\"23\"` (yopishtirish), `2 + 3` → `5` (qo'shish).",
                "So'z bilan yozilgan sonni `int()` ga bersak — `ValueError`.",
            ]),
        ],
        "exercises": [
            ("Foydalanuvchidan ma'lumot oladigan funksiya nomi: ____", ["input"]),
            ("Natija nima? `print(\"4\" + \"5\")`", ["45"], 'print("4" + "5")'),
            ("Natija nima? `print(int(\"4\") + int(\"5\"))`", ["9"], 'print(int("4") + int("5"))'),
            ("Matnni butun songa aylantiruvchi funksiya: ____", ["int"]),
        ],
        "quiz": [
            ("`input()` qanday turdagi qiymat qaytaradi?", ["Har doim matn", "Har doim son", "Foydalanuvchi nima yozsa, o'sha tur", "Hech narsa qaytarmaydi"],
             "Foydalanuvchi `7` yozsa ham `\"7\"` matni qaytadi."),
            ("Foydalanuvchi `3` va `4` kiritdi. `print(input() + input())` nima chiqaradi?", ["34", "7", "3 4", "Xato"],
             "Ikkala qiymat matn, `+` ularni yopishtiradi."),
            ("Kiritilgan yoshni son sifatida olishning to'g'ri usuli?", ['`yosh = int(input("Yosh: "))`', '`yosh = input(int("Yosh: "))`',
                                                                       '`yosh = input("Yosh: ") + 0`', '`int yosh = input()`'],
             "Avval `input` matn oladi, keyin `int()` uni songa aylantiradi."),
            ("`int(\"abc\")` nima beradi?", ["ValueError xatosi", "0", "abc", "None"], "Harflarni butun songa aylantirib bo'lmaydi."),
            ("Nega savol oxiriga bo'sh joy qo'yiladi: `input(\"Ism: \")`?", ["Javob savolga yopishib qolmasligi uchun", "Bu majburiy qoida",
                                                                           "Dastur tezroq ishlashi uchun", "Aks holda xato beradi"],
             "Bo'sh joy faqat chiroyli ko'rinish uchun; u bo'lmasa ham xato bo'lmaydi."),
            ("`ism = input(\"Ism: \")` qatorida `ism` nima?", ["Kiritilgan matn saqlanadigan nom (o'zgaruvchi)", "Funksiya", "Xato", "Python kalit so'zi"],
             "`=` o'ng tarafdagi natijani chapdagi nomga saqlaydi. Batafsil — keyingi mavzuda."),
        ],
    },
]

HOMEWORK = [
    "1) `tanishuv.py` faylini yarating. Dastur foydalanuvchidan ismi, shahri va sevimli fanini so'rasin, "
    "so'ng `Salom, Ali! Siz Toshkentdansiz va matematikani yaxshi ko'rasiz.` ko'rinishida javob bersin.",
    "2) Foydalanuvchidan ikkita son so'rab, ularning yig'indisini va ayirmasini chiqaring. `int()` ni unutmang — avval usiz sinab, nima bo'lishini ko'ring.",
    "3) `print()` ning `sep` parametri yordamida bitta qatorda `01.09.2026` sanasini chiqaring, `end` yordamida esa ikkita `print` natijasini bitta qatorga joylang.",
]

EXTRA = [
    ("Python 2 dagi `print \"Salom\"` yozuvi Python 3 da nima beradi?", ["SyntaxError", "Salom", "print Salom", "Hech narsa"],
     "Python 3 da `print` — funksiya, qavs shart."),
    ("`print(\"a\", \"b\", sep=\"\\n\")` natijasi?", ["a va b alohida qatorlarda", "a b", "ab", "a\\nb"],
     "`sep` sifatida yangi qator belgisi berilgan."),
    ("Foydalanuvchi `10` kiritdi: `x = input()`. `print(x * 2)` nima chiqaradi?", ["1010", "20", "Xato", "10 10"],
     "Matnni songa ko'paytirish uni takrorlaydi: `\"10\" * 2` → `\"1010\"`."),
    ("Windows terminalida `salom.py` ni ishga tushiruvchi buyruq?", ["`py salom.py`", "`>>> salom.py`", "`print(salom.py)`", "`input salom.py`"],
     "Fayllar terminalda ishga tushirgich orqali ishga tushiriladi."),
    ("Qaysi biri izoh?", ["`# narxni hisoblaymiz`", '`print("# narx")`', "`// narx`", "`<!-- narx -->`"],
     "Python'da izoh `#` bilan boshlanadi; qo'shtirnoq ichidagi `#` esa oddiy matn."),
]
