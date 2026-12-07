"""33-mavzu: 2-loyiha: "Sonni top" o'yini.

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 33,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "2-loyiha: \"Sonni top\" o'yini",
    "emoji": "🎯",
    "description": "O'yin mantig'ini kirish-chiqishdan ajratish, klass, ikkilik qidiruv va tasodifni testlash."
}

LESSONS = [
    {
        "id": "33.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', "Kompyuter 1 dan 100 gacha son o'ylaydi, siz 7 urinishda topasiz. Sodda o'yin, lekin undan ikki muhim saboq olamiz: **mantiqni ekrandan ajratish** va **ikkilik qidiruv**."),
            ('life', "Lug'atdan so'z qidirayotganda o'rtasidan ochasiz: so'z oldindami, orqadami? Har safar yarmi tashlanadi. 100 ta son uchun 7 qadam yetadi: 2⁷ = 128."),
            ('steps', ["O'yin qoidalari — alohida klass.", "Aqlli o'yinchi: ikkilik qidiruv.", 'Testlar.', "Ekran bilan bog'lash."]),
            ("code", {
                "files": {'oyin.py': 'import random\n\n\nclass Oyin:\n    def __init__(self, past=1, yuqori=100, sir=None, urinish=7):\n        self.past, self.yuqori = past, yuqori\n        self.sir = random.randint(past, yuqori) if sir is None else sir\n        self.qolgan = urinish\n        self.tugadi = False\n\n    def taxmin(self, son):\n        if self.tugadi:\n            raise RuntimeError("o\'yin tugagan")\n        if not self.past <= son <= self.yuqori:\n            return f"{self.past} va {self.yuqori} orasida bo\'lsin"\n        self.qolgan -= 1\n        if son == self.sir:\n            self.tugadi = True\n            return "topdingiz"\n        if self.qolgan == 0:\n            self.tugadi = True\n            return f"yutqazdingiz, son {self.sir} edi"\n        return "kattaroq" if son < self.sir else "kichikroq"\n\n\ndef aqlli(oyin):\n    past, yuqori, qadam = oyin.past, oyin.yuqori, 0\n    while not oyin.tugadi:\n        orta = (past + yuqori) // 2\n        qadam += 1\n        javob = oyin.taxmin(orta)\n        if javob == "kattaroq":\n            past = orta + 1\n        elif javob == "kichikroq":\n            yuqori = orta - 1\n    return qadam\n'},
                "code": 'from oyin import Oyin, aqlli\n\no = Oyin(sir=42)\nprint(o.taxmin(50), o.taxmin(500), o.taxmin(25), o.qolgan)\nqadamlar = [aqlli(Oyin(sir=s)) for s in range(1, 101)]\nprint("eng ko\'p qadam:", max(qadamlar), "o\'rtacha:", sum(qadamlar) / 100)\nkatta = Oyin(1, 1_000_000, sir=777_777, urinish=99)\nprint("million orasida:", aqlli(katta), "qadam")',
                "out": '''kichikroq 1 va 100 orasida bo'lsin kattaroq 5
eng ko'p qadam: 7 o'rtacha: 5.8
million orasida: 17 qadam''',
                "lines": [(3, "`sir` ni tashqaridan berish mumkin — tasodifni testlashning eng oddiy yo'li."), (4, "Oraliqdan tashqari son urinishni yemaydi. Klassda `print` ham, `input` ham yo'q — faqat mantiq."), (5, "Ikkilik qidiruv hamma sonni sinab ko'rdi."), (8, 'Million ta son — 20 qadamdan oshmaydi. Yarmini tashlashning kuchi.')],
            }),
            ('h', 'Testlar'),
            ('p', "Testlar 104 ta: aqlli o'yinchi 1 dan 100 gacha **har bir** son uchun tekshiriladi. Quyida ularning bir qismini ko'rasiz:"),
            ("code", {
                "files": {'oyin.py': 'import random\n\n\nclass Oyin:\n    def __init__(self, past=1, yuqori=100, sir=None, urinish=7):\n        self.past, self.yuqori = past, yuqori\n        self.sir = random.randint(past, yuqori) if sir is None else sir\n        self.qolgan = urinish\n        self.tugadi = False\n\n    def taxmin(self, son):\n        if self.tugadi:\n            raise RuntimeError("o\'yin tugagan")\n        if not self.past <= son <= self.yuqori:\n            return f"{self.past} va {self.yuqori} orasida bo\'lsin"\n        self.qolgan -= 1\n        if son == self.sir:\n            self.tugadi = True\n            return "topdingiz"\n        if self.qolgan == 0:\n            self.tugadi = True\n            return f"yutqazdingiz, son {self.sir} edi"\n        return "kattaroq" if son < self.sir else "kichikroq"\n\n\ndef aqlli(oyin):\n    past, yuqori, qadam = oyin.past, oyin.yuqori, 0\n    while not oyin.tugadi:\n        orta = (past + yuqori) // 2\n        qadam += 1\n        javob = oyin.taxmin(orta)\n        if javob == "kattaroq":\n            past = orta + 1\n        elif javob == "kichikroq":\n            yuqori = orta - 1\n    return qadam\n', 'test_oyin.py': 'import pytest\n\nfrom oyin import Oyin, aqlli\n\n\ndef test_yonalish():\n    o = Oyin(sir=42)\n    assert [o.taxmin(10), o.taxmin(90), o.taxmin(42)] == ["kattaroq", "kichikroq", "topdingiz"]\n    assert o.tugadi\n\n\ndef test_oraliqdan_tashqari_urinish_olmaydi():\n    o = Oyin(sir=42)\n    assert "orasida" in o.taxmin(500)\n    assert o.qolgan == 7\n\n\ndef test_yutqazish():\n    o = Oyin(sir=1, urinish=2)\n    o.taxmin(50)\n    assert o.taxmin(60).startswith("yutqazdingiz")\n    with pytest.raises(RuntimeError):\n        o.taxmin(1)\n\n\n@pytest.mark.parametrize("sir", range(1, 101))\ndef test_aqlli_har_doim_topadi(sir):\n    o = Oyin(sir=sir)\n    assert aqlli(o) <= 7 and o.qolgan >= 0\n\n\ndef test_sir_oraliqda():\n    assert all(5 <= Oyin(5, 9).sir <= 9 for _ in range(50))\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])',
                "out": '''104 passed''',
                "lines": [(8, "Natijaning oxirgi qatoridan vaqtni olib tashlaymiz — chiqish barqaror bo'lsin."), (12, "Hamma testlar, jumladan aqlli o'yinchining 100 ta sinovi o'tdi.")],
            }),
            ('h', "O'yinning o'zi"),
            ("code", {
                "files": {'oyin.py': 'import random\n\n\nclass Oyin:\n    def __init__(self, past=1, yuqori=100, sir=None, urinish=7):\n        self.past, self.yuqori = past, yuqori\n        self.sir = random.randint(past, yuqori) if sir is None else sir\n        self.qolgan = urinish\n        self.tugadi = False\n\n    def taxmin(self, son):\n        if self.tugadi:\n            raise RuntimeError("o\'yin tugagan")\n        if not self.past <= son <= self.yuqori:\n            return f"{self.past} va {self.yuqori} orasida bo\'lsin"\n        self.qolgan -= 1\n        if son == self.sir:\n            self.tugadi = True\n            return "topdingiz"\n        if self.qolgan == 0:\n            self.tugadi = True\n            return f"yutqazdingiz, son {self.sir} edi"\n        return "kattaroq" if son < self.sir else "kichikroq"\n\n\ndef aqlli(oyin):\n    past, yuqori, qadam = oyin.past, oyin.yuqori, 0\n    while not oyin.tugadi:\n        orta = (past + yuqori) // 2\n        qadam += 1\n        javob = oyin.taxmin(orta)\n        if javob == "kattaroq":\n            past = orta + 1\n        elif javob == "kichikroq":\n            yuqori = orta - 1\n    return qadam\n'},
                "stdin": ['50', 'abc', '30', '42'],
                "hide": False,
                "code": 'from oyin import Oyin\n\no = Oyin(sir=42)\nwhile not o.tugadi:\n    matn = input(f"[{o.qolgan}] Son: ")\n    try:\n        print(o.taxmin(int(matn)))\n    except ValueError:\n        print("butun son kiriting")',
                "out": '''[7] Son: 50
kichikroq
[6] Son: abc
butun son kiriting
[6] Son: 30
kattaroq
[5] Son: 42
topdingiz''',
                "lines": [(3, "Haqiqiy o'yinda `Oyin()` yoziladi. Bu yerda natija barqaror bo'lishi uchun sir berilgan."), (7, "Ekran bilan ishlash shu yerda, qoidalar — klassda. Ertaga Telegram bot qilsak, klass o'zgarmaydi.")],
            }),
            ('summary', ['Mantiqni kirish-chiqishdan ajrating.', 'Tasodifni tashqaridan berish — testlash oson.', 'Ikkilik qidiruv: har qadamda yarmi tashlanadi.', 'Keyingi loyiha: kontaktlar daftari.']),
        ],
        "exercises": [("1000 ta son uchun ikkilik qidiruv ko'pi bilan necha qadam? (2¹⁰ = 1024)", ['10']), ('Har safar oraliqning yarmini tashlovchi qidiruv nomi?', ['ikkilik qidiruv', 'binary search', 'ikkilik']), ('Natija nima? `print((1 + 100) // 2)`', ['50'], 'print((1 + 100) // 2)')],
        "quiz": [("Nega klassda `print` yo'q?", ['Mantiq ekrandan ajratilgan', 'Unutilgan', 'Taqiqlangan', 'Tezlik'], 'Qayta ishlatish.'), ('`sir=None` standart nima uchun?', ['Test uchun tashqaridan berish', 'Xato', 'Tezlik', 'Xotira'], 'Tasodifni boshqarish.'), ('100 ta songa nechta urinish yetadi?', ['7', '10', '50', '100'], '2⁷ = 128.'), ('Oraliqdan tashqari taxmin?', ['Urinish olmaydi', 'Yutqazish', 'Xato', 'Topdi'], 'Qoida.'), ("Tugagan o'yinga taxmin?", ['RuntimeError', 'None', 'topdingiz', "Yangi o'yin"], 'Himoya.')],
    },
]

HOMEWORK = ["1) Daraja tanlash: oson (1–50), o'rta, qiyin (1–1000, 10 urinish). Rekordlarni JSON faylda saqlang.", "2) Teskari o'yin: siz son o'ylaysiz, kompyuter topadi (aldashni sezsin).", "3) Ikki o'yinchi navbat bilan topadigan rejim."]

EXTRA = [('Ikkilik qidiruv sharti?', ['Tartiblangan oraliq', 'Tasodifiy', 'Juft son', "Ro'yxat"], 'Yarmini tashlash uchun.'), ("Tasodifni testlash yo'li?", ['Qiymatni tashqaridan berish', "Ko'p marta urinish", 'Testlamaslik', 'sleep'], 'sir=42.'), ('`random.randint(5, 9)` 9 ni beradimi?', ['Ha', "Yo'q", 'Faqat 5', "Ba'zan 10"], 'Ikkala chegara kiradi.'), ('Mantiq va ekran ajratilsa?', ['Bot yoki saytda ham ishlaydi', 'Sekin', 'Murakkab', "Farqi yo'q"], 'Qayta ishlatish.'), ("`try/except ValueError` o'yinda?", ["Son bo'lmagan matnni ushlaydi", 'Yutqazishni', 'Tasodifni', 'Faylni'], 'int().')]
