"""19-mavzu: Fayllar, CSV va JSON.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 9-bob (Files) va Python hujjati (pathlib, csv, json) bilan solishtirilgan.
Qo'shilgan: "x" rejimi, xavfsiz saqlash (vaqtinchalik fayl), katta faylni qator-qator o'qish, newline="" sababi, JSON'ga sig'maydigan turlar, bytes fayl.
"""

STYLE = 2

TOPIC = {
    "id": 19,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Fayllar, CSV va JSON",
    "emoji": "🗂️",
    "description": "Matnli fayllarni o'qish va yozish, rejimlar, kodlash, pathlib, CSV va JSON formatlari.",
}

LESSONS = [
    {
        "id": "19.1",
        "title": "Matnli faylni o'qish va yozish",
        "body": [
            ("p", "O'zgaruvchilar dastur tugagach yo'qoladi. Ma'lumot saqlanib qolishi uchun uni **faylga** yozamiz."),
            ("life", "Doskaga yozilgan narsa dars oxirida o'chiriladi (xotira). Daftarga yozilgani — qoladi (fayl)."),
            ("code", {
                "code": '''with open("kundalik.txt", "w", encoding="utf-8") as f:
    f.write("Dushanba: kitob o'qidim\\n")
    f.write("Seshanba: sport\\n")
with open("kundalik.txt", "a", encoding="utf-8") as f:
    print("Chorshanba: dars", file=f)
with open("kundalik.txt", encoding="utf-8") as f:
    matn = f.read()
print(matn, len(matn.splitlines()))''',
                "out": '''Dushanba: kitob o'qidim
Seshanba: sport
Chorshanba: dars
 3''',
                "lines": [(1, "`with` (17.3) faylni o'zi yopadi. `\"w\"` — yozish: fayl yo'q bo'lsa yaratadi, bor bo'lsa **ichini o'chirib** yuboradi!"),
                          (2, "`write` yangi qatorni o'zi qo'shmaydi — `\\n` ni biz yozamiz."),
                          (4, "`\"a\"` (append) — oxiriga qo'shish, eskisi qoladi."),
                          (5, "`print` ni ham faylga yo'naltirsa bo'ladi; u `\\n` ni o'zi qo'yadi."),
                          (6, "Rejim yozilmasa — `\"r\"`, o'qish.")],
            }),
            ("warn", "Har doim `encoding=\"utf-8\"` yozing. Windows'da busiz boshqa kodlash ishlatilishi mumkin va `o'`, `ў`, emoji buziladi."),
            ("table", [
                ["Rejim", "Ma'nosi", "Fayl bo'lmasa", "Fayl bo'lsa"],
                ["`\"r\"`", "O'qish", "Xato", "O'qiydi"],
                ["`\"w\"`", "Yozish", "Yaratadi", "**O'chirib** yozadi"],
                ["`\"a\"`", "Qo'shish", "Yaratadi", "Oxiriga qo'shadi"],
                ["`\"x\"`", "Yangi yaratish", "Yaratadi", "Xato — bexosdan o'chirmaysiz"],
                ["`\"rb\"`, `\"wb\"`", "Baytlar (rasm, pdf)", "", ""],
            ]),
            ("h", "Qator-qator o'qish"),
            ("p", "Katta faylni butunligicha xotiraga olish shart emas. Fayl bo'ylab sikl qatorlarni **bittadan** beradi:"),
            ("code", {
                "files": {"ballar.txt": "Ali 85\nLola 92\n\nBek oltmish\nZara 78\n"},
                "code": '''jami = soni = 0
with open("ballar.txt", encoding="utf-8") as f:
    for raqam, qator in enumerate(f, start=1):
        qator = qator.strip()
        if not qator:
            continue
        ism, ball = qator.split()
        try:
            jami += int(ball)
            soni += 1
        except ValueError:
            print(f"{raqam}-qator: ball son emas ({ball})")
print(soni, "ta,", "o'rtacha", jami / soni)''',
                "out": '''4-qator: ball son emas (oltmish)
3 ta, o'rtacha 85.0''',
                "lines": [(3, "Fayl — iterator: har qadamda bitta qator. Gigabaytli fayl ham bemalol."),
                          (4, "Har qator oxirida `\\n` bor, `strip` uni olib tashlaydi."),
                          (11, "Haqiqiy fayllarda xato qatorlar bo'ladi: raqamini aytib, davom etamiz.")],
            }),
            ("code", {
                "title": "Fayl topilmasa",
                "code": '''try:
    open("yoq.txt", encoding="utf-8")
except FileNotFoundError:
    print("Fayl topilmadi, yangisini boshlaymiz")
open("bor.txt", "x", encoding="utf-8").close()
open("bor.txt", "x", encoding="utf-8")''',
                "out": '''Fayl topilmadi, yangisini boshlaymiz''',
                "error": "FileExistsError",
                "lines": [(5, "`\"x\"` birinchi marta yaratdi."),
                          (6, "Ikkinchi marta — xato: bor faylni bexosdan o'chirib yubormadik.")],
            }),
            ("summary", [
                "`with open(nom, rejim, encoding=\"utf-8\") as f`.",
                "`w` o'chirib yozadi, `a` qo'shadi, `x` faqat yangi, `b` — baytlar.",
                "`for qator in f` — bittadan; `strip()` bilan `\\n` ni oling.",
                "`FileNotFoundError` ni kuting.",
            ]),
        ],
        "exercises": [
            ("Fayl oxiriga qo'shish rejimi?", ["a", "\"a\""]),
            ("Natija nima?\n`with open(\"t.txt\", \"w\") as f:`\n`    f.write(\"ab\")`\n`print(open(\"t.txt\").read())`", ["ab"], 'with open("t.txt", "w") as f:\n    f.write("ab")\nprint(open("t.txt").read())'),
            ("O'zbekcha matn uchun doim yoziladigan parametr: `encoding=____`", ["\"utf-8\"", "'utf-8'", "utf-8", "\"utf8\""]),
        ],
        "quiz": [
            ("`\"w\"` bor faylni?", ["Ichini o'chirib yozadi", "Oxiriga qo'shadi", "Xato beradi", "O'qiydi"], "Ehtiyot bo'ling."),
            ("`write` yangi qator qo'yadimi?", ["Yo'q", "Ha", "Faqat Windows'da", "Faqat a rejimida"], "\\n ni o'zingiz."),
            ("Katta faylni o'qish?", ["for qator in f", "f.read()", "f.readlines()", "open ikki marta"], "Bittadan."),
            ("`\"x\"` rejimi?", ["Faqat yangi fayl", "Hammasini o'chiradi", "Baytlar", "O'qish"], "Bor bo'lsa xato."),
            ("Rasmni o'qish rejimi?", ["rb", "r", "w", "a"], "Baytlar."),
            ("Yo'q faylni o'qish?", ["FileNotFoundError", "None", "Bo'sh matn", "Yaratadi"], "r yaratmaydi."),
        ],
    },
    {
        "id": "19.2",
        "title": "pathlib — fayl yo'llari bilan ishlash",
        "body": [
            ("p", "Yo'lni matn qilib yopishtirish (`papka + \"/\" + nom`) xatoga to'la: Windows'da `\\`, Linux'da `/`. `pathlib.Path` yo'lni **obyekt** qiladi:"),
            ("code", {
                "code": '''from pathlib import Path

p = Path("hujjat") / "2026" / "hisobot.final.txt"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("Salom, o'zbek", encoding="utf-8")
print(p.name, p.stem, p.suffix, p.parent.name)
print(p.exists(), p.is_file(), p.stat().st_size, p.read_text(encoding="utf-8"))
print(p.with_suffix(".md").name, p.as_posix())''',
                "out": '''hisobot.final.txt hisobot.final .txt 2026
True True 13 Salom, o'zbek
hisobot.final.md hujjat/2026/hisobot.final.txt''',
                "lines": [(3, "`/` amali yo'l bo'laklarini ulaydi — qaysi tizimdaligini o'zi biladi."),
                          (4, "Papkani yaratadi. `parents` — oraliqlarini ham, `exist_ok` — bor bo'lsa xato bermasin."),
                          (5, "Bir qatorda yozish va yopish. `read_text` — o'qish."),
                          (6, "To'liq nom, kengaytmasiz nom, kengaytma, ustki papka."),
                          (8, "Kengaytmasi boshqa yo'l. Fayl o'zgarmaydi — bu faqat yo'l.")],
            }),
            ("h", "Papkani ko'rib chiqish"),
            ("code", {
                "code": '''from pathlib import Path

for nom, matn in {"a.txt": "12345", "b.py": "x = 1", "ichki/c.txt": "ab"}.items():
    f = Path(nom)
    f.parent.mkdir(exist_ok=True)
    f.write_text(matn, encoding="utf-8")
hozirgi = Path(".")
print(sorted(x.name for x in hozirgi.iterdir()))
print(sorted(x.as_posix() for x in hozirgi.glob("*.txt")), sorted(x.as_posix() for x in hozirgi.rglob("*.txt")))
print(sum(x.stat().st_size for x in hozirgi.rglob("*") if x.is_file()), "bayt")''',
                "out": '''['a.txt', 'b.py', 'ichki']
['a.txt'] ['a.txt', 'ichki/c.txt']
12 bayt''',
                "lines": [(8, "`iterdir` — papka ichidagilar (faqat shu qavat)."),
                          (9, "`glob` — qolip bo'yicha; `rglob` — ichki papkalarda ham (16.2 dagi daraxtni o'zi aylanadi)."),
                          (10, "Papkadagi hamma fayllarning umumiy hajmi.")],
            }),
            ("h", "Nusxalash, ko'chirish, o'chirish"),
            ("code", {
                "code": '''import shutil
from pathlib import Path

Path("asl.txt").write_text("muhim", encoding="utf-8")
shutil.copy("asl.txt", "nusxa.txt")
Path("nusxa.txt").rename("zaxira.txt")
Path("asl.txt").unlink()
Path("yoq.txt").unlink(missing_ok=True)
print([x.name for x in Path().iterdir()])''',
                "out": '''['zaxira.txt']''',
                "lines": [(5, "`shutil` — nusxalash, papkalar bilan ishlash."),
                          (6, "Nomini o'zgartirish yoki ko'chirish."),
                          (7, "`unlink` faylni **butunlay** o'chiradi — korzinaga tushmaydi!"),
                          (8, "`missing_ok` — yo'q bo'lsa ham xato bermasin.")],
            }),
            ("tip", "Dastur **yonidagi** faylni topish: `Path(__file__).parent / \"sozlama.json\"`. Aks holda nisbiy yo'l dastur **qayerdan ishga tushirilganiga** qarab o'zgaradi."),
            ("summary", [
                "`Path(\"a\") / \"b.txt\"` — yo'llarni ulash.",
                "`mkdir(parents=True, exist_ok=True)`, `read_text`, `write_text`.",
                "`iterdir`, `glob`, `rglob`; `name`, `stem`, `suffix`, `parent`.",
                "`unlink` qaytarib bo'lmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`from pathlib import Path`\n`print(Path(\"a/b.txt\").suffix)`", [".txt"], 'from pathlib import Path\nprint(Path("a/b.txt").suffix)'),
            ("Natija nima?\n`from pathlib import Path`\n`print(Path(\"a/b.txt\").stem)`", ["b"], 'from pathlib import Path\nprint(Path("a/b.txt").stem)'),
            ("Ichki papkalarda ham qidiruvchi metod?", ["rglob", "rglob()"]),
        ],
        "quiz": [
            ("Yo'llarni ulash belgisi?", ["/", "+", "&", "\\\\"], "Path amali."),
            ("`mkdir(exist_ok=True)`?", ["Bor bo'lsa xato bermaydi", "O'chirib yaratadi", "Faqat tekshiradi", "Fayl yaratadi"], "Xavfsiz."),
            ("`unlink()` dan keyin fayl?", ["Butunlay o'chadi", "Korzinada", "Nomi o'zgaradi", "Bo'shaydi"], "Qaytmaydi."),
            ("`glob` va `rglob` farqi?", ["rglob ichki papkalarni ham", "Farqi yo'q", "glob tezroq va chuqur", "rglob faqat .py"], "recursive."),
            ("`with_suffix(\".md\")` faylni o'zgartiradimi?", ["Yo'q, yangi yo'l beradi", "Ha", "O'chiradi", "Nusxalaydi"], "Faqat yo'l."),
            ("Dastur yonidagi fayl?", ["Path(__file__).parent", "Path(\".\") doim", "Path()", "os.name"], "Ishga tushgan joyga bog'liq emas."),
        ],
    },
    {
        "id": "19.3",
        "title": "CSV va JSON",
        "body": [
            ("p", "**CSV** — jadval: har qator bir yozuv, ustunlar vergul bilan. Excel ham ochadi. **JSON** — lug'at va ro'yxatlardan iborat ma'lumot; saytlar bir-biri bilan shu tilda gaplashadi."),
            ("h", "CSV"),
            ("code", {
                "code": '''import csv

qatorlar = [{"nom": "Non", "narx": 4000}, {"nom": "Sut, 1 l", "narx": 12000}]
with open("narx.csv", "w", encoding="utf-8", newline="") as f:
    yozuvchi = csv.DictWriter(f, fieldnames=["nom", "narx"])
    yozuvchi.writeheader()
    yozuvchi.writerows(qatorlar)
print(open("narx.csv", encoding="utf-8").read())
with open("narx.csv", encoding="utf-8", newline="") as f:
    oqilgan = list(csv.DictReader(f))
print(oqilgan[1])
print(sum(int(q["narx"]) for q in oqilgan))''',
                "out": '''nom,narx
Non,4000
"Sut, 1 l",12000

{'nom': 'Sut, 1 l', 'narx': '12000'}
16000''',
                "lines": [(4, "`newline=\"\"` — csv qatorlarni o'zi boshqaradi; busiz Windows'da bo'sh qatorlar paydo bo'ladi."),
                          (8, "Ichida vergul bor qiymat o'zi qo'shtirnoqqa olindi. `split(\",\")` bilan o'qiganingizda bu buzilardi — shuning uchun `csv` moduli."),
                          (11, "Har qator — lug'at. Lekin **hamma** qiymat matn!"),
                          (12, "Sonni o'zimiz `int` ga aylantiramiz.")],
            }),
            ("h", "JSON"),
            ("code", {
                "code": '''import json

odam = {"ism": "O'ktam", "yosh": 20, "tillar": ["uz", "ru"], "faol": True, "ish": None}
matn = json.dumps(odam, ensure_ascii=False)
print(matn)
qaytdi = json.loads(matn)
print(qaytdi == odam, type(qaytdi).__name__)
print(json.dumps({1: (1, 2)}), json.loads(json.dumps({1: (1, 2)})))''',
                "out": '''{"ism": "O'ktam", "yosh": 20, "tillar": ["uz", "ru"], "faol": true, "ish": null}
True dict
{"1": [1, 2]} {'1': [1, 2]}''',
                "lines": [(4, "`dumps` — obyektdan matnga. `ensure_ascii=False` — kirill va o'zbek harflari o'zicha qolsin."),
                          (5, "`True` → `true`, `None` → `null`: JSON o'z yozuviga ega."),
                          (6, "`loads` — matndan obyektga."),
                          (8, "Diqqat: JSON'da kalitlar doim **matn**, kortej esa **ro'yxat** bo'lib qaytadi.")],
            }),
            ("h", "Faylda saqlash"),
            ("code", {
                "code": '''import json
import os
from datetime import date
from pathlib import Path

FAYL = Path("baza.json")


def yukla():
    try:
        return json.loads(FAYL.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as x:
        print("Fayl buzilgan:", x.lineno, "-qator")
        return []


def saqla(baza):
    vaqtincha = FAYL.with_suffix(".tmp")
    vaqtincha.write_text(json.dumps(baza, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    os.replace(vaqtincha, FAYL)


print(yukla())
saqla([{"nom": "Non", "sana": date(2026, 1, 5)}])
print(yukla())
FAYL.write_text("[{buzuq", encoding="utf-8")
print(yukla())''',
                "out": '''[]
[{'nom': 'Non', 'sana': '2026-01-05'}]
Fayl buzilgan: 1 -qator
[]''',
                "lines": [(12, "Birinchi ishga tushishda fayl yo'q — bo'sh ro'yxat."),
                          (14, "Buzilgan JSON — alohida xato turi."),
                          (21, "`indent=2` — odam o'qiydigan ko'rinish. `default=str` — JSON bilmaydigan tur (sana) matnga aylansin, aks holda `TypeError`."),
                          (22, "Avval yangi faylga yozib, keyin almashtiramiz: yozish o'rtasida dastur o'chsa, eski fayl **butun** qoladi.")],
            }),
            ("table", [
                ["", "CSV", "JSON"],
                ["Tuzilishi", "Tekis jadval", "Ichma-ich"],
                ["Turlar", "Hammasi matn", "Son, matn, bool, null saqlanadi"],
                ["Qachon", "Excel, jadval almashish", "API, sozlama, murakkab ma'lumot"],
            ]),
            ("summary", [
                "CSV: `DictWriter`, `DictReader`, `newline=\"\"`; qiymatlar matn.",
                "JSON: `dumps`/`loads`, `ensure_ascii=False`, `indent`.",
                "Kalitlar matn, kortej ro'yxat bo'lib qaytadi.",
                "Xavfsiz saqlash: vaqtinchalik fayl + `os.replace`.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`import json`\n`print(json.loads(\"[1, true, null]\"))`", ["[1, True, None]"], 'import json\nprint(json.loads("[1, true, null]"))'),
            ("Natija nima?\n`import json`\n`print(json.dumps({\"a\": [1, 2]}))`", ["{\"a\": [1, 2]}"], 'import json\nprint(json.dumps({"a": [1, 2]}))'),
            ("CSV'dan o'qilgan sonlar qaysi turda keladi?", ["str", "matn"]),
        ],
        "quiz": [
            ("`json.dumps` nima qiladi?", ["Obyekt → matn", "Matn → obyekt", "Fayl o'qiydi", "Saralaydi"], "loads teskarisi."),
            ("`json.dumps({1: 2})`?", ["'{\"1\": 2}'", "'{1: 2}'", "Xato", "'[1, 2]'"], "Kalit matn."),
            ("CSV'da vergulli qiymat?", ["Qo'shtirnoqqa olinadi", "Bo'linib ketadi", "Xato", "O'chadi"], "csv moduli."),
            ("`newline=\"\"` nega?", ["Bo'sh qatorlar chiqmasin", "Tezlik", "Kodlash", "Majburiy emas"], "Windows."),
            ("JSON'da `date` obyekti?", ["TypeError (default bo'lmasa)", "Sana bo'ladi", "None", "0"], "default=str."),
            ("`os.replace` nega ishlatildi?", ["Yozish uzilsa eski fayl butun qolsin", "Tez yozish", "Nom uchun", "O'chirish"], "Xavfsiz saqlash."),
            ("Excel bilan almashish uchun?", ["CSV", "JSON", "pickle", "txt"], "Jadval."),
        ],
    },
]

HOMEWORK = [
    "1) `vazifalar.py`: vazifalar `vazifalar.json` da saqlansin — qo'shish, bajarildi deb belgilash, o'chirish, ro'yxat. Dastur qayta yoqilganda yo'qolmasin.",
    "2) Papkadagi hamma `.txt` fayllarni topib, har birining qatorlari va so'zlari sonini CSV ga yozing.",
    "3) Katta log fayldan (`rglob` bilan) \"ERROR\" so'zi bor qatorlarni alohida faylga ko'chiring — faylni to'liq xotiraga olmasdan.",
]

EXTRA = [
    ("Rejim yozilmasa `open`?", ["r", "w", "a", "x"], "O'qish."),
    ("`Path(\"a\") / \"b\"`?", ["a/b yo'li", "Bo'lish xatosi", "ab", "0"], "Ulash."),
    ("JSON `null` Python'da?", ["None", "0", "False", "\"\""], "Yo'qlik."),
    ("`f.closed` with dan keyin?", ["True", "False", "None", "Xato"], "O'zi yopadi."),
    ("DictReader har qatorni qanday beradi?", ["Lug'at", "Tuple", "Matn", "Set"], "Ustun nomi bilan."),
    ("`ensure_ascii=False` nima uchun?", ["Harflar o'zicha qolsin", "Tezlik", "Fayl kichik", "Xato bo'lmasin"], "Kirill, emoji."),
]
