"""30-mavzu: Testlash, xato qidirish va kod uslubi.

STYLE = 2. Manbalar: pytest hujjati, Python hujjati (pdb, logging, unittest.mock), PEP 8. pytest misollari haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 30,
    "group": "4-daraja: Professional Python",
    "title": "pytest, xato qidirish va PEP 8",
    "emoji": "🧪",
    "description": "Avtomatik testlar, parametrlash, fixture'lar, testni sinash, logging, breakpoint va toza kod qoidalari.",
}

_ILOVA = '''def chegirma(narx, foiz):
    if not 0 <= foiz <= 100:
        raise ValueError("foiz 0-100 bo'lsin")
    return narx * (100 - foiz) // 100


class Savat:
    def __init__(self):
        self.qatorlar = {}

    def qosh(self, nom, narx, soni=1):
        if soni < 1:
            raise ValueError("soni musbat bo'lsin")
        eski = self.qatorlar.get(nom, (narx, 0))[1]
        self.qatorlar[nom] = (narx, eski + soni)

    def jami(self):
        return sum(n * s for n, s in self.qatorlar.values())
'''

_TEST = '''import pytest

from dokon import Savat, chegirma


@pytest.mark.parametrize(("narx", "foiz", "kutilgan"), [(1000, 0, 1000), (1000, 10, 900), (1000, 100, 0), (999, 50, 499)])
def test_chegirma(narx, foiz, kutilgan):
    assert chegirma(narx, foiz) == kutilgan


@pytest.mark.parametrize("foiz", [-1, 101])
def test_yaroqsiz_foiz(foiz):
    with pytest.raises(ValueError, match="0-100"):
        chegirma(1000, foiz)


@pytest.fixture
def savat():
    s = Savat()
    s.qosh("non", 4000, 2)
    return s


def test_jami(savat):
    savat.qosh("sut", 12000)
    assert savat.jami() == 20000


def test_takror_qoshish_sonini_oshiradi(savat):
    savat.qosh("non", 4000)
    assert savat.qatorlar["non"] == (4000, 3)


def test_bosh_savat():
    assert Savat().jami() == 0
'''

LESSONS = [
    {
        "id": "30.1",
        "title": "pytest bilan avtomatik testlar",
        "body": [
            ("p", "Har o'zgarishdan keyin hamma imkoniyatni qo'lda tekshirish zerikarli va unutiladi. **Test** — kodni tekshiradigan kod: bir buyruq bilan hammasi tekshiriladi."),
            ("life", "Samolyot har parvozdan oldin ro'yxat bo'yicha tekshiriladi — uchuvchi qanchalik tajribali bo'lmasin."),
            ("shell", "pip install pytest\npytest -q"),
            ("p", "Qoidalar oddiy: fayl nomi `test_` bilan, funksiya nomi `test_` bilan boshlanadi, ichida `assert`. Quyida haqiqiy pytest ishga tushiriladi:"),
            ("code", {
                "files": {"dokon.py": _ILOVA, "test_dokon.py": _TEST},
                "code": '''import re
import subprocess
import sys
from pathlib import Path


def pytest():
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")
    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)


print(pytest()[0])
asl = Path("dokon.py").read_text(encoding="utf8")
for nom, eski, yangi in [("// o'rniga /", "// 100", "/ 100"), ("eski soni unutildi", "eski + soni", "soni"), ("chegara", "<= 100", "< 100")]:
    Path("dokon.py").write_text(asl.replace(eski, yangi), encoding="utf8")
    print(nom, "->", pytest()[1])''',
                "out": '''9 passed
// o'rniga / -> ['test_chegirma[999-50-499]']
eski soni unutildi -> ['test_takror_qoshish_sonini_oshiradi']
chegara -> ['test_chegirma[1000-100-0]']''',
                "lines": [(12, "Asl kodda hamma testlar o'tdi — solishtirish asosi."),
                          (14, "Kodni **ataylab buzamiz**: yaxshi test buni sezishi kerak. Sezmasa, u hech narsani tekshirmayapti."),
                          (16, "Har buzishda aynan tegishli test yiqildi.")],
            }),
            ("list", [
                "`parametrize` — bitta testni ko'p qiymat bilan yurgizish: chekka holatlar (0, 100, toq son).",
                "`pytest.raises` — \"shu xato chiqishi **kerak**\".",
                "`@pytest.fixture` — tayyorgarlik: test uni parametr qilib so'raydi, har testga **yangi** savat beriladi.",
            ]),
            ("h", "Yaxshi test qanday bo'ladi?"),
            ("table", [
                ["Qoida", "Nega"],
                ["Bitta test — bitta savol", "Yiqilsa, nima buzilgani darrov ma'lum"],
                ["Nomi gapirsin: `test_bosh_savat`", "Ro'yxatni o'qib, loyihani tushunasiz"],
                ["Chekka holatlar: bo'sh, nol, manfiy, juda katta", "Xatolar o'sha yerda yashirinadi"],
                ["Testlar bir-biriga bog'liq emas", "Tartib o'zgarsa ham o'tadi"],
                ["Topilgan har xatoga — test", "U qaytib kelmaydi"],
            ]),
            ("summary", [
                "`test_*.py`, `def test_*`, `assert`; `pytest -q`.",
                "`parametrize`, `raises`, `fixture`.",
                "Testni sinang: kodni buzing — yiqilsin.",
            ]),
        ],
        "exercises": [
            ("pytest topadigan funksiya nomi qanday boshlanadi?", ["test_"]),
            ("\"Shu xato chiqishi kerak\" tekshiruvi: `with pytest.____(ValueError):`", ["raises"]),
            ("Tayyorgarlik funksiyasi dekoratori?", ["@pytest.fixture", "pytest.fixture"]),
        ],
        "quiz": [
            ("Test nima?", ["Kodni tekshiradigan kod", "Hujjat", "Xato", "Import"], "Avtomatik."),
            ("`parametrize` nima beradi?", ["Bir test, ko'p qiymat", "Parallel", "Tezlik", "Kesh"], "Chekka holatlar."),
            ("Fixture har testga?", ["Yangidan beriladi", "Bitta umumiy", "Faqat birinchisiga", "Qo'lda"], "Mustaqillik."),
            ("Kod buzildi, test o'tdi. Demak?", ["Test yetishmaydi", "Kod yaxshi", "pytest xato", "Normal"], "Bo'shliq."),
            ("Qaysi holatlarni sinash kerak?", ["Chekka holatlarni ham", "Faqat oddiyni", "Faqat katta sonni", "Hech birini"], "0, bo'sh, manfiy."),
            ("Xato topildi. Birinchi?", ["Uni ko'rsatadigan test", "Darrov tuzatish", "Log o'chirish", "Qayta yozish"], "Keyin tuzatish."),
        ],
    },
    {
        "id": "30.2",
        "title": "Xato qidirish, logging va PEP 8",
        "body": [
            ("h", "Xato qidirish tartibi"),
            ("steps", [
                "Xatoni **takrorlang**: qaysi kirishda chiqadi? Eng kichik misolni toping.",
                "Traceback'ni pastdan o'qing (17.1): turi, xabari, sizning faylingizdagi qator.",
                "Taxmin qiling va **tekshiring**: `print(repr(x))` yoki `breakpoint()`.",
                "Bitta narsani o'zgartiring, qayta sinang.",
                "Test yozing — qaytmasin.",
            ]),
            ("p", "`breakpoint()` qatorida dastur to'xtaydi va o'zgaruvchilarni ko'rish mumkin. Asosiy buyruqlar: `n` — keyingi qator, `s` — ichiga kirish, `p x` — ko'rsatish, `c` — davom, `q` — chiqish. PyCharm va VS Code'da buni qizil nuqta bilan qilasiz."),
            ("code", {
                "code": '''def ortacha(sonlar):
    print(f"{sonlar=}, {len(sonlar)=}")
    return sum(sonlar) / len(sonlar)


print(ortacha([4, 6]))
matn = "salom "
print(f"{matn=}", repr("1l"), [type(x).__name__ for x in (5, "5")])''',
                "out": '''sonlar=[4, 6], len(sonlar)=2
5.0
matn='salom ' '1l' ['int', 'str']''',
                "lines": [(2, "`f\"{x=}\"` — nomi va qiymatini birga chiqaradi: tez tekshirish uchun eng qulay."),
                          (8, "`repr` ko'rinmas bo'sh joyni ham, `1` va `l` farqini ham, 5 va `\"5\"` farqini ham ko'rsatadi.")],
            }),
            ("h", "logging — print o'rniga"),
            ("code", {
                "code": '''import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout, force=True)
log = logging.getLogger("dokon")
log.debug("tafsilot")
log.info("buyurtma %s qabul qilindi", 15)
log.warning("ombor tugayapti")
try:
    1 / 0
except ZeroDivisionError:
    log.error("hisob xatosi", exc_info=False)''',
                "out": '''INFO dokon: buyurtma 15 qabul qilindi
WARNING dokon: ombor tugayapti
ERROR dokon: hisob xatosi''',
                "lines": [(4, "Daraja: `INFO` dan pastlari (DEBUG) chiqmaydi. Sozlamani o'zgartirib, hammasini yoqish mumkin — kodga tegmasdan."),
                          (7, "Qiymatlar `%s` bilan alohida beriladi."),
                          (12, "`exc_info=True` qo'yilsa (yoki `log.exception`), traceback ham yoziladi. `print` buni bermaydi.")],
            }),
            ("h", "PEP 8 — bir xil uslub"),
            ("table", [
                ["Narsa", "Uslub"],
                ["O'zgaruvchi, funksiya", "`kichik_harf_chiziq`"],
                ["Klass", "`KattaHarf`"],
                ["Doimiy", "`KATTA_HARF`"],
                ["Surilish", "4 bo'sh joy"],
                ["Amallar atrofida", "`x = a + b`, lekin `f(a, b=1)`"],
                ["Funksiyalar orasida", "2 bo'sh qator"],
                ["Importlar", "Boshida: standart → o'rnatilgan → o'ziniki"],
            ]),
            ("code", {
                "code": '''MAX_URINISH = 3


class FoydalanuvchiXizmati:
    def __init__(self, baza):
        self._baza = baza

    def topish(self, nom):
        return self._baza.get(nom.strip().lower())


def tekshir(xizmat, nom):
    if xizmat.topish(nom) is None:
        return "topilmadi"
    return "bor"


print(tekshir(FoydalanuvchiXizmati({"ali": 1}), " ALI "), MAX_URINISH)''',
                "out": '''bor 3''',
                "lines": [(1, "Doimiy — KATTA harflarda."),
                          (13, "Erta `return`: ichma-ich `else` kerak bo'lmadi. `== None` emas, `is None`.")],
            }),
            ("tip", "Uslubni qo'lda tekshirmang: `pip install ruff`, keyin `ruff check .` (xatolar) va `ruff format .` (formatlash)."),
            ("shell", "python -i fayl.py\npython -m pdb fayl.py\nruff check .\nruff format ."),
            ("summary", [
                "Takrorlash → traceback → taxmin → tekshirish → test.",
                "`f\"{x=}\"`, `repr`, `breakpoint()`.",
                "`logging` darajalari bilan; `print` vaqtincha.",
                "PEP 8: nomlar, 4 bo'sh joy; `ruff` yordam beradi.",
            ]),
        ],
        "exercises": [
            ("Dasturni to'xtatib, tekshirish buyrug'i?", ["breakpoint()", "breakpoint"]),
            ("Natija nima?\n`x = 5`\n`print(f\"{x=}\")`", ["x=5"], 'x = 5\nprint(f"{x=}")'),
            ("PEP 8 bo'yicha klass nomi: `foydalanuvchi_xizmati` → ?", ["FoydalanuvchiXizmati"]),
        ],
        "quiz": [
            ("Xato qidirishda birinchi qadam?", ["Takrorlash", "Qayta yozish", "Internet", "O'chirish"], "Eng kichik misol."),
            ("`logging` ning `print` dan afzalligi?", ["Daraja va sozlama", "Qisqa", "Rangli", "Tez"], "Kodga tegmasdan."),
            ("INFO darajada DEBUG xabar?", ["Chiqmaydi", "Chiqadi", "Xato", "Faylga"], "Pastroq."),
            ("Doimiy qanday yoziladi?", ["KATTA_HARF", "kichik", "KattaHarf", "_chiziq"], "PEP 8."),
            ("`x == None` o'rniga?", ["x is None", "not x", "x = None", "None(x)"], "Aniq."),
            ("Formatlashni kim qilsin?", ["ruff format", "Qo'lda", "pytest", "pip"], "Avtomatik."),
        ],
    },
]

HOMEWORK = [
    "1) 13 va 20-mavzu uy vazifalaringizga kamida 10 ta pytest testi yozing; kodni 3 joyda buzib, testlar sezishini ko'ring.",
    "2) `print` ishlatgan dasturingizni `logging` ga o'tkazing: DEBUG, INFO, ERROR.",
    "3) `ruff` ni o'rnatib, eski dasturlaringizni tekshiring va formatlang.",
]

EXTRA = [
    ("`assert 2 + 2 == 5` testda?", ["Test yiqiladi", "O'tadi", "Ogohlantirish", "None"], "AssertionError."),
    ("Test fayli nomi?", ["test_dokon.py", "dokon_tests", "sinov.py", "dokon.test"], "test_ bilan."),
    ("`log.exception()` qayerda?", ["except ichida", "try ichida", "Istalgan joyda", "finally"], "Traceback bilan."),
    ("pdb'da keyingi qator?", ["n", "s", "c", "q"], "next."),
    ("Importlar tartibi?", ["Standart, o'rnatilgan, o'ziniki", "Alifbo", "Tasodifiy", "O'ziniki birinchi"], "PEP 8."),
    ("Testlar tartibi o'zgarsa?", ["Baribir o'tishi kerak", "Yiqiladi", "Farq qiladi", "Xato"], "Mustaqil."),
]
