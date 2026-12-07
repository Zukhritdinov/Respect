"""14-mavzu: Ko'rinish doirasi va closure.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 17-bobi bilan solishtirilgan.
Qo'shilgan: if/for blok doira yaratmasligi; built-in nomni yopib qo'yish; sikldagi closure tuzog'i va standart qiymat bilan yechimi;
holatni saqlash usullari taqqosi.
"""

STYLE = 2

TOPIC = {
    "id": 14,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Ko'rinish doirasi va closure",
    "emoji": "🔭",
    "description": "Lokal va global nomlar, LEGB qoidasi, global va nonlocal, ichki funksiyalar, closure va uning tuzog'i.",
}

LESSONS = [
    {
        "id": "14.1",
        "title": "Lokal va global o'zgaruvchilar",
        "body": [
            ("p", "Bir xil nom turli joyda turli narsani bildirishi mumkin. Nom qayerda \"ko'rinishi\" — uning **doirasi** (scope)."),
            ("life", "Uyda \"Ali\" desangiz — ukangiz. Maktabda \"Ali\" — sinfdoshingiz. Nom bitta, lekin qayerda aytilganiga qarab odam boshqa."),
            ("code", {
                "title": "Lokal nom tashqarida yo'q",
                "code": '''def hisobla():
    natija = 42
    print("Ichkarida:", natija)


hisobla()
print(natija)''',
                "out": '''Ichkarida: 42''',
                "error": "NameError: name 'natija' is not defined",
                "lines": [(2, "Funksiya ichida yaratilgan nom — **lokal**: har chaqiruvda yangidan paydo bo'ladi, funksiya tugagach yo'qoladi."),
                          (7, "Tashqarida bunday nom yo'q. Natija kerak bo'lsa — `return` qiling.")],
            }),
            ("code", {
                "code": '''soliq = 12
x = "global"


def soliq_bilan(narx):
    return narx * (100 + soliq) // 100


def f():
    x = "lokal"
    return x


print(soliq_bilan(10000), f(), x)
if True:
    blokda = "ko'rinadi"
print(blokda)''',
                "out": '''11200 lokal global
ko'rinadi''',
                "lines": [(1, "Fayl darajasidagi nom — **global**."),
                          (6, "Funksiya global nomni **o'qiy** oladi."),
                          (10, "Qiymat berilgani uchun bu yangi, lokal `x`. Tashqaridagiga tegmadi."),
                          (16, "`if` va `for` bloklari doira **yaratmaydi** — nom tashqarida ham ko'rinadi. Doirani faqat funksiya (va klass, comprehension) yaratadi.")],
            }),
            ("h", "LEGB — qidirish tartibi"),
            ("table", [
                ["Harf", "Qayerda", "Misol"],
                ["**L**ocal", "Shu funksiya ichida", "Parametrlar, ichida berilgan nomlar"],
                ["**E**nclosing", "Tashqi funksiyada", "14.2"],
                ["**G**lobal", "Fayl darajasida", "`soliq`"],
                ["**B**uilt-in", "Python'ning tayyorlari", "`len`, `print`"],
            ]),
            ("p", "Python nomni shu tartibda qidiradi va **birinchi** topganini oladi. Shuning uchun tayyor nomlarni yopib qo'yish mumkin — xavfli xato:"),
            ("code", {
                "code": '''list = [1, 2, 3]
try:
    print(list("ab"))
except TypeError as xato:
    print("TypeError:", xato)
del list
print(list("ab"))''',
                "out": '''TypeError: 'list' object is not callable
['a', 'b']''',
                "lines": [(1, "Global `list` nomi tayyor `list` ni **yopib qo'ydi** (B dan oldin G topiladi)."),
                          (3, "Endi `list(...)` — ro'yxatni funksiya kabi chaqirish. Xato matni g'alati tuyuladi."),
                          (6, "O'z nomimizni o'chirsak, tayyori yana ko'rinadi. Yaxshisi — bunday nom bermaslik: `list`, `sum`, `max`, `str`, `id`...")],
            }),
            ("h", "global — globalni o'zgartirish"),
            ("code", {
                "title": "UnboundLocalError",
                "code": '''hisob = 0


def oshir():
    hisob += 1


oshir()''',
                "out": '''''',
                "error": "UnboundLocalError: cannot access local variable 'hisob'",
                "lines": [(5, "Funksiyada `hisob` ga qiymat berilyapti, demak Python uni **lokal** deb hisoblaydi — butun funksiya uchun. Lekin qo'shishdan oldin lokal `hisob` hali yo'q.")],
            }),
            ("code", {
                "code": '''hisob = 0


def oshir():
    global hisob
    hisob += 1


def oshirilgan(son):
    return son + 1


oshir()
oshir()
print(hisob)
hisob = oshirilgan(hisob)
print(hisob)''',
                "out": '''2
3''',
                "lines": [(5, "\"Bu nom — global\" degan ko'rsatma. Endi tashqaridagi o'zgaradi."),
                          (9, "Yaxshiroq yo'l: qiymatni parametr qilib olish va yangisini qaytarish."),
                          (16, "O'zgarish chaqirgan joyda ko'rinib turibdi — yashirin ta'sir yo'q.")],
            }),
            ("warn", "`global` ni kam ishlating: kim, qachon o'zgartirganini topish qiyinlashadi. O'zgarmas sozlamalarni (`SOLIQ = 12`) o'qish esa bemalol."),
            ("summary", [
                "Funksiya ichidagi nom — lokal; fayl darajasidagi — global.",
                "Qidirish: L → E → G → B.",
                "`if`/`for` doira yaratmaydi.",
                "Ichkarida qiymat berilsa — lokal; globalni o'zgartirish uchun `global` (kam).",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`x = 1`\n`def f():`\n`    x = 2`\n`f()`\n`print(x)`", ["1"], "x = 1\ndef f():\n    x = 2\nf()\nprint(x)"),
            ("Natija nima?\n`x = 1`\n`def f():`\n`    global x`\n`    x = 2`\n`f()`\n`print(x)`", ["2"], "x = 1\ndef f():\n    global x\n    x = 2\nf()\nprint(x)"),
            ("LEGB dagi B harfi nima? (inglizcha bir so'z)", ["built-in", "builtin", "built in"]),
        ],
        "quiz": [
            ("Funksiya ichida yaratilgan nom?", ["Lokal", "Global", "Built-in", "Doimiy"], "Tashqarida yo'q."),
            ("Funksiya global nomni o'qiy oladimi?", ["Ha", "Yo'q", "Faqat global bilan", "Faqat sonni"], "O'zgartirish uchun global."),
            ("`hisob += 1` (global hisob, `global` siz)?", ["UnboundLocalError", "Ishlaydi", "NameError", "0"], "Lokal deb hisoblanadi."),
            ("`if` ichida yaratilgan nom tashqarida?", ["Ko'rinadi", "Ko'rinmaydi", "Xato", "None"], "Blok doira emas."),
            ("`sum = 0` dan keyin `sum([1, 2])`?", ["TypeError", "3", "0", "None"], "Yopib qo'yildi."),
            ("Qidirish tartibi?", ["L, E, G, B", "G, L, B, E", "B, G, E, L", "L, G, B, E"], "Ichkaridan tashqariga."),
            ("`global` o'rniga yaxshiroq?", ["Parametr va return", "Ko'proq global", "import", "print"], "Yashirin ta'sir yo'q."),
        ],
    },
    {
        "id": "14.2",
        "title": "Ichki funksiyalar va closure",
        "body": [
            ("h", "Funksiya ichida funksiya"),
            ("code", {
                "code": '''def hisobot(ballar):
    def ortacha():
        return sum(ballar) / len(ballar)

    return f"O'rtacha: {ortacha():.1f}, eng yuqori: {max(ballar)}"


print(hisobot([5, 4, 5, 3]))''',
                "out": '''O'rtacha: 4.2, eng yuqori: 5''',
                "lines": [(2, "Ichki funksiya faqat `hisobot` ichida ko'rinadi — yordamchi."),
                          (3, "U tashqi funksiyaning `ballar` ini ko'radi: LEGB dagi **E**.")],
            }),
            ("h", "Closure — eslab qoladigan funksiya"),
            ("p", "Tashqi funksiya ichkisini **qaytarsa**, ichki funksiya tashqi o'zgaruvchilarni u tugagandan **keyin ham** eslab qoladi. Bu **closure** deyiladi:"),
            ("life", "Usta shogirdiga \"doim 2 ga ko'paytir\" deb ta'lim berdi va ketdi. Usta yo'q, lekin shogird eslab qolgan. Boshqa shogirdga \"3 ga\" degan edi — u o'zinikini eslaydi."),
            ("code", {
                "code": '''def kopaytiruvchi(n):
    def kopaytir(x):
        return x * n

    return kopaytir


ikki = kopaytiruvchi(2)
uch = kopaytiruvchi(3)
print(ikki(10), uch(10), kopaytiruvchi(5)(4))''',
                "out": '''20 30 20''',
                "lines": [(5, "Qavssiz: funksiyaning **o'zini** qaytaryapmiz, chaqirmayapmiz."),
                          (8, "`kopaytiruvchi(2)` tugadi, lekin `ikki` o'zining `n = 2` sini saqlaydi."),
                          (9, "`uch` da alohida `n = 3`: har chaqiruv o'z xotirasini yaratadi."),
                          (10, "Birinchi qavs — funksiya yasaydi, ikkinchisi — uni darrov chaqiradi.")],
            }),
            ("h", "nonlocal — tashqisini o'zgartirish"),
            ("code", {
                "code": '''def hisoblagich(boshi=0):
    son = boshi

    def keyingi():
        nonlocal son
        son += 1
        return son

    return keyingi


navbat = hisoblagich()
kassa = hisoblagich(100)
print(navbat(), navbat(), kassa(), navbat())''',
                "out": '''1 2 101 3''',
                "lines": [(5, "`nonlocal` — \"`son` tashqi **funksiyadan**\". Busiz 14.1 dagi `UnboundLocalError` chiqardi. (`global` esa faylnikini olardi.)"),
                          (13, "Ikki mustaqil hisoblagich: birining o'zgarishi ikkinchisiga ta'sir qilmaydi.")],
            }),
            ("h", "Tuzoq: sikldagi closure"),
            ("code", {
                "code": '''xato = []
for i in range(3):
    def f():
        return i
    xato.append(f)
print([f() for f in xato])

togri = []
for i in range(3):
    def g(i=i):
        return i
    togri.append(g)
print([g() for g in togri])''',
                "out": '''[2, 2, 2]
[0, 1, 2]''',
                "lines": [(4, "Closure qiymatni emas, **nomni** eslaydi. Chaqirilganda `i` allaqachon 2."),
                          (6, "Uchalasi ham 2! Ko'pchilik 0, 1, 2 kutadi."),
                          (10, "Yechim: standart qiymat funksiya **yaratilganda** hisoblanadi (13.2) — har biri o'z `i` sini saqladi.")],
            }),
            ("h", "Qayerda kerak?"),
            ("code", {
                "code": '''def chegirma(foiz):
    return lambda narx: narx * (100 - foiz) // 100


narxlar = {"non": 4000, "sut": 12000}
talaba = chegirma(10)
print({nom: talaba(n) for nom, n in narxlar.items()})


def cheklangan(limit):
    qolgan = limit

    def yubor(matn):
        nonlocal qolgan
        if qolgan == 0:
            return "limit tugadi"
        qolgan -= 1
        return f"yuborildi: {matn}"

    return yubor


sms = cheklangan(2)
print(sms("a"), "|", sms("b"), "|", sms("c"))''',
                "out": '''{'non': 3600, 'sut': 10800}
yuborildi: a | yuborildi: b | limit tugadi''',
                "lines": [(2, "`lambda` — bir qatorli funksiya (15-mavzu). U `foiz` ni eslab qoladi."),
                          (11, "Holat — qolgan urinishlar soni. Uni tashqaridan buzib bo'lmaydi."),
                          (23, "Sozlangan, tayyor funksiya. Global o'zgaruvchi kerak bo'lmadi.")],
            }),
            ("table", [
                ["Holatni saqlash usuli", "Qachon"],
                ["Global o'zgaruvchi", "Deyarli hech qachon"],
                ["Closure", "Bitta kichik holat, bitta amal"],
                ["Klass (20-mavzu)", "Bir nechta maydon va amal"],
            ]),
            ("summary", [
                "Ichki funksiya tashqi funksiyaning nomlarini ko'radi.",
                "Closure — ularni tashqisi tugagach ham eslaydi; har chaqiruvda alohida.",
                "`nonlocal` — tashqi funksiya o'zgaruvchisini o'zgartirish.",
                "Siklda closure nomni eslaydi — `i=i` bilan qiymatni saqlang.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(a):`\n`    def g(b):`\n`        return a + b`\n`    return g`\n`print(f(10)(5))`", ["15"], "def f(a):\n    def g(b):\n        return a + b\n    return g\nprint(f(10)(5))"),
            ("Tashqi funksiya o'zgaruvchisini o'zgartirish uchun kalit so'z?", ["nonlocal"]),
            ("Natija nima?\n`fs = [lambda: i for i in range(3)]`\n`print(fs[0]())`", ["2"], "fs = [lambda: i for i in range(3)]\nprint(fs[0]())"),
        ],
        "quiz": [
            ("Closure nima?", ["Tashqi o'zgaruvchini eslaydigan ichki funksiya", "Yopiq fayl", "Xato turi", "Sikl"], "Eslab qoladi."),
            ("`return kopaytir` va `return kopaytir()` farqi?", ["Birinchisi funksiyani, ikkinchisi natijani qaytaradi", "Farqi yo'q", "Birinchisi xato", "Ikkinchisi tez"], "Qavs — chaqiruv."),
            ("Ikki closure (`a = f(1)`, `b = f(2)`) xotirasi?", ["Alohida", "Umumiy", "Global", "Yo'q"], "Har chaqiruv o'ziniki."),
            ("`nonlocal` siz `son += 1`?", ["UnboundLocalError", "Ishlaydi", "0", "None"], "Lokal deb hisoblanadi."),
            ("Sikldagi closure nimani eslaydi?", ["Nomni", "O'sha paytdagi qiymatni", "Hech narsani", "Indeksni"], "Oxirgi qiymat chiqadi."),
            ("Yechim?", ["def g(i=i)", "global i", "nonlocal i", "return i"], "Standart qiymat."),
            ("Ko'p maydonli holat uchun?", ["Klass", "Global", "Closure majburiy", "Tuple"], "20-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) `bank(balans)` closure yozing: qaytgan funksiya `(\"qo'sh\", 500)` yoki `(\"ol\", 200)` qabul qilsin, pul yetmasa rad etsin.",
    "2) `parol_tekshir(urinishlar=3)` closure: 3 ta xato urinishdan keyin \"bloklandi\" qaytarsin.",
    "3) Eski dasturingizdagi `global` larni toping va parametr/`return` ga almashtiring.",
]

EXTRA = [
    ("`x = 5; def f(): print(x)`; `f()`?", ["5", "NameError", "None", "Xato"], "Global o'qiladi."),
    ("`for` dan keyin sikl o'zgaruvchisi?", ["Oxirgi qiymat bilan qoladi", "O'chadi", "None", "0"], "Doira emas."),
    ("`max = 10` dan keyin `max(1, 2)`?", ["TypeError", "2", "10", "1"], "Built-in yopildi."),
    ("Enclosing doira qayer?", ["Tashqi funksiya", "Fayl", "Python", "Blok"], "E harfi."),
    ("`f(2)(3)` nima?", ["f qaytargan funksiyani 3 bilan chaqirish", "f(6)", "Xato", "f(2) + 3"], "Closure."),
    ("Closure holatini kim o'zgartira oladi?", ["Faqat ichki funksiya (nonlocal)", "Hamma", "Hech kim", "Faqat global"], "Himoyalangan."),
]
