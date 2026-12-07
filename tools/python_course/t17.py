"""17-mavzu: Xatolar bilan ishlash.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 33–36-boblari va "Python Exceptions 12-dars" slaydi bilan solishtirilgan.
Qo'shilgan: except'lar tartibi (aniqdan umumiyga), xatoni qayta ko'tarish, `raise ... from`, o'z xatolar oilasi, o'z kontekst menejerimiz, traceback o'qish.
"""

STYLE = 2

TOPIC = {
    "id": 17,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Xatolar bilan ishlash",
    "emoji": "🛡️",
    "description": "Xato turlari, try/except/else/finally, raise, o'z xato turingiz, assert va with.",
}

LESSONS = [
    {
        "id": "17.1",
        "title": "Xato turlari va try/except",
        "body": [
            ("p", "Dasturda ikki xil xato bo'ladi. **Sintaksis xatosi** — kod noto'g'ri yozilgan, dastur ishga ham tushmaydi. **Istisno** (exception) — kod to'g'ri, lekin ishlash paytida nimadir noto'g'ri ketdi: fayl yo'q, nolga bo'lindi, son o'rniga matn keldi."),
            ("life", "Haydovchi yo'lda g'ildirak teshilishini oldindan biladi va zaxira g'ildirak olib yuradi. `try/except` — zaxira g'ildirak: muammo bo'lsa, dastur yo'lda qolib ketmaydi."),
            ("table", [
                ["Xato", "Qachon", "Misol"],
                ["`ValueError`", "Turi to'g'ri, qiymati yaramaydi", "`int(\"abc\")`"],
                ["`TypeError`", "Turi yaramaydi", "`\"a\" + 1`"],
                ["`ZeroDivisionError`", "Nolga bo'lish", "`5 / 0`"],
                ["`IndexError`, `KeyError`", "O'rin yoki kalit yo'q", "`[1][5]`, `{}[\"a\"]`"],
                ["`NameError`, `AttributeError`", "Nom yoki metod yo'q", "`x_yoq`, `\"a\".push()`"],
                ["`FileNotFoundError`", "Fayl yo'q", "`open(\"yoq.txt\")`"],
            ]),
            ("code", {
                "code": '''def bolish(a, b):
    try:
        natija = int(a) / int(b)
        print("Hisoblandi")
    except ZeroDivisionError:
        return "nolga bo'lib bo'lmaydi"
    return natija


print(bolish("10", "4"))
print(bolish("10", "0"))
print(bolish("o'n", "2"))''',
                "out": '''Hisoblandi
2.5
nolga bo'lib bo'lmaydi''',
                "error": "ValueError: invalid literal for int() with base 10: \"o'n\"",
                "lines": [(2, "`try` — \"urinib ko'r\". Xato chiqishi mumkin bo'lgan kod shu yerda."),
                          (4, "Yuqoridagi qatorda xato chiqsa, bu qator bajarilmaydi: boshqaruv darrov `except` ga o'tadi."),
                          (5, "Faqat **shu turdagi** xatoni ushlaydi."),
                          (12, "Bu — `ValueError`. Biz uni ushlamadik, shuning uchun dastur to'xtadi. Kutilmagan xatoni yashirmaslik — to'g'ri.")],
            }),
            ("h", "Xato haqida ma'lumot: as"),
            ("code", {
                "code": '''for qiymat in ["12", "olma", None]:
    try:
        print(int(qiymat))
    except (ValueError, TypeError) as xato:
        print(type(xato).__name__, "|", xato)''',
                "out": "12\nValueError | invalid literal for int() with base 10: 'olma'\nTypeError | int() argument must be a string, a bytes-like object or a real number, not 'NoneType'",
                "lines": [(4, "Qavsda bir nechta tur. `as xato` — xatoning o'zini nomga oladi."),
                          (5, "Xato ham obyekt: turi va matni bor.")],
            }),
            ("h", "To'g'ri son kiritilguncha"),
            ("code", {
                "code": '''while True:
    try:
        yosh = int(input("Yosh: "))
        break
    except ValueError:
        print("Faqat son kiriting")
print("Rahmat,", yosh)''',
                "stdin": ["o'n", "15"],
                "out": '''Yosh: o'n
Faqat son kiriting
Yosh: 15
Rahmat, 15''',
                "hide": False,
                "lines": [(4, "Xato bo'lmasa shu yerga yetamiz va sikldan chiqamiz."),
                          (5, "Xato bo'lsa `break` bajarilmay, sikl yana so'raydi. Bu usul `isdigit` dan ishonchliroq: `-5` ni ham tushunadi.")],
            }),
            ("h", "Xato xabarini o'qish"),
            ("p", "Xato matnini **pastdan yuqoriga** o'qing: eng oxirgi qator — xato turi va sababi; uning ustida — fayl va qator raqami; yana yuqorida — kim kimni chaqirgani (traceback). O'z faylingiz nomini qidiring — xato odatda o'sha qatorda."),
            ("summary", [
                "Istisno — ishlash paytidagi xato; `try/except` uni ushlaydi.",
                "Aniq turni ushlang: `except ValueError`.",
                "`except (A, B) as xato` — bir nechta tur va xatoning o'zi.",
                "Xato matnini pastdan yuqoriga o'qing.",
            ]),
        ],
        "exercises": [
            ("`int(\"abc\")` qaysi xatoni beradi?", ["ValueError"]),
            ("Natija nima?\n`try:`\n`    print(1 / 0)`\n`except ZeroDivisionError:`\n`    print(\"xato\")`", ["xato"], 'try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print("xato")'),
            ("Natija nima?\n`try:`\n`    [][0]`\n`except Exception as e:`\n`    print(type(e).__name__)`", ["IndexError"], 'try:\n    [][0]\nexcept Exception as e:\n    print(type(e).__name__)'),
        ],
        "quiz": [
            ("`{}[\"a\"]` qaysi xato?", ["KeyError", "IndexError", "ValueError", "NameError"], "Kalit yo'q."),
            ("`\"a\" + 1`?", ["TypeError", "ValueError", "SyntaxError", "a1"], "Turlar mos emas."),
            ("Xato chiqqan qatordan keyingi `try` qatorlari?", ["Bajarilmaydi", "Bajariladi", "Ikki marta", "Xato"], "except ga o'tadi."),
            ("Mos `except` topilmasa?", ["Dastur to'xtaydi", "Jim davom etadi", "Qaytadan urinadi", "None"], "Xato yuqoriga ketadi."),
            ("`as xato` nima uchun?", ["Xato ma'lumotini olish", "Xatoni o'chirish", "Nom berish shart", "Tezlik"], "Obyekt."),
            ("Sintaksis xatosini `try` ushlaydimi (shu faylda)?", ["Yo'q", "Ha", "Ba'zan", "Faqat Windows'da"], "Dastur ishga tushmaydi."),
            ("Traceback'ni qayerdan o'qish kerak?", ["Pastdan", "Yuqoridan", "O'rtadan", "Farqi yo'q"], "Sabab oxirida."),
        ],
    },
    {
        "id": "17.2",
        "title": "Bir nechta except, else va finally",
        "body": [
            ("code", {
                "code": '''def oqi(baza, kalit):
    try:
        qiymat = baza[kalit]
        natija = 100 / qiymat
    except KeyError:
        return "kalit yo'q"
    except ZeroDivisionError:
        return "nolga bo'lish"
    except Exception as xato:
        return f"boshqa xato: {type(xato).__name__}"
    else:
        return f"natija {natija}"
    finally:
        print("[tekshirildi]", end=" ")


baza = {"a": 4, "b": 0, "c": "matn"}
for k in "abcd":
    print(oqi(baza, k))''',
                "out": '''[tekshirildi] natija 25.0
[tekshirildi] nolga bo'lish
[tekshirildi] boshqa xato: TypeError
[tekshirildi] kalit yo'q''',
                "lines": [(5, "Python `except` larni **yuqoridan pastga** ko'radi va birinchi moslikda to'xtaydi."),
                          (9, "`Exception` — deyarli hamma xatolarning otasi. Shuning uchun **oxirida** turadi, aks holda hammasini o'zi olib qo'yadi."),
                          (11, "`else` — `try` xatosiz tugaganda."),
                          (13, "`finally` — **har doim**: xato bo'lsa ham, `return` bo'lsa ham. Yopish va tozalash uchun.")],
            }),
            ("table", [
                ["Blok", "Qachon bajariladi"],
                ["`try`", "Har doim boshlanadi"],
                ["`except`", "Mos xato bo'lsa"],
                ["`else`", "Xato **bo'lmasa**"],
                ["`finally`", "**Har doim**, eng oxirida"],
            ]),
            ("h", "Nega else kerak?"),
            ("p", "`try` ichida faqat **xavfli** qator tursin. Qolganini `else` ga yozsangiz, undagi boshqa xato tasodifan ushlanib qolmaydi — sabab yashirinmaydi."),
            ("h", "Hammasini ushlash — xavfli"),
            ("code", {
                "code": '''def xavfli(narxlar):
    try:
        return sum(narxlr.values())
    except Exception:
        return 0


def halol(narxlar):
    try:
        return sum(narxlar.values())
    except AttributeError:
        return 0


print(xavfli({"non": 4000}))
print(halol({"non": 4000}), halol(None))''',
                "out": '''0
4000 0''',
                "lines": [(3, "Nomda **imlo xatosi** bor: `narxlr`. Bu `NameError` — dasturchining xatosi."),
                          (4, "Lekin keng `except` uni ham yutib, jimgina 0 qaytardi. Bunday xatoni kunlab qidirasiz."),
                          (11, "Faqat kutilgan xatoni ushlaymiz; imlo xatosi bo'lsa, dastur darrov aytadi.")],
            }),
            ("h", "Xato yuqoriga ko'tariladi"),
            ("code", {
                "code": '''def ichki():
    return int("x")


def orta():
    return ichki() + 1


try:
    orta()
except ValueError as xato:
    print("Eng yuqorida ushlandi:", xato)''',
                "out": "Eng yuqorida ushlandi: invalid literal for int() with base 10: 'x'",
                "lines": [(2, "Xato shu yerda chiqdi, bu yerda ushlanmadi."),
                          (6, "Chaqirgan funksiyaga ko'tarildi, u ham ushlamadi — uning qolgan qismi bajarilmadi."),
                          (11, "Kim nima qilishni **biladi**, o'sha ushlasin: odatda bu eng yuqori daraja (foydalanuvchiga xabar).")],
            }),
            ("summary", [
                "`except` lar aniqdan umumiyga; `Exception` oxirida.",
                "`else` — xato bo'lmasa, `finally` — har doim.",
                "Keng `except` dasturchi xatosini yashiradi.",
                "Ushlanmagan xato chaqirgan funksiyaga ko'tariladi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`try:`\n`    x = 1`\n`except ValueError:`\n`    print(\"A\")`\n`else:`\n`    print(\"B\")`", ["B"], 'try:\n    x = 1\nexcept ValueError:\n    print("A")\nelse:\n    print("B")'),
            ("Natija nima?\n`def f():`\n`    try:`\n`        return 1`\n`    finally:`\n`        print(\"F\", end=\" \")`\n`print(f())`", ["F 1"], 'def f():\n    try:\n        return 1\n    finally:\n        print("F", end=" ")\nprint(f())'),
            ("Har doim bajariladigan blok?", ["finally"]),
        ],
        "quiz": [
            ("`except Exception` qayerda turishi kerak?", ["Oxirida", "Boshida", "O'rtada", "Farqi yo'q"], "Aniqdan umumiyga."),
            ("`else` bloki qachon?", ["Xato bo'lmasa", "Xato bo'lsa", "Har doim", "Hech qachon"], "try tinch tugasa."),
            ("`return` bo'lsa `finally`?", ["Baribir bajariladi", "Bajarilmaydi", "Xato", "return bekor"], "Har doim."),
            ("Keng `except` ning yomonligi?", ["Imlo xatosini ham yashiradi", "Sekin", "Taqiqlangan", "Yomon emas"], "NameError ham Exception."),
            ("Ichki funksiyadagi ushlanmagan xato?", ["Chaqirganga ko'tariladi", "Yo'qoladi", "None bo'ladi", "Qaytadan uriniladi"], "Yuqoriga."),
            ("`finally` odatda nima uchun?", ["Yopish, tozalash", "Xatoni yashirish", "Natija qaytarish", "Sikl"], "Fayl, ulanish."),
        ],
    },
    {
        "id": "17.3",
        "title": "raise, o'z xato turingiz, assert va with",
        "body": [
            ("h", "raise — xatoni o'zingiz chiqarish"),
            ("p", "Funksiyaga yaroqsiz qiymat kelsa, `None` yoki `-1` qaytarib chalg'itmang — **xato chiqaring**: chaqirgan odam uni sezmay qolmaydi."),
            ("code", {
                "code": '''class BankXatosi(Exception):
    """Shu dasturdagi hamma bank xatolarining otasi."""


class PulYetmaydi(BankXatosi):
    def __init__(self, kerak, bor):
        super().__init__(f"{kerak} kerak, hisobda {bor}")
        self.yetmaydi = kerak - bor


def yechish(balans, summa):
    if summa <= 0:
        raise ValueError("summa musbat bo'lsin")
    if summa > balans:
        raise PulYetmaydi(summa, balans)
    return balans - summa


print(yechish(1000, 300))
for summa in [5000, -1]:
    try:
        yechish(1000, summa)
    except BankXatosi as x:
        print("Bank:", x, "| yetmaydi:", x.yetmaydi)
    except ValueError as x:
        print("Noto'g'ri:", x)''',
                "out": '''700
Bank: 5000 kerak, hisobda 1000 | yetmaydi: 4000
Noto'g'ri: summa musbat bo'lsin''',
                "lines": [(1, "O'z xato turimiz — `Exception` dan meros olgan klass (klasslar — 20-mavzu). Nomining o'zi ma'noli."),
                          (7, "Xabarni otasiga beramiz, qo'shimcha ma'lumotni esa o'zimizda saqlaymiz."),
                          (13, "Tayyor tur mos kelsa, yangisini yasash shart emas."),
                          (23, "Otasini ushlasak, uning hamma bolalari ushlanadi: \"bank bilan bog'liq har qanday xato\".")],
            }),
            ("h", "Qayta ko'tarish va sababini saqlash"),
            ("code", {
                "code": '''def sozlama_oqi(matn):
    try:
        return int(matn)
    except ValueError as asl:
        raise RuntimeError("sozlama buzilgan") from asl


try:
    sozlama_oqi("abc")
except RuntimeError as x:
    print(x, "| sababi:", repr(x.__cause__)[:24])
try:
    try:
        1 / 0
    except ZeroDivisionError:
        print("yozib qo'ydik")
        raise
except ZeroDivisionError:
    print("yuqorida ham ushlandi")''',
                "out": '''sozlama buzilgan | sababi: ValueError("invalid lite
yozib qo'ydik
yuqorida ham ushlandi''',
                "lines": [(5, "`from asl` — tushunarliroq xato chiqaramiz, lekin asl sababini ham saqlaymiz."),
                          (11, "Asl xato `__cause__` da; oddiy holatda traceback'da ikkalasi ham ko'rinadi."),
                          (17, "Yolg'iz `raise` — ushlangan xatoni o'zgarishsiz yana yuqoriga yuboradi.")],
            }),
            ("h", "assert — dasturchi uchun"),
            ("code", {
                "code": '''def ortacha(sonlar):
    assert sonlar, "ro'yxat bo'sh bo'lmasin"
    return sum(sonlar) / len(sonlar)


print(ortacha([4, 6]))
print(ortacha([]))''',
                "out": '''5.0''',
                "error": "AssertionError: ro'yxat bo'sh bo'lmasin",
                "lines": [(2, "\"Bu yerda albatta shunday bo'lishi kerak\". Yolg'on bo'lsa — `AssertionError`.")],
            }),
            ("warn", "Foydalanuvchi kiritganini `assert` bilan tekshirmang: Python `-O` bilan ishga tushirilsa, hamma `assert` lar **o'chadi**. Ular testlar va dasturchi xatolari uchun (30-mavzu)."),
            ("h", "with — o'zi yopadi"),
            ("p", "Fayl ochildi — yopilishi kerak, xato bo'lsa ham. `with` buni o'zi qiladi: kirishda ochadi, chiqishda (xato bo'lsa ham) yopadi. Bunday obyekt **kontekst menejeri** deyiladi, o'zimiz ham yasay olamiz:"),
            ("code", {
                "code": '''from contextlib import contextmanager, suppress


@contextmanager
def bolim(nom):
    print(f"<{nom}>")
    try:
        yield nom.upper()
    finally:
        print(f"</{nom}>")


with open("xat.txt", "w", encoding="utf-8") as f:
    f.write("salom")
print(f.closed)
with suppress(ZeroDivisionError), bolim("hisob") as katta:
    print(katta)
    1 / 0
print("davom etdik")''',
                "out": '''True
<hisob>
HISOB
</hisob>
davom etdik''',
                "lines": [(8, "`yield` gacha — kirish, undan keyin — chiqish. `yield` qiymati `as` ga tushadi (26-mavzu)."),
                          (9, "`finally` — blok ichida xato bo'lsa ham yopilsin."),
                          (15, "`with` dan chiqilgach fayl yopilgan."),
                          (16, "`suppress` — aynan shu xatoni jim o'tkazib yuboradi. Bir `with` da bir nechta menejer bo'lishi mumkin.")],
            }),
            ("summary", [
                "`raise ValueError(\"...\")` — yaroqsiz qiymatda xato chiqaring.",
                "O'z xatongiz: `class X(Exception)`; otasini ushlasangiz, bolalari ham ushlanadi.",
                "`raise ... from asl`; yolg'iz `raise` — qayta ko'tarish.",
                "`assert` — dasturchi uchun; `with` — o'zi yopadi.",
            ]),
        ],
        "exercises": [
            ("Xatoni o'zingiz chiqaruvchi kalit so'z?", ["raise"]),
            ("Natija nima?\n`class X(Exception): pass`\n`try:`\n`    raise X(\"a\")`\n`except Exception as e:`\n`    print(e)`", ["a"], 'class X(Exception): pass\ntry:\n    raise X("a")\nexcept Exception as e:\n    print(e)'),
            ("Faylni o'zi yopadigan buyruq?", ["with"]),
        ],
        "quiz": [
            ("O'z xato klassi nimadan meros oladi?", ["Exception", "Error", "object yetarli", "str"], "Istisnolar otasi."),
            ("Yolg'iz `raise` (except ichida)?", ["Xatoni qayta ko'taradi", "Yangi xato", "Jim", "Sintaksis xatosi"], "O'zgarishsiz."),
            ("`raise A from B` nima beradi?", ["Asl sabab saqlanadi", "Ikkala xato chiqadi", "B yo'qoladi", "Xato"], "__cause__."),
            ("Foydalanuvchi kiritganini tekshirish?", ["if + raise", "assert", "print", "global"], "assert o'chirilishi mumkin."),
            ("`with open(...)` ning foydasi?", ["Xato bo'lsa ham yopadi", "Tez o'qiydi", "Kodlash kerak emas", "Xatoni yashiradi"], "Kontekst menejeri."),
            ("`except BankXatosi` `PulYetmaydi` ni ushlaydimi?", ["Ha, u bolasi", "Yo'q", "Faqat as bilan", "Xato"], "Meros."),
        ],
    },
]

HOMEWORK = [
    "1) `kalkulyator.py`: ikki son va amal so'rang; noto'g'ri son, noto'g'ri amal va nolga bo'lishda tushunarli xabar chiqsin, dastur yiqilmasin.",
    "2) `YoshXatosi(ValueError)` yarating; `ro'yxatdan_otish(ism, yosh)` 0–120 dan tashqarida uni chiqarsin.",
    "3) `vaqt_olchagich` kontekst menejeri yozing: `with` ichidagi kod necha soniya ishlaganini chiqarsin (xato bo'lsa ham).",
]

EXTRA = [
    ("`open(\"yoq.txt\")`?", ["FileNotFoundError", "ValueError", "None", "TypeError"], "Fayl yo'q."),
    ("`finally` qachon?", ["Har doim", "Xato bo'lsa", "Xato bo'lmasa", "Hech qachon"], "Oxirida."),
    ("Bir `except` da ikki tur?", ["except (A, B):", "except A or B:", "except A and B:", "except [A, B]:"], "Qavsda."),
    ("Hamma xatoni jim yutish?", ["Yomon odat", "Yaxshi", "Majburiy", "Tez"], "Sabab yashirinadi."),
    ("`assert 1 == 2`?", ["AssertionError", "False", "None", "ValueError"], "Shart yolg'on."),
    ("Xato turini bilish?", ["type(x).__name__", "x.type", "str(x)", "x.name()"], "Klass nomi."),
]
