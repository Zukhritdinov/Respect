"""24-mavzu: Abstraksiya.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 29-bob (Abstract Superclasses) va "Python Abstraction 5-dars" slaydi bilan solishtirilgan.
Qo'shilgan: NotImplementedError usuli va farqi, abstrakt property, super() bilan abstrakt metod tanasi, runtime_checkable Protocol.
"""

STYLE = 2

TOPIC = {
    "id": 24,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "Abstraksiya",
    "emoji": "🧱",
    "description": "abc moduli, abstrakt klass va metodlar, interfeys g'oyasi va amaliy misol: to'lov tizimlari.",
}

LESSONS = [
    {
        "id": "24.1",
        "title": "Abstrakt klass va abstrakt metod",
        "body": [
            ("p", "**Abstraksiya** — \"**nima** qilishi\" ni belgilab, \"**qanday** qilishi\" ni yashirish yoki keyinga qoldirish."),
            ("life", "Mashina haydayotganda rul va pedallarni bilasiz, dvigatel ichini emas. Har mashinada rul **bo'lishi shart** — bu shartnoma. Dvigatel benzinlimi, elektrlimi — har zavodning ishi."),
            ("h", "Muammo: shartnoma buzilsa"),
            ("code", {
                "title": "Xato juda kech bilindi",
                "code": '''class Shakl:
    def yuza(self):
        raise NotImplementedError


class Doira(Shakl):
    def yuzaa(self):
        return 3.14


d = Doira()
print("obyekt yaratildi")
d.yuza()''',
                "out": '''obyekt yaratildi''',
                "error": "NotImplementedError",
                "lines": [(3, "Eski usul: \"bolalar yozsin\"."),
                          (7, "Dasturchi nomni xato yozdi: `yuzaa`."),
                          (11, "Obyekt bemalol yaratildi! Xato faqat metod **chaqirilganda** chiqdi — balki bir oydan keyin.")],
            }),
            ("h", "abc moduli"),
            ("code", {
                "code": '''from abc import ABC, abstractmethod


class Shakl(ABC):
    def __init__(self, nom):
        self.nom = nom

    @abstractmethod
    def yuza(self):
        """Yuzani qaytaradi."""

    @property
    @abstractmethod
    def burchaklar(self): ...

    def tasvir(self):
        return f"{self.nom}: yuza {self.yuza()}, {self.burchaklar} burchak"


class Kvadrat(Shakl):
    burchaklar = 4

    def __init__(self, a):
        super().__init__("Kvadrat")
        self.a = a

    def yuza(self):
        return self.a ** 2


print(Kvadrat(5).tasvir())
print(sorted(Shakl.__abstractmethods__))
Shakl("oddiy")''',
                "out": '''Kvadrat: yuza 25, 4 burchak
['burchaklar', 'yuza']''',
                "error": "TypeError: Can't instantiate abstract class Shakl",
                "lines": [(4, "`ABC` dan meros — abstrakt klass."),
                          (8, "Bolalar **albatta** yozishi kerak bo'lgan metod."),
                          (12, "Abstrakt atribut (property) ham bo'ladi."),
                          (16, "Oddiy metod ham bo'lishi mumkin: u hali yozilmagan `yuza` ga tayanadi — qolip metod."),
                          (21, "Abstrakt property'ni oddiy klass atributi bilan ham yopsa bo'ladi."),
                          (33, "Abstrakt klassdan obyekt yasab bo'lmaydi: \"umuman shakl\" degan narsa yo'q.")],
            }),
            ("code", {
                "title": "Endi xato darrov bilinadi",
                "code": '''from abc import ABC, abstractmethod


class Shakl(ABC):
    @abstractmethod
    def yuza(self): ...


class Doira(Shakl):
    def yuzaa(self):
        return 3.14


Doira()''',
                "out": '''''',
                "error": "TypeError: Can't instantiate abstract class Doira",
                "lines": [(13, "Obyekt yaratishning o'zi to'xtatildi va qaysi metod yo'qligi aytildi.")],
            }),
            ("tip", "Abstrakt metodning **tanasi** ham bo'lishi mumkin: umumiy qismni yozib qo'ysangiz, bola `super().yuza()` bilan ishlatadi. Lekin bola baribir o'zinikini yozishi shart."),
            ("summary", [
                "Abstraksiya — nima qilishini belgilash, qandayligini yashirish.",
                "`class X(ABC)` + `@abstractmethod` — bolalar yozishi shart.",
                "Abstrakt klassdan (va to'liq bo'lmagan boladan) obyekt yasab bo'lmaydi.",
                "Oddiy metodlar abstraktlarga tayanishi mumkin.",
            ]),
        ],
        "exercises": [
            ("Abstrakt klass qaysi klassdan meros oladi? (`abc` dan)", ["ABC"]),
            ("Majburiy metod dekoratori?", ["@abstractmethod", "abstractmethod"]),
            ("To'liq bo'lmagan abstrakt klassdan obyekt yasalsa qaysi xato?", ["TypeError"]),
        ],
        "quiz": [
            ("Abstrakt klassdan obyekt?", ["Yaratib bo'lmaydi", "Yaratiladi", "Bo'sh yaratiladi", "Ogohlantirish"], "TypeError."),
            ("Bola abstrakt metodni yozmasa?", ["Undan ham obyekt bo'lmaydi", "Ishlaydi", "None qaytadi", "Otaniki ishlaydi"], "Shartnoma."),
            ("`NotImplementedError` usulining kamchiligi?", ["Xato faqat chaqirilganda", "Sekin", "Ishlamaydi", "Yo'q"], "Kech bilinadi."),
            ("Abstrakt klassda oddiy metod?", ["Bo'lishi mumkin", "Mumkin emas", "Faqat bitta", "Faqat __init__"], "tasvir misoli."),
            ("Abstraksiya maqsadi?", ["Nima qilishini belgilash", "Tezlik", "Xotira", "Nusxalash"], "Shartnoma."),
            ("Abstrakt property?", ["Mumkin", "Mumkin emas", "Faqat setter", "Faqat int"], "@property + @abstractmethod."),
        ],
    },
    {
        "id": "24.2",
        "title": "Amaliy: to'lov tizimi va Protocol",
        "body": [
            ("p", "Do'kon pulni turli yo'l bilan oladi: naqd, karta, bo'lib to'lash. Do'kon kodi **qaysi biri** ekanini bilmasin — faqat shartnomani bilsin:"),
            ("code", {
                "code": '''from abc import ABC, abstractmethod


class Tolov(ABC):
    komissiya = 0

    def tola(self, summa):
        if summa <= 0:
            raise ValueError("summa musbat bo'lsin")
        jami = summa + summa * self.komissiya // 100
        self._otkaz(jami)
        return f"{type(self).__name__}: {jami:,} so'm"

    @abstractmethod
    def _otkaz(self, jami): ...


class Naqd(Tolov):
    def _otkaz(self, jami):
        pass


class Karta(Tolov):
    komissiya = 1

    def __init__(self, balans):
        self.balans = balans

    def _otkaz(self, jami):
        if jami > self.balans:
            raise ValueError("kartada mablag' yetmaydi")
        self.balans -= jami


def sotib_ol(tolov: Tolov, summa):
    try:
        return tolov.tola(summa)
    except ValueError as x:
        return f"rad etildi: {x}"


karta = Karta(50_000)
for t, s in [(Naqd(), 20_000), (karta, 40_000), (karta, 40_000), (Naqd(), 0)]:
    print(sotib_ol(t, s))''',
                "out": '''Naqd: 20,000 so'm
Karta: 40,400 so'm
rad etildi: kartada mablag' yetmaydi
rad etildi: summa musbat bo'lsin''',
                "lines": [(7, "**Qolip metod**: umumiy qadamlar (tekshirish, komissiya) bir joyda."),
                          (11, "O'zgaradigan qadam — bolaniki."),
                          (34, "Do'kon faqat `Tolov` ni biladi. Yangi usul qo'shilsa, bu funksiya o'zgarmaydi."),
                          (43, "Ikkinchi karta to'lovida mablag' yetmadi — qoida har bolaning o'zida.")],
            }),
            ("h", "Abstraksiya va polimorfizm"),
            ("table", [
                ["", "Abstraksiya", "Polimorfizm"],
                ["Savol", "Nima qila olishi **shart**?", "Kim qanday bajaradi?"],
                ["Vosita", "`ABC`, `@abstractmethod`", "Metodni qayta yozish"],
                ["Bu misolda", "`Tolov` shartnomasi", "`Naqd`, `Karta` bajarishi"],
            ]),
            ("h", "Protocol — merossiz shartnoma"),
            ("p", "Boshqa birov yozgan klass sizning `Tolov` ingizdan meros olmagan bo'lishi mumkin. `Protocol` — \"shunday metodi bo'lsa bas\" (duck typing'ning rasmiy ko'rinishi):"),
            ("code", {
                "code": '''from typing import Protocol, runtime_checkable


@runtime_checkable
class Yuboruvchi(Protocol):
    def yubor(self, matn: str) -> bool: ...


class Sms:
    def yubor(self, matn):
        return True


class Kaptar:
    def uch(self):
        return "uchdi"


def xabar(y: Yuboruvchi, matn: str) -> bool:
    return y.yubor(matn)


print(isinstance(Sms(), Yuboruvchi), isinstance(Kaptar(), Yuboruvchi))
print(xabar(Sms(), "salom"))''',
                "out": '''True False
True''',
                "lines": [(4, "`isinstance` bilan tekshirish mumkin bo'lsin (faqat metod **nomi** borligini ko'radi)."),
                          (9, "Hech kimdan meros olmadi, lekin shakli mos."),
                          (19, "mypy va muharrir `Kaptar` berilsa, oldindan ogohlantiradi.")],
            }),
            ("table", [
                ["Vaziyat", "Tanlov"],
                ["O'z klasslaringiz, umumiy kod bor", "`ABC`"],
                ["Begona klasslar, faqat shakl muhim", "`Protocol`"],
                ["Kichik dastur", "Oddiy duck typing"],
            ]),
            ("summary", [
                "Qolip metod: umumiy qadamlar otada, o'zgaradigani bolada.",
                "Foydalanuvchi kod faqat shartnomani biladi.",
                "`Protocol` — merossiz shartnoma.",
            ]),
        ],
        "exercises": [
            ("Merossiz shartnoma klassi (`typing` dan)?", ["Protocol"]),
            ("`isinstance` bilan Protocol'ni tekshirish dekoratori?", ["@runtime_checkable", "runtime_checkable"]),
            ("Umumiy qadamlarni otada, o'zgaradiganini bolada qoldiradigan metod nima deyiladi?", ["qolip metod", "template method"]),
        ],
        "quiz": [
            ("`Tolov.tola` nima?", ["Qolip metod", "Abstrakt metod", "Statik metod", "Mixin"], "Qadamlar tartibi."),
            ("Yangi to'lov usuli qo'shilsa `sotib_ol`?", ["O'zgarmaydi", "Qayta yoziladi", "Xato beradi", "O'chiriladi"], "Shartnoma."),
            ("Protocol uchun meros kerakmi?", ["Yo'q", "Ha", "Faqat ABC", "Faqat object"], "Shakl yetadi."),
            ("runtime_checkable nimani tekshiradi?", ["Metod borligini", "Parametr turlarini", "Natijani", "Tezlikni"], "Faqat nom."),
            ("ABC qachon yaxshi?", ["O'z klasslaringizda umumiy kod bo'lsa", "Begona klasslarda", "Har doim", "Hech qachon"], "Meros."),
            ("Abstraksiya savoli?", ["Nima qila olishi shart?", "Kim bajaradi?", "Qachon?", "Qayerda?"], "Shartnoma."),
        ],
    },
]

