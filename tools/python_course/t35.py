"""35-mavzu: 4-loyiha: Baholar tahlili (CSV).

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 35,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "4-loyiha: Baholar tahlili (CSV)",
    "emoji": "📊",
    "description": "CSV o'qish, xato qatorlarni hisobotga yig'ish, guruhlash va statistika, matnli diagramma."
}

LESSONS = [
    {
        "id": "35.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', "O'qituvchi jurnalni Excel'dan CSV qilib beradi. Ichida xatolar bor: ball o'rniga matn, 150 ball, bo'sh ism. Dastur **yiqilmasligi**, xatolarni **aytishi** va qolganini tahlil qilishi kerak."),
            ('life', 'Don elagi: toshlarini tashlamaysiz — alohida idishga yig\'ib, "mana bular chiqdi" deysiz. Xato qatorlar ham shunday.'),
            ('steps', ["CSV ni xatolarga chidamli o'qish.", 'Guruhlash va statistika.', 'Chiroyli hisobot.', 'Testlar.']),
            ("code", {
                "files": {'tahlil.py': 'import csv\nfrom collections import defaultdict\nfrom dataclasses import dataclass\nfrom statistics import mean, median\n\n\n@dataclass(frozen=True)\nclass Baho:\n    ism: str\n    fan: str\n    ball: int\n\n\ndef oqi(fayl):\n    baholar, xatolar = [], []\n    with open(fayl, encoding="utf-8", newline="") as f:\n        for q in csv.DictReader(f):\n            joy = f"{q[\'ism\'] or \'?\'}/{q[\'fan\'] or \'?\'}"\n            try:\n                ball = int(q["ball"])\n            except (TypeError, ValueError):\n                xatolar.append(f"{joy}: ball son emas ({q[\'ball\']})")\n                continue\n            if not 0 <= ball <= 100:\n                xatolar.append(f"{joy}: ball 0-100 emas ({ball})")\n            elif not (q["ism"].strip() and q["fan"].strip()):\n                xatolar.append(f"{joy}: bo\'sh maydon")\n            else:\n                baholar.append(Baho(q["ism"].strip(), q["fan"].strip().lower(), ball))\n    return baholar, xatolar\n\n\ndef guruhla(baholar, kalit):\n    g = defaultdict(list)\n    for b in baholar:\n        g[getattr(b, kalit)].append(b.ball)\n    return g\n\n\ndef hisobot(baholar, kalit):\n    qatorlar = [(nom, len(b), round(mean(b), 1), median(b), min(b), max(b)) for nom, b in guruhla(baholar, kalit).items()]\n    return sorted(qatorlar, key=lambda q: (-q[2], q[0]))\n', 'baholar.csv': "ism,fan,ball\nAli,Matematika,90\nLola,matematika,75\nAli,Fizika,60\nBek,Fizika,yo'q\nLola,Fizika,88\nZara,Matematika,150\n,Fizika,50\nBek,Matematika,40\n"},
                "code": 'from tahlil import guruhla, hisobot, oqi\n\nbaholar, xatolar = oqi("baholar.csv")\nprint(len(baholar), "ta baho;", "xatolar:")\nprint(*xatolar, sep="\\n")\nfor nom, soni, ort, med, kichik, katta in hisobot(baholar, "ism"):\n    print(f"{nom:<6}{soni:>2} ta  o\'rtacha {ort:>5}  {kichik}-{katta}  {\'#\' * round(ort / 10)}")\nprint([(q[0], q[2]) for q in hisobot(baholar, "fan")], max(guruhla(baholar, "ism")["Ali"]))',
                "out": '''5 ta baho; xatolar:
Bek/Fizika: ball son emas (yo'q)
Zara/Matematika: ball 0-100 emas (150)
?/Fizika: bo'sh maydon
Lola   2 ta  o'rtacha  81.5  75-88  ########
Ali    2 ta  o'rtacha    75  60-90  ########
Bek    1 ta  o'rtacha    40  40-40  ####
[('fizika', 74), ('matematika', 68.3)] 90''',
                "lines": [(3, "Ikki ro'yxat: yaroqli baholar va **tushunarli** xatolar. Bitta buzuq qator butun ishni to'xtatmadi."), (6, "Bir xil funksiya ism bo'yicha ham, fan bo'yicha ham hisoblaydi — `kalit` parametri."), (7, 'Oddiy matnli diagramma: har 10 ball — bitta belgi.'), (8, 'Fan nomi kichik harfga keltirilgan: `Matematika` va `matematika` bitta.')],
            }),
            ('h', 'Testlar va ularni sinash'),
            ("code", {
                "files": {'tahlil.py': 'import csv\nfrom collections import defaultdict\nfrom dataclasses import dataclass\nfrom statistics import mean, median\n\n\n@dataclass(frozen=True)\nclass Baho:\n    ism: str\n    fan: str\n    ball: int\n\n\ndef oqi(fayl):\n    baholar, xatolar = [], []\n    with open(fayl, encoding="utf-8", newline="") as f:\n        for q in csv.DictReader(f):\n            joy = f"{q[\'ism\'] or \'?\'}/{q[\'fan\'] or \'?\'}"\n            try:\n                ball = int(q["ball"])\n            except (TypeError, ValueError):\n                xatolar.append(f"{joy}: ball son emas ({q[\'ball\']})")\n                continue\n            if not 0 <= ball <= 100:\n                xatolar.append(f"{joy}: ball 0-100 emas ({ball})")\n            elif not (q["ism"].strip() and q["fan"].strip()):\n                xatolar.append(f"{joy}: bo\'sh maydon")\n            else:\n                baholar.append(Baho(q["ism"].strip(), q["fan"].strip().lower(), ball))\n    return baholar, xatolar\n\n\ndef guruhla(baholar, kalit):\n    g = defaultdict(list)\n    for b in baholar:\n        g[getattr(b, kalit)].append(b.ball)\n    return g\n\n\ndef hisobot(baholar, kalit):\n    qatorlar = [(nom, len(b), round(mean(b), 1), median(b), min(b), max(b)) for nom, b in guruhla(baholar, kalit).items()]\n    return sorted(qatorlar, key=lambda q: (-q[2], q[0]))\n', 'test_tahlil.py': 'import pytest\n\nfrom tahlil import Baho, hisobot, oqi\n\n\ndef test_oqish(tmp_path):\n    f = tmp_path / "b.csv"\n    f.write_text("ism,fan,ball\\nAli,Fizika,90\\nBek,FIZIKA ,x\\nZara,Fizika,101\\n ,Fizika,5\\n", encoding="utf-8")\n    baholar, xatolar = oqi(f)\n    assert baholar == [Baho("Ali", "fizika", 90)]\n    assert len(xatolar) == 3\n\n\n@pytest.fixture\ndef baholar():\n    return [Baho("Ali", "fizika", 100), Baho("Ali", "tarix", 50), Baho("Lola", "fizika", 80)]\n\n\ndef test_ism_boyicha(baholar):\n    assert hisobot(baholar, "ism") == [("Lola", 1, 80, 80, 80, 80), ("Ali", 2, 75, 75, 50, 100)]\n\n\ndef test_fan_boyicha(baholar):\n    assert [q[0] for q in hisobot(baholar, "fan")] == ["fizika", "tarix"]\n\n\ndef test_teng_bolsa_alifbo():\n    assert [q[0] for q in hisobot([Baho("Z", "a", 5), Baho("A", "a", 5)], "ism")] == ["A", "Z"]\n\n\ndef test_bosh():\n    assert hisobot([], "ism") == []\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])\nasl = Path("tahlil.py").read_text(encoding="utf8")\nfor nom, eski, yangi in [(\'chegara\', \'0 <= ball <= 100\', \'0 <= ball\'), (\'fan registri\', \'.strip().lower()\', \'.strip()\'), (\'saralash\', \'(-q[2], q[0])\', \'q[2]\'), ("teng bo\'lsa alifbo", \'(-q[2], q[0])\', \'-q[2]\'), ("median o\'rniga min", \'median(b), min\', \'min(b), min\')]:\n    assert eski in asl\n    Path("tahlil.py").write_text(asl.replace(eski, yangi), encoding="utf8")\n    print(nom, "->", sorted(set(pytest()[1])))',
                "out": '''5 passed
chegara -> ['test_oqish']
fan registri -> ['test_oqish']
saralash -> ['test_fan_boyicha', 'test_ism_boyicha', 'test_teng_bolsa_alifbo']
teng bo'lsa alifbo -> ['test_teng_bolsa_alifbo']
median o'rniga min -> ['test_ism_boyicha']''',
                "lines": [(12, "Asl kod: hamma test o'tadi — solishtirish asosi."), (16, "Kodni ataylab buzamiz; tegishli test yiqilsa, u haqiqatan qo'riqlayapti (30.1).")],
            }),
            ('summary', ["Xato qatorni tashlamang — hisobotga yig'ing.", "Bitta guruhlash funksiyasi — ko'p kesim.", '`statistics`: `mean`, `median`.', 'Keyingi loyiha: bank hisobi.']),
        ],
        "exercises": [("O'rtada turgan qiymatni topuvchi `statistics` funksiyasi?", ['median', 'statistics.median']), ("Obyekt atributini nomi (matn) bilan o'qish funksiyasi?", ['getattr', 'getattr()']), ('Natija nima?\n`from statistics import median`\n`print(median([1, 100, 3]))`', ['3'], 'from statistics import median\nprint(median([1, 100, 3]))')],
        "quiz": [('Xato qator kelsa?', ['Hisobotga yozib, davom etamiz', "To'xtaymiz", 'Jim tashlaymiz', '0 deymiz'], 'Aytamiz.'), ('`getattr(b, kalit)` nega?', ['Bir funksiya har xil ustunga', 'Tezlik', 'Majburiy', 'Xato ushlash'], 'Umumlashtirish.'), ("O'rtacha va median farqi?", ['Median chetdagi qiymatga sezgir emas', "Farqi yo'q", 'Median kattaroq', "O'rtacha butun son"], "O'rtadagi."), ('`frozen=True` dataclass?', ["O'zgarmas baho", 'Tez', 'Saralangan', "Bo'sh"], '25.2.'), ('CSV qiymatlari qaysi turda?', ['Matn', 'Son', 'Aralash', 'None'], 'int() kerak.')],
    },
]

HOMEWORK = ['1) Natijani yangi CSV ga yozing.', '2) `argparse` bilan: `python tahlil.py baholar.csv --kalit fan --eng 3`.', "3) Har o'quvchining fanlar bo'yicha o'sishini (oy ustuni qo'shib) ko'rsating."]

EXTRA = [('DictReader nima beradi?', ["Lug'atlar", 'Tuple', 'Matn', 'Set'], 'Ustun nomi bilan.'), ('`defaultdict(list)` nega?', ['Guruhlash', 'Saralash', 'Sanash', 'Tozalash'], '29.1.'), ('Saralash kaliti `(-q[2], q[0])`?', ["O'rtacha kamayish, nom o'sish", 'Aksincha', 'Faqat nom', 'Xato'], 'Ikki mezon.'), ('`newline=""`?', ['csv uchun kerak', 'Bezak', 'Kodlash', 'Xato'], '19.3.'), ("Bo'sh ro'yxatda hisobot?", ['[]', 'Xato', 'None', '0'], 'Chekka holat.')]
