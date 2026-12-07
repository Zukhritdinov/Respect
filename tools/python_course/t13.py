"""13-mavzu: Funksiyalar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 16, 18 va 19-boblari bilan solishtirilgan.
Qo'shilgan: def — bajariladigan buyruq va funksiya — obyekt; bitta funksiya ko'p turga (polimorfizm); faqat nom bilan (`*`) va faqat
o'rin bilan (`/`) beriladigan argumentlar; argument havola bo'lib borishi; standart qiymat bir marta hisoblanishi.
"""

STYLE = 2

TOPIC = {
    "id": 13,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Funksiyalar",
    "emoji": "🧩",
    "description": "def va return, parametrlar, standart va nomli argumentlar, *args va **kwargs, docstring, tur izohlari, yaxshi funksiya qoidalari.",
}

LESSONS = [
    {
        "id": "13.1",
        "title": "Funksiya yaratish va chaqirish",
        "body": [
            ("p", "Bir xil kodni uch joyga nusxalasangiz, xatoni ham uch joyda tuzatasiz. **Funksiya** — nom berilgan kod bo'lagi: bir marta yoziladi, ko'p marta chaqiriladi."),
            ("life", "Choynak tugmasini bosasiz — u o'zi qaynatadi. Har safar \"suvni isit, haroratni o'lcha, o'chir\" demaysiz. Tugma — funksiya nomi."),
            ("code", {
                "code": '''def salomlash(ism):
    print(f"Salom, {ism}!")


print("Dastur boshlandi")
salomlash("Lola")
salomlash("Jasur")''',
                "out": '''Dastur boshlandi
Salom, Lola!
Salom, Jasur!''',
                "lines": [(1, "`def` — \"aniqla\". `ism` — **parametr**: keyin keladigan qiymatning nomi. Bu qator funksiyani **yaratadi**, lekin tanasini bajarmaydi."),
                          (2, "Tana surib yoziladi. U faqat chaqirilganda bajariladi."),
                          (6, "Chaqiruv. `\"Lola\"` — **argument**: parametrga beriladigan haqiqiy qiymat.")],
            }),
            ("warn", "Qavssiz `salomlash` — funksiyaning o'zi, chaqiruv emas: hech narsa bajarilmaydi va xato ham chiqmaydi. Chaqirish uchun **qavs** shart."),
            ("h", "return — natijani qaytarish"),
            ("p", "`print` faqat ekranga chiqaradi. Natijani hisob-kitobda ishlatish uchun funksiya uni **qaytarishi** kerak. Farqini ko'ring:"),
            ("code", {
                "code": '''def chiqaradi(x):
    print(x * 2)


def qaytaradi(x):
    return x * 2


a = chiqaradi(5)
b = qaytaradi(5)
print(a, b)
print(qaytaradi(3) + qaytaradi(4))''',
                "out": '''10
None 10
14''',
                "lines": [(2, "Ekranga chiqdi, lekin hech narsa qaytmadi."),
                          (6, "`return` qiymatni chaqirgan joyga beradi: `qaytaradi(5)` o'rnida 10 paydo bo'ladi."),
                          (11, "`return` siz funksiya `None` qaytaradi — `a` da `None`."),
                          (12, "Qaytgan qiymatlar bilan hisoblash mumkin. `chiqaradi(3) + ...` esa xato berardi.")],
            }),
            ("h", "return funksiyani darhol tugatadi"),
            ("code", {
                "code": '''def baho(ball):
    if ball >= 86:
        return 5
    if ball >= 71:
        return 4
    return 3


def topish(sonlar, kerak):
    for i, s in enumerate(sonlar):
        if s == kerak:
            return i
    return None


print(baho(90), baho(75), baho(40))
print(topish([4, 8, 15], 8), topish([4, 8], 99))''',
                "out": '''5 4 3
1 None''',
                "lines": [(3, "Shart bajarilsa, funksiya shu yerda tugaydi. Shuning uchun `elif` va `else` ham shart emas."),
                          (12, "`return` siklni ham to'xtatadi — 7.4 dagi bayroq usulidan ancha oson."),
                          (13, "Sikl hech narsa topmasa, shu yerga yetadi.")],
            }),
            ("h", "Funksiya ham qiymat"),
            ("code", {
                "code": '''def ikki(x):
    return x * 2


boshqa_nom = ikki
amallar = {"ikkilash": ikki, "uzunlik": len}
print(boshqa_nom(4), amallar["ikkilash"](10), amallar["uzunlik"]("salom"))
print(ikki("ha"), ikki([1, 2]))''',
                "out": '''8 20 5
haha [1, 2, 1, 2]''',
                "lines": [(5, "Qavssiz — funksiyaning o'zi. Unga ikkinchi nom berdik (2.1 dagidek)."),
                          (6, "Lug'atga ham solsa bo'ladi: nom → funksiya. `key=len` (8.3) ham shu sabab ishlaydi."),
                          (8, "`*` matn va ro'yxat uchun ham bor, demak funksiyamiz ham ular bilan ishlaydi. Turini tekshirmadik — bu Python uslubi.")],
            }),
            ("summary", [
                "`def nom(parametr):` yaratadi, `nom(argument)` chaqiradi.",
                "`return` natija qaytaradi va funksiyani tugatadi; yo'q bo'lsa — `None`.",
                "Funksiya — qiymat: nomlash, ro'yxatga solish, argument qilish mumkin.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(x):`\n`    return x + 1`\n`print(f(4))`", ["5"], "def f(x):\n    return x + 1\nprint(f(4))"),
            ("Natija nima?\n`def f(x):`\n`    x + 1`\n`print(f(4))`", ["None"], "def f(x):\n    x + 1\nprint(f(4))"),
            ("Natija nima?\n`def f():`\n`    return 1`\n`    return 2`\n`print(f())`", ["1"], "def f():\n    return 1\n    return 2\nprint(f())"),
            ("Funksiya natijasini qaytaruvchi kalit so'z?", ["return"]),
        ],
        "quiz": [
            ("`def` qatori nima qiladi?", ["Funksiyani yaratadi", "Tanani bajaradi", "Chaqiradi", "Import qiladi"], "Tana chaqirilganda bajariladi."),
            ("`return` siz funksiya nima qaytaradi?", ["None", "0", "\"\"", "Xato"], "Standart."),
            ("`f` (qavssiz) yozilsa?", ["Bajarilmaydi", "Chaqiriladi", "Xato", "None"], "Funksiyaning o'zi."),
            ("Parametr va argument farqi?", ["Parametr — nom, argument — qiymat", "Farqi yo'q", "Teskarisi", "Argument — tur"], "E'londa va chaqiruvda."),
            ("`return` dan keyingi qator?", ["Bajarilmaydi", "Bajariladi", "Xato", "Ikki marta"], "Funksiya tugadi."),
            ("Sikl ichidagi `return`?", ["Sikl va funksiyani tugatadi", "Faqat siklni", "Keyingi aylanishga o'tadi", "Xato"], "Darhol chiqadi."),
            ("`g = f` dan keyin `g(3)`?", ["f(3) bilan bir xil", "Xato", "None", "f ni o'chiradi"], "Ikkinchi nom."),
        ],
    },
    {
        "id": "13.2",
        "title": "Standart va nomli argumentlar",
        "body": [
            ("code", {
                "code": '''def narx_hisobla(narx, chegirma=0, valyuta="so'm"):
    return f"{narx * (100 - chegirma) // 100} {valyuta}"


print(narx_hisobla(50000))
print(narx_hisobla(50000, 20))
print(narx_hisobla(50000, valyuta="tenge"))
print(narx_hisobla(chegirma=50, narx=10))''',
                "out": '''50000 so'm
40000 so'm
50000 tenge
5 so'm''',
                "lines": [(1, "`chegirma=0` — **standart qiymat**: berilmasa shu olinadi. Standartlilar oddiylardan **keyin** yoziladi."),
                          (6, "O'rni bo'yicha: birinchisi `narx`, ikkinchisi `chegirma`."),
                          (7, "**Nomi** bo'yicha: `chegirma` ni tashlab, `valyuta` ni berdik."),
                          (8, "Nom bilan berilsa, tartib ahamiyatsiz.")],
            }),
            ("code", {
                "title": "Majburiy argument berilmasa",
                "code": '''def yuza(eni, boyi):
    return eni * boyi


print(yuza(3, 5))
print(yuza(3))''',
                "out": '''15''',
                "error": "TypeError: yuza() missing 1 required positional argument: 'boyi'",
                "lines": [(6, "Xato matnini o'qing: qaysi funksiyada, nechta va **qaysi** argument yetishmaydi — hammasi aytilgan.")],
            }),
            ("warn", "Chaqiruvda nomli argumentdan keyin oddiy argument yozib bo'lmaydi: `f(a=1, 2)` — `SyntaxError`."),
            ("h", "Faqat nom bilan: `*`"),
            ("p", "`yubor(\"Ali\", True, False)` — bu `True` nima edi? Bunday parametrlarni **faqat nom bilan** berishga majburlash mumkin: `*` dan keyin yoziladi. `/` esa teskarisi — undan oldingilar faqat **o'rin** bilan:"),
            ("code", {
                "code": '''def yubor(kimga, /, matn, *, tez=False, maxfiy=False):
    return f"{kimga}: {matn} tez={tez} maxfiy={maxfiy}"


print(yubor("Ali", "Salom", tez=True))
print(yubor("Ali", matn="Salom"))
try:
    yubor("Ali", "Salom", True)
except TypeError as xato:
    print("TypeError:", xato)''',
                "out": '''Ali: Salom tez=True maxfiy=False
Ali: Salom tez=False maxfiy=False
TypeError: yubor() takes 2 positional arguments but 3 were given''',
                "lines": [(1, "`/` dan oldin — faqat o'rin bilan; o'rtada — ikkala usul; `*` dan keyin — faqat nom bilan."),
                          (5, "Chaqiruvni o'qiganda `tez=True` nimaligi aniq."),
                          (8, "Nomsiz `True` qabul qilinmadi — chalkash chaqiruvning oldi olindi.")],
            }),
            ("h", "Tuzoq: standart qiymat sifatida ro'yxat"),
            ("p", "Standart qiymat funksiya **yaratilganda bir marta** hisoblanadi, har chaqiruvda emas:"),
            ("code", {
                "code": '''def qosh_xato(narsa, savat=[]):
    savat.append(narsa)
    return savat


def qosh(narsa, savat=None):
    if savat is None:
        savat = []
    savat.append(narsa)
    return savat


print(qosh_xato("olma"), qosh_xato("nok"))
print(qosh("olma"), qosh("nok"))''',
                "out": '''['olma', 'nok'] ['olma', 'nok']
['olma'] ['nok']''',
                "lines": [(1, "Bitta ro'yxat hamma chaqiruvlar orasida **umumiy** bo'lib qoldi."),
                          (7, "To'g'ri namuna: standart `None`, ichkarida har safar yangi ro'yxat."),
                          (13, "Ikkala natija ham bitta ro'yxatni ko'rsatadi: \"olma\" ikkinchi chaqiruvda yo'qolmadi.")],
            }),
            ("h", "Argument — havola"),
            ("code", {
                "code": '''def ozgartir(son, royxat):
    son += 1
    royxat.append("yangi")


x, r = 5, [1]
ozgartir(x, r)
print(x, r)
ozgartir(x, r[:])
print(r)''',
                "out": '''5 [1, 'yangi']
[1, 'yangi']''',
                "lines": [(2, "`son` ga yangi qiymat bog'landi — tashqaridagi `x` ga ta'sir qilmaydi."),
                          (3, "Ro'yxat esa **joyida** o'zgardi: ikkala nom bitta obyektni ko'rsatadi (8.4)."),
                          (9, "Nusxa beramiz — asli o'zgarmaydi.")],
            }),
            ("summary", [
                "`def f(a, b=1)` — standart; chaqiruvda o'rin yoki nom bilan.",
                "`*` dan keyingilar — faqat nom bilan, `/` dan oldingilar — faqat o'rin bilan.",
                "Standart qiymat qilib ro'yxat/lug'at yozmang — `None`.",
                "Ro'yxat argumentni funksiya joyida o'zgartirishi mumkin.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(a, b=10):`\n`    return a + b`\n`print(f(1), f(1, 2))`", ["11 3"], "def f(a, b=10):\n    return a + b\nprint(f(1), f(1, 2))"),
            ("Natija nima?\n`def f(a, b):`\n`    return a - b`\n`print(f(b=1, a=5))`", ["4"], "def f(a, b):\n    return a - b\nprint(f(b=1, a=5))"),
            ("Natija nima?\n`def f(r):`\n`    r.append(1)`\n`a = []`\n`f(a)`\n`print(a)`", ["[1]"], "def f(r):\n    r.append(1)\na = []\nf(a)\nprint(a)"),
            ("Parametrlarni faqat nom bilan berishga majburlovchi belgi?", ["*"]),
        ],
        "quiz": [
            ("`def f(a=1, b):`?", ["SyntaxError", "Ishlaydi", "b = None", "a majburiy"], "Standartli keyin yoziladi."),
            ("`f(2, a=3)`, bu yerda `def f(a, b)`?", ["TypeError", "a=3, b=2", "a=2, b=3", "None"], "a ikki marta berildi."),
            ("Standart qiymat qachon hisoblanadi?", ["Funksiya yaratilganda bir marta", "Har chaqiruvda", "Dastur oxirida", "Hech qachon"], "Ro'yxat tuzog'i."),
            ("`def f(*, x)` ni `f(5)`?", ["TypeError", "x = 5", "None", "SyntaxError"], "Faqat nom bilan."),
            ("Funksiya ichida `son += 1` (son — parametr) tashqaridagini?", ["O'zgartirmaydi", "O'zgartiradi", "O'chiradi", "Xato"], "Yangi bog'lanish."),
            ("Funksiya ichida `r.append(1)`?", ["Tashqaridagi ro'yxat ham o'zgaradi", "O'zgarmaydi", "Xato", "Nusxa o'zgaradi"], "Bitta obyekt."),
            ("Ro'yxat uchun to'g'ri standart?", ["None", "[]", "{}", "list"], "Ichkarida yangi yasaladi."),
        ],
    },
    {
        "id": "13.3",
        "title": "*args va **kwargs",
        "body": [
            ("p", "`print` ga 1 ta ham, 10 ta ham qiymat berish mumkin. O'z funksiyamiz ham shunday bo'lishi uchun yulduzchalar bor:"),
            ("code", {
                "code": '''def yigindi(*sonlar):
    return f"{sonlar} -> {sum(sonlar)}"


def profil(ism, **malumot):
    qatorlar = [f"{k}={v}" for k, v in malumot.items()]
    return ism + ": " + ", ".join(qatorlar)


print(yigindi(1, 2))
print(yigindi(5, 10, 15, 20))
print(yigindi())
print(profil("Aziz", yosh=17, shahar="Namangan"))''',
                "out": '''(1, 2) -> 3
(5, 10, 15, 20) -> 50
() -> 0
Aziz: yosh=17, shahar=Namangan''',
                "lines": [(1, "`*sonlar` — ortiqcha **oddiy** argumentlarning hammasini bitta **tuple**ga yig'adi. Odatda nomi `args`."),
                          (5, "`**malumot` — ortiqcha **nomli** argumentlarni **lug'at**ga yig'adi. Odatda nomi `kwargs`."),
                          (12, "Hech narsa berilmasa — bo'sh tuple, xato emas.")],
            }),
            ("h", "Hammasi birga"),
            ("code", {
                "code": '''def f(a, b=2, *args, c=0, **kwargs):
    print(a, b, args, c, kwargs)


f(1)
f(1, 5, 6, 7, x=8)
f(1, c=3, y=9)''',
                "out": '''1 2 () 0 {}
1 5 (6, 7) 0 {'x': 8}
1 2 () 3 {'y': 9}''',
                "lines": [(1, "Tartib: oddiy → standartli → `*args` → faqat nomli → `**kwargs`."),
                          (6, "1 → a, 5 → b, qolgan 6 va 7 → args, notanish nom x → kwargs."),
                          (7, "`c` `*args` dan keyin turibdi, shuning uchun faqat nom bilan beriladi.")],
            }),
            ("h", "Chaqiruvda yulduzcha — ochib berish"),
            ("p", "E'londa yulduzcha **yig'adi**, chaqiruvda esa teskarisi — tayyor ro'yxat yoki lug'atni **ochib** beradi:"),
            ("code", {
                "code": '''def yuza(eni, boyi):
    return eni * boyi


olchamlar = [4, 6]
sozlama = {"boyi": 3, "eni": 7}
print(yuza(*olchamlar), yuza(**sozlama))
print(*["a", "b", "c"], sep="-")
print([*olchamlar, 8], {**sozlama, "balandligi": 2})''',
                "out": '''24 21
a-b-c
[4, 6, 8] {'boyi': 3, 'eni': 7, 'balandligi': 2}''',
                "lines": [(7, "`*olchamlar` → `yuza(4, 6)`. `**sozlama` → `yuza(boyi=3, eni=7)`."),
                          (8, "`print` ga uchta alohida qiymat keldi."),
                          (9, "Ro'yxat va lug'at yasashda ham shunday ochiladi.")],
            }),
            ("h", "Amaliy: o'tkazib yuborish"),
            ("code", {
                "code": '''def jurnal(*args, **kwargs):
    print("[JURNAL]", *args, **kwargs)


jurnal("kirdi", "Ali", sep=" | ")
jurnal("tugadi", end="!\\n")''',
                "out": '''[JURNAL] | kirdi | Ali
[JURNAL] tugadi!''',
                "lines": [(1, "Nimaki berilsa, hammasini qabul qilamiz..."),
                          (2, "...va boshiga belgi qo'shib, `print` ga o'zgarishsiz uzatamiz. `print` ning hamma imkoniyati saqlanib qoldi.")],
            }),
            ("warn", "`*args` va `**kwargs` ni \"har ehtimolga\" yozmang: qanday argument kerakligi ko'rinmay qoladi, xato nom esa jimgina `kwargs` ga tushib ketadi."),
            ("summary", [
                "`*args` — tuple, `**kwargs` — lug'at.",
                "Tartib: oddiy, standartli, `*args`, faqat nomli, `**kwargs`.",
                "Chaqiruvda `*` va `**` ochib beradi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(*a):`\n`    return len(a)`\n`print(f(1, 2, 3))`", ["3"], "def f(*a):\n    return len(a)\nprint(f(1, 2, 3))"),
            ("Natija nima?\n`def f(**k):`\n`    return k`\n`print(f(x=1))`", ["{'x': 1}"], "def f(**k):\n    return k\nprint(f(x=1))"),
            ("Natija nima?\n`def f(a, b):`\n`    return a * b`\n`print(f(*[3, 4]))`", ["12"], "def f(a, b):\n    return a * b\nprint(f(*[3, 4]))"),
            ("Natija nima?\n`def f(a, *b):`\n`    return b`\n`print(f(1))`", ["()"], "def f(a, *b):\n    return b\nprint(f(1))"),
        ],
        "quiz": [
            ("`*args` qaysi turda keladi?", ["tuple", "list", "dict", "set"], "O'zgarmas."),
            ("`**kwargs` turi?", ["dict", "list", "tuple", "str"], "Nom → qiymat."),
            ("`f(**{\"a\": 1})` nimaga teng?", ["f(a=1)", "f({\"a\": 1})", "f(\"a\", 1)", "Xato"], "Ochildi."),
            ("`def f(**k, *a)`?", ["SyntaxError", "Ishlaydi", "k bo'sh", "a bo'sh"], "Tartib noto'g'ri."),
            ("`*args` dan keyin kelgan oddiy parametr?", ["Faqat nom bilan beriladi", "O'rin bilan", "Standart shart", "Mumkin emas"], "Ortig'i args'ga ketadi."),
            ("`print(*[1, 2], sep=\"+\")`?", ["1+2", "[1, 2]", "[1, 2]+", "Xato"], "Alohida qiymatlar."),
            ("Har ehtimolga `**kwargs` nega yomon?", ["Xato nom jimgina yutiladi", "Sekin", "Taqiqlangan", "Yomon emas"], "Tekshiruv yo'qoladi."),
        ],
    },
    {
        "id": "13.4",
        "title": "Docstring, tur izohlari va yaxshi funksiya",
        "body": [
            ("h", "Docstring — funksiya hujjati"),
            ("code", {
                "code": '''def bmi(vazn, boy):
    """Tana massasi indeksini qaytaradi.

    vazn — kilogrammda, boy — metrda.
    """
    return round(vazn / boy ** 2, 1)


print(bmi(60, 1.7))
print(bmi.__doc__.splitlines()[0])
print(bmi.__name__)''',
                "out": '''20.8
Tana massasi indeksini qaytaradi.
bmi''',
                "lines": [(2, "Tananing birinchi qatoridagi uch qo'shtirnoqli matn — **docstring**. **Nima** qilishini yozing, **qanday** qilishini emas."),
                          (10, "Matn funksiyada saqlanadi: `help(bmi)` va muharrirdagi maslahat oynasi shuni ko'rsatadi."),
                          (11, "Funksiya o'z nomini ham biladi.")],
            }),
            ("h", "Tur izohlari"),
            ("code", {
                "code": '''def chegirma(narx: int, foiz: int = 10) -> int:
    return narx * (100 - foiz) // 100


def salom(ism: str | None = None) -> str:
    return f"Salom, {ism or 'mehmon'}!"


print(chegirma(20000), salom(), salom("Lola"))
print(chegirma.__annotations__)
print(chegirma("ab", 98))''',
                "out": '''18000 Salom, mehmon! Salom, Lola!
{'narx': <class 'int'>, 'foiz': <class 'int'>, 'return': <class 'int'>}''',
                "error": "TypeError",
                "lines": [(1, "`narx: int` — butun son kutiladi, `-> int` — butun son qaytaradi."),
                          (5, "`str | None` — matn yoki `None`."),
                          (10, "Izohlar saqlanadi, lekin Python ularni **tekshirmaydi** (2.5)."),
                          (11, "Matn bemalol ichkariga kirdi va xato **keyinroq**, hisoblashda chiqdi. Muharrir yoki `mypy` buni oldindan aytardi.")],
            }),
            ("tip", "FastAPI tur izohlarini **haqiqatan** tekshiradi. Shuning uchun FastAPI kursining 1-mavzusi ham shu haqda."),
            ("h", "Bir nechta natija"),
            ("code", {
                "code": '''def statistika(sonlar: list[int]) -> tuple[int, int, float]:
    return min(sonlar), max(sonlar), sum(sonlar) / len(sonlar)


kichik, katta, ortacha = statistika([4, 8, 15, 16, 23, 42])
print(kichik, katta, ortacha)''',
                "out": '''4 42 18.0''',
                "lines": [(2, "Vergul — demak bitta tuple qaytdi (9.1)."),
                          (5, "Uni darrov uch nomga ochamiz (9.2).")],
            }),
            ("h", "Yaxshi funksiya qoidalari"),
            ("table", [
                ["Qoida", "Nega"],
                ["Bitta ish qilsin", "Nomlash, sinash va qayta ishlatish oson"],
                ["Nomi fe'l bo'lsin: `hisobla_soliq`", "Nima qilishi ko'rinib turadi"],
                ["Ma'lumotni parametrdan olsin, natijani `return` qilsin", "Tashqi o'zgaruvchilarga bog'liq emas"],
                ["Argumentni bexosdan o'zgartirmasin", "Chaqirgan odam kutmaydi (13.2)"],
                ["Ekranga chiqarish va hisoblashni aralashtirmasin", "Hisobni boshqa joyda ham ishlatish mumkin"],
            ]),
            ("code", {
                "code": '''def tozala(matn: str) -> str:
    return " ".join(matn.split()).lower()


def sozlar_soni(matn: str) -> int:
    return len(tozala(matn).split())


def eng_uzun_soz(matn: str) -> str:
    return max(tozala(matn).split(), key=len, default="")


gap = "  Men   PYTHON dasturlashni o'rganyapman "
print(tozala(gap))
print(sozlar_soni(gap), eng_uzun_soz(gap), repr(eng_uzun_soz("  ")))''',
                "out": "men python dasturlashni o'rganyapman\n4 dasturlashni ''",
                "lines": [(6, "Kichik funksiyalar bir-birini chaqiradi. Tozalash qoidasi o'zgarsa, bitta joyda tuzatamiz."),
                          (10, "`default=\"\"` — bo'sh matnda ham yiqilmaydi. Chekka holatlarni o'ylash — yaxshi funksiya belgisi."),
                          (15, "Hech biri `print` qilmaydi: natijani xohlagancha ishlatish mumkin.")],
            }),
            ("summary", [
                "Docstring — tananing birinchi matni: nima qiladi.",
                "Tur izohlari — odam va muharrir uchun; Python tekshirmaydi.",
                "Bitta ish, aniq nom, parametr bilan kirish, `return` bilan chiqish.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f():`\n`    \"\"\"Salom\"\"\"`\n`print(f.__doc__)`", ["Salom"], 'def f():\n    """Salom"""\nprint(f.__doc__)'),
            ("Natija nima?\n`def f(a, b):`\n`    return a, b`\n`print(f(1, 2))`", ["(1, 2)"], "def f(a, b):\n    return a, b\nprint(f(1, 2))"),
            ("Funksiya matn qaytarishini ko'rsating: `def f() ____ :`", ["-> str", "->str"]),
        ],
        "quiz": [
            ("Docstring qayerda turadi?", ["Tananing birinchi qatorida", "def dan oldin", "Fayl oxirida", "Qavs ichida"], "Uch qo'shtirnoq."),
            ("`def f(x: int)` ga matn berilsa?", ["Python tekshirmaydi", "TypeError", "O'giradi", "Ogohlantiradi"], "Izoh xolos."),
            ("`return a, b` nima qaytaradi?", ["Bitta tuple", "Ikki qiymat alohida", "Ro'yxat", "Xato"], "Ochib olinadi."),
            ("Yaxshi funksiya nomi?", ["hisobla_soliq", "funksiya1", "narsa", "x"], "Fe'l."),
            ("Hisoblovchi funksiya ichida `print`?", ["Odatda yomon", "Shart", "Tezlashtiradi", "Xato"], "Natijani return qiling."),
            ("`help(f)` nimani ko'rsatadi?", ["Docstring va imzoni", "Kodni", "Natijani", "Xatolarni"], "Hujjat."),
            ("`max(..., default=\"\")` nega kerak edi?", ["Bo'sh matnda yiqilmasin", "Tezlik", "Saralash", "Tur uchun"], "Chekka holat."),
        ],
    },
]

HOMEWORK = [
    "1) `kalkulyator.py`: `qosh`, `ayir`, `kopaytir`, `bol` funksiyalari (nolga bo'lishda `None`). Ularni lug'atga solib, menyu yozing.",
    "2) `ortacha(*ballar, yaxlitlash=1)` — istalgan sondagi ball; bo'sh bo'lsa 0.",
    "3) `parol_kuchi(parol: str) -> str` — \"kuchsiz\", \"o'rta\", \"kuchli\"; docstring va tur izohlari bilan, kamida 5 ta turli parolda sinang.",
    "4) Avvalgi uy vazifalaringizdan birini oling va uni kamida 3 ta kichik funksiyaga bo'ling.",
]

EXTRA = [
    ("`def f(): pass`, `print(f())`?", ["None", "pass", "Xato", "0"], "return yo'q."),
    ("`def f(a, *, b)` ni to'g'ri chaqirish?", ["f(1, b=2)", "f(1, 2)", "f(b=2, 1)", "f(a)"], "b faqat nom bilan."),
    ("`def f(x=[])` xavfi?", ["Ro'yxat chaqiruvlar orasida umumiy", "Sekin", "Xato", "Xavf yo'q"], "Bir marta hisoblanadi."),
    ("`f(*\"ab\")` nimaga teng?", ["f(\"a\", \"b\")", "f(\"ab\")", "f([\"a\"])", "Xato"], "Ochildi."),
    ("Funksiyani argument qilib berish mumkinmi?", ["Ha", "Yo'q", "Faqat lambda", "Faqat len"], "U — qiymat."),
    ("`return` ning vazifasi?", ["Qiymat qaytarish va tugatish", "Ekranga chiqarish", "Qaytadan boshlash", "Import"], "print emas."),
]
