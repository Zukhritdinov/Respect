"""94-mavzu: WeakRef va FinalizationRegistry (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 94,
    "group": "Chuqur",
    "title": "WeakRef va FinalizationRegistry",
    "emoji": "🧠",
    "description": "Kuchli va kuchsiz havolalar: WeakRef va uning deref() metodi, kuchsiz kesh, DOM elementlarini kuzatish, FinalizationRegistry va tozalash kolbeklari.",
}

LESSONS = [
    {
        "id": "94.1",
        "title": "WeakRef va FinalizationRegistry",
        "body": [
            ('idea', "Juda **tor** mavzu — ko'p dasturchilar amalda unga kam duch keladı. To'g'rı qo'llash puxta o'ylash talab qiladı; iloji bo'lsa, ulardan foydalanmaslik yaxshiroq."),

            ('h', 'Erishuvchanlık va kuchli havola'),
            ('p', "JavaScript dvigateli **erishib bo'ladıgan** qiymatlarnı xotirada saqlaydı. Obyektga oddiy havola — **kuchli havola**: u obyektnı «tirik» ushlab turadı. Havola yo'qolsa, obyekt axlat yig'uvchı tomonidan o'chiriladi."),
            ("code", {
                "code": '''let user = { name: "John" };   // obyektga kuchli havola

user = null;   // havolani qayta yozdik

console.log(user);   // null — obyekt endi erishib bo'lmaydi, o'chiriladi''',
                "out": "null",
            }),

            ('h', 'Ikkita kuchli havola'),
            ('p', "Havola **nusxalansa**, obyekt faqat **barcha** kuchli havolalar yo'qolgandagina o'chiriladi."),
            ("code", {
                "code": '''let user = { name: "John" };
let admin = user;   // kuchli havolani nusxaladik

user = null;        // bitta havola yo'qoldi, lekin admin qoldi

console.log(admin.name);   // John — obyekt hali mavjud''',
                "out": "John",
            }),

            ('h', 'WeakRef va deref()'),
            ('p', "**`new WeakRef(target)`** — obyektga **kuchsiz havola**: u obyektnı «tirik» ushlab turmaydi. **`deref()`** obyekt hali xotirada bo'lsa uni qaytaradı, axlat yig'uvchı o'chirgan bo'lsa — **`undefined`**. `WeakRef` faqat obyekt (yoki ro'yxatdan o'tmagan Symbol) qabul qiladı."),
            ("code", {
                "code": '''let user = { name: "John" };
let admin = new WeakRef(user);   // kuchsiz havola

console.log(admin.deref() === user);   // true — deref() obyektning o'zini qaytaradi
console.log(admin.deref().name);       // John

// obyekt tirik ekan, deref() uni qaytaradi:
let ref = admin.deref();
console.log(ref ? "hali tirik: " + ref.name : "o'chirilgan");

// WeakRef faqat obyekt qabul qiladi:
try {
  new WeakRef("satr");
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": '''true
John
hali tirik: John
TypeError''',
            }),
            ('warn', "`user = null` dan keyin obyekt **«Shryodinger mushugı»**ga aylanadı: faqat kuchsiz havolalar qolsa, axlat yig'uvchı uni **istalgan payt** o'chirιshi mumkın — `deref()` undefined qaytarιshi mumkın. Axlat yig'ιshnı **koddan boshqarıb bo'lmaydi**."),

            ('h', '1-misol: kuchsiz kesh'),
            ('p', "**`Map` (satr kalit) + qiymatları `WeakRef`** — resurs talab qiladıgan obyektlar (rasmlar) keshı uchun ideal: kesh ularnı **ushlab turmaydi**, kerak bo'lsa qayta yuklanadı. Quyıda `a` obyektnı tirik ushlab turgani uchun ikkinchı so'rov **keshdan** keladı."),
            ("code", {
                "code": '''let fetchCount = 0;

function fetchImg(name) {       // rasm yuklashning abstrakt funksiyasi
  fetchCount++;
  return { name, data: new ArrayBuffer(1024) };
}

function weakRefCache(fetchImg) {
  const imgCache = new Map();
  return (name) => {
    const cached = imgCache.get(name);
    if (cached?.deref()) return cached.deref();      // keshdan
    const img = fetchImg(name);
    imgCache.set(name, new WeakRef(img));            // kuchsiz havola sifatida saqlaymiz
    return img;
  };
}

const getImg = weakRefCache(fetchImg);

let a = getImg("tog.jpg");
let b = getImg("tog.jpg");     // keshdan (a obyektni tirik ushlab turibdi)
let c = getImg("dengiz.jpg");

console.log(a === b);      // true
console.log(fetchCount);   // 2 — "tog.jpg" faqat bir marta yuklandi''',
                "out": '''true
2''',
            }),

            ('h', '2-misol: DOM elementlarını kuzatιsh (brauzer)'),
            ('p', "Brauzerda `new WeakRef(element)` bilan DOM elementnı kuzatιsh mumkın: `setInterval` ichida **`deref()`** tekshiriladı — element DOM'dan o'chirilsa, `deref()` oxir-oqibat `undefined` qaytaradı va timer to'xtatiladı. (Node'da DOM yo'q — bu faqat tushuntirιsh.)"),

            ('h', 'FinalizationRegistry'),
            ('p', "**`new FinalizationRegistry(callback)`** — obyekt yig'ilganda **tozalash kolbeki**nı chaqiradı. **`register(target, heldValue, [unregisterToken])`** — ro'yxatga qo'shadı; `heldValue` kolbekka uzatiladi. **`unregister(token)`** — chiqaradı (topilsa `true`). `target` va `heldValue` **bir xil bo'lishi mumkın emas**."),
            ("code", {
                "code": '''let user = { name: "John" };

const registry = new FinalizationRegistry((heldValue) => {
  console.log(heldValue + " yig'ildi");   // yig'ilganda chaqiriladi (kechikadi)
});

// ro'yxatdan o'tkazish: target, heldValue, unregisterToken
registry.register(user, user.name, user);

console.log(registry.unregister(user));   // true  — topildi va chiqarildi
console.log(registry.unregister(user));   // false — endi ro'yxatda yo'q

// target === heldValue taqiqlangan (aks holda obyekt hech qachon yig'ilmaydi):
try {
  registry.register(user, user);
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": '''true
false
TypeError''',
            }),

            ('h', 'FinalizationRegistry bilan keshnı tozalash'),
            ('p', "Kesh obyektı yig'ilganda **registry kolbeki** eski yozuvnı `Map`'dan o'chiradı — «o'lik» yozuvlar to'planmaydi. Quyıda yuklash/kesh jurnalı ko'rinadı."),
            ("code", {
                "code": '''let log = [];

function fetchImg(name) {
  log.push("FETCHED: " + name);
  return { name };
}

function weakRefCache(fetchImg) {
  const imgCache = new Map();
  const registry = new FinalizationRegistry((name) => {
    const c = imgCache.get(name);
    if (c && !c.deref()) imgCache.delete(name);   // o'lik yozuvni tozalaymiz
  });

  return (name) => {
    const cached = imgCache.get(name);
    if (cached?.deref()) { log.push("CACHED: " + name); return cached.deref(); }
    const img = fetchImg(name);
    imgCache.set(name, new WeakRef(img));
    registry.register(img, name);
    return img;
  };
}

const getImg = weakRefCache(fetchImg);
let img1 = getImg("bog.jpg");
let img2 = getImg("bog.jpg");       // keshdan
let img3 = getImg("shahar.jpg");

console.log(log.join("\\n"));''',
                "out": '''FETCHED: bog.jpg
CACHED: bog.jpg
FETCHED: shahar.jpg''',
            }),
            ('warn', "Finalizatorlar **kafolatlanmagan** — ular **kechikadı** yoki umuman chaqirilmasligi mumkın (masalan dastur tugasa). Ularga muhim mantıqnı **bog'lamang** — faqat qo'shimcha tozalash uchun."),

            ('summary', [
                "**Kuchli havola** obyektnı tirik ushlaydı; **kuchsiz havola** (`WeakRef`) — yo'q.",
                "**`new WeakRef(obj)`** + **`deref()`**: obyekt tirik bo'lsa qaytaradı, aks holda `undefined`.",
                "Amaliy: **`Map` (satr kalit) + `WeakRef` qiymatlar** — resurs talab qiladıgan keshlar.",
                "**`FinalizationRegistry`** — obyekt yig'ilganda tozalash kolbeki (`register`/`unregister`).",
                "Axlat yig'ιsh **koddan boshqarilmaydi**; finalizatorlar kechikadı/chaqirilmasligi mumkın — muhim mantıq bog'lamang.",
            ]),
        ],
        "exercises": [
            ("Kuchsiz havola yaratadıgan konstruktor?", ['WeakRef', 'new WeakRef']),
            ("WeakRef'dan obyektnı oladıgan metod?", ['deref', 'deref()']),
            ("deref() obyekt o'chirilgan bo'lsa?", ['undefined']),
            ("Obyekt yig'ilganda kolbek chaqiradıgan obyekt?", ['FinalizationRegistry']),
            ("Ro'yxatga qo'shadıgan metod?", ['register']),
        ],
        "quiz": [
            ("Oddiy obyekt havolası qanday?", ['Kuchli', 'Kuchsiz', 'WeakRef', 'Yo\'q'], "Tirik ushlaydı."),
            ("`WeakRef` obyektnı tirik ushlaydımı?", ['Yo\'q', 'Ha', 'Ba\'zan', 'Doim'], "Kuchsiz."),
            ("`deref()` tirik obyektda?", ['Obyektnı qaytaradı', 'undefined', 'null', 'Xato'], "Yig'ilgan bo'lsa undefined."),
            ("`new WeakRef(\"satr\")`?", ['TypeError', 'OK', 'undefined', 'null'], "Faqat obyekt."),
            ("Kesh uchun qaysı tuzilma?", ['Map + WeakRef qiymatlar', 'Map', 'WeakMap', 'Set'], "Satr kalit kerak."),
            ("`FinalizationRegistry` qachon kolbek?", ['Obyekt yig\'ilganda', 'Yaratilganda', 'Darhol', 'Hech'], "Kechikadı."),
            ("`register(user, user)` (bir xil)?", ['TypeError', 'OK', 'true', 'undefined'], "Hech yig'ilmaydi."),
            ("Finalizatorga muhim mantıq?", ['Bog\'lamang (kafolatsız)', 'Bog\'lang', 'Doim ishlaydı', 'Tezroq'], "Kechikadı."),
        ],
    },
]

HOMEWORK = [
    "1) `WeakRef` yasab, `deref()` tirik obyektnı qaytarishını tekshiring.",
    "2) `Map` + `WeakRef` bilan oddiy kesh yozıb, bir xil kalıt ikkı marta so'ralsa yuklash sonını ko'ring.",
    "3) `FinalizationRegistry` da `register`/`unregister` nı sinang.",
]

EXTRA = [
    ("Kuchsiz havola axlat yig'ιshga?", ['To\'sqinlık qilmaydi', 'To\'sqinlık qiladı', 'Tezlashtiradı', 'Xato'], "Obyekt yig'ilιshi mumkın."),
    ("`Map` kalitları qanday havola?", ['Kuchli', 'Kuchsiz', 'WeakRef', 'Yo\'q'], "WeakMap kalitı kuchsiz."),
    ("`unregister` topilsa?", ['true', 'false', 'undefined', 'Obyekt'], "Chiqariladi."),
    ("Axlat yig'ιshnı koddan?", ['Boshqarıb bo\'lmaydi', 'Boshqarsa bo\'ladı', 'gc()', 'free()'], "Dvigatel hal qiladı."),
    ("heldValue nima?", ['Kolbekka uzatilgan qiymat', 'Obyekt', 'Token', 'Kalit'], "register 2-argument."),
]
