"""136-mavzu: Regex: almashtirish va metodlar.

STYLE = 2. Manbalar: MDN; ECMAScript. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 136,
    "group": "Regex va xavfsizlik",
    "title": "Regex: almashtirish va metodlar",
    "emoji": "🔧",
    "description": "replace va funksiya, replaceAll, split, exec va lastIndex, sticky; mini shablon dvigateli va tokenizer."
}

LESSONS = [
    {
        "id": "136.1",
        "title": 'replace va boshqalar',
        "body": [
            ("code", {
                "code": 'console.log("2026-11-26".replace(/(\\d+)-(\\d+)-(\\d+)/, "$3.$2.$1"));\nconsole.log("Ali Valiyev".replace(/(?<ism>\\w+) (?<fam>\\w+)/, "$<fam>, $<ism>"));\nconsole.log("a-b-c".replace("-", "+"), "a-b-c".replaceAll("-", "+"), "a-b-c".replace(/-/g, "+"));\nconsole.log("narx 10, 20".replace(/\\d+/g, (son) => son * 1.1));\nconsole.log("salom-dunyo-uz".replace(/-(\\w)/g, (_, h) => h.toUpperCase()));',
                "out": '''26.11.2026
Valiyev, Ali
a+b-c a+b+c a+b+c
narx 11, 22
salomDunyoUz''',
                "lines": [(1, '`$1`, `$2` — guruhlar. Tartibni almashtirdik: kun.oy.yil.'), (2, "`$<nom>` — nomli guruhni nomi bilan qo'yish."), (3, 'Satr berilsa, faqat **birinchisi** almashadi!'), (4, "Funksiya: har topilma uchun chaqiriladi, qaytargani qo'yiladi."), (5, "Parametrlar: topilma, guruhlar, o'rin, butun satr. kebab → camelCase.")],
            }),
            ('h', 'Shablon dvigateli — 10 qatorda'),
            ("code", {
                "code": 'const HTML = { "&": "&amp;", "<": "&lt;", ">": "&gt;", \'"\': "&quot;", "\'": "&#39;" };\nconst himoya = (s) => String(s).replace(/[&<>"\']/g, (b) => HTML[b]);\n\nfunction shablon(matn, malumot) {\n  return matn.replace(/\\{\\{\\s*([\\w.]+)\\s*\\}\\}/g, (_, yol) => {\n    const qiymat = yol.split(".").reduce((o, k) => (o != null && Object.hasOwn(o, k) ? o[k] : undefined), malumot);\n    return himoya(qiymat ?? "");\n  });\n}\n\nconsole.log(shablon("<b>{{ kitob.nom }}</b> — {{narx}} {{yoq.bu}}", { kitob: { nom: "Olma & <anor>" }, narx: 5 }));\nconsole.log(JSON.stringify(shablon("{{constructor.name}}", {})));',
                "out": '''<b>Olma &amp; &lt;anor&gt;</b> — 5 
""''',
                "lines": [(2, "Ma'lumotni HTML'ga qo'yishdan **oldin** himoyalaymiz (137)."), (6, "`Object.hasOwn` — faqat o'z xossasi. Busiz `constructor`, `__proto__` kabi ichki narsalarga yo'l ochilardi."), (11, "Yo'q yo'l — bo'sh satr, xato emas.")],
            }),
            ('h', 'split va exec'),
            ("code", {
                "code": 'console.log("olma, anor;  uzum".split(/[,;]\\s*/));\nconsole.log("2026-11-26".split(/(-)/));\n\nconst r = /\\d+/g;\nconst s = "a1 b22";\nconsole.log(r.exec(s)[0], r.lastIndex, r.exec(s)[0], r.lastIndex, r.exec(s), r.lastIndex);\n\nconst t = /olma/g;\nconsole.log(t.test("olma"), t.test("olma"), t.test("olma"));',
                "out": '''[ 'olma', 'anor', 'uzum' ]
[ '2026', '-', '11', '-', '26' ]
1 2 22 6 null 0
true false true''',
                "lines": [(2, 'Qavsga olinsa, ajratuvchi ham natijaga kiradi.'), (6, "`g` li qolip qayerda to'xtaganini **eslab qoladi** (`lastIndex`). Topolmasa — `null` va 0 ga qaytadi."), (9, 'Mashhur tuzoq: `g` li `test` ikkinchi marta **false** berdi! `test` uchun `g` yozmang.')],
            }),
            ('h', "Tokenizer: sticky bayrog'i"),
            ("code", {
                "code": 'const TOKEN = /\\s*(?:(?<son>\\d+(?:\\.\\d+)?)|(?<amal>[-+*\\/()]))/y;\n\nfunction bolaklar(ifoda) {\n  const natija = [];\n  TOKEN.lastIndex = 0;\n  while (TOKEN.lastIndex < ifoda.trimEnd().length) {\n    const joy = TOKEN.lastIndex;\n    const m = TOKEN.exec(ifoda);\n    if (!m) throw new SyntaxError(`${joy}-o\'rinda tushunarsiz: "${ifoda.slice(joy, joy + 5)}"`);\n    natija.push(m.groups.son ? Number(m.groups.son) : m.groups.amal);\n  }\n  return natija;\n}\nconsole.log(bolaklar("2.5 * (10 - 4)"));\ntry {\n  bolaklar("2 + x");\n} catch (x) {\n  console.log(x.message);\n}',
                "out": '''[
  2.5, '*', '(', 10,
  '-', 4,   ')'
]
3-o'rinda tushunarsiz: " x"''',
                "lines": [(1, "`y` — **aynan** `lastIndex` o'rnidan mos kelsin. Dasturlash tili yoki hisoblagich matnni shunday bo'laklaydi."), (9, "Hech biri mos kelmadi — aniq o'rin bilan xabar."), (10, "Qaysi guruh topilgan bo'lsa, shunga qarab tur.")],
            }),
            ('summary', ['`replace`: `$1`, `$<nom>`, `$&` yoki funksiya; satr — faqat birinchisi.', "HTML'ga qo'yishdan oldin himoyalang; `Object.hasOwn`.", '`g` li `test`/`exec` `lastIndex` ni eslaydi — tuzoq.', '`y` — tokenizer.']),
        ],
        "exercises": [("Hamma moslikni satr bo'yicha almashtiruvchi metod?", ['replaceAll', 'replaceAll()']), ("`g` li qolip qayerda to'xtaganini saqlaydigan xossa?", ['lastIndex']), ("Aynan shu o'rindan moslash bayrog'i?", ['y'])],
        "quiz": [('`"a-b-c".replace("-", "+")`?', ['a+b-c', 'a+b+c', 'a-b-c', 'abc'], 'Birinchisi.'), ('`$&`?', ["Topilganning o'zi", '1-guruh', 'Oxiri', 'Dollar'], 'Butun topilma.'), ('`g` li `test` ikki marta?', ["true, keyin false bo'lishi mumkin", 'Doim true', 'Xato', 'Doim false'], 'lastIndex.'), ('replace funksiyasi 1-parametri?', ['Topilma', 'Indeks', '1-guruh', 'Satr'], 'match.'), ('`split(/(-)/)`?', ['Ajratuvchi ham qoladi', 'Xato', "Bo'sh", "O'chadi"], 'Qavs.'), ('`Object.hasOwn` nega?', ['constructor kabi ichki narsadan himoya', 'Tezlik', 'Odat', 'Majburiy'], 'Prototip.')],
    },
]

HOMEWORK = ['1) Markdown → HTML: `**qalin**`, `*yotiq*`, `` `kod` ``, havola. Avval himoyalang!', "2) Hisoblagich: tokenizer + qavs va amallar tartibi (eval'siz).", '3) `camelCase` ↔ `kebab-case` ↔ `snake_case` — testlari bilan.']

EXTRA = [("Guruhni qo'yish?", ['$1', '\\1', '#1', '{1}'], "replace'da."), ('Hammasini almashtirish?', ['/.../g', '/.../', 'replace(satr)', '/.../i'], 'g.'), ('exec topolmasa?', ['null va lastIndex=0', '-1', '[]', 'Xato'], 'Qaytadi.'), ('HTML himoyasi kamida?', ['& < > " \'', 'Faqat <', "Faqat bo'sh joy", '/'], 'Beshta.'), ('sticky?', ['y', 's', 'g', 'x'], "lastIndex o'rni.")]
