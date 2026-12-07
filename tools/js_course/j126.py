"""126-mavzu: localStorage va sessionStorage.

STYLE = 2. Manbalar: HTML Standard (Web Storage); MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 126,
    "group": "Saqlash",
    "title": "localStorage va sessionStorage",
    "emoji": "💾",
    "description": "Brauzerda saqlash: setItem, JSON, storage hodisasi, chegaralar, xavfsiz o'rovchi."
}

LESSONS = [
    {
        "id": "126.1",
        "title": 'Web Storage',
        "body": [
            ('p', "`localStorage` — brauzerda qoladigan kalit–qiymat ombori: sahifa yopilsa ham saqlanadi. `sessionStorage` — faqat shu oyna (tab) uchun. Cookie'dan farqi: serverga **yuborilmaydi** va hajmi kattaroq (~5 MB)."),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''localStorage.setItem("mavzu", "tungi");
localStorage.setItem("son", 5);
console.log(localStorage.getItem("mavzu"), typeof localStorage.getItem("son"), localStorage.getItem("yoq"));

localStorage.setItem("obyekt", { a: 1 });
console.log(localStorage.getItem("obyekt"));

localStorage.setItem("togri", JSON.stringify({ a: 1 }));
console.log(JSON.parse(localStorage.getItem("togri")).a);

localStorage.removeItem("obyekt");
console.log(Object.keys(localStorage).sort(), localStorage.length);''',
                "out": '''tungi string null
[object Object]
1
["mavzu", "son", "togri"] 3''',
                "lines": [(2, 'Hamma narsa **satr** bo\'ladi: 5 — `"5"`.'), (3, "Yo'q kalit — `null`, xato emas. Son esa satr bo'lib qaytdi."), (5, "Obyekt `[object Object]` ga aylanib, ma'lumot yo'qoldi. Shuning uchun JSON.")],
            }),
            ('h', "Xavfsiz o'rovchi"),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''const ombor = {
  ol(kalit, standart = null) {
    try {
      return JSON.parse(localStorage.getItem(kalit)) ?? standart;
    } catch {
      return standart;
    }
  },
  qoy(kalit, qiymat) {
    try {
      localStorage.setItem(kalit, JSON.stringify(qiymat));
      return true;
    } catch (x) {
      console.log("saqlanmadi:", x.name);
      return false;
    }
  },
};

localStorage.setItem("buzuq", "{a:");
console.log(ombor.ol("buzuq", []), ombor.ol("yoq", "standart"));
console.log(ombor.qoy("savat", [{ id: 1, soni: 2 }]), ombor.ol("savat")[0].soni);
console.log(ombor.qoy("katta", "x".repeat(6_000_000)));''',
                "out": '''[] standart
true 2
saqlanmadi: QuotaExceededError
false''',
                "lines": [(4, 'Buzuq JSON, eski formatdagi yozuv sahifani qulatmasin.'), (13, "Joy tugasa yoki saqlash taqiqlangan bo'lsa (maxfiy rejim) — xato. Saqlash — **qulaylik**, ilovaning asosi emas."), (23, "6 million belgi sig'madi.")],
            }),
            ('h', 'Oynalar orasida xabar: storage hodisasi'),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": 'addEventListener("storage", (e) => {\n  console.log("boshqa oyna:", e.key, e.oldValue, "->", e.newValue);\n});\n\nlocalStorage.setItem("savat", "1");\nconst oyna = document.createElement("iframe");\noyna.srcdoc = "<script>localStorage.setItem(\'savat\', \'2\')<\\/script>";\ndocument.body.append(oyna);',
                "out": '''boshqa oyna: savat 1 -> 2''',
                "lines": [(1, "Hodisa **boshqa** oyna o'zgartirganda chiqadi — o'zgartirgan oynaning o'zida emas."), (5, "O'zimiz yozdik: hodisa yo'q."), (6, 'Bir manbadagi ichki oyna — xuddi ikkinchi tab. Bir tabda chiqib ketilsa, boshqalarida ham chiqarish uchun qulay.')],
            }),
            ('table', [['', 'cookie', 'localStorage', 'sessionStorage', 'IndexedDB (127)'], ['Hajm', '4 KB', '~5 MB', '~5 MB', 'yuzlab MB'], ['Serverga', 'ketadi', "yo'q", "yo'q", "yo'q"], ['Muddat', 'sozlanadi', "o'chirilguncha", 'tab yopilguncha', "o'chirilguncha"], ['Tur', 'satr', 'satr', 'satr', 'obyekt, fayl'], ['Ishlashi', 'sinxron', 'sinxron', 'sinxron', 'asinxron']]),
            ('warn', "`localStorage` ni shu saytdagi **har qanday** skript o'qiydi. Parol, token, karta raqami saqlanmaydi. Va u sinxron: katta ma'lumot sahifani qotiradi."),
            ('summary', ['`setItem/getItem/removeItem`; faqat satr → JSON.', "try/catch bilan o'rang, standart qiymat bering.", "`storage` — boshqa oynadagi o'zgarish.", 'Maxfiy narsa saqlanmaydi.']),
        ],
        "exercises": [("Tab yopilganda o'chadigan ombor?", ['sessionStorage']), ('Saqlash metodi?', ['setItem', 'localStorage.setItem']), ("Boshqa oynadagi o'zgarish hodisasi?", ['storage'])],
        "quiz": [('`setItem("a", {x:1})`?', ['[object Object]', 'JSON', 'Xato', 'null'], 'Satrga.'), ("Yo'q kalit?", ['null', 'undefined', '""', 'Xato'], 'null.'), ('localStorage serverga ketadimi?', ["Yo'q", 'Ha', "HTTPS'da", "POST'da"], 'Cookie ketadi.'), ('Taxminiy hajm?', ['5 MB', '4 KB', '1 GB', '100 MB'], 'Manbaga.'), ("O'z oynasida `storage` hodisasi?", ['Chiqmaydi', 'Chiqadi', 'Ikki marta', 'Xato'], 'Boshqalarda.'), ('Token saqlash?', ["Yo'q, XSS", 'Ha', "sessionStorage'da xavfsiz", 'Base64 bilan'], "O'g'irlanadi.")],
    },
]

HOMEWORK = ["1) Qorong'u/yorug' mavzu: tanlov saqlansin, `storage` bilan hamma tablar birga o'zgarsin.", "2) Qoralama: forma yozilayotganda saqlanib borsin (debounce), yuborilganda o'chsin.", "3) Muddatli kesh: `{qiymat, muddat}`; muddati o'tgan bo'lsa, `null`."]

EXTRA = [('Qolib ketadigan?', ['localStorage', 'sessionStorage', "o'zgaruvchi", 'Map'], "O'chirilguncha."), ('Obyekt saqlash?', ['JSON.stringify', 'toString', 'Shundoq', 'eval'], 'Satr.'), ('Joy tugasa?', ['QuotaExceededError', 'Jimgina', 'null', "O'chadi"], 'catch.'), ('`Object.keys(localStorage)`?', ['Kalitlar', 'Qiymatlar', 'Xato', "Bo'sh"], "Ro'yxat."), ("Nega katta ma'lumot yaramaydi?", ['Sinxron — qotadi', 'Shifrlanadi', 'Sekin internet', 'Cookie'], 'IndexedDB.')]
