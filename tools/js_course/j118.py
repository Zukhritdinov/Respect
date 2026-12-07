"""118-mavzu: Voqealar sikli.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 118,
    "group": "Yuklanish va kuzatish",
    "title": "Voqealar sikli",
    "emoji": "🔄",
    "description": "Makro va mikrovazifalar, chizish navbati, og'ir ishni bo'lish, Web Worker."
}

LESSONS = [
    {
        "id": "118.1",
        "title": 'Navbatlar',
        "body": [
            ('p', "JavaScript bir vaqtda **bitta** ish qiladi. Qolganlari navbatda turadi. **Voqealar sikli** — cheksiz aylanish: navbatdan vazifa ol → bajar → mikrovazifalarni tugat → kerak bo'lsa ekranni chiz → qaytadan."),
            ('life', 'Bitta oshpaz: buyurtma (makrovazifa) tayyorlaydi; oraliqda "tuz ber" degan mayda ishlarni (mikrovazifa) **darrov** bajaradi; keyin stolga tortadi (chizish); so\'ng keyingi buyurtma.'),
            ("code", {
                "code": '''console.log("1: sinxron");
setTimeout(() => console.log("5: makrovazifa"));
Promise.resolve()
  .then(() => console.log("3: mikro"))
  .then(() => console.log("4: yana mikro"));
console.log("2: sinxron");''',
                "out": '''1: sinxron
2: sinxron
3: mikro
4: yana mikro
5: makrovazifa''',
                "lines": [(2, "Taymer — makrovazifa: navbatga qo'yildi, 0 ms bo'lsa ham."), (4, '`.then` — mikrovazifa. Joriy kod tugagach **darrov**, keyingi makrovazifadan oldin.'), (5, "Mikrovazifa ichida tug'ilgan mikrovazifa ham navbatini kutib o'tirmaydi.")],
            }),
            ('h', "Og'ir ish ekranni qotiradi"),
            ("code", {
                "files": {'index.html': '''<p></p>''', '__kutish': '''2500'''},
                "code": '''const el = document.querySelector("p");
let kadrlar = 0;
let tugadi = false;
(function kadr() {
  kadrlar++;
  if (!tugadi) requestAnimationFrame(kadr);
})();

async function ogir(n) {
  let s = 0;
  for (let i = 0; i < n; i++) {
    s += i;
    if (i % 500_000 === 0) {
      el.textContent = Math.round((i / n) * 100) + "%";
      await new Promise((r) => setTimeout(r));
    }
  }
  return s;
}

ogir(10_000_000).then((s) => {
  tugadi = true;
  console.log(s, "| ish paytida ekran chizildi:", kadrlar > 2);
});''',
                "out": '''49999995000000 | ish paytida ekran chizildi: true''',
                "lines": [(13, "Har yarim millionda to'xtab, brauzerga navbat beramiz."), (15, '`setTimeout` — makrovazifa: orada brauzer chizadi va bosishlarga javob beradi. Bu yerda `await Promise.resolve()` **yaramaydi** — mikrovazifalar orasida chizilmaydi.'), (22, "Uzluksiz siklda bo'lganda foiz ekranda ko'rinmas, faqat oxirida 100% chiqardi.")],
            }),
            ('h', 'Web Worker — alohida oqim'),
            ('p', "Haqiqatan og'ir hisob uchun **Worker**: alohida oqimda ishlaydi, sahifaga tegmaydi. Aloqa — xabar orqali."),
            ("code", {
                "files": {'ishchi.js': '''const fib = (n) => (n < 2 ? n : fib(n - 1) + fib(n - 2));

onmessage = (e) => postMessage(fib(e.data.n));
''', 'index.html': '''''', '__kutish': '''1500'''},
                "live": False,
                "code": '''const ishchi = new Worker("ishchi.js");

ishchi.onmessage = (e) => {
  console.log("natija:", e.data);
  ishchi.terminate();
};
ishchi.onerror = (e) => console.log("ishchida xato:", e.message);
ishchi.postMessage({ n: 30 });
console.log("sahifa band emas");''',
                "out": '''sahifa band emas
natija: 832040''',
                "lines": [(1, "Worker — alohida fayl. Unda `document` va DOM **yo'q**."), (3, "Javob xabar bo'lib keladi. Ma'lumot nusxalanadi (structured clone)."), (5, "Kerak bo'lmasa, to'xtatamiz — aks holda xotirada turaveradi."), (9, 'Hisob ketayotganda ham sahifa ishlayveradi: bu qator birinchi chiqdi.')],
            }),
            ('summary', ['Sikl: makrovazifa → hamma mikrovazifa → chizish → keyingisi.', 'Mikro: `.then`, `await`, `queueMicrotask`, MutationObserver. Makro: taymer, hodisa.', "Og'ir ishni `setTimeout` bilan bo'lib qiling.", "Juda og'iri — Worker (DOM'siz)."]),
        ],
        "exercises": [('Alohida oqimda ishlovchi klass?', ['Worker', 'Web Worker']), ("Mikrovazifa qo'yuvchi funksiya?", ['queueMicrotask', 'queueMicrotask()']), ("Worker'ga xabar yuboruvchi metod?", ['postMessage', 'postMessage()'])],
        "quiz": [('Qaysi biri oldin: setTimeout 0 yoki .then?', ['.then', 'setTimeout', 'Teng', 'Tasodifiy'], 'Mikro oldin.'), ('Chizish qachon?', ['Mikrovazifalar tugagach', 'Har qatorda', 'Sinxron kod ichida', 'Faqat yuklanganda'], 'Sikl oxirida.'), ('`await Promise.resolve()` chizishga imkon beradimi?', ["Yo'q", 'Ha', "Ba'zan", 'Faqat Chrome'], 'Mikro.'), ("Worker'da DOM?", ["Yo'q", 'Bor', "Faqat o'qish", 'iframe orqali'], 'Alohida.'), ('`setTimeout(f)` nima?', ['Makrovazifa', 'Mikrovazifa', 'Sinxron', 'Chizish'], 'Navbat.'), ('`terminate()`?', ["Worker'ni to'xtatadi", 'Sahifani yopadi', 'Kutadi', 'Xabar yuboradi'], 'Tozalash.')],
    },
]

HOMEWORK = ['1) 5 ta qatorli kod yozing (sinxron, then, setTimeout, await, queueMicrotask) va natijani ishga tushirishdan oldin toping.', '2) 100 000 qatorli CSV\'ni bo\'lib o\'qing: foiz chizig\'i va "Bekor qilish" tugmasi.', "3) Tub sonlarni Worker'da hisoblang, sahifada esa aylanib turuvchi belgi silliq ishlasin."]

EXTRA = [('JS bir vaqtda nechta ish?', ['Bitta', 'Ikkita', 'Yadrocha', 'Cheksiz'], 'Bitta oqim.'), ('Mikrovazifa misoli?', ['.then', 'setTimeout', 'click', 'setInterval'], 'Promise.'), ("Og'ir ish yechimi?", ["Bo'lish yoki Worker", 'alert', 'while(true)', 'CSS'], 'Qotmaydi.'), ('Worker bilan aloqa?', ['postMessage', "Umumiy o'zgaruvchi", 'DOM', 'return'], 'Xabar.'), ('0 ms taymer?', ['Baribir navbatda', 'Darrov', 'Xato', 'Mikro'], 'Makro.')]
