"""38-mavzu: 7-loyiha: Matn va parol tahlilchisi.

STYLE = 2. Amaliy loyiha; yakuniy kod va testlar haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 38,
    "group": "5-daraja: Amaliy loyihalar",
    "title": "7-loyiha: Matn va parol tahlilchisi",
    "emoji": "🔎",
    "description": "Regulyar ifodalar, argparse bilan buyruq qatori dasturi, chiqish kodlari va CLI'ni testlash."
}

LESSONS = [
    {
        "id": "38.1",
        "title": "Loyiha: kod, testlar va kengaytirish",
        "body": [
            ('p', 'Terminaldan ishlaydigan haqiqiy asbob: `python tahlil.py matn kitob.txt --eng 5` va `python tahlil.py parol "..."`. `argparse` buyruqlarni o\'zi tekshiradi va yordam matnini yasaydi.'),
            ('life', "Yaxshi asbobning dastasida qanday ishlatish yozilgan bo'ladi. `--help` — dasturingizning dastasi."),
            ('steps', ["So'zlar va statistika (re, Counter).", 'Parol tekshiruvi.', 'Buyruq qatori (argparse).', 'Testlar.']),
            ("code", {
                "files": {'tahlil.py': 'import argparse\nimport re\nfrom collections import Counter\nfrom pathlib import Path\n\nTOXTASH = {"va", "bu", "bilan", "uchun", "ham", "esa"}\nODATIY = {"parol", "password", "qwerty", "123456", "salom"}\n\n\ndef sozlar(matn):\n    return re.findall(r"[^\\W\\d_]+(?:[\'’ʻ`][^\\W\\d_]+)*", matn.lower())\n\n\ndef tahlil(matn, eng=3):\n    s = sozlar(matn)\n    return {\n        "belgi": len(matn),\n        "soz": len(s),\n        "gap": len(re.findall(r"[.!?]+(?=\\s|$)", matn)),\n        "kop": Counter(x for x in s if x not in TOXTASH).most_common(eng),\n        "email": sorted(set(re.findall(r"[\\w.+-]+@[\\w-]+(?:\\.[\\w-]+)+", matn))),\n    }\n\n\ndef parol(p):\n    kamchilik = []\n    if len(p) < 10:\n        kamchilik.append("10 belgidan qisqa")\n    for nom, qolip in [("katta harf", r"[A-Z]"), ("kichik harf", r"[a-z]"), ("raqam", r"[0-9]"), ("belgi", r"[^\\w\\s]")]:\n        if not re.search(qolip, p):\n            kamchilik.append(f"{nom} yo\'q")\n    if any(x in p.lower() for x in ODATIY):\n        kamchilik.append("odatiy so\'z bor")\n    if re.search(r"(.)\\1\\1", p):\n        kamchilik.append("bir belgi 3 marta ketma-ket")\n    return kamchilik\n\n\ndef main(argv=None):\n    a = argparse.ArgumentParser(prog="tahlil")\n    ost = a.add_subparsers(dest="buyruq", required=True)\n    m = ost.add_parser("matn")\n    m.add_argument("fayl", type=Path)\n    m.add_argument("--eng", type=int, default=3)\n    ost.add_parser("parol").add_argument("qiymat")\n    n = a.parse_args(argv)\n    if n.buyruq == "parol":\n        k = parol(n.qiymat)\n        print("kuchli" if not k else "kuchsiz: " + ", ".join(k))\n        return bool(k)\n    if not n.fayl.exists():\n        print(f"fayl topilmadi: {n.fayl}")\n        return 2\n    for nom, qiymat in tahlil(n.fayl.read_text(encoding="utf-8"), n.eng).items():\n        print(f"{nom}: {qiymat}")\n    return 0\n\n\nif __name__ == "__main__":\n    raise SystemExit(main())\n', 'matn.txt': "Kitob — bilim manbai. Kitob o'qing! Kitob va ilm. Savol bo'lsa: ustoz@maktab.uz, ali@mail.uz?\n"},
                "code": 'from tahlil import main, parol, sozlar\n\nprint(sozlar("O\'zbek tili: g\'oz, 12 ta!"))\nprint(main(["matn", "matn.txt", "--eng", "2"]))\nfor p in ["salom123", "Qx7!zLm2#Kp", "AAAbbb111!!!xyz"]:\n    print(p, "->", parol(p) or "kuchli")\nprint(main(["parol", "abc"]), main(["matn", "yoq.txt"]))',
                "out": '''["o'zbek", 'tili', "g'oz", 'ta']
belgi: 94
soz: 16
gap: 4
kop: [('kitob', 3), ('uz', 2)]
email: ['ali@mail.uz', 'ustoz@maktab.uz']
0
salom123 -> ['10 belgidan qisqa', "katta harf yo'q", "belgi yo'q", "odatiy so'z bor"]
Qx7!zLm2#Kp -> kuchli
AAAbbb111!!!xyz -> ['bir belgi 3 marta ketma-ket']
kuchsiz: 10 belgidan qisqa, katta harf yo'q, raqam yo'q, belgi yo'q
fayl topilmadi: yoq.txt
True 2''',
                "lines": [(3, "Qolip `o'` va `g'` ni so'z ichida qoldiradi; sonlar so'z emas."), (4, "`main` ga argumentlarni ro'yxat qilib berish mumkin — testlash oson. Qaytgan son — **chiqish kodi**: 0 — muvaffaqiyat."), (6, "Bo'sh ro'yxat — kamchilik yo'q. Uchinchisida uch belgi ketma-ket takrorlangan."), (7, 'Xatoda noldan farqli kod: boshqa dasturlar shunga qarab ishlaydi.')],
            }),
            ('h', 'Testlar va ularni sinash'),
            ("code", {
                "files": {'tahlil.py': 'import argparse\nimport re\nfrom collections import Counter\nfrom pathlib import Path\n\nTOXTASH = {"va", "bu", "bilan", "uchun", "ham", "esa"}\nODATIY = {"parol", "password", "qwerty", "123456", "salom"}\n\n\ndef sozlar(matn):\n    return re.findall(r"[^\\W\\d_]+(?:[\'’ʻ`][^\\W\\d_]+)*", matn.lower())\n\n\ndef tahlil(matn, eng=3):\n    s = sozlar(matn)\n    return {\n        "belgi": len(matn),\n        "soz": len(s),\n        "gap": len(re.findall(r"[.!?]+(?=\\s|$)", matn)),\n        "kop": Counter(x for x in s if x not in TOXTASH).most_common(eng),\n        "email": sorted(set(re.findall(r"[\\w.+-]+@[\\w-]+(?:\\.[\\w-]+)+", matn))),\n    }\n\n\ndef parol(p):\n    kamchilik = []\n    if len(p) < 10:\n        kamchilik.append("10 belgidan qisqa")\n    for nom, qolip in [("katta harf", r"[A-Z]"), ("kichik harf", r"[a-z]"), ("raqam", r"[0-9]"), ("belgi", r"[^\\w\\s]")]:\n        if not re.search(qolip, p):\n            kamchilik.append(f"{nom} yo\'q")\n    if any(x in p.lower() for x in ODATIY):\n        kamchilik.append("odatiy so\'z bor")\n    if re.search(r"(.)\\1\\1", p):\n        kamchilik.append("bir belgi 3 marta ketma-ket")\n    return kamchilik\n\n\ndef main(argv=None):\n    a = argparse.ArgumentParser(prog="tahlil")\n    ost = a.add_subparsers(dest="buyruq", required=True)\n    m = ost.add_parser("matn")\n    m.add_argument("fayl", type=Path)\n    m.add_argument("--eng", type=int, default=3)\n    ost.add_parser("parol").add_argument("qiymat")\n    n = a.parse_args(argv)\n    if n.buyruq == "parol":\n        k = parol(n.qiymat)\n        print("kuchli" if not k else "kuchsiz: " + ", ".join(k))\n        return bool(k)\n    if not n.fayl.exists():\n        print(f"fayl topilmadi: {n.fayl}")\n        return 2\n    for nom, qiymat in tahlil(n.fayl.read_text(encoding="utf-8"), n.eng).items():\n        print(f"{nom}: {qiymat}")\n    return 0\n\n\nif __name__ == "__main__":\n    raise SystemExit(main())\n', 'test_tahlil.py': 'import pytest\n\nfrom tahlil import main, parol, sozlar, tahlil\n\n\ndef test_ozbekcha_sozlar():\n    assert sozlar("O\'zbek tili, g’oz va 12 ta") == ["o\'zbek", "tili", "g’oz", "va", "ta"]\n\n\ndef test_toxtash_sozlari_sanalmaydi():\n    assert tahlil("va va va kitob")["kop"] == [("kitob", 1)]\n\n\ndef test_gap_va_email():\n    t = tahlil("Salom! Yozing: ali@mail.uz. Narx 3.5 so\'m?")\n    assert t["gap"] == 3 and t["email"] == ["ali@mail.uz"]\n\n\n@pytest.mark.parametrize(("p", "soni"), [("Qx7!zLm2#Kp", 0), ("qisqa", 4), ("Password123!", 1), ("Aaaa1!bcdefg", 1), ("", 5)])\ndef test_parol(p, soni):\n    assert len(parol(p)) == soni\n\n\ndef test_buyruq_qatori(tmp_path, capsys):\n    f = tmp_path / "m.txt"\n    f.write_text("Kitob. Kitob!", encoding="utf-8")\n    assert main(["matn", str(f), "--eng", "1"]) == 0\n    assert "(\'kitob\', 2)" in capsys.readouterr().out\n    assert main(["matn", str(tmp_path / "yoq")]) == 2\n    assert main(["parol", "abc"]) == 1\n\n\ndef test_notogri_buyruq():\n    with pytest.raises(SystemExit):\n        main([])\n'},
                "code": 'import re\nimport subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef pytest():\n    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")\n    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1]), [x.split("[")[0] for x in re.findall(r"^FAILED \\S+::(\\S+)", p.stdout, re.M)]\n\n\nprint(pytest()[0])\nasl = Path("tahlil.py").read_text(encoding="utf8")\nfor nom, eski, yangi in [("to\'xtash so\'zlari", \'if x not in TOXTASH\', \'if True\'), (\'gap qolipi\', \'[.!?]+(?=\\\\s|$)\', \'[.!?]\'), ("odatiy so\'z", \'if any(x in p.lower() for x in ODATIY)\', \'if False\'), (\'chiqish kodi\', \'return bool(k)\', \'return 0\'), (\'fayl tekshiruvi\', \'return 2\', \'return 0\')]:\n    assert eski in asl\n    Path("tahlil.py").write_text(asl.replace(eski, yangi), encoding="utf8")\n    print(nom, "->", sorted(set(pytest()[1])))',
                "out": '''10 passed
to'xtash so'zlari -> ['test_toxtash_sozlari_sanalmaydi']
gap qolipi -> ['test_gap_va_email']
odatiy so'z -> ['test_parol']
chiqish kodi -> ['test_buyruq_qatori']
fayl tekshiruvi -> ['test_buyruq_qatori']''',
                "lines": [(12, "Asl kod: hamma test o'tadi — solishtirish asosi."), (16, "Kodni ataylab buzamiz; tegishli test yiqilsa, u haqiqatan qo'riqlayapti (30.1).")],
            }),
            ('shell', 'python tahlil.py --help\npython tahlil.py matn kitob.txt --eng 5\npython tahlil.py parol "Qx7!zLm2#Kp"'),
            ('warn', "Haqiqiy parolni buyruq qatoriga yozmang: u terminal tarixida qoladi. Haqiqiy dasturda `getpass.getpass()` bilan so'rang."),
            ('summary', ['`argparse` — buyruqlar, tekshiruv, `--help`.', 'Chiqish kodi: 0 — yaxshi, boshqasi — xato.', "`main(argv)` — CLI'ni testlash uchun.", 'Keyingi loyiha: vazifalar menejeri.']),
        ],
        "exercises": [('Buyruq qatori uchun standart modul?', ['argparse']), ('Muvaffaqiyatli dasturning chiqish kodi?', ['0']), ("Testda ekranga chiqqan matnni ushlovchi pytest fixture'i?", ['capsys'])],
        "quiz": [('`main(argv=None)` nega?', ['Test argument bera olsin', 'Majburiy', 'Tez', 'Xato'], "None bo'lsa sys.argv."), ('Chiqish kodi 2?', ['Xato', 'Muvaffaqiyat', "Ogohlantirish yo'q", 'Versiya'], 'Noldan farqli.'), ('`(.)\\1\\1` qolipi?', ['Bir belgi uch marta', 'Uch xil belgi', 'Nuqta', 'Raqam'], 'Orqaga havola.'), ('`[.!?]+(?=\\s|$)` nega?', ['3.5 dagi nuqta gap emas', 'Tezlik', 'Chiroy', 'Email uchun'], "Keyin bo'shliq bo'lsin."), ('Parolni argumentda berish?', ['Tarixda qoladi', 'Xavfsiz', 'Tez', 'Shart'], 'getpass.')],
    },
]

HOMEWORK = ["1) `--json` bayrog'i: natijani JSON qilib chiqaring.", '2) Papkadagi hamma `.txt` ni tahlil qiling (`rglob`).', "3) Parolning taxminiy buzish vaqtini hisoblang (belgilar to'plami ^ uzunlik)."]

EXTRA = [('`add_subparsers` nima uchun?', ['Bir nechta buyruq (matn, parol)', 'Yordam', 'Rang', 'Log'], 'git commit kabi.'), ('`type=Path` argumentda?', ["Yo'l obyektiga aylantiradi", 'Tekshiradi', 'Yaratadi', "O'qiydi"], 'argparse.'), ('`most_common(3)`?', ["Eng ko'p 3 ta", 'Birinchi 3 ta', '3 marta uchragan', 'Xato'], '29.1.'), ('`raise SystemExit(main())`?', ['Chiqish kodini beradi', 'Xato chiqaradi', 'Qayta ishga tushiradi', 'Yopadi xolos'], 'Terminal uchun.'), ("Noto'g'ri buyruqda argparse?", ['SystemExit va yordam', 'Jim', 'None', "Qayta so'raydi"], 'Tayyor tekshiruv.')]