HOMEWORK = [
    "1) `Saqlovchi(ABC)`: `saqla(kalit, qiymat)`, `oqi(kalit)`. `XotiraSaqlovchi` va `JsonSaqlovchi` yozing; dastur qaysi biri ekanini bilmasin.",
    "2) `Xodim(ABC)` — `oylik()` abstrakt, `hisobot()` qolip metod. Uch xil xodim turi.",
    "3) `Protocol` bilan `Saralanadigan` shartnomasini yozing va mypy bilan tekshiring.",
]

EXTRA = [
    ("`@abstractmethod` qayerda ishlaydi?", ["ABC avlodida", "Istalgan funksiyada", "Modulda", "Faqat __init__ da"], "abc."),
    ("Abstrakt klassning foydasi?", ["Xato erta bilinadi", "Tezroq", "Kam xotira", "Yashirin"], "Yaratishda."),
    ("Mashina ruli misoli nima?", ["Abstraksiya", "Meros", "Closure", "Rekursiya"], "Ichini bilmaysiz."),
    ("`...` (uch nuqta) tana sifatida?", ["Bo'sh tana", "Xato", "Cheksiz sikl", "Izoh"], "pass kabi."),
    ("Bola hamma abstraktni yozsa?", ["Obyekt yaratiladi", "Xato", "Abstrakt qoladi", "Ogohlantirish"], "To'liq."),
    ("Duck typing'ning rasmiy ko'rinishi?", ["Protocol", "ABC", "Enum", "dataclass"], "typing."),
]
