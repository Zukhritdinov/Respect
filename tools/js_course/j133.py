"""133-mavzu: Regex: asoslar va bayroqlar.

STYLE = 2. Manbalar: MDN; ECMAScript. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 133,
    "group": "Regex va xavfsizlik",
    "title": "Regex: asoslar va bayroqlar",
    "emoji": "🔎",
    "description": "Muntazam ifoda nima, yaratish, test va match, bayroqlar, belgi sinflari, boshlanish va oxir."
}

LESSONS = [
    {
        "id": "133.1",
        "title": 'Birinchi ifodalar',
        "body": [
            ('p', '**Muntazam ifoda** (regex) — matndan **qolip** bo\'yicha qidirish tili. "Uchta raqam, keyin chiziqcha" degan qoidani bir qatorda yozish mumkin.'),
            ('life', 'Kutubxonachidan "muqovasi qizil, nomi A bilan boshlanadigan kitob" so\'raysiz. Aniq nomni emas, **belgisini** aytasiz.'),
            ("code", {
                "code": 'const matn = "Buyurtma 125, summa 45000 so\'m. Buyurtma 98.";\n\nconsole.log(/buyurtma/.test(matn), /buyurtma/i.test(matn));\nconsole.log(matn.match(/Buyurtma/g));\nconsole.log(matn.match(/\\d+/)[0], matn.match(/\\d+/).index);\nconsole.log(matn.match(/\\d+/g));\nconsole.log(matn.match(/yo\'q/), matn.search(/summa/));',
                "out": '''false true
[ 'Buyurtma', 'Buyurtma' ]
125 9
[ '125', '45000', '98' ]
null 14''',
                "lines": [(3, "`test` — bormi (true/false). `i` bayrog'i — katta-kichik harf farqsiz."), (4, "`g` — hammasini top. Busiz faqat birinchisi va u haqida batafsil ma'lumot keladi."), (5, "`\\d` — raqam, `+` — bir yoki ko'p. `index` — qayerda boshlangani."), (7, "Topilmasa `match` — `null` (bo'sh massiv emas!), `search` — `-1`.")],
            }),
            ('table', [['Bayroq', 'Vazifasi'], ['`i`', 'Harf kattaligi farqsiz'], ['`g`', 'Hammasini'], ['`m`', '`^` va `$` har qator uchun'], ['`s`', 'Nuqta yangi qatorni ham oladi'], ['`u` / `v`', "To'liq Unicode"], ['`y`', "Aynan shu o'rindan"]]),
            ('h', 'Belgi sinflari'),
            ("code", {
                "code": 'const s = "Ali_1 bor-yo\'g\'i 25 yosh,\\n+998 90";\nconsole.log(s.match(/\\d/g).join(""));\nconsole.log(s.match(/\\w+/g));\nconsole.log(s.match(/\\s/g).length, s.replace(/\\D/g, ""));\nconsole.log("2.5 va 2x5".match(/2.5/g), "2.5 va 2x5".match(/2\\.5/g));\nconsole.log("O\'zbek ёлка".match(/\\p{L}+/gu), "😀".match(/./g).length, "😀".match(/./gu).length);',
                "out": '''12599890
[
  'Ali_1', 'bor',
  'yo',    'g',
  'i',     '25',
  'yosh',  '998',
  '90'
]
5 12599890
[ '2.5', '2x5' ] [ '2.5' ]
[ 'O', 'zbek', 'ёлка' ] 2 1''',
                "lines": [(2, "`\\d` — raqam. Katta harfli `\\D` — raqam **bo'lmagan**."), (3, "`\\w` — lotin harfi, raqam yoki `_`. O'zbekcha `o'` dagi tutuq belgisi va kirill **kirmaydi**."), (5, "Nuqta — **istalgan** belgi. Aynan nuqta kerak bo'lsa, `\\.` yoziladi."), (6, "`\\p{L}` — har qanday tildagi harf (`u` bayrog'i shart). Emoji `u` siz ikki bo'lak bo'lib ko'rinadi.")],
            }),
            ('h', "Boshlanish, oxir, so'z chegarasi"),
            ("code", {
                "code": 'console.log(/^\\d{4}$/.test("2026"), /^\\d{4}$/.test("a2026"), /\\d{4}/.test("a2026"));\nconsole.log("bir\\nikki".match(/^\\w+/g), "bir\\nikki".match(/^\\w+/gm));\nconsole.log("non, nonvoy, anon".match(/\\bnon\\b/g), "non, nonvoy, anon".match(/non/g).length);',
                "out": '''true false true
[ 'bir' ] [ 'bir', 'ikki' ]
[ 'non' ] 3''',
                "lines": [(1, '`^` — boshi, `$` — oxiri. Tekshiruvda **ikkalasini** yozing: busiz "a2026" ham o\'tib ketadi.'), (2, '`m` bilan har qatorning boshi.'), (3, "`\\b` — so'z chegarasi: `nonvoy` ichidagi `non` hisobga olinmadi.")],
            }),
            ('h', 'Satrdan yaratish'),
            ("code", {
                "code": 'function hammasi(matn, qidiruv) {\n  const xavfsiz = qidiruv.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&");\n  return matn.match(new RegExp(xavfsiz, "gi"))?.length ?? 0;\n}\nconsole.log(hammasi("C++ va c++ va C", "c++"));\nconsole.log(new RegExp("\\\\d+").source, "a.b".split(/\\./));\ntry {\n  new RegExp("c++(");\n} catch (x) {\n  console.log(x.name);\n}',
                "out": "2\n\\d+ [ 'a', 'b' ]\nSyntaxError",
                "lines": [(2, "Foydalanuvchi yozgan maxsus belgilarni (`+`, `.`, `(`) **himoyalaymiz**: har biriga `\\` qo'shiladi. `$&` — topilganning o'zi."), (6, 'Satr ichida `\\` ikkita yoziladi: `"\\\\d"`.'), (8, "Himoyasiz bo'lsa — xato (yoki noto'g'ri qidiruv).")],
            }),
            ('summary', ['`/qolip/bayroq`; `test`, `match`, `search`.', '`\\d \\w \\s` va teskarisi `\\D \\W \\S`; nuqta — istalgan belgi.', '`^ $ \\b` — chegaralar; tekshiruvda `^...$`.', '`new RegExp(satr)` — foydalanuvchi matnini himoyalang.']),
        ],
        "exercises": [("Hammasini topish bayrog'i?", ['g']), ('Raqamni bildiruvchi belgi sinfi?', ['\\d']), ("Bor-yo'qligini tekshiruvchi metod?", ['test', 'test()'])],
        "quiz": [('Topilmasa `match`?', ['null', '[]', 'undefined', '-1'], "Ehtiyot bo'ling."), ('`/\\d{4}/.test("a2026")`?', ['true', 'false', 'null', 'Xato'], "Chegara yo'q."), ('Nuqta nima?', ['Istalgan belgi', 'Nuqta', 'Raqam', "Bo'sh joy"], '\\. kerak.'), ('`\\w` kirillni oladimi?', ["Yo'q", 'Ha', 'i bilan', 'g bilan'], '\\p{L}.'), ('`\\b`?', ["So'z chegarasi", "Bo'sh joy", 'Qalin', 'Orqaga'], 'Chegara.'), ('Foydalanuvchi matnidan RegExp?', ['Himoyalash shart', 'Shundoq', 'eval', 'Mumkin emas'], 'Maxsus belgilar.')],
    },
]

HOMEWORK = ['1) Matndagi hamma yil (4 raqam) va narxlarni ("... so\'m") ajratib oling.', "2) Qidiruv: topilgan so'zlarni `<mark>` bilan bo'yang — HTML'ni xavfsiz qo'ying.", "3) So'z sanagich: o'zbekcha harflar va tutuq belgisi bilan."]

EXTRA = [("`i` bayrog'i?", ['Harf kattaligi farqsiz', 'Hammasi', "Ko'p qator", 'Unicode'], 'ignore case.'), ('`^` ?', ['Boshi', 'Oxiri', 'Istalgan', 'Inkor doim'], 'Satr boshi.'), ('`\\D`?', ['Raqam emas', 'Raqam', 'Harf', 'Nuqta'], 'Teskari.'), ('Har tildagi harf?', ['\\p{L} + u', '\\w', '[a-z]', '.'], 'Unicode.'), ('`search` topolmasa?', ['-1', 'null', '0', 'false'], "O'rin.")]
