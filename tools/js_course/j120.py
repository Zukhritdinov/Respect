"""120-mavzu: Fetch: serverdan ma'lumot olish.

STYLE = 2. Manbalar: Fetch Standard; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 120,
    "group": "Tarmoq",
    "title": "Fetch: serverdan ma'lumot olish",
    "emoji": "📡",
    "description": "fetch, Response, JSON, holat kodlari, xatolarni ajratish, POST, parallel so'rovlar va qayta urinish."
}

LESSONS = [
    {
        "id": "120.1",
        "title": 'GET va javob',
        "body": [
            ('p', "`fetch` — serverga so'rov yuboradi va promis (74) qaytaradi. Javob **ikki bosqichda** keladi: avval sarlavhalar (holat kodi), keyin tana."),
            ('life', 'Pochtadan posilka: avval "posilkangiz keldi" degan xabar (sarlavha), keyin borib qutini ochasiz (tana). Xabar kelgani posilka butunligini bildirmaydi.'),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''const javob = await fetch("/api/kitoblar");
console.log(javob.status, javob.ok, javob.headers.get("content-type"));

const kitoblar = await javob.json();
console.log(kitoblar);
console.log(javob.bodyUsed);''',
                "out": '''200 true application/json; charset=utf-8
[{id: 1, nom: "Sarob", narx: 45000}, {id: 2, nom: "Kecha va kunduz", narx: 60000}]
true''',
                "lines": [(1, 'Birinchi `await` — sarlavhalar keldi.'), (2, '`ok` — holat 200–299 orasidami.'), (4, "Ikkinchi `await` — tana o'qildi va JSON'dan obyektga aylandi. Boshqalari: `text()`, `blob()`, `formData()`."), (6, "Tana **bir marta** o'qiladi. Ikkinchi `json()` xato beradi; kerak bo'lsa avval `javob.clone()`.")],
            }),
            ('h', "Eng ko'p xato: 404 — bu xato emas!"),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''async function ol(manzil) {
  let javob;
  try {
    javob = await fetch(manzil);
  } catch (x) {
    return "tarmoq xatosi: " + x.name;
  }
  if (!javob.ok) return "server xatosi: " + javob.status;
  try {
    return await javob.json();
  } catch (x) {
    return "JSON emas: " + x.name;
  }
}

console.log(await ol("/api/holat/404"));
console.log(await ol("/api/holat/500"));
console.log(await ol("http://127.0.0.1:9/yoq"));
console.log(await ol("/api/matn"));''',
                "out": '''server xatosi: 404
server xatosi: 500
tarmoq xatosi: TypeError
JSON emas: SyntaxError''',
                "lines": [(5, "`fetch` faqat **javob kelmaganda** rad etiladi: internet yo'q, manzil noto'g'ri, CORS."), (8, "404 va 500 — javob **keldi**. Shuning uchun `ok` ni tekshirish shart; unutilsa, xato sahifasi ma'lumot deb o'qiladi."), (10, "Server JSON o'rniga matn yuborishi ham mumkin."), (18, "Bu portda hech kim yo'q — tarmoq xatosi.")],
            }),
            ('summary', ['`fetch` → sarlavhalar; `json()`/`text()`/`blob()` → tana.', '404/500 da promis rad **etilmaydi** — `ok` ni tekshiring.', 'Uch xil xato: tarmoq, server, JSON.', "Tana bir marta o'qiladi (`clone`)."]),
        ],
        "exercises": [('Holat 200–299 ekanini bildiruvchi xossa?', ['ok', 'javob.ok']), ("Tanani obyekt qilib o'quvchi metod?", ['json', 'json()']), ("Tanani ikki marta o'qish uchun avval: `javob.____()`", ['clone'])],
        "quiz": [('404 da `fetch`?', ['Promis bajariladi, ok=false', 'Rad etiladi', 'null', 'Qayta urinadi'], 'Javob keldi.'), ('`fetch` qachon rad etiladi?', ['Tarmoq/CORS xatosida', '404 da', '500 da', "Bo'sh javobda"], "Javob yo'q."), ('Nega ikki `await`?', ['Sarlavha va tana alohida', 'Xavfsizlik', "Ikki so'rov", 'Odat'], 'Ikki bosqich.'), ('`json()` ikki marta?', ['Xato', 'Ishlaydi', 'null', 'Sekin'], 'bodyUsed.'), ('Rasm olish?', ['blob()', 'json()', 'text()', 'image()'], 'Ikkilik.'), ('`headers.get`?', ['Sarlavha qiymati', 'Tana', 'Holat', 'Cookie'], 'content-type.')],
    },
    {
        "id": "120.2",
        "title": 'POST va amaliy yordamchilar',
        "body": [
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''const javob = await fetch("/api/kitoblar", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ nom: "Alpomish", narx: 30000 }),
});
console.log(javob.status, await javob.json());

const a = await fetch("/api/aks", { method: "PUT", headers: { "X-Kalit": "42" }, body: "oddiy matn" });
console.log(await a.json());''',
                "out": '''201 {id: 3, nom: "Alpomish", narx: 30000}
{metod: "PUT", tur: "text/plain", tana: "oddiy matn", kalit: "42", cookie: null}''',
                "lines": [(3, "`Content-Type` ni yozing: aks holda server tanani matn deb o'ylaydi (FastAPI 422 beradi)."), (4, "Obyektni o'zi yuborib bo'lmaydi — satrga aylantiramiz."), (8, "Satr yuborilsa, tur avtomatik `text/plain` bo'ladi.")],
            }),
            ('h', 'Bitta joyda: api() yordamchisi'),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''class ApiXato extends Error {
  constructor(holat, tana) {
    super(`Server ${holat}: ${tana?.xato ?? "noma'lum"}`);
    this.name = "ApiXato";
    this.holat = holat;
  }
}

async function api(yol, { tana, ...sozlama } = {}) {
  const javob = await fetch("/api" + yol, {
    method: tana ? "POST" : "GET",
    headers: tana && { "Content-Type": "application/json" },
    body: tana && JSON.stringify(tana),
    ...sozlama,
  });
  const natija = await javob.json().catch(() => null);
  if (!javob.ok) throw new ApiXato(javob.status, natija);
  return natija;
}

const [kitoblar, yangi] = await Promise.all([api("/kitoblar"), api("/kitoblar", { tana: { nom: "Mehrobdan chayon" } })]);
console.log(kitoblar.length, yangi.nom);
try {
  await api("/holat/403");
} catch (x) {
  console.log(x.name, x.holat, "|", x.message);
}''',
                "out": '''2 Mehrobdan chayon
ApiXato 403 | Server 403: atayin''',
                "lines": [(9, 'Loyihada `fetch` ni har joyda qayta yozmang — bitta yordamchi: sarlavha, xato, JSON bir joyda.'), (17, 'Server xatosini **haqiqiy xatoga** aylantirdik — endi `catch` ushlaydi.'), (21, "`Promise.all` — ikki so'rov **bir vaqtda**. Ketma-ket `await` bo'lsa, vaqt qo'shilib ketadi.")],
            }),
            ('h', 'Qayta urinish'),
            ("code", {
                "code": '''async function qaytaUrin(f, marta = 3, kutish = 20) {
  for (let i = 1; ; i++) {
    try {
      return await f();
    } catch (x) {
      if (i === marta || (x.holat >= 400 && x.holat < 500)) throw x;
      console.log(`${i}-urinish bo'lmadi, ${kutish} ms kutamiz`);
      await new Promise((r) => setTimeout(r, kutish));
      kutish *= 2;
    }
  }
}

let n = 0;
console.log(await qaytaUrin(async () => {
  if (++n < 3) throw Object.assign(new Error("band"), { holat: 503 });
  return "tayyor";
}));
await qaytaUrin(async () => {
  throw Object.assign(new Error("topilmadi"), { holat: 404 });
}).catch((x) => console.log(x.message, "— qayta urinilmadi"));''',
                "out": '''1-urinish bo'lmadi, 20 ms kutamiz
2-urinish bo'lmadi, 40 ms kutamiz
tayyor
topilmadi — qayta urinilmadi''',
                "lines": [(6, "4xx — so'rovning o'zi noto'g'ri: qayta yuborish befoyda. 5xx va tarmoq xatosi — vaqtincha."), (9, "Har safar ikki baravar ko'p kutamiz: server tiklanishiga imkon beramiz.")],
            }),
            ('warn', "`POST` ni ko'r-ko'rona takrorlamang: birinchisi serverga **yetib borgan**, faqat javob yo'qolgan bo'lishi mumkin — pul ikki marta yechiladi. Takrorlash kaliti (FastAPI 108) kerak."),
            ('summary', ['JSON yuborish: `Content-Type` + `JSON.stringify`.', '`api()` yordamchisi: xatoni bir joyda tashlang.', '`Promise.all` — parallel.', 'Qayta urinish: faqat 5xx/tarmoq; POST uchun kalit.']),
        ],
        "exercises": [('Obyektni satrga aylantiruvchi: `JSON.____`', ['stringify', 'stringify()']), ('Bir vaqtda kutish: `Promise.____`', ['all', 'all()']), ('JSON uchun Content-Type qiymati?', ['application/json'])],
        "quiz": [('`Content-Type` yozilmasa (satr)?', ['text/plain', 'application/json', 'Xato', 'html'], 'Avtomatik.'), ("Ikki mustaqil so'rov?", ['Promise.all', 'Ketma-ket await', 'setTimeout', 'Worker shart'], 'Parallel.'), ('404 ni qayta urinish?', ['Befoyda', 'Foydali', 'Shart', '3 marta'], "So'rov xato."), ('POST takrori xavfi?', ['Ikki marta bajarilish', "Yo'q", 'Sekin', 'CORS'], 'Kalit.'), ('`api()` nega?', ['Xato va JSON bir joyda', 'Tezlik', 'Majburiy', 'Xavfsizlik'], "Takror yo'q."), ('Kutishni ikki baravar oshirish?', ['Serverga imkon', 'Xato', 'Animatsiya', 'Tasodif'], 'backoff.')],
    },
]

HOMEWORK = ['1) Kitoblar ro\'yxati sahifasi: "yuklanmoqda", "xato + qayta urinish", "bo\'sh" va "ro\'yxat" holatlari.', "2) GitHub'ning ochiq API'sidan foydalanuvchi ma'lumotini ko'rsating (topilmasa — xabar).", "3) `api()` ga 10 soniyalik vaqt chegarasi va tokenni qo'shing."]

EXTRA = [('`fetch` nima qaytaradi?', ['Promis', 'Satr', 'Obyekt', 'Callback'], 'Response.'), ('Xatoni bilish?', ['javob.ok', 'catch yetadi', 'javob.error', "status yo'q"], 'ok.'), ('JSON yuborish?', ['stringify + Content-Type', "Obyektni o'zi", 'toString', 'FormData'], 'Ikkalasi.'), ("Tana necha marta o'qiladi?", ['Bir', 'Ikki', 'Cheksiz', '0'], 'clone.'), ('500 da qayta urinish?', ["Bo'ladi", 'Hech qachon', 'Faqat POST', 'Faqat 3 sekundda'], 'Vaqtincha.')]
