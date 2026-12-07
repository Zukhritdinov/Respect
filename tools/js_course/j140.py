"""140-mavzu: Node.js: HTTP server va API.

STYLE = 2. Manbalar: Node.js hujjatlari; E. Sarrion, 7-bob (o'zbekcha bayon). Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 140,
    "group": "Amaliyot va Node.js",
    "title": "Node.js: HTTP server va API",
    "emoji": "🌐",
    "description": "node:http bilan server, marshrutlar, JSON tana, xatolar, statik fayllar, Express bilan taqqoslash."
}

LESSONS = [
    {
        "id": "140.1",
        "title": 'Server',
        "body": [
            ('p', "Express va FastAPI ostida nima bor? Oddiy HTTP server: so'rov keladi → yo'l va metodga qaraymiz → javob yozamiz. Uni bir marta **o'zimiz** yozsak, freymvorklar sehr bo'lmay qoladi."),
            ("code", {
                "code": '''import { createServer } from "node:http";

const server = createServer((sorov, javob) => {
  console.log(sorov.method, sorov.url);
  javob.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
  javob.end("Salom!");
});
server.listen(0, async () => {
  const { port } = server.address();
  const j = await fetch(`http://127.0.0.1:${port}/a?b=1`);
  console.log(j.status, await j.text());
  server.close();
});''',
                "out": '''GET /a?b=1
200 Salom!''',
                "lines": [(3, "Har so'rovda chaqiriladi: `sorov` — kelgan, `javob` — yozadigan."), (6, '`end` chaqirilmasa, brauzer **abadiy** kutadi.'), (8, "0-port — bo'sh portni tizim tanlaydi (sinov uchun qulay). Haqiqatda 3000 kabi.")],
            }),
            ('h', 'Mini freymvork: marshrut, JSON, xatolar'),
            ("code", {
                "files": {'mini.mjs': 'import { createServer } from "node:http";\n\nexport class HttpXato extends Error {\n  constructor(holat, matn) {\n    super(matn);\n    this.holat = holat;\n  }\n}\n\nasync function tanaOqi(sorov, chegara = 100_000) {\n  let hajm = 0;\n  const bolaklar = [];\n  for await (const b of sorov) {\n    hajm += b.length;\n    if (hajm <= chegara) bolaklar.push(b); // ortig\'i tashlab yuboriladi\n  }\n  if (hajm > chegara) throw new HttpXato(413, "Tana juda katta");\n  if (!hajm) return undefined;\n  try {\n    return JSON.parse(Buffer.concat(bolaklar).toString("utf8"));\n  } catch {\n    throw new HttpXato(400, "JSON buzuq");\n  }\n}\n\nexport function ilova() {\n  const marshrutlar = [];\n  const qosh = (metod) => (yol, f) => {\n    const qolip = new RegExp("^" + yol.replace(/:(\\w+)/g, "(?<$1>[^/]+)") + "$");\n    marshrutlar.push({ metod, qolip, f });\n  };\n\n  async function bajar(sorov) {\n    const url = new URL(sorov.url, "http://x");\n    const mos = marshrutlar.filter((m) => m.qolip.test(url.pathname));\n    if (!mos.length) throw new HttpXato(404, "Yo\'l topilmadi");\n    const m = mos.find((m) => m.metod === sorov.method);\n    if (!m) throw new HttpXato(405, "Bu metod yo\'q");\n    const p = { ...url.pathname.match(m.qolip).groups };\n    const tana = ["POST", "PUT", "PATCH"].includes(sorov.method) ? await tanaOqi(sorov) : undefined;\n    const r = await m.f({ p, tana, q: url.searchParams });\n    return Array.isArray(r) && typeof r[0] === "number" ? r : [200, r];\n  }\n\n  const server = createServer(async (sorov, javob) => {\n    let holat, natija;\n    try {\n      [holat, natija] = await bajar(sorov);\n    } catch (x) {\n      if (!(x instanceof HttpXato)) console.log("[jurnal]", x.message);\n      holat = x.holat ?? 500;\n      natija = { xato: x.holat ? x.message : "Ichki xato" };\n    }\n    javob.writeHead(holat, { "Content-Type": "application/json; charset=utf-8" });\n    javob.end(JSON.stringify(natija));\n  });\n\n  return {\n    get: qosh("GET"),\n    post: qosh("POST"),\n    delete: qosh("DELETE"),\n    tingla: (port) => new Promise((hal) => server.listen(port, () => hal({ port: server.address().port, yop: () => server.close() }))),\n  };\n}\n'},
                "code": '''import { ilova, HttpXato } from "./mini.mjs";

const app = ilova();
const kitoblar = new Map([[1, { id: 1, nom: "Sarob" }]]);

app.get("/kitoblar", () => [...kitoblar.values()]);
app.get("/kitoblar/:id", ({ p }) => {
  const k = kitoblar.get(Number(p.id));
  if (!k) throw new HttpXato(404, "Kitob topilmadi");
  return k;
});
app.post("/kitoblar", ({ tana }) => {
  const nom = typeof tana?.nom === "string" ? tana.nom.trim() : "";
  if (!nom || nom.length > 100) throw new HttpXato(422, "nom: 1–100 belgi");
  const k = { id: kitoblar.size + 1, nom };
  kitoblar.set(k.id, k);
  return [201, k];
});
app.get("/qulash", () => {
  throw new Error("baza paroli: 12345");
});

const { port, yop } = await app.tingla(0);
async function sina(yol, tana, xom) {
  const j = await fetch(`http://127.0.0.1:${port}${yol}`, tana !== undefined ? { method: "POST", body: xom ? tana : JSON.stringify(tana) } : {});
  console.log(j.status, await j.text());
}
await sina("/kitoblar");
await sina("/kitoblar", { nom: " Kecha va kunduz " });
await sina("/kitoblar", { nom: 5 });
await sina("/kitoblar", "{buzuq", true);
await sina("/kitoblar", "x".repeat(200_000), true);
await sina("/kitoblar/2");
await sina("/kitoblar/99");
await sina("/yoq");
await sina("/qulash");
yop();''',
                "out": '''200 [{"id":1,"nom":"Sarob"}]
201 {"id":2,"nom":"Kecha va kunduz"}
422 {"xato":"nom: 1–100 belgi"}
400 {"xato":"JSON buzuq"}
413 {"xato":"Tana juda katta"}
200 {"id":2,"nom":"Kecha va kunduz"}
404 {"xato":"Kitob topilmadi"}
404 {"xato":"Yo'l topilmadi"}
[jurnal] baza paroli: 12345
500 {"xato":"Ichki xato"}''',
                "lines": [(1, "`mini.mjs` — quyidagi fayl. Express'dagi `app.get` kabi ishlaydi."), (9, "Kutilgan xato — o'z klassimiz bilan."), (13, "Kelgan ma'lumotga **ishonmaymiz**: turi ham, uzunligi ham tekshiriladi."), (32, "Juda katta tana — 413: xotirani to'ldirishga yo'l yo'q."), (36, 'Kutilmagan xato: foydalanuvchiga tafsilot **chiqmadi** (parol sizib ketmadi), jurnalga yozildi.')],
            }),
            ('table', [['Ish', 'Bizda', 'Express', 'FastAPI'], ['Marshrut', '`app.get(yol, f)`', '`app.get(yol, (req, res))`', '`@app.get(yol)`'], ['JSON tana', '`tanaOqi`', '`express.json()`', 'Pydantic model'], ['Tekshiruv', "qo'lda", 'zod/joi', 'avtomatik (422)'], ['Hujjat', "yo'q", "qo'shimcha", 'avtomatik `/docs`']]),
            ('tip', "Express o'rnatish: `npm install express`. Kitobdagi MongoDB misollari uchun alohida MongoDB server kerak; bu kursda baza FastAPI qismida (SQLite/PostgreSQL) o'rganiladi. Express va MongoDB bu darsda **bajarib tekshirilmagan** — faqat taqqoslash uchun."),
            ('summary', ['`createServer((sorov, javob) => ...)`; `javob.end` shart.', 'Marshrut — regex + metod; tana — oqim, hajmi cheklangan.', 'Kutilgan xato 4xx, kutilmagani 500 tafsilotsiz.', 'Freymvork shu ishlarni tayyor beradi.']),
        ],
        "exercises": [('Server yaratuvchi funksiya (node:http)?', ['createServer', 'createServer()']), ('Javobni tugatuvchi metod?', ['end', 'javob.end', 'end()']), ("Tana juda katta bo'lsa holat kodi?", ['413'])],
        "quiz": [('`end()` chaqirilmasa?', ['Mijoz kutib qoladi', "Bo'sh javob", 'Xato', 'Server yopiladi'], 'Osilib qoladi.'), ('500 da nima yuboriladi?', ['Umumiy xabar', "To'liq xato", 'Stack trace', 'Parol'], 'Sizmasin.'), ("Yo'l bor, metod yo'q?", ['405', '404', '400', '500'], 'Method Not Allowed.'), ('Tana qanday keladi?', ["Oqim bo'laklarida", 'Bir satrda', 'Faylda', "Cookie'da"], 'for await.'), ('Hajm chegarasi nega?', ["Xotira to'lmasin", 'Tezlik', 'Chiroyli', 'Majburiy'], 'Hujum.'), ('Port 0?', ["Bo'sh portni tizim tanlaydi", 'Xato', '80', 'Yopiq'], 'Sinov.')],
    },
]

HOMEWORK = ["1) `mini.mjs` ga `DELETE`, `PUT` va statik fayl berish (xavfsiz yo'l bilan) qo'shing.", "2) Oraliq qatlam (middleware): har so'rov vaqti jurnalga yozilsin.", "3) Shu API'ni Express'da qayta yozib, solishtiring."]

EXTRA = [("So'rov metodi?", ['sorov.method', 'sorov.type', 'sorov.verb', 'javob.method'], 'GET/POST.'), ('Buzuq JSON?', ['400', '200', '500', '404'], 'Mijoz xatosi.'), ('Yangi yaratildi?', ['201', '200', '204', '301'], 'Created.'), ('Tekshiruv xatosi?', ['422', '404', '500', '302'], "Noto'g'ri qiymat."), ('Express nima?', ['Node freymvorki', 'Baza', 'Brauzer', 'Til'], 'Marshrutlar.')]
