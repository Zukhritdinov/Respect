"""8-mavzu: Ro'yxatlar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 8 va 9-boblari (References Versus Copies, Built-in Type Gotchas) bilan solishtirilgan.
Qo'shilgan: kesmaga qiymat berishning uch ko'rinishi; `+=` va `+` farqi; ro'yxatlarni solishtirish; sort'ning barqarorligi; sayoz va chuqur nusxa.
"""

STYLE = 2

TOPIC = {
    "id": 8,
    "group": "1-daraja: Asoslar",
    "title": "Ro'yxatlar (list)",
    "emoji": "📋",
    "description": "Ro'yxat yaratish, o'zgartirish, kesmalar, metodlar, saralash, nusxa va havola farqi, ichma-ich ro'yxatlar.",
}

LESSONS = [
    {
        "id": "8.1",
        "title": "Ro'yxat yaratish va elementlarga murojaat",
        "body": [
            ("p", "30 ta o'quvchining bali uchun 30 ta o'zgaruvchi ochish noqulay. **Ro'yxat** (`list`) ko'p qiymatni **bitta nom** ostida, tartib bilan saqlaydi."),
            ("life", "Bozorga borishdan oldin ro'yxat yozasiz: non, sut, tuxum. Unga qo'shasiz, o'chirasiz, o'rnini almashtirasiz."),
            ("code", {
                "code": '''xarid = ["non", "sut", "tuxum", "choy"]
aralash = ["Ali", 15, True, [1, 2]]
bosh = []
print(len(xarid), len(aralash), len(bosh))
print(xarid[0], xarid[-1])
print(xarid[1:3], xarid[:2], xarid[::-1])''',
                "out": '''4 4 0
non choy
['sut', 'tuxum'] ['non', 'sut'] ['choy', 'tuxum', 'sut', 'non']''',
                "lines": [(1, "Kvadrat qavs, elementlar vergul bilan."),
                          (2, "Turli xil qiymatlar, hatto boshqa ro'yxat ham element bo'la oladi. `[1, 2]` — **bitta** element."),
                          (5, "Indeks satrdagidek 0 dan boshlanadi, `-1` — oxirgisi (5.1)."),
                          (6, "Kesma ham satrdagidek: `[1:3]` — 1 va 2-elementlar, `[::-1]` — teskarisi. Kesma **yangi ro'yxat** beradi.")],
            }),
            ("code", {
                "title": "Yo'q o'ringa murojaat",
                "code": '''xarid = ["non", "sut"]
print(xarid[1:100])
print(xarid[5])''',
                "out": '''['sut']''',
                "error": "IndexError: list index out of range",
                "lines": [(2, "Kesma chegaradan oshsa ham xato bermaydi — borini beradi."),
                          (3, "Indeks esa aniq element so'raydi. 5-o'rin yo'q — `IndexError`.")],
            }),
            ("h", "Asosiy farq: ro'yxat o'zgaradi"),
            ("p", "Satr o'zgarmas edi. Ro'yxat **o'zgaruvchan** (mutable): elementini joyida almashtirsa bo'ladi. Kesmaga qiymat berish esa uch ishni qiladi — almashtirish, qo'shish va o'chirish:"),
            ("code", {
                "code": '''a = ["non", "sut", "choy"]
a[1] = "qatiq"
print(a)
a[0:2] = ["guruch"]
print(a)
a[1:1] = ["yog'", "tuz"]
print(a)
del a[0:2]
print(a)''',
                "out": '''['non', 'qatiq', 'choy']
['guruch', 'choy']
['guruch', "yog'", 'tuz', 'choy']
['tuz', 'choy']''',
                "lines": [(2, "Bitta elementni almashtirish. Satrda bu `TypeError` berardi."),
                          (4, "Ikki element o'rniga bittasi keldi — uzunlik o'zgardi."),
                          (6, "`[1:1]` — bo'sh kesma. Hech narsa o'chirmasdan, 1-o'rinning **oldiga** qo'shadi."),
                          (8, "`del` — ro'yxatdan element yoki bo'lakni olib tashlaydi.")],
            }),
            ("h", "in, qo'shish, takrorlash, solishtirish"),
            ("code", {
                "code": '''print("sut" in ["non", "sut"], [1, 2] + [3], [0] * 4)
print([1, 2, 3] == [1, 2, 3], [1, 2] < [1, 5], [2] > [1, 99])
print(list("salom"), list(range(1, 4)), "a b c".split())''',
                "out": '''True [1, 2, 3] [0, 0, 0, 0]
True True True
['s', 'a', 'l', 'o', 'm'] [1, 2, 3] ['a', 'b', 'c']''',
                "lines": [(1, "`in` — bormi? `+` — birlashtirib yangi ro'yxat beradi, `*` — takrorlaydi."),
                          (2, "Solishtirish chapdan o'ngga, birinchi **farq qilgan** element bo'yicha: 2 > 1 bo'lgani uchun uzunlik ahamiyatsiz."),
                          (3, "`list()` istalgan ketma-ketlikni ro'yxatga aylantiradi.")],
            }),
            ("summary", [
                "Ro'yxat — tartibli, o'zgaruvchan; indeks 0 dan, `-1` oxirgisi.",
                "Yo'q indeks — `IndexError`, kesma esa xato bermaydi.",
                "`a[i] = x` almashtiradi; `a[1:1] = [...]` qo'shadi; `del a[i]` o'chiradi.",
                "Solishtirish birinchi farqli element bo'yicha.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`a = [10, 20, 30, 40]`\n`print(a[-2])`", ["30"], "a = [10, 20, 30, 40]\nprint(a[-2])"),
            ("Natija nima?\n`a = [1, 2, 3]`\n`a[1] = 9`\n`print(a)`", ["[1, 9, 3]"], "a = [1, 2, 3]\na[1] = 9\nprint(a)"),
            ("Natija nima?\n`a = [1, 4]`\n`a[1:1] = [2, 3]`\n`print(a)`", ["[1, 2, 3, 4]"], "a = [1, 4]\na[1:1] = [2, 3]\nprint(a)"),
            ("Natija nima? `print(len([1, [2, 3], \"ab\"]))`", ["3"], 'print(len([1, [2, 3], "ab"]))'),
        ],
        "quiz": [
            ("`a = [5, 6, 7]`, `a[3]`?", ["IndexError", "7", "None", "5"], "O'rinlar 0, 1, 2."),
            ("`a[1:100]` uzunligi 3 bo'lgan ro'yxatda?", ["Xatosiz, borini beradi", "IndexError", "Bo'sh", "100 element"], "Kesma yumshoq."),
            ("Ro'yxatning satrdan asosiy farqi?", ["O'zgaruvchan", "Tartibsiz", "Indekssiz", "Faqat sonlar"], "Mutable."),
            ("`[0] * 3`?", ["[0, 0, 0]", "[0]", "0", "Xato"], "Takrorlash."),
            ("`[1, 2] + [3]`?", ["Yangi [1, 2, 3] ro'yxati", "[1, 2, [3]]", "6", "Xato"], "Birlashadi."),
            ("`a[2:2] = [9]` nima qiladi?", ["2-o'rin oldiga 9 qo'shadi", "2-elementni almashtiradi", "O'chiradi", "Xato"], "Bo'sh kesma."),
            ("`[1, 5] < [1, 7]`?", ["True", "False", "Xato", "None"], "5 < 7."),
        ],
    },
    {
        "id": "8.2",
        "title": "Ro'yxat metodlari: qo'shish va o'chirish",
        "body": [
            ("p", "Satr metodlari har doim **yangi** satr qaytarardi. Ro'yxat metodlarining ko'pi esa **ro'yxatning o'zini** o'zgartiradi va `None` qaytaradi. Bu farq eng ko'p xatoga sabab bo'ladi."),
            ("h", "Qo'shish"),
            ("code", {
                "code": '''navbat = ["Ali", "Lola"]
navbat.append("Jasur")
navbat.insert(0, "Malika")
navbat.extend(["Bek", "Zarina"])
print(navbat)
a = [1, 2]
a.append([3, 4])
b = [1, 2]
b.extend([3, 4])
print(a, len(a), "|", b, len(b))''',
                "out": '''['Malika', 'Ali', 'Lola', 'Jasur', 'Bek', 'Zarina']
[1, 2, [3, 4]] 3 | [1, 2, 3, 4] 4''',
                "lines": [(2, "`append` — oxiriga **bitta** element."),
                          (3, "`insert(o'rin, qiymat)` — o'sha o'ringa qo'yadi, qolganlari o'ngga suriladi."),
                          (4, "`extend` — boshqa ro'yxatning elementlarini **birma-bir** qo'shadi."),
                          (7, "`append` ga ro'yxat bersak, u butunligicha bitta element bo'ldi: uzunlik 3."),
                          (9, "`extend` esa 3 va 4 ni alohida qo'shdi: uzunlik 4.")],
            }),
            ("h", "O'chirish"),
            ("code", {
                "code": '''v = ["dars", "sport", "kitob", "sport"]
v.remove("sport")
print(v)
oxirgi = v.pop()
birinchi = v.pop(0)
print(oxirgi, birinchi, v)
v.clear()
print(v)''',
                "out": '''['dars', 'kitob', 'sport']
sport dars ['kitob']
[]''',
                "lines": [(2, "`remove(qiymat)` — **birinchi** uchraganini o'chiradi. Bo'lmasa — `ValueError`."),
                          (4, "`pop()` — oxirgisini olib tashlaydi **va qaytaradi**."),
                          (5, "`pop(0)` — 0-o'rindagisini. Ro'yxat uzun bo'lsa sekin: qolganlari hammasi suriladi."),
                          (7, "Ro'yxatni bo'shatadi, lekin o'sha ro'yxatning o'zi qoladi.")],
            }),
            ("table", [
                ["Vazifa", "Yozilishi"],
                ["O'rni ma'lum, qiymati kerak", "`x = a.pop(i)`"],
                ["O'rni ma'lum, qiymati kerak emas", "`del a[i]`"],
                ["Qiymati ma'lum", "`a.remove(x)`"],
                ["Hammasi", "`a.clear()`"],
            ]),
            ("h", "Qidirish va sanash"),
            ("code", {
                "code": '''ranglar = ["qizil", "yashil", "ko'k", "yashil"]
print(ranglar.index("yashil"), ranglar.count("yashil"))
if "sariq" in ranglar:
    print(ranglar.index("sariq"))
else:
    print("sariq yo'q")''',
                "out": '''1 2
sariq yo'q''',
                "lines": [(2, "`index` — birinchi uchragan o'rni, `count` — nechta."),
                          (3, "`index` topa olmasa `ValueError` beradi, shuning uchun avval `in` bilan tekshiramiz.")],
            }),
            ("h", "Eng ko'p uchraydigan xato: None"),
            ("code", {
                "code": '''sonlar = [3, 1, 2]
natija = sonlar.append(4)
print(natija)
print(sonlar)''',
                "out": '''None
[3, 1, 2, 4]''',
                "lines": [(2, "`append` ro'yxatni joyida o'zgartirdi va `None` qaytardi."),
                          (3, "`natija` da `None`. `sonlar = sonlar.append(4)` deb yozilganda ro'yxat **yo'qolgan** bo'lardi!")],
            }),
            ("summary", [
                "`append` — bitta, `extend` — bir nechta, `insert` — o'ringa.",
                "`pop` — olib qaytaradi, `remove` — qiymat bo'yicha, `del` — o'rin bo'yicha.",
                "O'zgartiruvchi metodlar `None` qaytaradi: `a = a.append(x)` yozmang.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`a = [1]`\n`a.append([2, 3])`\n`print(len(a))`", ["2"], "a = [1]\na.append([2, 3])\nprint(len(a))"),
            ("Natija nima?\n`a = [5, 6, 7]`\n`x = a.pop(0)`\n`print(x, a)`", ["5 [6, 7]"], "a = [5, 6, 7]\nx = a.pop(0)\nprint(x, a)"),
            ("Natija nima?\n`a = [2, 1]`\n`print(a.append(3))`", ["None"], "a = [2, 1]\nprint(a.append(3))"),
            ("Ro'yxat oxiriga bitta element qo'shuvchi metod?", ["append", "append()"]),
        ],
        "quiz": [
            ("`a.extend([4, 5])` nechta element qo'shadi?", ["2", "1", "0", "Xato"], "Birma-bir."),
            ("`a.append([4, 5])`?", ["1 ta element (ro'yxat)", "2 ta", "0", "Xato"], "Butunligicha."),
            ("`pop()` nima qaytaradi?", ["O'chirilgan element", "None", "Ro'yxat", "Indeks"], "Olib beradi."),
            ("`remove(\"x\")`, `x` yo'q bo'lsa?", ["ValueError", "Jim turadi", "None", "IndexError"], "Avval `in`."),
            ("`a = a.sort()` dan keyin `a`?", ["None", "Saralangan", "Bo'sh", "Xato"], "Metod None qaytaradi."),
            ("Ro'yxatning boshiga qo'shish?", ["a.insert(0, x)", "a.append(x)", "a.extend(x)", "a.push(x)"], "0-o'rin."),
            ("`a.remove(5)` 5 uch marta bo'lsa?", ["Birinchisini o'chiradi", "Hammasini", "Oxirgisini", "Xato"], "Faqat bittasini."),
        ],
    },
    {
        "id": "8.3",
        "title": "Saralash va hisoblash funksiyalari",
        "body": [
            ("h", "sort() va sorted()"),
            ("life", "`sort()` — javondagi kitoblarni **joyida** terib chiqish. `sorted()` — kitoblar ro'yxatini tartiblab, **yangi qog'ozga** yozish; javon o'zgarmaydi."),
            ("code", {
                "code": '''ballar = [72, 95, 61, 88]
yangi = sorted(ballar)
print(yangi, ballar)
ballar.sort(reverse=True)
print(ballar)
print(sorted("python"), sorted(["10", "9", "2"]))''',
                "out": '''[61, 72, 88, 95] [72, 95, 61, 88]
[95, 88, 72, 61]
['h', 'n', 'o', 'p', 't', 'y'] ['10', '2', '9']''',
                "lines": [(2, "`sorted` — yangi ro'yxat, asli o'zgarmaydi. Istalgan ketma-ketlik bilan ishlaydi."),
                          (4, "`sort` — ro'yxatning o'zini tartiblaydi (va `None` qaytaradi). `reverse=True` — kamayish tartibida."),
                          (6, "Matnlar **belgi bo'yicha** solishtiriladi: `\"10\"` `\"2\"` dan oldin. Sonlarni matn ko'rinishida saralamang.")],
            }),
            ("h", "key — nima bo'yicha saralash"),
            ("p", "`key` ga funksiya beriladi. Python har elementni undan o'tkazadi va **natijalarni** solishtiradi, elementlarning o'zi esa o'zgarmaydi:"),
            ("code", {
                "code": '''shaharlar = ["Toshkent", "Xiva", "Samarqand", "Nukus"]
print(sorted(shaharlar, key=len))
ismlar = ["bek", "Ali", "zarina", "Lola"]
print(sorted(ismlar))
print(sorted(ismlar, key=str.lower))
print(max(shaharlar, key=len), sorted(["10", "9", "2"], key=int))''',
                "out": '''['Xiva', 'Nukus', 'Toshkent', 'Samarqand']
['Ali', 'Lola', 'bek', 'zarina']
['Ali', 'bek', 'Lola', 'zarina']
Samarqand ['2', '9', '10']''',
                "lines": [(2, "Uzunlik bo'yicha. `len` qavssiz — funksiyaning **o'zini** beryapmiz, uni Python chaqiradi."),
                          (4, "Katta harflar kichiklardan oldin turadi — odamga g'alati tuyuladi."),
                          (5, "`str.lower` bilan taqqoslash kichik harfda, lekin chiqqan ismlar asl holida."),
                          (6, "`key` `max`/`min` da ham ishlaydi. `key=int` matn-sonlarni to'g'ri tartiblaydi.")],
            }),
            ("p", "Saralash **barqaror**: teng elementlar avvalgi tartibini saqlaydi. Shuning uchun ikki mezon bo'yicha saralash mumkin:"),
            ("code", {
                "code": '''talabalar = [["Lola", 5], ["Ali", 4], ["Bek", 5], ["Zara", 4]]
talabalar.sort()
talabalar.sort(key=lambda t: t[1], reverse=True)
print(talabalar)''',
                "out": '''[['Bek', 5], ['Lola', 5], ['Ali', 4], ['Zara', 4]]''',
                "lines": [(2, "Avval ikkinchi darajali mezon: ism bo'yicha (ichki ro'yxatlar birinchi elementi bilan solishtiriladi)."),
                          (3, "Keyin asosiysi: baho, kattadan kichikka. `lambda t: t[1]` — \"t ning 1-elementi\" degan kichik funksiya (15-mavzu). Baholari teng bo'lganlar alifbo tartibida qoldi.")],
            }),
            ("code", {
                "title": "Aralash turlarni saralab bo'lmaydi",
                "code": '''print(sorted([3, "a", 1]))''',
                "out": '''''',
                "error": "TypeError: '<' not supported between instances of 'str' and 'int'",
                "lines": [(1, "Python matn bilan sonni qaysi biri kichik ekanini bilmaydi.")],
            }),
            ("h", "Hisoblash funksiyalari va teskari tartib"),
            ("code", {
                "code": '''ballar = [72, 95, 61, 88]
print(len(ballar), sum(ballar), min(ballar), max(ballar))
print(round(sum(ballar) / len(ballar), 1))
ballar.reverse()
print(ballar, list(reversed([1, 2, 3])))
print(sum([]), max([], default="bo'sh"))''',
                "out": '''4 316 61 95
79.0
[88, 61, 95, 72] [3, 2, 1]
0 bo'sh''',
                "lines": [(3, "O'rtacha — yig'indi bo'lingan soni. Bo'sh ro'yxatda nolga bo'lish xatosi chiqadi — avval tekshiring."),
                          (4, "`reverse` joyida teskari qiladi, `reversed` esa yangi ketma-ketlik beradi."),
                          (6, "Bo'sh ro'yxatda `max` xato beradi; `default` — o'shanda qaytadigan qiymat.")],
            }),
            ("summary", [
                "`sorted` — yangi ro'yxat; `sort` — joyida va `None` qaytaradi.",
                "`key=` — nima bo'yicha; `reverse=True` — kamayish.",
                "Saralash barqaror: avval ikkilamchi, keyin asosiy mezon.",
                "`sum`, `min`, `max`, `len`; bo'sh ro'yxat uchun `default=`.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(sorted([3, 1, 2], reverse=True))`", ["[3, 2, 1]"], "print(sorted([3, 1, 2], reverse=True))"),
            ("Natija nima? `print(sorted([\"bb\", \"a\", \"ccc\"], key=len))`", ["['a', 'bb', 'ccc']"], 'print(sorted(["bb", "a", "ccc"], key=len))'),
            ("Natija nima?\n`a = [2, 1]`\n`b = sorted(a)`\n`print(a, b)`", ["[2, 1] [1, 2]"], "a = [2, 1]\nb = sorted(a)\nprint(a, b)"),
        ],
        "quiz": [
            ("Asl ro'yxatni o'zgartirmaydigani?", ["sorted(a)", "a.sort()", "a.reverse()", "a.clear()"], "Yangi ro'yxat."),
            ("`key=len` da nega qavs yo'q?", ["Funksiyaning o'zi beriladi", "Xato", "Qavs ixtiyoriy", "len son"], "Python o'zi chaqiradi."),
            ("`sorted([\"10\", \"9\"])`?", ["['10', '9']", "['9', '10']", "[9, 10]", "Xato"], "Matn sifatida: \"1\" < \"9\"."),
            ("Barqaror saralash nimani anglatadi?", ["Teng elementlar tartibi saqlanadi", "Tez ishlaydi", "O'zgarmaydi", "Xatosiz"], "Ikki mezon uchun qulay."),
            ("`max([])`?", ["ValueError", "0", "None", "[]"], "`default=` bering."),
            ("`sorted([1, \"a\"])`?", ["TypeError", "[1, 'a']", "['a', 1]", "None"], "Solishtirib bo'lmaydi."),
            ("`a.reverse()` nima qaytaradi?", ["None", "Teskari ro'yxat", "Iterator", "True"], "Joyida o'zgartiradi."),
        ],
    },
    {
        "id": "8.4",
        "title": "Nusxa, havola va ichma-ich ro'yxatlar",
        "body": [
            ("h", "Ikki nom — bitta ro'yxat"),
            ("life", "Bitta uyning ikki kaliti bor. Biri bilan kirib devorni bo'yasangiz, ikkinchisi bilan kirgan odam ham bo'yalgan devorni ko'radi. `b = a` — **ikkinchi kalit**, ikkinchi uy emas."),
            ("code", {
                "code": '''a = [1, 2, 3]
b = a
b.append(4)
print(a, a is b)
c = a[:]
c.append(5)
print(a, c, a is c)''',
                "out": '''[1, 2, 3, 4] True
[1, 2, 3, 4] [1, 2, 3, 4, 5] False''',
                "lines": [(2, "Nusxa olinmadi! Endi ikki nom bitta ro'yxatni ko'rsatadi (2.1)."),
                          (4, "`b` orqali o'zgartirdik, `a` da ham ko'rindi. `is` — ayni o'sha obyektmi?"),
                          (5, "`a[:]` — yangi ro'yxat. `a.copy()` va `list(a)` ham shunday."),
                          (7, "Endi `c` mustaqil: o'zgarishi `a` ga ta'sir qilmadi.")],
            }),
            ("h", "`+` va `+=` bir xil emas"),
            ("code", {
                "code": '''a = [1]
b = a
a = a + [2]
print(a, b)
a = [1]
b = a
a += [2]
print(a, b)''',
                "out": '''[1, 2] [1]
[1, 2] [1, 2]''',
                "lines": [(3, "`a + [2]` **yangi** ro'yxat yasadi, `a` endi o'shani ko'rsatadi. `b` eskisida qoldi."),
                          (7, "`+=` esa ro'yxatni **joyida** o'zgartiradi (`extend` kabi) — `b` da ham ko'rindi.")],
            }),
            ("h", "Ichma-ich ro'yxat — jadval"),
            ("code", {
                "code": '''jadval = [
    [1, 2, 3],
    [4, 5, 6],
]
print(jadval[1][0], len(jadval), len(jadval[0]))
for qator in jadval:
    print(*qator, sep=" | ")''',
                "out": '''4 2 3
1 | 2 | 3
4 | 5 | 6''',
                "lines": [(5, "`jadval[1]` — ikkinchi qator, uning `[0]` i — birinchi ustun."),
                          (7, "`*qator` ro'yxatni alohida qiymatlarga ochib beradi: `print(1, 2, 3, sep=...)` (13.3).")],
            }),
            ("h", "Sayoz nusxa tuzog'i"),
            ("p", "`a[:]` va `copy()` faqat **birinchi qavatni** nusxalaydi. Ichki ro'yxatlar umumiy qoladi. To'liq nusxa uchun `copy.deepcopy`:"),
            ("code", {
                "code": '''import copy

asl = [[1, 2], [3, 4]]
sayoz = asl[:]
chuqur = copy.deepcopy(asl)
asl[0].append(99)
print("sayoz:", sayoz)
print("chuqur:", chuqur)''',
                "out": '''sayoz: [[1, 2, 99], [3, 4]]
chuqur: [[1, 2], [3, 4]]''',
                "lines": [(1, "`copy` moduli Python bilan birga keladi (import — 18-mavzu)."),
                          (4, "Tashqi ro'yxat yangi, lekin ichkaridagi `[1, 2]` **o'sha-o'sha**."),
                          (5, "Hamma qavatlar nusxalanadi."),
                          (6, "Ichki ro'yxatni o'zgartirdik: sayoz nusxada ham ko'rindi, chuqurda yo'q.")],
            }),
            ("h", "Tuzoq: `[[0] * 3] * 2`"),
            ("code", {
                "code": '''xato = [[0] * 3] * 2
xato[0][0] = 1
print(xato)
togri = []
for _ in range(2):
    togri.append([0] * 3)
togri[0][0] = 1
print(togri)''',
                "out": '''[[1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0]]''',
                "lines": [(1, "Ichki ro'yxat **bitta**, `* 2` uni ikki marta ko'rsatdi xolos."),
                          (3, "Bitta katak o'zgardi, lekin ikkala qatorda ko'rindi."),
                          (6, "Har aylanishda yangi `[0] * 3`. Qisqaroq yozilishi 12-mavzuda.")],
            }),
            ("table", [
                ["Amal", "Tezligi (ro'yxat uzun bo'lsa)"],
                ["`a[i]`, `append`, oxirgisini `pop()`", "Juda tez"],
                ["`insert(0, x)`, `pop(0)`", "Sekin — hammasi suriladi"],
                ["`x in a`, `index`, `count`", "Sekin — birma-bir ko'radi (tezi: `set`, 10-mavzu)"],
            ]),
            ("summary", [
                "`b = a` — nusxa emas, ikkinchi nom.",
                "`a[:]`, `copy()`, `list(a)` — sayoz nusxa; `deepcopy` — to'liq.",
                "`a += [...]` joyida o'zgartiradi, `a = a + [...]` yangi yasaydi.",
                "Jadvalni `[[0] * 3] * 2` bilan yaratmang.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`a = [1, 2]`\n`b = a`\n`b[0] = 9`\n`print(a)`", ["[9, 2]"], "a = [1, 2]\nb = a\nb[0] = 9\nprint(a)"),
            ("Natija nima?\n`a = [1, 2]`\n`b = a[:]`\n`b[0] = 9`\n`print(a)`", ["[1, 2]"], "a = [1, 2]\nb = a[:]\nb[0] = 9\nprint(a)"),
            ("Natija nima?\n`j = [[1, 2], [3, 4]]`\n`print(j[1][0])`", ["3"], "j = [[1, 2], [3, 4]]\nprint(j[1][0])"),
            ("Ichki ro'yxatlarni ham nusxalaydigan funksiya? (`copy....`)", ["deepcopy", "copy.deepcopy"]),
        ],
        "quiz": [
            ("`b = a` (ro'yxat) nima qiladi?", ["Ikkinchi nom beradi", "Nusxa oladi", "Xato", "Bo'sh ro'yxat"], "Bitta obyekt."),
            ("`a is b` nimani tekshiradi?", ["Ayni bir obyektmi", "Qiymati tengmi", "Turi bir xilmi", "Uzunligi"], "`==` — qiymat."),
            ("`a += [2]` dan keyin `b` (`b = a` edi)?", ["U ham o'zgaradi", "O'zgarmaydi", "None", "Xato"], "Joyida."),
            ("`a = a + [2]` dan keyin `b`?", ["O'zgarmaydi", "U ham o'zgaradi", "None", "Xato"], "Yangi ro'yxat."),
            ("`asl[:]` ichki ro'yxatlarni?", ["Umumiy qoldiradi", "Nusxalaydi", "O'chiradi", "Saralaydi"], "Sayoz."),
            ("`[[0] * 2] * 3` xavfi?", ["Qatorlar bitta ro'yxat", "Sekin", "Xato beradi", "Xavf yo'q"], "Bir katak — hammasida."),
            ("Uzun ro'yxatda eng sekin amal?", ["insert(0, x)", "append(x)", "a[5]", "pop()"], "Hammasi suriladi."),
        ],
    },
]

HOMEWORK = [
    "1) `xarid.py`: menyu — 1) qo'shish 2) o'chirish 3) ko'rsatish 4) chiqish. `while True`, `append`, `remove` va `enumerate` ishlating; yo'q narsani o'chirganda dastur yiqilmasin.",
    "2) 10 ta bal kiritilsin: o'rtacha, eng katta, eng kichik va o'rtachadan yuqori ballar ro'yxati chiqsin.",
    "3) Ro'yxatning takrorlarini, tartibini saqlagan holda olib tashlang (`[3, 1, 3, 2, 1]` → `[3, 1, 2]`).",
    "4) 3×3 jadval yarating va bosh diagonalidagi sonlar yig'indisini toping.",
]

EXTRA = [
    ("`[1, 2, 3][-1]`?", ["3", "1", "Xato", "2"], "Oxirgisi."),
    ("`a.extend(\"ab\")` (`a = []`)?", ["['a', 'b']", "['ab']", "Xato", "[]"], "Matn ham ketma-ketlik."),
    ("`sorted(a)` va `a.sort()` farqi?", ["Birinchisi yangi ro'yxat qaytaradi", "Farqi yo'q", "Ikkinchisi yangi qaytaradi", "Birinchisi tez"], "sort — None."),
    ("Mustaqil nusxa (bir qavatli)?", ["b = a.copy()", "b = a", "b is a", "b == a"], "Yoki a[:]."),
    ("`a[1:3] = []`?", ["1 va 2-elementlarni o'chiradi", "Xato", "Bo'sh ro'yxat qo'shadi", "None"], "Bo'sh bilan almashtirish."),
    ("`len([[1, 2], [3]])`?", ["2", "3", "1", "Xato"], "Ikki ichki ro'yxat."),
]
