"""21-mavzu: Meros.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 29–31-boblari va "Python Inheritance 4-dars" slaydi bilan solishtirilgan.
Qo'shilgan: meros o'rniga tarkib (composition); hamkor super() ko'p merosda; mixin; tayyor klassni kengaytirish.
"""

STYLE = 2

TOPIC = {
    "id": 21,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "Meros (inheritance)",
    "emoji": "🧬",
    "description": "Ota va bola klasslar, super(), metodni qayta yozish, isinstance/issubclass, ko'p darajali va ko'p merosli klasslar, MRO.",
}

LESSONS = [
    {
        "id": "21.1",
        "title": "Meros va super()",
        "body": [
            ("p", "Talaba ham, o'qituvchi ham — odam: ikkalasining ismi va yoshi bor. Bir xil kodni ikki klassga yozmaslik uchun umumiysini **ota klass**ga chiqaramiz, bolalar esa uni **meros** oladi."),
            ("life", "Farzand ota-onasidan familiya va ko'z rangini oladi, lekin o'z kasbi ham bor."),
            ("code", {
                "code": '''class Odam:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def tanishtir(self):
        return f"{self.ism}, {self.yosh} yosh"


class Talaba(Odam):
    def __init__(self, ism, yosh, kurs):
        super().__init__(ism, yosh)
        self.kurs = kurs

    def keyingi_kurs(self):
        self.kurs += 1
        return self.kurs


class Qorovul(Odam):
    pass


t = Talaba("Ali", 19, 2)
print(t.tanishtir(), "|", t.keyingi_kurs())
print(Qorovul("Vali aka", 55).tanishtir())''',
                "out": '''Ali, 19 yosh | 3
Vali aka, 55 yosh''',
                "lines": [(10, "Qavsda — ota klass. `Talaba` hamma metodlarni oldi."),
                          (12, "`super()` — \"otam\". Umumiy qismni ota sozlasin, biz faqat o'zimiznikini qo'shamiz."),
                          (20, "O'z `__init__` i yo'q — otaniki ishlaydi."),
                          (25, "`tanishtir` `Talaba` da yo'q, Python uni otasidan topdi.")],
            }),
            ("code", {
                "title": "super() unutilsa",
                "code": '''class Odam:
    def __init__(self, ism):
        self.ism = ism


class Talaba(Odam):
    def __init__(self, ism, kurs):
        self.kurs = kurs


print(Talaba("Ali", 2).ism)''',
                "out": '''''',
                "error": "AttributeError: 'Talaba' object has no attribute 'ism'",
                "lines": [(7, "Bola o'z `__init__` ini yozdi — otaniki endi **o'zi chaqirilmaydi**. `ism` o'rnatilmay qoldi.")],
            }),
            ("h", "Meros yoki tarkib?"),
            ("p", "Savol bering: \"**X — bu Y mi?**\" Talaba — odam ✅ meros. \"**X da Y bormi?**\" Mashinada dvigatel bor ✅ **tarkib** (ichida saqlash). Mashina — dvigatel emas!"),
            ("code", {
                "code": '''class Dvigatel:
    def yoq(self):
        return "dvigatel yondi"


class Mashina:
    def __init__(self, nom):
        self.nom = nom
        self.dvigatel = Dvigatel()

    def yur(self):
        return f"{self.nom}: {self.dvigatel.yoq()}, yurdik"


print(Mashina("Cobalt").yur())''',
                "out": '''Cobalt: dvigatel yondi, yurdik''',
                "lines": [(9, "Meros olmadik — ichiga qo'ydik. Dvigatelni boshqasiga almashtirish ham oson."),
                          (12, "Ishni ichidagi obyektga topshiramiz.")],
            }),
            ("summary", [
                "`class Bola(Ota)` — hamma metodlarni oladi.",
                "`super().__init__(...)` — ota qismini sozlash; unutmang.",
                "\"X — bu Y\" → meros; \"X da Y bor\" → tarkib.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    def f(self): return 1`\n`class B(A): pass`\n`print(B().f())`", ["1"], "class A:\n    def f(self): return 1\nclass B(A): pass\nprint(B().f())"),
            ("Ota klass metodiga murojaat funksiyasi?", ["super()", "super"]),
            ("`Talaba` klassi `Odam` dan meros olsin: `class Talaba____:`", ["(Odam)"]),
        ],
        "quiz": [
            ("Meros nima beradi?", ["Ota metod va atributlarini", "Nusxa obyekt", "Tezlik", "Xavfsizlik"], "Qayta yozmaslik."),
            ("Bolada `__init__` bo'lsa, otaniki?", ["O'zi chaqirilmaydi", "O'zi chaqiriladi", "Xato", "Ikki marta"], "super() kerak."),
            ("Bolada `__init__` bo'lmasa?", ["Otaniki ishlaydi", "Xato", "Bo'sh", "None"], "Meros."),
            ("Mashina va dvigatel?", ["Tarkib", "Meros", "Ikkalasi ham emas", "Ko'p meros"], "Ichida bor."),
            ("Metod qayerdan qidiriladi?", ["Avval bola, keyin ota", "Avval ota", "Tasodifiy", "Faqat bola"], "Yuqoriga."),
            ("`super()` nima?", ["Ota klassga murojaat", "Yangi obyekt", "Global", "Xato"], "MRO bo'yicha keyingisi."),
        ],
    },
    {
        "id": "21.2",
        "title": "Metodni qayta yozish va isinstance",
        "body": [
            ("p", "Bola ota metodini o'zicha **qayta yozishi** (overriding) mumkin: to'liq almashtirish yoki otaniki ustiga qo'shish."),
            ("code", {
                "code": '''class Xodim:
    def __init__(self, ism, oylik):
        self.ism, self.oylik = ism, oylik

    def hisobla(self):
        return self.oylik

    def hisobot(self):
        return f"{type(self).__name__} {self.ism}: {self.hisobla():,}"


class Sotuvchi(Xodim):
    def __init__(self, ism, oylik, savdo):
        super().__init__(ism, oylik)
        self.savdo = savdo

    def hisobla(self):
        return super().hisobla() + self.savdo * 5 // 100


class Amaliyotchi(Xodim):
    def hisobla(self):
        return 1_000_000


for x in [Xodim("Ali", 5_000_000), Sotuvchi("Lola", 3_000_000, 20_000_000), Amaliyotchi("Bek", 0)]:
    print(x.hisobot())''',
                "out": '''Xodim Ali: 5,000,000
Sotuvchi Lola: 4,000,000
Amaliyotchi Bek: 1,000,000''',
                "lines": [(9, "Ota `self.hisobla()` ni chaqiradi. Qaysi klassning obyekti bo'lsa, **o'shaniki** ishlaydi — bolani bilmasa ham."),
                          (18, "Kengaytirish: otaniki + o'zimizniki."),
                          (23, "To'liq almashtirish: otaniki chaqirilmadi.")],
            }),
            ("h", "isinstance va issubclass"),
            ("code", {
                "code": '''class A: ...
class B(A): ...


b = B()
print(isinstance(b, B), isinstance(b, A), isinstance(b, (int, A)))
print(type(b) is A, issubclass(B, A), issubclass(A, B))
print(B.__mro__[-1].__name__, isinstance(5, object))''',
                "out": '''True True True
False True False
object True''',
                "lines": [(1, "`...` — bo'sh tana (`pass` kabi)."),
                          (6, "`isinstance` merosni hisobga oladi: bola — otaning ham obyekti."),
                          (7, "`type(b) is A` — aynan shu klassmi? Odatda `isinstance` to'g'riroq."),
                          (8, "Hamma klasslarning eng ustki otasi — `object`.")],
            }),
            ("h", "Tayyor klassni kengaytirish"),
            ("code", {
                "code": '''class Sanovchi(dict):
    def __missing__(self, kalit):
        return 0


s = Sanovchi()
for harf in "banan":
    s[harf] += 1
print(dict(s), s["z"], len(s))''',
                "out": '''{'b': 1, 'a': 2, 'n': 2} 0 3''',
                "lines": [(1, "Tayyor `dict` dan meros: hamma imkoniyatlari bor."),
                          (2, "`__missing__` — kalit topilmaganda chaqiriladi. Endi `KeyError` yo'q, 0 qaytadi."),
                          (9, "O'qish yangi kalit qo'shmadi.")],
            }),
            ("summary", [
                "Qayta yozish: bola metodi otanikini almashtiradi; `super().m()` bilan kengaytiradi.",
                "Ota `self.m()` desa, bola versiyasi ishlaydi.",
                "`isinstance` merosni hisobga oladi.",
                "Tayyor `dict`, `list`, `Exception` dan ham meros olsa bo'ladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    def f(self): return \"A\"`\n`class B(A):`\n`    def f(self): return super().f() + \"B\"`\n`print(B().f())`", ["AB"], 'class A:\n    def f(self): return "A"\nclass B(A):\n    def f(self): return super().f() + "B"\nprint(B().f())'),
            ("Natija nima?\n`class A: pass`\n`class B(A): pass`\n`print(isinstance(B(), A))`", ["True"], "class A: pass\nclass B(A): pass\nprint(isinstance(B(), A))"),
            ("Hamma klasslarning eng ustki otasi?", ["object"]),
        ],
        "quiz": [
            ("Overriding nima?", ["Ota metodini bolada qayta yozish", "Ikki metod bir nomda", "Meros olish", "O'chirish"], "Almashtirish."),
            ("`super().m()` nima uchun?", ["Otanikini ham ishlatish", "O'chirish", "Yangi obyekt", "Global"], "Kengaytirish."),
            ("Ota ichidagi `self.m()` bola obyektida?", ["Bola metodi", "Ota metodi", "Ikkalasi", "Xato"], "self — bola."),
            ("`isinstance(bola, Ota)`?", ["True", "False", "Xato", "None"], "Meros."),
            ("`type(b) is A` (B(A))?", ["False", "True", "Xato", "None"], "Aynan klass."),
            ("`issubclass(A, B)` (B(A))?", ["False", "True", "Xato", "None"], "Teskarisi."),
        ],
    },
    {
        "id": "21.3",
        "title": "Ko'p darajali va ko'p merosli klasslar, MRO",
        "body": [
            ("p", "**Ko'p darajali:** A → B → C (bobo, ota, nabira). **Ko'p merosli:** bitta klassning bir nechta otasi. Python metodni qaysi tartibda qidiradi? Javob — **MRO** (Method Resolution Order):"),
            ("code", {
                "code": '''class Uchuvchi:
    def harakat(self):
        return "uchadi"


class Suzuvchi:
    def harakat(self):
        return "suzadi"

    def nafas(self):
        return "suv ostida"


class Ordak(Uchuvchi, Suzuvchi):
    pass


o = Ordak()
print(o.harakat(), o.nafas())
print([k.__name__ for k in Ordak.__mro__])''',
                "out": '''uchadi suv ostida
['Ordak', 'Uchuvchi', 'Suzuvchi', 'object']''',
                "lines": [(14, "Ikki ota. Tartib muhim: **chapdan o'ngga**."),
                          (19, "`harakat` ikkalasida bor — chapdagisi yutdi. `nafas` faqat `Suzuvchi` da."),
                          (20, "Qidirish ro'yxati: klassning o'zi, otalari tartib bilan, oxirida `object`.")],
            }),
            ("h", "super() va MRO"),
            ("p", "`super()` aslida \"otam\" emas, \"**MRO'dagi keyingisi**\". Ko'p merosda har klass `super()` ni chaqirsa, zanjirdagi hammasi bir martadan ishlaydi:"),
            ("code", {
                "code": '''class Asos:
    def saqla(self):
        return ["saqlandi"]


class Jurnal(Asos):
    def saqla(self):
        return ["jurnalga yozildi"] + super().saqla()


class Tekshir(Asos):
    def saqla(self):
        return ["tekshirildi"] + super().saqla()


class Hujjat(Tekshir, Jurnal):
    pass


print(Hujjat().saqla())
print(" -> ".join(k.__name__ for k in Hujjat.__mro__))''',
                "out": '''['tekshirildi', 'jurnalga yozildi', 'saqlandi']
Hujjat -> Tekshir -> Jurnal -> Asos -> object''',
                "lines": [(11, "`Tekshir` ning otasi `Asos`, lekin bu yerda `super()` **`Jurnal`** ga o'tdi — MRO'da keyingisi u."),
                          (20, "Uchala qadam ham bajarildi, `Asos` esa faqat bir marta."),
                          (21, "\"Olmos\" shakli: umumiy ota eng oxirida turadi.")],
            }),
            ("h", "Mixin — kichik qo'shimcha"),
            ("code", {
                "code": '''import json


class JsonMixin:
    def json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)


class Nuqta(JsonMixin):
    def __init__(self, x, y):
        self.x, self.y = x, y


class Shahar(JsonMixin):
    def __init__(self, nom):
        self.nom = nom


print(Nuqta(1, 2).json(), Shahar("Xiva").json())''',
                "out": '''{"x": 1, "y": 2} {"nom": "Xiva"}''',
                "lines": [(4, "**Mixin** — o'zi mustaqil obyekt emas, boshqalarga bitta imkoniyat qo'shadigan klass."),
                          (19, "Ikki begona klass bir xil imkoniyat oldi.")],
            }),
            ("code", {
                "title": "Mumkin bo'lmagan tartib",
                "code": '''class A: ...
class B(A): ...


class C(A, B): ...''',
                "out": '''''',
                "error": "TypeError: Cannot create a consistent method resolution order (MRO)",
                "lines": [(5, "\"A oldin\" deyapmiz, lekin `B` — `A` ning bolasi va undan oldin turishi shart. Python bunday klassni yaratmaydi.")],
            }),
            ("warn", "Ko'p merosni kam ishlating. Chalkashsa — tarkib (21.1) deyarli har doim soddaroq."),
            ("summary", [
                "MRO — metod qidirish tartibi: `Klass.__mro__`.",
                "`super()` — MRO'dagi keyingi klass.",
                "Mixin — bitta imkoniyat qo'shuvchi klass.",
                "Ko'p meros o'rniga ko'pincha tarkib yaxshi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    x = 1`\n`class B:`\n`    x = 2`\n`class C(B, A): pass`\n`print(C.x)`", ["2"], "class A:\n    x = 1\nclass B:\n    x = 2\nclass C(B, A): pass\nprint(C.x)"),
            ("Metod qidirish tartibini saqlaydigan klass atributi?", ["__mro__", "mro"]),
            ("Bitta imkoniyat qo'shuvchi yordamchi klass nima deyiladi?", ["mixin"]),
        ],
        "quiz": [
            ("`class C(A, B)` da ikkalasida `f` bo'lsa?", ["A niki", "B niki", "Xato", "Ikkalasi"], "Chapdan o'ngga."),
            ("MRO oxirida nima turadi?", ["object", "Klassning o'zi", "Birinchi ota", "None"], "Eng ustki ota."),
            ("`super()` ko'p merosda?", ["MRO'dagi keyingi klass", "Doim birinchi ota", "Oxirgi ota", "object"], "Zanjir."),
            ("Mixin nima?", ["Qo'shimcha imkoniyat klassi", "Xato turi", "Modul", "Mustaqil obyekt"], "Aralashtiriladi."),
            ("`class C(A, B)`, bu yerda `B(A)`?", ["TypeError", "Ishlaydi", "A yutadi", "B yutadi"], "Ziddiyatli tartib."),
            ("Chalkash ko'p meros o'rniga?", ["Tarkib", "Global", "Nusxa kod", "lambda"], "Ichida saqlash."),
        ],
    },
]

HOMEWORK = [
    "1) `Shakl` → `Doira`, `Tortburchak`, `Kvadrat(Tortburchak)`: `yuza()`, `perimetr()`, `__str__`. Aralash ro'yxatning umumiy yuzini toping.",
    "2) `Hisob` → `JamgarmaHisob` (foiz qo'shadi), `KreditHisob` (limitgacha minusga tushadi). `yech` ni qayta yozing.",
    "3) `VaqtMixin`: obyekt yaratilgan vaqtni saqlaydi va \"necha soniya oldin\" ni aytadi. Uni ikki klassga qo'shing.",
]

EXTRA = [
    ("`class B(A)` da A?", ["Ota klass", "Bola klass", "Obyekt", "Modul"], "B meros oladi."),
    ("`super().__init__()` qayerda yoziladi?", ["Bola __init__ ida", "Ota __init__ ida", "Klassdan tashqarida", "Hech qayerda"], "Ota qismini sozlash."),
    ("Talaba va Odam munosabati?", ["Meros", "Tarkib", "Mixin", "Yo'q"], "Talaba — odam."),
    ("`isinstance(True, int)`?", ["True", "False", "Xato", "None"], "bool int dan meros."),
    ("Uyda oshxona bor?", ["Tarkib", "Meros", "Override", "MRO"], "Ichida."),
    ("Bola metodi ota metodini to'liq almashtirishi?", ["super() chaqirmaydi", "super() shart", "Mumkin emas", "Xato"], "Qayta yozish."),
]
