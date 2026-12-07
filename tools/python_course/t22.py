"""22-mavzu: Inkapsulyatsiya va property.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 31 va 38-boblari, "Encapsulation in Python 6-dars" va "Access Modifiers Python 7-dars" slaydlari bilan solishtirilgan.
Qo'shilgan: __x nima uchun aslida kerak (merosda to'qnashuv), __slots__, hisoblanadigan va keshlanadigan property.
"""

STYLE = 2

TOPIC = {
    "id": 22,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "Inkapsulyatsiya va property",
    "emoji": "🔒",
    "description": "Public, _protected va __private kelishuvlari, name mangling, getter/setter va @property.",
}

LESSONS = [
    {
        "id": "22.1",
        "title": "Public, _protected va __private",
        "body": [
            ("p", "**Inkapsulyatsiya** — ma'lumotni va u bilan ishlash qoidalarini bitta joyda saqlash, ichki tafsilotlarni esa **yashirish**."),
            ("life", "Bankomat: siz tugmalarni bosasiz (ochiq), lekin ichidagi pul qutisiga qo'l tiqolmaysiz. Balans faqat **qoidalar orqali** o'zgaradi."),
            ("code", {
                "title": "Muammo: hamma narsa ochiq",
                "code": '''class Hisob:
    def __init__(self, balans):
        self.balans = balans


h = Hisob(100)
h.balans = -999_999
print(h.balans)''',
                "out": '''-999999''',
                "lines": [(7, "Hech qanday tekshiruvsiz manfiy balans. Bitta imlo xatosi — buzuq ma'lumot.")],
            }),
            ("table", [
                ["Yozilishi", "Nomi", "Ma'nosi"],
                ["`balans`", "public", "Hamma foydalanadi"],
                ["`_balans`", "protected", "\"Ichki narsa, tegmang\" — **kelishuv**, Python to'smaydi"],
                ["`__balans`", "private", "Nomi o'zgartiriladi: `_Klass__balans`"],
            ]),
            ("code", {
                "code": '''class Hisob:
    def __init__(self, balans):
        self._balans = balans
        self.__pin = "1234"

    def yech(self, summa):
        if not 0 < summa <= self._balans:
            return False
        self._balans -= summa
        return True

    def tekshir(self, pin):
        return pin == self.__pin


h = Hisob(100)
print(h.yech(500), h.yech(30), h._balans, h.tekshir("1234"))
print([a for a in vars(h)])
print(h._Hisob__pin)
print(h.__pin)''',
                "out": '''False True 70 True
['_balans', '_Hisob__pin']
1234''',
                "error": "AttributeError: 'Hisob' object has no attribute '__pin'",
                "lines": [(6, "Balans faqat shu eshikdan o'zgaradi — qoida bir joyda."),
                          (17, "`_balans` ni o'qisa bo'ladi: pastki chiziq — odamlar orasidagi kelishuv, qulf emas."),
                          (18, "`__pin` ichkarida `_Hisob__pin` bo'lib saqlangan (**name mangling**)."),
                          (19, "Istasangiz, baribir topasiz. Demak bu **xavfsizlik emas**, adashishdan himoya."),
                          (20, "Oddiy nom bilan esa topilmaydi.")],
            }),
            ("warn", "`__nom` — parolni yashirish vositasi emas! Haqiqiy himoya: xeshlash, server tomonda saqlash, ruxsatlar."),
            ("h", "__ aslida nima uchun?"),
            ("p", "Merosda nomlar **to'qnashmasligi** uchun: ota va bolada bir xil ichki nom bo'lsa, bir-birini buzmaydi:"),
            ("code", {
                "code": '''class Ota:
    def __init__(self):
        self.__holat = "ota"

    def ota_holati(self):
        return self.__holat


class Bola(Ota):
    def __init__(self):
        super().__init__()
        self.__holat = "bola"

    def bola_holati(self):
        return self.__holat


b = Bola()
print(b.ota_holati(), b.bola_holati(), sorted(vars(b)))''',
                "out": '''ota bola ['_Bola__holat', '_Ota__holat']''',
                "lines": [(12, "Bola otasining ichki `__holat` ini bilmasdan xuddi shu nomni ishlatdi."),
                          (19, "Ikkalasi ham butun: `_Ota__holat` va `_Bola__holat` — alohida.")],
            }),
            ("summary", [
                "`nom` — ochiq, `_nom` — ichki (kelishuv), `__nom` — nomi o'zgaradi.",
                "Python hech narsani qattiq to'smaydi; bu xavfsizlik emas.",
                "O'zgarish metod orqali, tekshiruv bilan bo'lsin.",
                "`__` merosda nom to'qnashuvidan saqlaydi.",
            ]),
        ],
        "exercises": [
            ("`class A` ichidagi `__x` aslida qanday nom bilan saqlanadi?", ["_A__x"]),
            ("\"Ichki, tegmang\" kelishuvi necha pastki chiziq? (raqam)", ["1"]),
            ("Natija nima?\n`class A:`\n`    def __init__(self):`\n`        self.__x = 5`\n`    def oqi(self):`\n`        return self.__x`\n`print(A().oqi())`", ["5"], "class A:\n    def __init__(self):\n        self.__x = 5\n    def oqi(self):\n        return self.__x\nprint(A().oqi())"),
        ],
        "quiz": [
            ("`_balans` ni tashqaridan o'qish?", ["Mumkin, lekin kelishuvga zid", "AttributeError", "SyntaxError", "None"], "To'smaydi."),
            ("`h.__pin` (tashqaridan)?", ["AttributeError", "Qiymat", "None", "Ogohlantirish"], "Nomi o'zgargan."),
            ("`__pin` parolni himoya qiladimi?", ["Yo'q", "Ha", "Faqat Windows'da", "Shifrlaydi"], "_Klass__pin bilan topiladi."),
            ("Inkapsulyatsiya maqsadi?", ["Ma'lumot faqat qoidalar orqali o'zgarsin", "Tezlik", "Kod qisqarsin", "Meros"], "Bir joyda."),
            ("`__` ning asl vazifasi?", ["Merosda nom to'qnashmasin", "Shifrlash", "Tezlik", "Konstanta"], "Name mangling."),
            ("`__init__` private'mi?", ["Yo'q, maxsus metod", "Ha", "Protected", "Xato"], "Ikki tomonida __."),
        ],
    },
    {
        "id": "22.2",
        "title": "@property — getter va setter",
        "body": [
            ("p", "`get_balans()` va `set_balans()` yozish shart emas. `@property` metodni **atributdek** ishlatish imkonini beradi: tashqaridan oddiy `t.ball`, ichida esa tekshiruv."),
            ("life", "Termostat: siz shunchaki 22 ni qo'yasiz. Ichida esa \"22 ruxsat etilganmi?\" tekshiruvi va isitgichni yoqish ishlaydi."),
            ("code", {
                "code": '''class Talaba:
    def __init__(self, ism, ball):
        self.ism = ism
        self.ball = ball

    @property
    def ball(self):
        return self._ball

    @ball.setter
    def ball(self, qiymat):
        if not 0 <= qiymat <= 100:
            raise ValueError(f"ball 0-100 bo'lsin, {qiymat} keldi")
        self._ball = qiymat

    @property
    def baho(self):
        return 5 if self._ball >= 86 else 4 if self._ball >= 71 else 3


t = Talaba("Ali", 75)
t.ball += 15
print(t.ball, t.baho)
try:
    t.ball = 500
except ValueError as x:
    print(x)
print(t.ball)
t.baho = 5''',
                "out": '''90 5
ball 0-100 bo'lsin, 500 keldi
90''',
                "error": "AttributeError: property 'baho' of 'Talaba' object has no setter",
                "lines": [(4, "`__init__` da ham **setter** orqali o'tadi — boshidanoq tekshiriladi."),
                          (6, "Getter: `t.ball` o'qilganda shu ishlaydi."),
                          (8, "Haqiqiy qiymat `_ball` da. Bu yerda `self.ball` yozilsa, getter o'zini chaqiraverib `RecursionError` berardi!"),
                          (10, "Setter: `t.ball = ...` yozilganda shu ishlaydi."),
                          (16, "Faqat getter — **hisoblanadigan**, faqat o'qiladigan atribut. Ball o'zgarsa, baho o'zi yangilanadi."),
                          (28, "Yaroqsiz qiymat saqlanmadi."),
                          (29, "Setteri yo'q — yozib bo'lmaydi.")],
            }),
            ("h", "Nega boshidan property yozish shart emas?"),
            ("p", "Python'da oddiy `self.narx` bilan boshlang. Keyin tekshiruv kerak bo'lsa, uni `property` ga aylantirasiz — **tashqi kod o'zgarmaydi**, chunki yozilishi bir xil. Java'dagidek oldindan getter/setter yozish kerak emas."),
            ("h", "Keshlanadigan property"),
            ("code", {
                "code": '''from functools import cached_property


class Hisobot:
    def __init__(self, sonlar):
        self.sonlar = sonlar

    @cached_property
    def jami(self):
        print("(hisoblandi)")
        return sum(self.sonlar)


h = Hisobot([1, 2, 3])
print(h.jami, h.jami)
h.sonlar.append(100)
print(h.jami)
del h.jami
print(h.jami)''',
                "out": '''(hisoblandi)
6 6
6
(hisoblandi)
106''',
                "lines": [(8, "Birinchi o'qishda hisoblaydi va natijani obyektda saqlaydi."),
                          (15, "Ikkinchi o'qish — tayyor natija, hisoblash bo'lmadi."),
                          (17, "Ma'lumot o'zgardi, kesh esa **eski**! Shuning uchun faqat o'zgarmaydigan narsaga ishlating."),
                          (18, "Keshni tozalash — keyingi o'qishda qayta hisoblanadi.")],
            }),
            ("h", "__slots__ — ruxsat etilgan atributlar"),
            ("code", {
                "code": '''class Nuqta:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


n = Nuqta(1, 2)
n.x = 5
print(n.x)
n.z = 3''',
                "out": '''5''',
                "error": "AttributeError",
                "lines": [(2, "Faqat shu atributlar bo'ladi. Xotira tejaladi (millionlab obyektda sezilarli) va imlo xatosi darrov bilinadi."),
                          (11, "Yangi atribut qo'shib bo'lmaydi.")],
            }),
            ("summary", [
                "`@property` — getter, `@nom.setter` — tekshiruv bilan yozish.",
                "Ichida `self._nom` ishlating, aks holda cheksiz rekursiya.",
                "Faqat getter — faqat o'qiladigan, hisoblanadigan atribut.",
                "Oddiy atributdan boshlang, kerak bo'lsa property'ga aylantiring.",
            ]),
        ],
        "exercises": [
            ("Metodni atributdek o'qitadigan dekorator?", ["@property", "property"]),
            ("`ball` property'si uchun setter dekoratori?", ["@ball.setter", "ball.setter"]),
            ("Natija nima?\n`class A:`\n`    @property`\n`    def x(self):`\n`        return 7`\n`print(A().x)`", ["7"], "class A:\n    @property\n    def x(self):\n        return 7\nprint(A().x)"),
        ],
        "quiz": [
            ("Getter ichida `return self.ball` (ball — property)?", ["RecursionError", "Ishlaydi", "None", "AttributeError"], "O'zini chaqiradi."),
            ("`t.ball = 500` nimani chaqiradi?", ["Setter", "Getter", "__init__", "Hech nimani"], "Tekshiruv."),
            ("Setteri yo'q property'ga yozish?", ["AttributeError", "Ishlaydi", "None", "Yangi atribut"], "Faqat o'qish."),
            ("Python'da boshidan getter/setter yozish?", ["Kerak emas", "Shart", "Taqiqlangan", "Faqat int uchun"], "Keyin aylantirsa bo'ladi."),
            ("`cached_property` xavfi?", ["Ma'lumot o'zgarsa kesh eskiradi", "Sekin", "Xotira", "Xavf yo'q"], "del bilan tozalanadi."),
            ("`__slots__` foydasi?", ["Xotira va imlo xatosidan himoya", "Meros", "Shifrlash", "Saralash"], "Ruxsat etilganlar."),
        ],
    },
]

