"""20-mavzu: Klass va obyekt.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 26–28-boblari va "Classes and Objects 2-dars" slaydi bilan solishtirilgan.
Qo'shilgan: obyekt.metod(x) = Klass.metod(obyekt, x); atribut qidirish tartibi; o'zgaruvchan klass atributi tuzog'i; __dict__; __repr__ qoidasi.
"""

STYLE = 2

TOPIC = {
    "id": 20,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "Klass va obyekt",
    "emoji": "🏗️",
    "description": "OOP g'oyasi, class, obyekt, __init__ va self, metodlar, klass va obyekt atributlari, __str__.",
}

LESSONS = [
    {
        "id": "20.1",
        "title": "Klass, obyekt va __init__",
        "body": [
            ("p", "Talabaning ismi, bali va \"baho qo'shish\" amali — bir-biriga tegishli. Ularni alohida o'zgaruvchi va funksiyalarda saqlasak, chalkashadi. **Klass** ma'lumot va uning ustidagi amallarni **bitta joyga** to'playdi."),
            ("life", "Klass — uy **chizmasi**: xonalar, eshiklar qayerda bo'lishi. Obyekt — chizma bo'yicha qurilgan **haqiqiy uy**. Bitta chizmadan yuzta uy qursa bo'ladi, har birining devori o'z rangida."),
            ("code", {
                "code": '''class Talaba:
    def __init__(self, ism, ball=0):
        self.ism = ism
        self.ball = ball


a = Talaba("Ali", 85)
b = Talaba("Lola")
print(a.ism, a.ball, b.ism, b.ball)
b.ball = 92
print(b.ball, a.ball, type(a).__name__, a is b)
print(a.__dict__)''',
                "out": '''Ali 85 Lola 0
92 85 Talaba False
{'ism': 'Ali', 'ball': 85}''',
                "lines": [(1, "Klass nomi Katta harfdan boshlanadi."),
                          (2, "`__init__` — **boshlang'ich sozlash**: obyekt yaratilganda o'zi chaqiriladi. `self` — hozir yaratilayotgan obyekt."),
                          (3, "`self.ism` — obyektning **atributi**. O'ngdagi `ism` — kelgan parametr. Nomlari bir xil, lekin boshqa narsa."),
                          (7, "Klassni funksiyadek chaqirdik: obyekt yaraldi va `__init__(obyekt, \"Ali\", 85)` bajarildi. `self` ni Python o'zi beradi."),
                          (10, "Atributni o'zgartirdik — faqat `b` da. Har obyektning o'z qiymatlari bor."),
                          (12, "Obyekt atributlari ichkarida lug'atda turadi.")],
            }),
            ("code", {
                "title": "self unutilsa",
                "code": '''class Talaba:
    def __init__(ism):
        pass


Talaba("Ali")''',
                "out": '''''',
                "error": "TypeError",
                "lines": [(2, "Birinchi parametr har doim obyektning o'zi. Python ikkita narsa berdi (obyekt va \"Ali\"), bizda joy bitta.")],
            }),
            ("h", "Yo'q atribut"),
            ("code", {
                "code": '''class Talaba:
    def __init__(self, ism):
        self.ism = ism


t = Talaba("Ali")
t.sinf = "9-A"
print(t.sinf, hasattr(t, "ball"), getattr(t, "ball", 0))
print(t.bal)''',
                "out": '''9-A False 0''',
                "error": "AttributeError: 'Talaba' object has no attribute 'bal'",
                "lines": [(7, "Python atributni keyin ham qo'shishga ruxsat beradi. Lekin yaxshi odat — hammasini `__init__` da e'lon qilish."),
                          (8, "Atribut bor-yo'qligini tekshirish va xavfsiz o'qish."),
                          (9, "Imlo xatosi — `AttributeError`.")],
            }),
            ("summary", [
                "Klass — chizma, obyekt — undan yasalgan narsa.",
                "`__init__` obyekt yaratilganda ishlaydi; `self` — o'sha obyekt.",
                "`self.nom = ...` — atribut; har obyektda alohida.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    def __init__(self, x):`\n`        self.x = x * 2`\n`print(A(5).x)`", ["10"], "class A:\n    def __init__(self, x):\n        self.x = x * 2\nprint(A(5).x)"),
            ("Obyekt yaratilganda o'zi chaqiriladigan metod?", ["__init__", "__init__()"]),
            ("Metodning birinchi parametri odatda qanday nomlanadi?", ["self"]),
        ],
        "quiz": [
            ("Klass nima?", ["Obyektlar chizmasi", "Obyekt", "Modul", "Funksiya turi"], "Qolip."),
            ("`self` nima?", ["Joriy obyekt", "Klass nomi", "Kalit so'z", "Ota klass"], "Python o'zi beradi."),
            ("`__init__` qachon chaqiriladi?", ["Obyekt yaratilganda", "Klass yozilganda", "Dastur oxirida", "Qo'lda"], "Avtomatik."),
            ("`a.ball = 5` boshqa obyektga ta'sir qiladimi?", ["Yo'q", "Ha", "Faqat keyingilariga", "Xato"], "Har birida alohida."),
            ("`self.ism = ism` dagi ikki `ism`?", ["Atribut va parametr", "Bir xil narsa", "Ikki atribut", "Xato"], "Nomi bir xil xolos."),
            ("Klass nomi qanday yoziladi?", ["KattaHarf bilan", "kichik_harf", "KATTA", "_chiziq"], "Kelishuv."),
            ("Yo'q atributni o'qish?", ["AttributeError", "None", "0", "NameError"], "getattr xavfsiz."),
        ],
    },
    {
        "id": "20.2",
        "title": "Metodlar, klass va obyekt atributlari",
        "body": [
            ("p", "Klass ichidagi funksiya — **metod**: obyekt qila oladigan ish."),
            ("code", {
                "code": '''class Hisob:
    def __init__(self, egasi, balans=0):
        self.egasi = egasi
        self.balans = balans

    def qosh(self, summa):
        self.balans += summa
        return self

    def yech(self, summa):
        if not self.yetadimi(summa):
            return False
        self.balans -= summa
        return True

    def yetadimi(self, summa):
        return summa <= self.balans


h = Hisob("Ali", 100)
h.qosh(50).qosh(25)
print(h.yech(500), h.yech(75), h.balans)
Hisob.qosh(h, 1000)
print(h.balans)''',
                "out": '''False True 100
1100''',
                "lines": [(7, "Metod `self` orqali o'z atributlarini o'qiydi va o'zgartiradi."),
                          (8, "O'zini qaytarsa, chaqiruvlarni **zanjir** qilsa bo'ladi."),
                          (11, "Boshqa metodini ham `self.` bilan chaqiradi. `self.` siz — `NameError`."),
                          (23, "`h.qosh(1000)` aslida shu: obyekt birinchi argument bo'lib boradi. `self` ning siri shu.")],
            }),
            ("h", "Klass atributi — hammaga umumiy"),
            ("code", {
                "code": '''class Talaba:
    maktab = "Respect School"
    soni = 0

    def __init__(self, ism):
        self.ism = ism
        Talaba.soni += 1


a, b = Talaba("Ali"), Talaba("Lola")
print(a.maktab, Talaba.soni)
Talaba.maktab = "RS"
print(a.maktab, b.maktab)
a.maktab = "Boshqa"
print(a.maktab, b.maktab, "maktab" in a.__dict__, "maktab" in b.__dict__)''',
                "out": '''Respect School 2
RS RS
Boshqa RS True False''',
                "lines": [(2, "Metodlardan tashqarida — **klass** atributi: bitta, hamma obyektga umumiy."),
                          (7, "Umumiy hisobni `Talaba.soni` orqali o'zgartiramiz. `self.soni += 1` faqat shu obyektda yangi atribut yaratardi."),
                          (12, "Klassda o'zgardi — hammada ko'rindi."),
                          (14, "Obyekt orqali yozsak, **obyektning o'zida** yangi atribut paydo bo'ladi va klassnikini yopadi.")],
            }),
            ("p", "O'qish tartibi: avval obyekt → keyin klass → keyin ota klass (21-mavzu). Yozish esa har doim ko'rsatilgan joyga."),
            ("h", "Tuzoq: umumiy ro'yxat"),
            ("code", {
                "code": '''class Xato:
    fanlar = []

    def qosh(self, fan):
        self.fanlar.append(fan)


class Togri:
    def __init__(self):
        self.fanlar = []

    def qosh(self, fan):
        self.fanlar.append(fan)


for Klass in [Xato, Togri]:
    ali, lola = Klass(), Klass()
    ali.qosh("fizika")
    print(Klass.__name__, ali.fanlar, lola.fanlar)''',
                "out": '''Xato ['fizika'] ['fizika']
Togri ['fizika'] []''',
                "lines": [(2, "Ro'yxat klassda — **bitta**. `append` uni joyida o'zgartiradi, hammada ko'rinadi (8.4)."),
                          (10, "`__init__` da — har obyektga yangi ro'yxat."),
                          (16, "Klass ham qiymat: o'zgaruvchiga olish, siklda aylantirish mumkin.")],
            }),
            ("summary", [
                "Metod — klass ichidagi funksiya; `h.m(x)` = `Klass.m(h, x)`.",
                "Klass atributi umumiy, obyektniki alohida.",
                "Umumiyni `Klass.nom` orqali o'zgartiring.",
                "Ro'yxat/lug'atni klass atributi qilmang — `__init__` da yarating.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    n = 1`\n`a = A()`\n`A.n = 5`\n`print(a.n)`", ["5"], "class A:\n    n = 1\na = A()\nA.n = 5\nprint(a.n)"),
            ("Natija nima?\n`class A:`\n`    n = 1`\n`a = A()`\n`b = A()`\n`a.n = 5`\n`print(b.n)`", ["1"], "class A:\n    n = 1\na = A()\nb = A()\na.n = 5\nprint(b.n)"),
            ("Natija nima?\n`class A:`\n`    def ikki(self, x):`\n`        return x * 2`\n`print(A().ikki(4))`", ["8"], "class A:\n    def ikki(self, x):\n        return x * 2\nprint(A().ikki(4))"),
        ],
        "quiz": [
            ("`h.qosh(5)` aslida?", ["Hisob.qosh(h, 5)", "qosh(5)", "h(5)", "Hisob(5)"], "self = h."),
            ("Metod ichida boshqa metod?", ["self.nom()", "nom()", "Klass()", "global nom"], "self. shart."),
            ("Klass atributi nechta?", ["Bitta, umumiy", "Har obyektda", "Ikkita", "Yo'q"], "Hammaga."),
            ("`self.soni += 1` (soni — klass atributi)?", ["Obyektda yangi atribut yaratadi", "Klassnikini oshiradi", "Xato", "Hech narsa"], "Yozish obyektga."),
            ("Klass atributi qilib `[]`?", ["Hamma obyektda umumiy bo'lib qoladi", "Har birida alohida", "Xato", "Tez"], "__init__ da yarating."),
            ("`return self` nima beradi?", ["Zanjir chaqiruv", "Yangi obyekt", "None", "Xato"], "h.a().b()."),
            ("Atribut qidirish tartibi?", ["Obyekt, klass, ota", "Klass, obyekt", "Ota, klass", "Tasodifiy"], "Ichkaridan."),
        ],
    },
    {
        "id": "20.3",
        "title": "__str__, __repr__ va amaliyot",
        "body": [
            ("p", "Obyektni `print` qilsangiz, `<__main__.Talaba object at 0x...>` chiqadi — foydasiz. Ikki **maxsus metod** buni tuzatadi:"),
            ("code", {
                "code": '''class Mahsulot:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx

    def __str__(self):
        return f"{self.nom}: {self.narx:,} so'm"

    def __repr__(self):
        return f"Mahsulot({self.nom!r}, {self.narx})"


m = Mahsulot("Non", 4000)
print(m)
print([m], repr(m), f"{m!r}")
print(str(m).upper())''',
                "out": '''Non: 4,000 so'm
[Mahsulot('Non', 4000)] Mahsulot('Non', 4000) Mahsulot('Non', 4000)
NON: 4,000 SO'M''',
                "lines": [(6, "`__str__` — **odam** uchun. `print` va `str()` shuni chaqiradi. `print` qilmaydi, matn **qaytaradi**!"),
                          (9, "`__repr__` — **dasturchi** uchun: qaysi klass, qanday qiymatlar. Yaxshisi — nusxalab qo'ysa bo'ladigan kod ko'rinishida."),
                          (15, "Ro'yxat ichida va xato qidirishda `__repr__` ishlatiladi.")],
            }),
            ("tip", "Faqat bittasini yozsangiz, `__repr__` ni yozing: `__str__` bo'lmasa, `print` ham shuni ishlatadi. Teskarisi emas."),
            ("h", "Amaliy: savatcha"),
            ("p", "Obyektlar bir-birini ichiga olishi mumkin. Savat mahsulotlarni emas, **qatorlarni** (mahsulot + soni) saqlaydi:"),
            ("code", {
                "code": '''class Mahsulot:
    def __init__(self, nom, narx):
        self.nom, self.narx = nom, narx


class Qator:
    def __init__(self, mahsulot, soni):
        self.mahsulot, self.soni = mahsulot, soni

    @property
    def summa(self):
        return self.mahsulot.narx * self.soni


class Savat:
    def __init__(self):
        self.qatorlar = {}

    def qosh(self, mahsulot, soni=1):
        if soni < 1:
            raise ValueError("soni musbat bo'lsin")
        if mahsulot.nom in self.qatorlar:
            self.qatorlar[mahsulot.nom].soni += soni
        else:
            self.qatorlar[mahsulot.nom] = Qator(mahsulot, soni)

    def jami(self):
        return sum(q.summa for q in self.qatorlar.values())

    def __str__(self):
        chek = [f"{q.mahsulot.nom:<6}x{q.soni:<3}{q.summa:>8,}" for q in self.qatorlar.values()]
        return "\\n".join([*chek, f"JAMI {self.jami():>13,}"])


non, sut = Mahsulot("Non", 4000), Mahsulot("Sut", 12000)
s = Savat()
s.qosh(non, 2)
s.qosh(sut)
s.qosh(non)
print(s)''',
                "out": '''Non   x3    12,000
Sut   x1    12,000
JAMI        24,000''',
                "lines": [(10, "`@property` — metodni atribut kabi, qavssiz o'qish (22.2): `q.summa`."),
                          (20, "Yaroqsiz qiymat — xato (17.3). Obyekt hech qachon buzuq holatda bo'lmasin."),
                          (23, "Bor bo'lsa sonini oshiramiz, yo'q bo'lsa yangi qator."),
                          (30, "Chekni chiqarish — savatning o'z ishi. Hisoblash (`jami`) alohida metodda.")],
            }),
            ("summary", [
                "`__str__` — odam uchun, `__repr__` — dasturchi uchun; matn qaytaradi.",
                "Obyektlar bir-birini o'z ichiga oladi (savat → qator → mahsulot).",
                "Metodlar bitta ish qilsin; buzuq holatga yo'l qo'ymang.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    def __str__(self):`\n`        return \"salom\"`\n`print(A())`", ["salom"], 'class A:\n    def __str__(self):\n        return "salom"\nprint(A())'),
            ("Natija nima?\n`class A:`\n`    def __repr__(self):`\n`        return \"A()\"`\n`print([A()])`", ["[A()]"], 'class A:\n    def __repr__(self):\n        return "A()"\nprint([A()])'),
            ("Dasturchi uchun ko'rinish beruvchi maxsus metod?", ["__repr__", "__repr__()"]),
        ],
        "quiz": [
            ("`print(obyekt)` nimani chaqiradi?", ["__str__", "__init__", "__len__", "__print__"], "Bo'lmasa __repr__."),
            ("`print([obyekt])`?", ["__repr__", "__str__", "__list__", "Xato"], "Ro'yxat ichida."),
            ("`__str__` nima qilishi kerak?", ["Matn qaytarishi", "print qilishi", "None qaytarishi", "Fayl yozishi"], "return."),
            ("Faqat bittasini yozsangiz?", ["__repr__", "__str__", "__init__", "Ikkalasi shart"], "print ham ishlatadi."),
            ("`@property` li `summa` ni o'qish?", ["q.summa", "q.summa()", "summa(q)", "q[\"summa\"]"], "Qavssiz."),
            ("`raise ValueError` metodda nega?", ["Buzuq holatga yo'l qo'ymaslik", "Tezlik", "Chiroy", "Majburiy"], "Himoya."),
        ],
    },
]

HOMEWORK = [
    "1) `Kitob` (nom, muallif, sahifa, oqilgan=0): `oqi(n)`, `foiz()`, `tugadimi()`, `__str__`, `__repr__`.",
    "2) `BankHisob`: egasi, balans; pul qo'shish, yechish, boshqa hisobga o'tkazish. Noto'g'ri summada `ValueError`. Nechta hisob ochilganini klass atributida sanang.",
    "3) `Kutubxona` klassi ichida `Kitob` lar: qo'shish, muallif bo'yicha qidirish, o'qilmaganlarni chiqarish.",
]

EXTRA = [
    ("`Talaba(\"Ali\")` nima?", ["Yangi obyekt", "Klass", "Metod", "Xato"], "__init__ chaqiriladi."),
    ("Metodda `self` ni unutsangiz?", ["TypeError", "Ishlaydi", "None", "NameError doim"], "Argumentlar soni mos emas."),
    ("`a.__dict__`?", ["Obyekt atributlari lug'ati", "Metodlar", "Klass nomi", "Xato"], "Ichki saqlash."),
    ("Klass atributini hammaga o'zgartirish?", ["Klass.nom = x", "obyekt.nom = x", "self.nom = x", "global nom"], "Umumiy."),
    ("`hasattr(t, \"x\")`?", ["x atributi bormi", "x ni yaratadi", "x ni o'chiradi", "Xato"], "True/False."),
    ("OOP'ning foydasi?", ["Ma'lumot va amal bir joyda", "Kod tezroq ishlaydi", "Kam xotira", "Fayl kichik"], "Tartib."),
]
