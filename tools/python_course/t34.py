"""34-mavzu: 3-loyiha: Kontaktlar daftari (JSON).

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 34,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "3-loyiha: Kontaktlar daftari (JSON)",
    "emoji": "📇",
    "description": "Ma'lumotni faylda saqlash, telefonni bir xil ko'rinishga keltirish, qidirish va xavfsiz yozish."
}

LESSONS = [
    {
        "id": "34.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', "Dastur yopilsa ham ma'lumot qoladigan kontaktlar daftari. Uchta haqiqiy muammoni hal qilamiz: telefon har xil yoziladi, ism takrorlanadi, fayl yozish paytida buzilishi mumkin."),
            ('life', "Daftaringizda bir odam ikki marta, telefoni uch xil ko'rinishda yozilgan bo'lsa, kerak paytida topolmaysiz. Dastur buni **kiritish paytida** tartibga solsin."),
            ('steps', ["Telefonni tekshirish va bir xil ko'rinishga keltirish.", "Qo'shish, o'chirish, qidirish.", 'Xavfsiz saqlash.', 'Testlar.']),
            ("code", {
                "files": {'daftar.py': 'import json\nimport os\nimport re\nfrom pathlib import Path\n\n\nclass KontaktXatosi(ValueError):\n    pass\n\n\ndef telefon(matn):\n    raqam = re.sub(r"[^0-9]", "", matn)\n    if len(raqam) == 9:\n        raqam = "998" + raqam\n    if not re.fullmatch(r"998[0-9]{9}", raqam):\n        raise KontaktXatosi(f"telefon noto\'g\'ri: {matn}")\n    return "+" + raqam\n\n\nclass Daftar:\n    def __init__(self, fayl):\n        self.fayl = Path(fayl)\n        try:\n            self.kontaktlar = json.loads(self.fayl.read_text(encoding="utf-8"))\n        except FileNotFoundError:\n            self.kontaktlar = {}\n\n    def qosh(self, ism, raqam):\n        ism = " ".join(ism.split())\n        if not ism:\n            raise KontaktXatosi("ism bo\'sh")\n        if ism.lower() in (x.lower() for x in self.kontaktlar):\n            raise KontaktXatosi(f"{ism} allaqachon bor")\n        self.kontaktlar[ism] = telefon(raqam)\n        self._saqla()\n\n    def ochir(self, ism):\n        if self.kontaktlar.pop(ism, None) is None:\n            raise KontaktXatosi(f"{ism} topilmadi")\n        self._saqla()\n\n    def izla(self, qism):\n        q = qism.lower()\n        raqam = re.sub(r"[^0-9]", "", qism)\n        return {i: t for i, t in sorted(self.kontaktlar.items()) if q in i.lower() or (raqam and raqam in t)}\n\n    def _saqla(self):\n        vaqtincha = self.fayl.with_suffix(".tmp")\n        vaqtincha.write_text(json.dumps(self.kontaktlar, ensure_ascii=False, indent=2), encoding="utf-8")\n        os.replace(vaqtincha, self.fayl)\n'},
                "code": 'from daftar import Daftar, KontaktXatosi\n\nd = Daftar("kontaktlar.json")\nfor ism, raqam in [("Ali Valiyev", "(90) 123-45-67"), ("Lola", "+998937654321"), ("ALI  valiyev", "901112233"), ("Bek", "12345")]:\n    try:\n        d.qosh(ism, raqam)\n    except KontaktXatosi as x:\n        print("Rad:", x)\nprint(d.izla("ali"), d.izla("765"))\nprint(Daftar("kontaktlar.json").kontaktlar)',
                "out": '''Rad: ALI valiyev allaqachon bor
Rad: telefon noto'g'ri: 12345
{'Ali Valiyev': '+998901234567'} {'Lola': '+998937654321'}
{'Ali Valiyev': '+998901234567', 'Lola': '+998937654321'}''',
                "lines": [(4, "To'rt xil holat: qavsli raqam, xalqaro raqam, takror ism (boshqacha yozilgan) va yaroqsiz raqam."), (9, "Ism bo'lagi yoki raqam bo'lagi bo'yicha qidirish."), (10, "Yangi obyekt fayldan o'qidi — ma'lumot saqlangan.")],
            }),
            ('h', 'Testlar va ularni sinash'),
            ("code", {
                "files": {'daftar.py': 'import json\nimport os\nimport re\nfrom pathlib import Path\n\n\nclass KontaktXatosi(ValueError):\n    pass\n\n\ndef telefon(matn):\n    raqam = re.sub(r"[^0-9]", "", matn)\n    if len(raqam) == 9:\n        raqam = "998" + raqam\n    if not re.fullmatch(r"998[0-9]{9}", raqam):\n        raise KontaktXatosi(f"telefon noto\'g\'ri: {matn}")\n    return "+" + raqam\n\n\nclass Daftar:\n    def __init__(self, fayl):\n        self.fayl = Path(fayl)\n        try:\n            self.kontaktlar = json.loads(self.fayl.read_text(encoding="utf-8"))\n        except FileNotFoundError:\n            self.kontaktlar = {}\n\n    def qosh(self, ism, raqam):\n        ism = " ".join(ism.split())\n        if not ism:\n            raise KontaktXatosi("ism bo\'sh")\n        if ism.lower() in (x.lower() for x in self.kontaktlar):\n            raise KontaktXatosi(f"{ism} allaqachon bor")\n        self.kontaktlar[ism] = telefon(raqam)\n        self._saqla()\n\n    def ochir(self, ism):\n        if self.kontaktlar.pop(ism, None) is None:\n            raise KontaktXatosi(f"{ism} topilmadi")\n        self._saqla()\n\n    def izla(self, qism):\n        q = qism.lower()\n        raqam = re.sub(r"[^0-9]", "", qism)\n        return {i: t for i, t in sorted(self.kontaktlar.items()) if q in i.lower() or (raqam and raqam in t)}\n\n    def _saqla(self):\n        vaqtincha = self.fayl.with_suffix(".tmp")\n        vaqtincha.write_text(json.dumps(self.kontaktlar, ensure_ascii=False, indent=2), encoding="utf-8")\n        os.replace(vaqtincha, self.fayl)\n', 'test_daftar.py': 'import pytest\n\nfrom daftar import Daftar, KontaktXatosi, telefon\n\n\n@pytest.fixture\ndef d(tmp_path):\n    x = Daftar(tmp_path / "k.json")\n    x.qosh("Ali Valiyev", "90 123-45-67")\n    return x\n\n\n@pytest.mark.parametrize("matn", ["901234567", "+998 90 123 45 67", "(90) 123-45-67", "998901234567"])\ndef test_telefon_bir_xil_korinish(matn):\n    assert telefon(matn) == "+998901234567"\n\n\n@pytest.mark.parametrize("matn", ["", "123", "+7 901 123 45 67", "90123456789"])\ndef test_telefon_xato(matn):\n    with pytest.raises(KontaktXatosi):\n        telefon(matn)\n\n\ndef test_qayta_ochilganda_saqlanib_qoladi(d):\n    assert Daftar(d.fayl).kontaktlar == {"Ali Valiyev": "+998901234567"}\n\n\ndef test_takror_ism(d):\n    with pytest.raises(KontaktXatosi, match="bor"):\n        d.qosh("  ali   valiyev ", "901112233")\n\n\ndef test_izlash(d):\n    d.qosh("Lola", "93 765 43 21")\n    assert list(d.izla("LO")) == ["Lola"]\n    assert list(d.izla("123-45")) == ["Ali Valiyev"]\n    assert d.izla("yoq") == {}\n\n\ndef test_ochirish(d):\n    d.ochir("Ali Valiyev")\n    assert Daftar(d.fayl).kontaktlar == {}\n    with pytest.raises(KontaktXatosi):\n        d.ochir("Ali Valiyev")\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])\nasl = Path("daftar.py").read_text(encoding="utf8")\nfor nom, eski, yangi in [(\'saqlash unutildi\', \'raqam)\\n        self._saqla()\', \'raqam)\'), (\'takror tekshiruvsiz\', \'if ism.lower() in (x.lower() for x in self.kontaktlar)\', \'if False\'), (\'telefon tekshiruvsiz\', \'if not re.fullmatch\', \'if False and not re.fullmatch\'), (\'registr\', \'q in i.lower()\', \'q in i\')]:\n    assert eski in asl\n    Path("daftar.py").write_text(asl.replace(eski, yangi), encoding="utf8")\n    print(nom, "->", sorted(set(pytest()[1])))',
                "out": '''12 passed
saqlash unutildi -> ['test_qayta_ochilganda_saqlanib_qoladi']
takror tekshiruvsiz -> ['test_takror_ism']
telefon tekshiruvsiz -> ['test_telefon_xato']
registr -> ['test_izlash']''',
                "lines": [(12, "Asl kod: hamma test o'tadi — solishtirish asosi."), (16, "Kodni ataylab buzamiz; tegishli test yiqilsa, u haqiqatan qo'riqlayapti (30.1).")],
            }),
            ('summary', ['Kiritishda tartibga soling (normallashtirish).', '`os.replace` bilan xavfsiz saqlash.', '`tmp_path` — har testga toza papka.', 'Keyingi loyiha: baholar tahlili.']),
        ],
        "exercises": [('Testda vaqtinchalik papka beruvchi fixture?', ['tmp_path']), ('JSON matnga aylantirish funksiyasi?', ['json.dumps', 'dumps']), ('Natija nima?\n`import re`\n`print(re.sub(r"[^0-9]", "", "(90) 12"))`', ['9012'], 'import re\nprint(re.sub(r"[^0-9]", "", "(90) 12"))')],
        "quiz": [('Telefonni normallashtirish nima?', ["Bir xil ko'rinishga keltirish", 'Shifrlash', "O'chirish", 'Qisqartirish'], 'Qidirish oson.'), ('Takror ism qanday topiladi?', ['Kichik harfda solishtirib', 'Uzunligi bilan', 'Raqami bilan', 'Topilmaydi'], 'Registr farqsiz.'), ('`os.replace` nega?', ['Yozish uzilsa eski fayl butun', 'Tez', 'Nom uchun', 'Majburiy'], '19.3.'), ("Fayl yo'q bo'lsa daftar?", ["Bo'sh boshlanadi", 'Xato', 'Yaratilmaydi', 'None'], 'FileNotFoundError.'), ('`KontaktXatosi(ValueError)`?', ["ValueError'ning bolasi", 'Yangi modul', 'Funksiya', 'Enum'], 'Meros.')],
    },
]

HOMEWORK = ["1) Har kontaktga teglar (oila, ish) va teg bo'yicha filtr.", '2) CSV ga eksport va CSV dan import (xato qatorlarni hisobot qilib).', "3) Tug'ilgan kunlar: yaqin 30 kundagilarni ko'rsating."]

EXTRA = [("Ma'lumot qayerda saqlanadi?", ['JSON faylda', 'Xotirada', 'Bazada', 'Internetda'], 'kontaktlar.json.'), ('`" ".join(ism.split())`?', ["Ortiqcha bo'shliqlarni olib tashlaydi", "Bo'ladi", 'Teskari', 'Katta harf'], 'Tozalash.'), ('Regex `[^0-9]`?', ["Raqam bo'lmaganlar", 'Raqamlar', 'Harflar', 'Boshi'], 'Inkor.'), ('`dict.pop(k, None)`?', ["Yo'q bo'lsa None", 'KeyError', '0', "Qo'shadi"], 'Xavfsiz.'), ('Xabarni kim chiqaradi?', ['Chaqirgan kod', 'Klass', 'JSON', 'Test'], 'Ajratish.')]
