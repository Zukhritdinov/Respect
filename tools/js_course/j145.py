"""145-mavzu: 4-loyiha: To'liq stek eslatmalar va yakun.

STYLE = 2. Manbalar: E. Sarrion, 9-bob g'oyasi (o'zbekcha bayon); Node.js hujjatlari. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 145,
    "group": "Loyihalar",
    "title": "4-loyiha: To'liq stek eslatmalar va yakun",
    "emoji": "🏆",
    "description": "Node server + SQLite + brauzer mijozi: versiyali yangilash (409), optimistik ekran, xavfsizlik sarlavhalari, uchidan-uchiga test; kurs yakuni."
}

LESSONS = [
    {
        "id": "145.1",
        "title": 'Server va mijoz',
        "body": [
            ('p', 'Yakuniy loyiha kitobdagi "frontend\'dan backend\'gacha" g\'oyasini takrorlaydi: bitta tilda ham server, ham mijoz. Farqi: hech narsa o\'rnatmaymiz — Node\'ning ichki `http` va `sqlite` modullari yetadi.'),
            ('table', [['Fayl', 'Vazifasi'], ['`server.mjs`', 'API, SQLite, statik fayllar, xavfsizlik sarlavhalari'], ['`app.mjs`', "Mijoz: so'rovlar, optimistik yangilash"], ['`misol.mjs`', "Uchidan-uchiga sinov: haqiqiy server, haqiqiy so'rov"]]),
            ('warn', "`node:sqlite` Node 22 da **tajribaviy** (ogohlantirish chiqadi, kelajakda o'zgarishi mumkin). Haqiqiy loyihada `better-sqlite3` yoki PostgreSQL + `pg` ishlatiladi."),
            ("code", {
                "files": {'server.mjs': 'import { createServer } from "node:http";\nimport { readFile } from "node:fs/promises";\nimport { DatabaseSync } from "node:sqlite";\n\nexport function yarat(yol = ":memory:") {\n  const db = new DatabaseSync(yol);\n  db.exec("CREATE TABLE IF NOT EXISTS eslatma (id INTEGER PRIMARY KEY, matn TEXT NOT NULL, versiya INTEGER NOT NULL DEFAULT 1)");\n  const s = {\n    hammasi: db.prepare("SELECT * FROM eslatma ORDER BY id"),\n    qosh: db.prepare("INSERT INTO eslatma (matn) VALUES (?) RETURNING *"),\n    yangila: db.prepare("UPDATE eslatma SET matn = ?, versiya = versiya + 1 WHERE id = ? AND versiya = ? RETURNING *"),\n    ochir: db.prepare("DELETE FROM eslatma WHERE id = ?"),\n    bitta: db.prepare("SELECT * FROM eslatma WHERE id = ?"),\n  };\n\n  const matnOl = (t) => {\n    const m = typeof t?.matn === "string" ? t.matn.trim() : "";\n    if (!m || m.length > 500) throw { holat: 422, xato: "matn: 1–500 belgi" };\n    return m;\n  };\n\n  async function api(metod, yol, tana) {\n    const id = Number(yol.match(/^\\/api\\/eslatmalar\\/(\\d+)$/)?.[1]);\n    if (yol === "/api/eslatmalar" && metod === "GET") return [200, s.hammasi.all()];\n    if (yol === "/api/eslatmalar" && metod === "POST") return [201, s.qosh.get(matnOl(tana))];\n    if (id && metod === "PUT") {\n      const r = s.yangila.get(matnOl(tana), id, Number(tana.versiya) || 0);\n      if (r) return [200, r];\n      const hozirgi = s.bitta.get(id);\n      throw hozirgi ? { holat: 409, xato: "boshqa joyda o\'zgargan", hozirgi } : { holat: 404, xato: "topilmadi" };\n    }\n    if (id && metod === "DELETE") return s.ochir.run(id).changes ? [204, null] : [404, { xato: "topilmadi" }];\n    throw { holat: 404, xato: "yo\'l topilmadi" };\n  }\n\n  async function tanaOqi(sorov) {\n    let matn = "";\n    for await (const b of sorov) {\n      matn += b;\n      if (matn.length > 50_000) throw { holat: 413, xato: "juda katta" };\n    }\n    if (!matn) return undefined;\n    try {\n      return JSON.parse(matn);\n    } catch {\n      throw { holat: 400, xato: "JSON buzuq" };\n    }\n  }\n\n  const STATIK = { "/": ["sahifa.html", "text/html"], "/app.mjs": ["app.mjs", "text/javascript"] };\n\n  return createServer(async (sorov, javob) => {\n    const yol = new URL(sorov.url, "http://x").pathname;\n    const xavfsizlik = { "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src \'self\'; frame-ancestors \'none\'" };\n    try {\n      if (sorov.method === "GET" && STATIK[yol]) {\n        const [fayl, tur] = STATIK[yol];\n        javob.writeHead(200, { "Content-Type": tur + "; charset=utf-8", ...xavfsizlik });\n        return javob.end(await readFile(fayl));\n      }\n      const [holat, natija] = await api(sorov.method, yol, await tanaOqi(sorov));\n      javob.writeHead(holat, { "Content-Type": "application/json; charset=utf-8", ...xavfsizlik });\n      javob.end(natija === null ? "" : JSON.stringify(natija));\n    } catch (x) {\n      if (!x.holat) console.error(x);\n      const { holat = 500, ...qolgan } = x.holat ? x : { xato: "ichki xato" };\n      javob.writeHead(holat, { "Content-Type": "application/json; charset=utf-8" });\n      javob.end(JSON.stringify(qolgan));\n    }\n  });\n}\n', 'app.mjs': '''export class Mijoz {
  constructor(asos = "", olish = fetch) {
    this.asos = asos;
    this.olish = (...a) => olish(...a);
  }

  async #sorov(metod, yol, tana) {
    const j = await this.olish(this.asos + "/api/eslatmalar" + yol, {
      method: metod,
      headers: tana && { "Content-Type": "application/json" },
      body: tana && JSON.stringify(tana),
      signal: AbortSignal.timeout(10_000),
    });
    if (j.status === 204) return null;
    const natija = await j.json();
    if (!j.ok) throw Object.assign(new Error(natija.xato), { holat: j.status, ...natija });
    return natija;
  }

  hammasi = () => this.#sorov("GET", "");
  qosh = (matn) => this.#sorov("POST", "", { matn });
  yangila = (e, matn) => this.#sorov("PUT", "/" + e.id, { matn, versiya: e.versiya });
  ochir = (id) => this.#sorov("DELETE", "/" + id);
}

/** Avval ekranda o'zgartiradi, server rad etsa — qaytaradi. */
export async function optimistik(royxat, e, matn, mijoz) {
  const eski = e.matn;
  e.matn = matn;
  try {
    Object.assign(e, await mijoz.yangila(e, matn));
    return "saqlandi";
  } catch (x) {
    if (x.holat === 409) Object.assign(e, x.hozirgi);
    else e.matn = eski;
    return x.message;
  }
}
''', 'sahifa.html': '''<!doctype html>
<html lang="uz">
<meta charset="utf-8">
<title>Eslatmalar</title>
<h1>Eslatmalar</h1>
<script type="module" src="/app.mjs"></script>
</html>
'''},
                "code": '''import assert from "node:assert/strict";
import { yarat } from "./server.mjs";
import { Mijoz, optimistik } from "./app.mjs";

const server = yarat();
await new Promise((r) => server.listen(0, r));
const asos = "http://127.0.0.1:" + server.address().port;
const m = new Mijoz(asos);

const a = await m.qosh("  Birinchi ");
await m.qosh("'); DROP TABLE eslatma;--");
console.log((await m.hammasi()).map((e) => e.matn));

const menda = { ...a };
const sizda = { ...a };
console.log(await optimistik([], menda, "men o'zgartirdim", m), menda.versiya);
console.log(await optimistik([], sizda, "siz o'zgartirdingiz", m), "->", sizda.matn, sizda.versiya);
console.log(await optimistik([], sizda, "endi bo'ladi", m), sizda.versiya);
console.log(await optimistik([], sizda, "", m), "->", sizda.matn);

const uzilgan = new Mijoz(asos, async () => { throw new TypeError("tarmoq yo'q"); });
console.log(await optimistik([], sizda, "offlayn", uzilgan), "->", sizda.matn);

await m.ochir(a.id);
await assert.rejects(m.ochir(a.id), { holat: 404 });
await assert.rejects(m.yangila(a, "x"), { holat: 404 });

const xom = (yol, s) => fetch(asos + yol, s).then(async (j) => [j.status, (await j.text()).slice(0, 40)]);
console.log(await xom("/api/eslatmalar", { method: "POST", body: "{buzuq" }));
console.log(await xom("/api/eslatmalar", { method: "POST", body: '"matn"' }));
console.log(await xom("/../server.mjs"), await xom("/server.mjs"));
const bosh = await fetch(asos + "/");
console.log(bosh.status, bosh.headers.get("content-security-policy"), (await bosh.text()).includes("app.mjs"));
server.close();''',
                "out": '''[ 'Birinchi', "'); DROP TABLE eslatma;--" ]
saqlandi 2
boshqa joyda o'zgargan -> men o'zgartirdim 2
saqlandi 3
matn: 1–500 belgi -> endi bo'ladi
tarmoq yo'q -> endi bo'ladi
[ 400, '{"xato":"JSON buzuq"}' ]
[ 422, '{"xato":"matn: 1–500 belgi"}' ]
[ 404, `{"xato":"yo'l topilmadi"}` ] [ 404, `{"xato":"yo'l topilmadi"}` ]
200 default-src 'self'; frame-ancestors 'none' true''',
                "lines": [(5, 'Har test uchun **toza** xotiradagi baza.'), (11, "SQL yozilgan matn — shunchaki matn: so'rov `?` bilan tayyorlangan (SQL injection yo'q)."), (16, 'Ikkalasi bir eslatmani ochgan. Birinchi saqlagan yutdi: versiya 2.'), (17, "Ikkinchisi eski versiya bilan keldi — **409**. Birovning o'zgarishi jimgina yo'qolmadi, ekranda hozirgisi ko'rindi."), (19, "Server rad etdi (bo'sh matn) — ekran **eski** holatga qaytdi."), (22, 'Tarmoq uzilsa ham xuddi shunday.'), (31, "Statik fayllar — faqat ro'yxatdagilar. `server.mjs` ning o'zi berilmaydi.")],
            }),
            ('summary', ['Bitta tilda server va mijoz; ichki modullar yetdi.', "Tayyorlangan so'rov (`?`) — SQL injection yo'q.", "Versiya + 409 — yo'qolgan yangilanish yo'q; optimistik ekran qaytadi.", "Statik fayl — ruxsatlar ro'yxati; CSP sarlavhasi."]),
        ],
        "exercises": [('Versiya mos kelmasa qaytadigan holat kodi?', ['409']), ("SQL'da qiymat o'rniga qo'yiladigan belgi?", ['?']), ("Avval ekranda o'zgartirish usuli nomi?", ['optimistik', 'optimistic', 'optimistik yangilash'])],
        "quiz": [('Versiya maydoni nega?', ["Birovning o'zgarishi yo'qolmasin", 'Tartib', 'Tezlik', 'Kesh'], "Yo'qolgan yangilanish."), ('Optimistik yangilashda server rad etsa?', ['Ekran qaytadi', 'Qoladi', 'reload', 'Xato sahifa'], 'Eski holat.'), ('SQL injection himoyasi?', ["Tayyorlangan so'rov", 'replace', 'try', 'HTTPS'], '?'), ('Statik fayllar?', ["Ruxsatlar ro'yxati", 'Hamma fayl', 'Papka', "URL bo'yicha"], 'server.mjs berilmaydi.'), (':memory: baza?', ['Testda toza baza', 'Tezroq internet', 'Saqlanadi', 'Bulut'], 'Har safar yangi.')],
    },
    {
        "id": "145.2",
        "title": 'Kurs yakuni',
        "body": [
            ('p', "Tabriklaymiz — JavaScript kursining oxiridasiz. Yo'l qanday edi?"),
            ('table', [['Qism', 'Nimani bilasiz'], ['Fundamental, Amaliy', "Til asoslari: o'zgaruvchi, shart, sikl, funksiya, obyekt, massiv"], ['Chuqur', 'Yopilish, prototip, klass, promis, modul, proxy'], ['Brauzer', 'DOM, uslub, koordinata'], ['Hodisalar, Formalar', 'Delegatsiya, pointer, validatsiya'], ['Tarmoq, Saqlash', 'fetch, abort, CORS, WebSocket, IndexedDB'], ['Animatsiya, Veb-komponentlar', 'rAF, custom elements, shadow DOM'], ['Regex va xavfsizlik', 'Qoliplar, XSS, CSP'], ['Node.js, Loyihalar', "Server, testlar, to'rtta to'liq ilova"]]),
            ('h', "O'zingizni tekshiring"),
            ("code", {
                "code": '''async function natija() {
  console.log("a");
  await null;
  console.log("b");
}
const f = ((n) => () => n++)(1);

natija();
console.log("c", f(), f());
Promise.resolve().then(() => console.log("d"));
setTimeout(() => console.log("e"));
console.log([3, 20, 100].sort(), [..."abc"].at(-1), 0.1 + 0.2 === 0.3);''',
                "out": '''a
c 1 2
[ 100, 20, 3 ] c false
b
d
e''',
                "lines": [(3, "`await` dan keyingi qism mikrovazifaga o'tadi (118)."), (6, 'Yopilish: `n` funksiya ichida yashaydi.'), (12, '`sort` satr kabi saralaydi — sonlar uchun `(a, b) => a - b`. Va kasr sonlar aniq emas.')],
            }),
            ('p', 'Har natijani **nega** shunday ekanini tushuntirib bera olsangiz — asoslaringiz mustahkam.'),
            ('h', 'Keyin nima?'),
            ('list', ['**TypeScript** — turlar bilan JavaScript; katta loyihada standart.', '**React** (bu sayt ham unda yozilgan) yoki Vue — komponentli interfeys.', "**FastAPI kursi** — to'liq backend: baza, xavfsizlik, deploy.", "**Git va GitHub** — loyihalaringizni ko'rsatadigan vitrina.", 'Eng muhimi: har hafta bitta **kichik, tugallangan** loyiha.']),
            ('summary', ['145 mavzu: til, brauzer, tarmoq, Node.', 'Natijani oldindan aytish — tushunish belgisi.', 'Keyingi qadam: TypeScript, React, FastAPI, Git.', "Tugallangan kichik loyihalar — eng yaxshi o'qituvchi."]),
        ],
        "exercises": [('Turlar bilan JavaScript tili?', ['TypeScript', 'TS']), ('`[3, 20, 100].sort()` natijasining birinchisi?', ['100']), ('`await` dan keyingi kod qaysi navbatga tushadi?', ['mikrovazifa', 'mikrovazifalar', 'microtask'])],
        "quiz": [('Yuqoridagi misolda "e" qachon?', ['Eng oxirida', 'Birinchi', 'c dan keyin', 'Chiqmaydi'], 'Makrovazifa.'), ('`0.1 + 0.2 === 0.3`?', ['false', 'true', 'Xato', 'NaN'], 'Kasr aniqligi.'), ('`f(), f()`?', ['1 2', '1 1', '2 3', '0 1'], 'n++ oldin qaytaradi.'), ("Bu sayt frontend'i?", ['React', 'Vue', 'jQuery', 'Angular'], 'React + Vite.'), ('Katta loyihada turlar?', ['TypeScript', 'JSON', 'JSX', 'Babel'], 'TS.')],
    },
]

HOMEWORK = ["1) Eslatmalar ilovasiga brauzer sahifasini to'liq yozing (142-mavzu uslubida) va serverga ulang.", "2) Foydalanuvchilar qo'shing: kirish (HttpOnly cookie), har kim o'z eslatmasini ko'rsin.", "3) Yakuniy loyiha: o'zingiz tanlagan mavzuda (kamida: forma, fetch, saqlash, 10 ta test, README)."]

EXTRA = [('409 nima?', ['Ziddiyat', 'Topilmadi', "Ruxsat yo'q", 'Xato server'], 'Conflict.'), ("To'liq stek?", ['Server va mijoz', 'Faqat CSS', "Ko'p til", 'Bulut'], 'Ikkala tomon.'), ('Testda baza?', ['Toza, xotirada', 'Haqiqiy', "Yo'q", 'Fayl'], ':memory:'), ('node:sqlite holati (Node 22)?', ['Tajribaviy', 'Barqaror', "O'chirilgan", 'npm paketi'], 'Ogohlantirish.'), ("O'rganishning eng yaxshi yo'li?", ['Tugallangan kichik loyihalar', "Faqat o'qish", 'Yodlash', 'Video'], 'Amaliyot.')]
