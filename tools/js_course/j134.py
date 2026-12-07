"""134-mavzu: Regex: to'plamlar va miqdorlar.

STYLE = 2. Manbalar: MDN; OWASP ReDoS. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 134,
    "group": "Regex va xavfsizlik",
    "title": "Regex: to'plamlar va miqdorlar",
    "emoji": "🔢",
    "description": "To'plam va oraliq, inkor, miqdorlar, ochko'z va dangasa qidiruv, halokatli ortga qaytish."
}

LESSONS = [
    {
        "id": "134.1",
        "title": "To'plam va miqdor",
        "body": [
            ("code", {
                "code": 'console.log("Ali, Oli, Eli, Uli".match(/[AO]li/g));\nconsole.log("A3 b7 #f0 zz".match(/[a-f0-9]+/gi));\nconsole.log("1-a, 2_b".match(/[^\\d\\s,]/g));\nconsole.log("a.b-c".match(/[.-]/g), /[\\p{Lu}]/u.test("Ш"));',
                "out": '''[ 'Ali', 'Oli' ]
[ 'A3', 'b7', 'f0' ]
[ '-', 'a', '_', 'b' ]
[ '.', '-' ] true''',
                "lines": [(1, '`[AO]` — **bittasi**: A yoki O.'), (2, 'Oraliq: a dan f gacha yoki raqam.'), (3, '`[^...]` — ichidagilardan **boshqa** belgi. Boshida turgandagina inkor.'), (4, "To'plam ichida nuqta — oddiy nuqta. Chiziqcha chetda tursa — oddiy chiziqcha. `\\p{Lu}` — katta harf.")],
            }),
            ('table', [['Miqdor', 'Necha marta'], ['`{3}`', 'Aynan 3'], ['`{2,4}`', '2 dan 4 gacha'], ['`{2,}`', "2 va undan ko'p"], ['`+`', "1 va ko'p"], ['`*`', "0 va ko'p"], ['`?`', '0 yoki 1']]),
            ("code", {
                "code": 'console.log("+998901234567 va 998 90".match(/\\+?\\d{12}/g));\nconsole.log("rang rangg ran".match(/rang?g?/g));\nconsole.log("0 5 -3 2.50 .5".match(/-?\\d+(?:\\.\\d+)?/g));\nconsole.log(/^[a-z][\\w-]{2,15}$/i.test("ali-99"), /^[a-z][\\w-]{2,15}$/i.test("9ali"));',
                "out": '''[ '+998901234567' ]
[ 'rang', 'rangg', 'ran' ]
[ '0', '5', '-3', '2.50', '5' ]
true false''',
                "lines": [(1, "Plyus bo'lishi ham, bo'lmasligi ham mumkin, keyin 12 raqam."), (3, 'Son: ixtiyoriy minus, raqamlar, ixtiyoriy kasr qism. ".5" dan faqat 5 olindi — qolip shunday.'), (4, 'Login: harf bilan boshlanadi, jami 3–16 belgi.')],
            }),
            ('h', "Ochko'z va dangasa"),
            ("code", {
                "code": "const s = '<b>bir</b> va <b>ikki</b>';\nconsole.log(s.match(/<b>.*<\\/b>/g));\nconsole.log(s.match(/<b>.*?<\\/b>/g));\nconsole.log(s.match(/<b>[^<]*<\\/b>/g));",
                "out": '''[ '<b>bir</b> va <b>ikki</b>' ]
[ '<b>bir</b>', '<b>ikki</b>' ]
[ '<b>bir</b>', '<b>ikki</b>' ]''',
                "lines": [(2, "Miqdorlar **ochko'z**: imkon boricha ko'p oladi, keyin kerak bo'lsa qaytaradi. Birinchi `<b>` dan oxirgi `</b>` gacha oldi."), (3, '`*?` — **dangasa**: imkon boricha kam.'), (4, 'Yoki aniqroq: "`<` bo\'lmagan belgilar". Ko\'pincha tezroq ham.')],
            }),
            ('warn', "HTML'ni regex bilan **to'liq** tahlil qilib bo'lmaydi (ichma-ich teglar, izohlar). Brauzerda `DOMParser` ishlating."),
            ('h', 'Halokatli ortga qaytish'),
            ("code", {
                "code": 'const yomon = /^(\\d+)+$/;\nconst yaxshi = /^\\d+$/;\n\nfunction vaqt(r, s) {\n  const b = performance.now();\n  r.test(s);\n  return performance.now() - b;\n}\nconst n = [16, 18, 20].map((k) => "1".repeat(k) + "!");\nconst v = n.map((s) => vaqt(yomon, s));\nconsole.log("2 ta belgi qo\'shilsa, kamida 2 baravar sekinmi:", v[2] > v[1] * 2);\nconsole.log("yaxshi qolip tezmi:", vaqt(yaxshi, "1".repeat(50_000) + "!") < 50);',
                "out": '''2 ta belgi qo'shilsa, kamida 2 baravar sekinmi: true
yaxshi qolip tezmi: true''',
                "lines": [(1, "Miqdor ichida miqdor: raqamlarni guruhlarga bo'lishning **milliardlab** yo'li bor va mos kelmasa, hammasini sinab chiqadi."), (2, "Xuddi shu ma'no, muammosiz."), (11, "Har belgi ishni ikki baravar oshiradi: 30 ta belgida sahifa **qotib qoladi**. Yomon niyatli odam shuni formaga yozib serverni ham to'xtatishi mumkin (ReDoS).")],
            }),
            ('summary', ['`[abc]`, `[a-z]`, `[^...]` — bitta belgi.', '`{n,m} + * ?` — miqdor.', "Ochko'z `.*`, dangasa `.*?`, aniq `[^<]*`.", 'Ichma-ich miqdor `(a+)+` — halokat.']),
        ],
        "exercises": [('0 yoki 1 marta miqdori?', ['?']), ('Aynan 3 marta: `\\d____`', ['{3}']), ("Dangasa qilish uchun miqdordan keyin qo'yiladi?", ['?'])],
        "quiz": [('`[^a]`?', ['a dan boshqa belgi', 'a bilan boshlangan', 'a va ^', 'Hech narsa'], 'Inkor.'), ('Miqdorlar standart holatda?', ["Ochko'z", 'Dangasa', 'Tasodifiy', 'Aniq'], "Ko'p oladi."), ('`(\\d+)+$` muammosi?', ["Juda sekin bo'lishi mumkin", 'Xato', 'Hech narsa topmaydi', "Yo'q"], 'ReDoS.'), ('HTML tahlili?', ['DOMParser', 'Regex', 'split', 'eval'], 'Ichma-ich.'), ('`[.]` nima?', ['Oddiy nuqta', 'Istalgan belgi', 'Xato', "Bo'sh"], "To'plam ichida."), ('`{2,}`?', ["2 va ko'p", '2 gacha', 'Aynan 2', '0–2'], 'Kamida.')],
    },
]

HOMEWORK = ['1) Telefon, pasport (AA1234567), sana (KK.OO.YYYY) qoliplari — testlari bilan.', '2) Parol kuchi: katta-kichik harf, raqam, belgi, uzunlik — har biriga alohida qolip.', '3) `(\\w+\\s?)*$` qolipini uzun matnda sinab, muammosiz variantini yozing.']

EXTRA = [('`a{2,3}` "aaaa" da (g)?', ['["aaa"]', '["aa","aa"]', '["aaaa"]', 'null'], "Ochko'z; qolgan bitta a yetmaydi."), ('`*`?', ["0 va ko'p", "1 va ko'p", '0 yoki 1', 'Aynan 1'], 'Yulduz.'), ('`[a-z]` katta harfni?', ['Olmaydi (i siz)', 'Oladi', 'Xato', 'Faqat A'], 'i.'), ('Dangasa?', ['.*?', '.*', '.+', '.{1}'], 'Kam.'), ('ReDoS?', ['Sekin regex hujumi', 'Virus', 'SQL', 'XSS'], "Xizmatni to'xtatish.")]
