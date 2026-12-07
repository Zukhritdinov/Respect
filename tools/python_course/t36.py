"""36-mavzu: 5-loyiha: Bank hisobi (OOP va xatolar).

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 36,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "5-loyiha: Bank hisobi (OOP va xatolar)",
    "emoji": "🏦",
    "description": "Balansni emas, amallarni saqlash; meros, xatolar oilasi, xavfsiz o'tkazma va inkapsulyatsiya."
}

LESSONS = [
    {
        "id": "36.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', "Pul bilan ishlaydigan dasturda xatoga o'rin yo'q. Asosiy g'oya: balansni **saqlamaymiz**, **amallarni** saqlaymiz — balans ulardan hisoblanadi. Shunda u hech qachon tarixga zid bo'lmaydi."),
            ('life', 'Bank sizga "hisobingizda shuncha" deb shunchaki aytmaydi — har bir kirim-chiqim ro\'yxatda turadi. Balans — o\'sha ro\'yxatning yig\'indisi.'),
            ('steps', ['Amal va xato turlari.', 'Hisob klassi va qoidalar.', 'Kredit hisobi (meros).', "Xavfsiz o'tkazma.", 'Testlar.']),
            ("code", {
                "files": {'bank.py': 'from dataclasses import dataclass, field\nfrom datetime import datetime, timezone\nfrom enum import StrEnum, auto\n\n\nclass BankXatosi(Exception):\n    pass\n\n\nclass MablagYetmaydi(BankXatosi):\n    def __init__(self, kerak, bor):\n        super().__init__(f"kerak {kerak}, bor {bor}")\n\n\nclass Tur(StrEnum):\n    KIRIM = auto()\n    CHIQIM = auto()\n\n\n@dataclass(frozen=True)\nclass Amal:\n    tur: Tur\n    summa: int\n    izoh: str\n    vaqt: datetime = field(default_factory=lambda: datetime.now(timezone.utc), compare=False)\n\n\nclass Hisob:\n    def __init__(self, egasi):\n        self.egasi = egasi\n        self._amallar = []\n\n    @property\n    def balans(self):\n        return sum(a.summa if a.tur is Tur.KIRIM else -a.summa for a in self._amallar)\n\n    @property\n    def tarix(self):\n        return tuple(self._amallar)\n\n    def _limit(self):\n        return self.balans\n\n    def kirim(self, summa, izoh="kirim"):\n        self._tekshir(summa)\n        self._amallar.append(Amal(Tur.KIRIM, summa, izoh))\n\n    def chiqim(self, summa, izoh="chiqim"):\n        self._tekshir(summa)\n        if summa > self._limit():\n            raise MablagYetmaydi(summa, self._limit())\n        self._amallar.append(Amal(Tur.CHIQIM, summa, izoh))\n\n    @staticmethod\n    def _tekshir(summa):\n        if isinstance(summa, bool) or not isinstance(summa, int) or summa <= 0:\n            raise BankXatosi(f"summa musbat butun son bo\'lsin: {summa!r}")\n\n\nclass KreditHisob(Hisob):\n    def __init__(self, egasi, kredit):\n        super().__init__(egasi)\n        self.kredit = kredit\n\n    def _limit(self):\n        return self.balans + self.kredit\n\n\ndef otkaz(dan, ga, summa):\n    if dan is ga:\n        raise BankXatosi("o\'ziga o\'tkazib bo\'lmaydi")\n    dan.chiqim(summa, f"-> {ga.egasi}")\n    ga.kirim(summa, f"<- {dan.egasi}")\n'},
                "code": 'from bank import BankXatosi, Hisob, KreditHisob, otkaz\n\nali, bek = Hisob("Ali"), KreditHisob("Bek", 500)\nali.kirim(1000, "oylik")\notkaz(ali, bek, 300)\nbek.chiqim(700, "telefon")\nfor amal in [lambda: otkaz(ali, bek, 9999), lambda: ali.kirim(-5), lambda: ali.kirim(True), lambda: bek.chiqim(200)]:\n    try:\n        amal()\n    except BankXatosi as x:\n        print(type(x).__name__, "|", x)\nprint(ali.balans, bek.balans)\nprint([(a.tur.value, a.summa, a.izoh) for a in bek.tarix])',
                "out": '''MablagYetmaydi | kerak 9999, bor 700
BankXatosi | summa musbat butun son bo'lsin: -5
BankXatosi | summa musbat butun son bo'lsin: True
MablagYetmaydi | kerak 200, bor 100
700 -400
[('kirim', 300, '<- Ali'), ('chiqim', 700, 'telefon')]''',
                "lines": [(3, 'Kredit hisobi minusga tusha oladi: faqat `_limit` qayta yozilgan, qolgan hammasi meros (21.2).'), (7, "`lambda` — amalni **keyin** bajarish uchun o'rab qo'ydik."), (10, 'Xatolar oilasi: ota `BankXatosi` hammasini ushlaydi. `True` ham rad etildi — u aslida `1` (2.4).'), (13, "Tarix — tuple: tashqaridan o'zgartirib bo'lmaydi.")],
            }),
            ('h', 'Testlar va ularni sinash'),
            ("code", {
                "files": {'bank.py': 'from dataclasses import dataclass, field\nfrom datetime import datetime, timezone\nfrom enum import StrEnum, auto\n\n\nclass BankXatosi(Exception):\n    pass\n\n\nclass MablagYetmaydi(BankXatosi):\n    def __init__(self, kerak, bor):\n        super().__init__(f"kerak {kerak}, bor {bor}")\n\n\nclass Tur(StrEnum):\n    KIRIM = auto()\n    CHIQIM = auto()\n\n\n@dataclass(frozen=True)\nclass Amal:\n    tur: Tur\n    summa: int\n    izoh: str\n    vaqt: datetime = field(default_factory=lambda: datetime.now(timezone.utc), compare=False)\n\n\nclass Hisob:\n    def __init__(self, egasi):\n        self.egasi = egasi\n        self._amallar = []\n\n    @property\n    def balans(self):\n        return sum(a.summa if a.tur is Tur.KIRIM else -a.summa for a in self._amallar)\n\n    @property\n    def tarix(self):\n        return tuple(self._amallar)\n\n    def _limit(self):\n        return self.balans\n\n    def kirim(self, summa, izoh="kirim"):\n        self._tekshir(summa)\n        self._amallar.append(Amal(Tur.KIRIM, summa, izoh))\n\n    def chiqim(self, summa, izoh="chiqim"):\n        self._tekshir(summa)\n        if summa > self._limit():\n            raise MablagYetmaydi(summa, self._limit())\n        self._amallar.append(Amal(Tur.CHIQIM, summa, izoh))\n\n    @staticmethod\n    def _tekshir(summa):\n        if isinstance(summa, bool) or not isinstance(summa, int) or summa <= 0:\n            raise BankXatosi(f"summa musbat butun son bo\'lsin: {summa!r}")\n\n\nclass KreditHisob(Hisob):\n    def __init__(self, egasi, kredit):\n        super().__init__(egasi)\n        self.kredit = kredit\n\n    def _limit(self):\n        return self.balans + self.kredit\n\n\ndef otkaz(dan, ga, summa):\n    if dan is ga:\n        raise BankXatosi("o\'ziga o\'tkazib bo\'lmaydi")\n    dan.chiqim(summa, f"-> {ga.egasi}")\n    ga.kirim(summa, f"<- {dan.egasi}")\n', 'test_bank.py': 'import pytest\n\nfrom bank import BankXatosi, Hisob, KreditHisob, MablagYetmaydi, otkaz\n\n\n@pytest.fixture\ndef ali():\n    h = Hisob("Ali")\n    h.kirim(1000)\n    return h\n\n\ndef test_balans(ali):\n    ali.chiqim(300)\n    assert ali.balans == 700 and len(ali.tarix) == 2\n\n\n@pytest.mark.parametrize("summa", [0, -5, 1.5, "100", True, None])\ndef test_yaroqsiz_summa(ali, summa):\n    with pytest.raises(BankXatosi):\n        ali.kirim(summa)\n    assert ali.balans == 1000\n\n\ndef test_yetmasa_hech_narsa_ozgarmaydi(ali):\n    lola = Hisob("Lola")\n    with pytest.raises(MablagYetmaydi):\n        otkaz(ali, lola, 5000)\n    assert (ali.balans, lola.balans, len(lola.tarix)) == (1000, 0, 0)\n\n\ndef test_otkazma(ali):\n    lola = Hisob("Lola")\n    otkaz(ali, lola, 400)\n    assert (ali.balans, lola.balans) == (600, 400)\n    assert lola.tarix[0].izoh == "<- Ali"\n\n\ndef test_oziga(ali):\n    with pytest.raises(BankXatosi):\n        otkaz(ali, ali, 10)\n\n\ndef test_kredit():\n    k = KreditHisob("Bek", 500)\n    k.chiqim(500)\n    assert k.balans == -500\n    with pytest.raises(MablagYetmaydi):\n        k.chiqim(1)\n\n\ndef test_tarixni_tashqaridan_buzib_bolmaydi(ali):\n    with pytest.raises(AttributeError):\n        ali.tarix.append("soxta")\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])\nasl = Path("bank.py").read_text(encoding="utf8")\nfor nom, eski, yangi in [("o\'tkazma tartibi", \'dan.chiqim(summa, f"-> {ga.egasi}")\\n    ga.kirim(summa, f"<- {dan.egasi}")\', \'ga.kirim(summa, f"<- {dan.egasi}")\\n    dan.chiqim(summa, f"-> {ga.egasi}")\'), (\'bool tekshiruvi\', \'isinstance(summa, bool) or \', \'\'), (\'kredit limiti\', \'self.balans + self.kredit\', \'self.balans + self.kredit + 1\'), (\'tarix ochiq\', \'return tuple(self._amallar)\', \'return self._amallar\'), ("o\'ziga", \'if dan is ga\', \'if False\')]:\n    assert eski in asl\n    Path("bank.py").write_text(asl.replace(eski, yangi), encoding="utf8")\n    print(nom, "->", sorted(set(pytest()[1])))',
                "out": '''12 passed
o'tkazma tartibi -> ['test_yetmasa_hech_narsa_ozgarmaydi']
bool tekshiruvi -> ['test_yaroqsiz_summa']
kredit limiti -> ['test_kredit']
tarix ochiq -> ['test_tarixni_tashqaridan_buzib_bolmaydi']
o'ziga -> ['test_oziga']''',
                "lines": [(12, "Asl kod: hamma test o'tadi — solishtirish asosi."), (16, "Kodni ataylab buzamiz; tegishli test yiqilsa, u haqiqatan qo'riqlayapti (30.1).")],
            }),
            ('summary', ['Balansni emas, amallarni saqlang.', "Avval chiqim, keyin kirim: xato bo'lsa hech narsa o'zgarmaydi.", 'Meros: faqat farq qiladigan metod.', 'Keyingi loyiha: kutubxona.']),
        ],
        "exercises": [('Balans qayerdan hisoblanadi?', ['amallardan', 'amallar', 'tarixdan']), ("Tashqaridan o'zgartirib bo'lmaydigan ro'yxat turi?", ['tuple']), ('Natija nima? `print(isinstance(True, int))`', ['True'], 'print(isinstance(True, int))')],
        "quiz": [('Nega balans saqlanmaydi?', ["Tarixga zid bo'lmasin", 'Xotira', 'Tezlik', 'Majburiy'], 'Hisoblanadi.'), ("O'tkazmada nega avval chiqim?", ["Yetmasa kirim bo'lmasin", "Farqi yo'q", 'Tezlik', 'Tarix uchun'], "Pul yo'qdan paydo bo'lmasin."), ('KreditHisob nimani qayta yozdi?', ['_limit', 'Hammasini', 'kirim', 'balans'], 'Meros.'), ('`True` summa sifatida?', ['Rad etiladi', "1 so'm", '0', 'Xato emas'], 'bool tekshiruvi.'), ('Xatolar nega oila?', ['Otasini ushlab, hammasini ushlash', 'Chiroy', 'Majburiy', 'Tez'], 'BankXatosi.')],
    },
]

HOMEWORK = ["1) Amalni bekor qilish: teskari amal qo'shiladi (o'chirilmaydi!).", '2) Oylik hisobot: kirim, chiqim, eng katta xarajat.', '3) Hisoblarni JSON faylga saqlang va tiklang.']

EXTRA = [('`@staticmethod _tekshir`?', ["Obyektga bog'liq emas", 'Klass kerak', 'Xato', 'Abstrakt'], '25.1.'), ('`compare=False` maydonda?', ['Tenglikda hisobga olinmaydi', "O'chiriladi", 'Majburiy', 'Yashirin'], 'Vaqt farq qiladi.'), ('Enum nega?', ["Faqat ikki tur bo'lsin", 'Tezlik', 'Son uchun', 'JSON uchun'], '25.3.'), ('Pul turi?', ['int', 'float', 'str', 'bool'], 'Aniqlik.'), ('Vaqt qaysi mintaqada?', ['UTC', 'Toshkent', 'Mahalliy', "Yo'q"], '29.2.')]
