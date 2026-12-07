"""32-mavzu: 1-loyiha: Kalkulyator.

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 32,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "1-loyiha: Kalkulyator",
    "emoji": "🧮",
    "description": "Matndagi ifodani (amallar tartibi va qavslar bilan) hisoblaydigan kalkulyator: tokenlar, rekursiya, o'z xato turi va testlar."
}

LESSONS = [
    {
        "id": "32.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', "Birinchi loyiha — ikki sonni qo'shadigan emas, **haqiqiy ifodani** tushunadigan kalkulyator: `2 + 3 * (4 - 1)`. `eval()` ishlatmaymiz: u foydalanuvchi yozgan **har qanday kodni** bajarib yuboradi."),
            ('life', "Gapni tushunish uchun avval so'zlarga ajratasiz, keyin ma'nosini anglaysiz. Dastur ham shunday: avval **tokenlar**, keyin hisob."),
            ('steps', ['Matnni tokenlarga ajratish.', 'Amallar tartibi bilan hisoblash (rekursiya).', 'Xatolarni tushunarli qilish.', 'Testlar va ularni sinash.', 'Suhbat dasturi.']),
            ("code", {
                "files": {'kalk.py': 'import operator\n\nAMALLAR = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}\n\n\nclass HisobXatosi(Exception):\n    pass\n\n\ndef tokenlar(matn):\n    natija, son = [], ""\n    for b in matn + " ":\n        if b.isdigit() or b == ".":\n            son += b\n            continue\n        if son:\n            natija.append(float(son))\n            son = ""\n        if b in "+-*/()":\n            natija.append(b)\n        elif not b.isspace():\n            raise HisobXatosi(f"notanish belgi: {b}")\n    return natija\n\n\ndef hisobla(matn):\n    t = tokenlar(matn)\n\n    def had():\n        qiymat = kopaytma()\n        while t and t[0] in ("+", "-"):\n            qiymat = AMALLAR[t.pop(0)](qiymat, kopaytma())\n        return qiymat\n\n    def kopaytma():\n        qiymat = asos()\n        while t and t[0] in ("*", "/"):\n            amal, o_ng = t.pop(0), asos()\n            if amal == "/" and o_ng == 0:\n                raise HisobXatosi("nolga bo\'lib bo\'lmaydi")\n            qiymat = AMALLAR[amal](qiymat, o_ng)\n        return qiymat\n\n    def asos():\n        if not t:\n            raise HisobXatosi("ifoda tugallanmagan")\n        x = t.pop(0)\n        if x == "-":\n            return -asos()\n        if x == "(":\n            qiymat = had()\n            if not t or t.pop(0) != ")":\n                raise HisobXatosi("qavs yopilmagan")\n            return qiymat\n        if isinstance(x, str):\n            raise HisobXatosi(f"kutilmagan {x}")\n        return x\n\n    natija = had()\n    if t:\n        raise HisobXatosi(f"ortiqcha: {t[0]}")\n    return int(natija) if natija == int(natija) else natija\n'},
                "code": 'from kalk import HisobXatosi, hisobla, tokenlar\n\nprint(tokenlar("2+3.5*(4-1)"))\nfor ifoda in ["2 + 3 * 4", "(2 + 3) * 4", "-2 * (1 - 4)", "7 / 2", "8 - 3 - 2", "5 / 0", "2 + ", "2 & 3"]:\n    try:\n        print(ifoda, "=", hisobla(ifoda))\n    except HisobXatosi as x:\n        print(ifoda, "-> xato:", x)',
                "out": '''[2.0, '+', 3.5, '*', '(', 4.0, '-', 1.0, ')']
2 + 3 * 4 = 14
(2 + 3) * 4 = 20
-2 * (1 - 4) = 6
7 / 2 = 3.5
8 - 3 - 2 = 3
5 / 0 -> xato: nolga bo'lib bo'lmaydi
2 +  -> xato: ifoda tugallanmagan
2 & 3 -> xato: notanish belgi: &''',
                "lines": [(3, "Matn sonlar va belgilarga ajraldi — hisoblash oson bo'ldi."), (6, "`had` qo'shish/ayirishni, `kopaytma` ko'paytirish/bo'lishni, `asos` son yoki qavsni biladi. Ichma-ich chaqirilgani uchun tartib o'zi to'g'ri chiqadi (16-mavzu)."), (7, "O'z xato turimiz: foydalanuvchiga tushunarli xabar, dasturchi xatosi esa yashirinmaydi (17.3).")],
            }),
            ('h', 'Testlar va ularni sinash'),
            ("code", {
                "files": {'kalk.py': 'import operator\n\nAMALLAR = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}\n\n\nclass HisobXatosi(Exception):\n    pass\n\n\ndef tokenlar(matn):\n    natija, son = [], ""\n    for b in matn + " ":\n        if b.isdigit() or b == ".":\n            son += b\n            continue\n        if son:\n            natija.append(float(son))\n            son = ""\n        if b in "+-*/()":\n            natija.append(b)\n        elif not b.isspace():\n            raise HisobXatosi(f"notanish belgi: {b}")\n    return natija\n\n\ndef hisobla(matn):\n    t = tokenlar(matn)\n\n    def had():\n        qiymat = kopaytma()\n        while t and t[0] in ("+", "-"):\n            qiymat = AMALLAR[t.pop(0)](qiymat, kopaytma())\n        return qiymat\n\n    def kopaytma():\n        qiymat = asos()\n        while t and t[0] in ("*", "/"):\n            amal, o_ng = t.pop(0), asos()\n            if amal == "/" and o_ng == 0:\n                raise HisobXatosi("nolga bo\'lib bo\'lmaydi")\n            qiymat = AMALLAR[amal](qiymat, o_ng)\n        return qiymat\n\n    def asos():\n        if not t:\n            raise HisobXatosi("ifoda tugallanmagan")\n        x = t.pop(0)\n        if x == "-":\n            return -asos()\n        if x == "(":\n            qiymat = had()\n            if not t or t.pop(0) != ")":\n                raise HisobXatosi("qavs yopilmagan")\n            return qiymat\n        if isinstance(x, str):\n            raise HisobXatosi(f"kutilmagan {x}")\n        return x\n\n    natija = had()\n    if t:\n        raise HisobXatosi(f"ortiqcha: {t[0]}")\n    return int(natija) if natija == int(natija) else natija\n', 'test_kalk.py': 'import pytest\n\nfrom kalk import HisobXatosi, hisobla\n\n\n@pytest.mark.parametrize(("ifoda", "kutilgan"), [("2+3*4", 14), ("(2+3)*4", 20), ("10/4", 2.5), ("-5+2", -3), ("2*-3", -6), ("8-3-2", 3), ("1.5*2", 3)])\ndef test_hisob(ifoda, kutilgan):\n    assert hisobla(ifoda) == kutilgan\n\n\n@pytest.mark.parametrize("ifoda", ["", "2+", "(2", "2 3", "5/0", "2+a", "*3"])\ndef test_xato(ifoda):\n    with pytest.raises(HisobXatosi):\n        hisobla(ifoda)\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])\nasl = Path("kalk.py").read_text(encoding="utf8")\nfor nom, eski, yangi in [(\'amallar tartibi\', \'qiymat = kopaytma()\\n        while t and t[0] in ("+", "-")\', \'qiymat = asos()\\n        while t and t[0] in ("+", "-")\'), ("nolga bo\'lish", \'o_ng == 0\', \'False\'), (\'ortiqcha token\', \'    if t:\\n        raise\', \'    if False:\\n        raise\'), (\'manfiy son\', \'return -asos()\', \'return asos()\')]:\n    assert eski in asl\n    Path("kalk.py").write_text(asl.replace(eski, yangi), encoding="utf8")\n    print(nom, "->", sorted(set(pytest()[1])))',
                "out": '''14 passed
amallar tartibi -> ['test_hisob']
nolga bo'lish -> ['test_xato']
ortiqcha token -> ['test_xato']
manfiy son -> ['test_hisob']''',
                "lines": [(12, "Asl kod: hamma test o'tadi — solishtirish asosi."), (16, "Kodni ataylab buzamiz; tegishli test yiqilsa, u haqiqatan qo'riqlayapti (30.1).")],
            }),
            ('h', 'Dasturga aylantirish'),
            ("code", {
                "files": {'kalk.py': 'import operator\n\nAMALLAR = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}\n\n\nclass HisobXatosi(Exception):\n    pass\n\n\ndef tokenlar(matn):\n    natija, son = [], ""\n    for b in matn + " ":\n        if b.isdigit() or b == ".":\n            son += b\n            continue\n        if son:\n            natija.append(float(son))\n            son = ""\n        if b in "+-*/()":\n            natija.append(b)\n        elif not b.isspace():\n            raise HisobXatosi(f"notanish belgi: {b}")\n    return natija\n\n\ndef hisobla(matn):\n    t = tokenlar(matn)\n\n    def had():\n        qiymat = kopaytma()\n        while t and t[0] in ("+", "-"):\n            qiymat = AMALLAR[t.pop(0)](qiymat, kopaytma())\n        return qiymat\n\n    def kopaytma():\n        qiymat = asos()\n        while t and t[0] in ("*", "/"):\n            amal, o_ng = t.pop(0), asos()\n            if amal == "/" and o_ng == 0:\n                raise HisobXatosi("nolga bo\'lib bo\'lmaydi")\n            qiymat = AMALLAR[amal](qiymat, o_ng)\n        return qiymat\n\n    def asos():\n        if not t:\n            raise HisobXatosi("ifoda tugallanmagan")\n        x = t.pop(0)\n        if x == "-":\n            return -asos()\n        if x == "(":\n            qiymat = had()\n            if not t or t.pop(0) != ")":\n                raise HisobXatosi("qavs yopilmagan")\n            return qiymat\n        if isinstance(x, str):\n            raise HisobXatosi(f"kutilmagan {x}")\n        return x\n\n    natija = had()\n    if t:\n        raise HisobXatosi(f"ortiqcha: {t[0]}")\n    return int(natija) if natija == int(natija) else natija\n'},
                "stdin": ['12*3', '(1+', '100/8', 'chiq'],
                "hide": False,
                "code": 'from kalk import HisobXatosi, hisobla\n\ntarix = []\nwhile (ifoda := input("> ").strip()) not in ("", "chiq"):\n    try:\n        natija = hisobla(ifoda)\n    except HisobXatosi as x:\n        print("Xato:", x)\n    else:\n        tarix.append(f"{ifoda} = {natija}")\n        print(natija)\nprint(*tarix, sep="\\n")',
                "out": '''> 12*3
36
> (1+
Xato: ifoda tugallanmagan
> 100/8
12.5
> chiq
12*3 = 36
100/8 = 12.5''',
                "lines": [(4, "`:=` bilan so'rash va tekshirish bir joyda (7.2)."), (9, "`else` — faqat xatosiz bo'lganda tarixga yoziladi (17.2).")],
            }),
            ('summary', ['Matn → tokenlar → rekursiv hisob.', '`eval` xavfli — ishlatmaymiz.', "O'z xato turi, testlar va ularni buzib sinash.", "Keyingi loyiha: sonni top o'yini."]),
        ],
        "exercises": [('Foydalanuvchi matnini bajarib yuboradigan xavfli funksiya?', ['eval', 'eval()']), ("Ifodani mayda bo'laklarga ajratish natijasi nima deyiladi?", ['tokenlar', 'token', 'tokens']), ('Natija nima?\n`import operator`\n`print(operator.mul(3, 4))`', ['12'], 'import operator\nprint(operator.mul(3, 4))')],
        "quiz": [('Nega `eval` ishlatilmadi?', ['Istalgan kodni bajaradi', 'Sekin', 'Eskirgan', 'Son bilmaydi'], 'Xavfsizlik.'), ("Amallar tartibi qanday ta'minlandi?", ['Ichma-ich funksiyalar bilan', 'Saralash bilan', 'eval bilan', 'Tasodifan'], 'had → kopaytma → asos.'), ('`8-3-2` nega 3?', ["Chapdan o'ngga", "O'ngdan chapga", 'Xato', 'Qavs bor'], 'while sikli.'), ("Xato turi nega o'zimizniki?", ['Boshqa xatolar yashirinmasin', 'Chiroyli', 'Majburiy', 'Tez'], 'Aniq ushlash.'), ('Testda `(2` nimani tekshiradi?', ['Yopilmagan qavsni', "Ko'paytirishni", 'Sonni', 'Tezlikni'], 'Chekka holat.')],
    },
]

HOMEWORK = ["1) Daraja (`^`) amalini qo'shing: ko'paytirishdan kuchli, o'ngdan chapga (`2^3^2 = 512`). Testlari bilan.", "2) O'zgaruvchilar: `x = 5`, keyin `x * 2`.", "3) Tarixni faylga saqlang va dastur ochilganda ko'rsating."]

EXTRA = [('Token nima?', ["Ifodaning mayda bo'lagi", 'Parol', 'Xato', 'Funksiya'], 'Son yoki belgi.'), ("`asos()` nimani o'qiydi?", ['Son, minus yoki qavs', 'Faqat son', 'Faqat qavs', 'Amal'], 'Eng kichik birlik.'), ("Amallar lug'ati qiymatlari?", ['Funksiyalar', 'Matnlar', 'Sonlar', 'Klasslar'], 'operator moduli.'), ('`2 3` nega xato?', ['Ortiqcha token', "Bo'sh joy taqiqlangan", 'Son katta', "Qavs yo'q"], "Amal yo'q."), ('Loyihada rekursiya qayerda?', ['Qavs ichida had() qayta chaqiriladi', 'Tarixda', 'input da', "Yo'q"], 'Ichma-ich qavslar.')]
