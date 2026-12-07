"""119-mavzu: URL bilan ishlash.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 119,
    "group": "Tarmoq",
    "title": "URL bilan ishlash",
    "emoji": "🔗",
    "description": "URL va URLSearchParams, kodlash, history API: sahifani yangilamay manzilni o'zgartirish."
}

LESSONS = [
    {
        "id": "119.1",
        "title": 'URL obyektlari',
        "body": [
            ('p', "Manzilni satr sifatida qirqib-ulash xatoga olib boradi: bo'sh joy, `&`, kirill harflar buziladi. `URL` klassi hammasini to'g'ri qiladi."),
            ("code", {
                "code": '''const u = new URL("https://dars.uz:8080/kitoblar/5?til=uz&bet=2#sharh");
console.log(u.protocol, u.host, u.hostname, u.port);
console.log(u.pathname, u.search, u.hash, u.origin);

console.log(new URL("../mualliflar", u).href);
console.log(URL.canParse("salom dunyo"), URL.canParse("/a", "https://x.uz"));''',
                "out": '''https: dars.uz:8080 dars.uz 8080
/kitoblar/5 ?til=uz&bet=2 #sharh https://dars.uz:8080
https://dars.uz:8080/mualliflar
false true''',
                "lines": [(2, "Manzilning har bo'lagi alohida. `host` — port bilan, `hostname` — portsiz."), (3, '`origin` — protokol + host: CORS (123) aynan shuni solishtiradi.'), (5, 'Nisbiy manzil asosga qarab hisoblandi.'), (6, 'Buzuq manzilda `new URL` xato beradi; `canParse` — oldindan tekshiradi.')],
            }),
            ('h', 'Qidiruv parametrlari'),
            ("code", {
                "code": '''const u = new URL("https://dars.uz/qidir");
u.searchParams.set("q", "olma & anor");
u.searchParams.append("teg", "meva");
u.searchParams.append("teg", "shirin");
console.log(u.href);

const p = new URLSearchParams("?q=olma+%26+anor&teg=meva&teg=shirin");
console.log(p.get("q"), p.getAll("teg"), p.get("yoq"), p.has("teg", "nordon"));

p.delete("teg");
p.set("bet", 3);
console.log(p.toString(), Object.fromEntries(p));''',
                "out": '''https://dars.uz/qidir?q=olma+%26+anor&teg=meva&teg=shirin
olma & anor [ 'meva', 'shirin' ] null false
q=olma+%26+anor&bet=3 { q: 'olma & anor', bet: '3' }''',
                "lines": [(2, '`&` va bo\'sh joy **o\'zi kodlanadi**. Qo\'lda `"?q=" + matn` yozilsa, `& anor` alohida parametr bo\'lib qolardi.'), (3, '`append` — takror nom, `set` — almashtirish.'), (8, "Yo'q parametr — `null`, xato emas. `has` qiymatni ham tekshiradi."), (12, '`?` siz satr va oddiy obyekt.')],
            }),
            ("code", {
                "code": '''console.log(encodeURIComponent("salom dunyo/100%?"));
console.log(encodeURI("https://dars.uz/salom dunyo?a=1"));
console.log(decodeURIComponent("o%CA%BBzbek"));
try {
  decodeURIComponent("%E0%A4");
} catch (x) {
  console.log(x.name);
}''',
                "out": '''salom%20dunyo%2F100%25%3F
https://dars.uz/salom%20dunyo?a=1
oʻzbek
URIError''',
                "lines": [(1, "Bir **bo'lak** uchun: `/`, `?`, `%` ham kodlanadi."), (2, 'Butun manzil uchun: tuzilishi (`:`, `/`, `?`) saqlanadi.'), (5, 'Buzuq kodlash — `URIError`: foydalanuvchi kiritganini ushlang.')],
            }),
            ('h', "History API: manzil o'zgaradi, sahifa yangilanmaydi"),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''addEventListener("popstate", (e) => console.log("orqaga:", location.search, e.state));

history.replaceState({ bet: 1 }, "", "?bet=1");
history.pushState({ bet: 2 }, "", "?bet=2");
console.log(location.search, history.state);
history.back();''',
                "out": '''?bet=2 {bet: 2}
orqaga: ?bet=1 {bet: 1}''',
                "lines": [(3, 'Joriy yozuvni almashtirish.'), (4, "Tarixga yangi yozuv: manzil o'zgardi, sahifa **yangilanmadi**. Filtr, sahifalash, tab uchun — havolani do'stga yuborsa bo'ladi."), (6, '"Orqaga" tugmasi — `popstate` chiqadi, ko\'rinishni o\'zimiz tiklaymiz. Bir sahifali ilovalar (SPA) shunday ishlaydi.')],
            }),
            ('summary', ["`new URL(manzil, asos)` — bo'laklar va to'g'ri kodlash.", '`searchParams`: get, getAll, set, append, delete.', "`encodeURIComponent` — bo'lak, `encodeURI` — butun manzil.", '`history.pushState` + `popstate` — SPA.']),
        ],
        "exercises": [("Manzilning qidiruv parametrlari xossasi (URL'da)?", ['searchParams']), ("Bo'lakni kodlovchi funksiya?", ['encodeURIComponent', 'encodeURIComponent()']), ('Orqaga bosilganda chiqadigan hodisa?', ['popstate'])],
        "quiz": [('`origin` nima?', ['Protokol + host (port bilan)', 'Faqat host', 'Butun manzil', "Yo'l"], 'CORS.'), ('Takror parametrlarni olish?', ['getAll', 'get', "entries yo'q", 'list'], 'Massiv.'), ("Yo'q parametr `get`?", ['null', 'undefined', '""', 'Xato'], 'null.'), ('`pushState` sahifani yangilaydimi?', ["Yo'q", 'Ha', "Ba'zan", 'Faqat Firefox'], 'SPA.'), ("`&` li matnni qo'lda ulash?", ['Parametr buziladi', "Zarari yo'q", 'Xato beradi', 'Tezroq'], 'Kodlang.'), ('`canParse`?', ['Yaroqli manzilmi', "O'qiydi", 'Ochadi', 'Kodlaydi'], 'Tekshiruv.')],
    },
]

HOMEWORK = ['1) Filtr formasi holatini manzilda saqlang: yangilansa ham filtr qolsin, "Orqaga" ishlasin.', '2) Havolalardagi `utm_*` parametrlarni tozalovchi funksiya.', "3) Mini router: `/`, `/kitob/:id` yo'llari, 404 sahifa."]

EXTRA = [("Parametr o'qish?", ['searchParams.get', 'url.q', 'split', 'regex shart'], 'get.'), ('`set` va `append`?', ["Almashtirish va qo'shish", 'Bir xil', 'Teskari', "O'chirish"], 'Takror.'), ('Kirill manzil?', ['Kodlanadi', 'Xato', "O'chiriladi", "Lotinga o'tadi"], '%XX.'), ('`new URL("buzuq")`?', ['TypeError', 'null', 'undefined', '""'], 'canParse.'), ('SPA tarix?', ['History API', 'cookie', 'alert', 'iframe'], 'pushState.')]
