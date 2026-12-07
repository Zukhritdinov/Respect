"""127-mavzu: IndexedDB.

STYLE = 2. Manbalar: IndexedDB API 3.0; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 127,
    "group": "Saqlash",
    "title": "IndexedDB",
    "emoji": "🗃️",
    "description": "Brauzerdagi haqiqiy baza: ochish va versiyalar, tranzaksiya, indeks, kursor, promisga o'rash."
}

LESSONS = [
    {
        "id": "127.1",
        "title": 'IndexedDB',
        "body": [
            ('p', "**IndexedDB** — brauzerdagi baza: obyektlar, indekslar, tranzaksiyalar, yuzlab megabayt. Internetsiz ishlaydigan ilovalar shunga tayanadi. API eski (hodisalar bilan), shuning uchun promisga o'rab olamiz."),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''900'''},
                "live": False,
                "code": '''const promis = (s) => new Promise((hal, rad) => {
  s.onsuccess = () => hal(s.result);
  s.onerror = () => rad(s.error);
});

async function och() {
  const s = indexedDB.open("kutubxona", 1);
  s.onupgradeneeded = () => {
    const ombor = s.result.createObjectStore("kitob", { keyPath: "id", autoIncrement: true });
    ombor.createIndex("muallif", "muallif");
    ombor.createIndex("narx", "narx");
  };
  return promis(s);
}

const baza = await och();
const tr = baza.transaction("kitob", "readwrite");
const kitob = tr.objectStore("kitob");
for (const k of [
  { nom: "O'tkan kunlar", muallif: "Qodiriy", narx: 50 },
  { nom: "Mehrobdan chayon", muallif: "Qodiriy", narx: 45 },
  { nom: "Sarob", muallif: "Qahhor", narx: 40 },
]) kitob.add(k);
await new Promise((hal, rad) => {
  tr.oncomplete = hal;
  tr.onabort = () => rad(tr.error);
});

const oqi = () => baza.transaction("kitob").objectStore("kitob");
console.log(await promis(oqi().count()), (await promis(oqi().get(1))).nom);
console.log((await promis(oqi().index("muallif").getAll("Qodiriy"))).map((k) => k.nom));
console.log((await promis(oqi().index("narx").getAll(IDBKeyRange.bound(40, 45)))).map((k) => k.narx));''',
                "out": '''3 O'tkan kunlar
["O'tkan kunlar", "Mehrobdan chayon"]
[40, 45]''',
                "lines": [(1, "Eski uslubdagi so'rovni promisga aylantiruvchi yordamchi (78-mavzu: promisifikatsiya)."), (8, "Faqat baza yangi yoki versiya **oshganda** chaqiriladi: tuzilma shu yerda yaratiladi (FastAPI'dagi migratsiya kabi)."), (10, "Indeks — shu maydon bo'yicha tez qidirish."), (17, 'Har amal tranzaksiya ichida: yozish uchun `readwrite`.'), (24, "So'rov bajarilishi emas, **tranzaksiya tugashi** — saqlandi degani."), (32, "Indeks bo'yicha oraliq: 40 dan 45 gacha.")],
            }),
            ('h', 'Tranzaksiya: hammasi yoki hech biri'),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''900'''},
                "live": False,
                "code": '''const promis = (s) => new Promise((hal, rad) => {
  s.onsuccess = () => hal(s.result);
  s.onerror = () => rad(s.error);
});
const s = indexedDB.open("bank", 1);
s.onupgradeneeded = () => s.result.createObjectStore("hisob", { keyPath: "nom" });
const baza = await promis(s);
const tr0 = baza.transaction("hisob", "readwrite").objectStore("hisob");
await promis(tr0.put({ nom: "ali", pul: 100 }));
await promis(tr0.put({ nom: "vali", pul: 0 }));

async function otkaz(kim, kimga, summa) {
  const tr = baza.transaction("hisob", "readwrite");
  const o = tr.objectStore("hisob");
  const tugash = new Promise((hal, rad) => {
    tr.oncomplete = hal;
    tr.onabort = () => rad(new Error("bekor qilindi"));
  });
  const [a, b] = await Promise.all([promis(o.get(kim)), promis(o.get(kimga))]);
  o.put({ ...b, pul: b.pul + summa });
  if (a.pul < summa) tr.abort();
  else o.put({ ...a, pul: a.pul - summa });
  return tugash;
}

const pullar = async () => (await promis(baza.transaction("hisob").objectStore("hisob").getAll())).map((h) => h.pul);
await otkaz("ali", "vali", 70);
console.log(await pullar());
await otkaz("ali", "vali", 500).catch((x) => console.log(x.message));
console.log(await pullar());''',
                "out": '''[30, 70]
bekor qilindi
[30, 70]''',
                "lines": [(20, "Vali hisobiga qo'shib bo'ldik..."), (21, "...lekin Alida pul yetmaydi: `abort()` — **hammasi** ortga qaytdi, Valiga qo'shilgani ham."), (30, "Pullar o'zgarmagan — yarim bajarilgan holat yo'q.")],
            }),
            ('warn', "Tranzaksiya ichida `await fetch(...)` qilmang: navbatda IndexedDB so'rovi qolmasa, tranzaksiya **o'zi yopiladi** va keyingi `put` xato beradi. Avval tarmoqdan oling, keyin tranzaksiya oching."),
            ('tip', 'Loyihada odatda `idb` yoki `Dexie` kutubxonalari ishlatiladi — xuddi shu, lekin promisli.'),
            ('summary', ['`indexedDB.open(nom, versiya)`; tuzilma — `onupgradeneeded` da.', 'Har amal tranzaksiyada; saqlandi = `oncomplete`.', 'Indeks + `IDBKeyRange` — tez qidirish.', '`abort()` hammasini qaytaradi; ichida `fetch` kutmang.']),
        ],
        "exercises": [('Bazani ochuvchi: `indexedDB.____`', ['open', 'open()']), ('Tuzilma yaratiladigan hodisa?', ['onupgradeneeded', 'upgradeneeded']), ('Yozish tranzaksiyasi rejimi?', ['readwrite'])],
        "quiz": [("Tuzilma qachon o'zgaradi?", ['Versiya oshganda', 'Har ochilganda', 'add da', 'Hech qachon'], 'Migratsiya.'), ('Saqlandi degan belgi?', ['tr.oncomplete', 'add qaytishi', 'onsuccess', 'console'], 'Tranzaksiya.'), ('`tr.abort()`?', ['Hammasi ortga qaytadi', 'Oxirgisi', 'Bazani yopadi', "O'chiradi"], 'Atomar.'), ('Tranzaksiya ichida fetch?', ['Yopilib qoladi', 'Yaxshi', 'Tezlashadi', 'Majburiy'], 'Avval oling.'), ('Qaysi biri katta hajm uchun?', ['IndexedDB', 'cookie', 'localStorage', 'URL'], 'Yuzlab MB.'), ('`put` va `add`?', ["put almashtiradi, add — xato agar bor bo'lsa", 'Bir xil', 'add almashtiradi', "put o'chiradi"], 'Kalit.')],
    },
]

HOMEWORK = ["1) Vazifalar ilovasi IndexedDB'da: qo'shish, bajarildi, filtr (indeks bilan).", "2) Versiya 2 ga ko'taring: yangi indeks qo'shing, eski ma'lumot saqlanib qolsin.", "3) Oflayn kesh: serverdan kelgan ro'yxatni saqlab, internetsiz ham ko'rsating."]

EXTRA = [('IndexedDB turi?', ['Asinxron', 'Sinxron', 'Server bazasi', 'Cookie'], 'Qotirmaydi.'), ('Indeks nega?', ['Tez qidirish', 'Chiroyli', 'Majburiy', 'Xavfsizlik'], 'Maydon.'), ('keyPath?', ['Kalit maydoni', "Fayl yo'li", 'Parol', 'URL'], 'Birlamchi kalit.'), ("Pul o'tkazishda kerak?", ['Tranzaksiya', 'Kesh', 'Cookie', 'alert'], 'Atomar.'), ('Tayyor kutubxona?', ['Dexie / idb', 'jQuery', 'React', 'Axios'], 'Promisli.')]