HOMEWORK = [
    "1) `Harorat`: `selsiy` property (−273.15 dan past bo'lmasin), `farengeyt` — o'qish va yozish mumkin bo'lgan hisoblanadigan property.",
    "2) `Foydalanuvchi`: `email` setter'da tekshirilsin (`@` va `.`), parol xeshlab saqlansin (`hashlib.sha256` — mashq uchun), `tekshir(parol)`.",
    "3) Eski klassingizdagi ochiq atributni property'ga aylantiring; undan foydalanadigan kod o'zgarmasligiga ishonch hosil qiling.",
]

EXTRA = [
    ("`_x` nimani bildiradi?", ["Ichki, kelishuv", "Taqiqlangan", "Konstanta", "Global"], "Protected."),
    ("`@property` qavssiz o'qiladimi?", ["Ha", "Yo'q", "Faqat setter bilan", "Faqat int"], "t.baho."),
    ("`_Klass__x` qayerdan keladi?", ["Name mangling", "Meros", "Import", "Xato"], "__x dan."),
    ("Hisoblanadigan atribut foydasi?", ["Doim yangi qiymat", "Tezroq", "Kam kod", "Majburiy"], "baho misoli."),
    ("Setter nega kerak?", ["Yozishda tekshirish", "O'qish", "O'chirish", "Meros"], "Yaroqsizni rad etadi."),
    ("Inkapsulyatsiya hayotiy misoli?", ["Bankomat", "Ko'zgu", "Daryo", "Soya"], "Faqat tugmalar orqali."),
]
