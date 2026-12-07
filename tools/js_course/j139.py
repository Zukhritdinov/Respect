"""139-mavzu: Node.js: modullar va fayllar.

STYLE = 2. Manbalar: Node.js hujjatlari; E. Sarrion, JavaScript from Frontend to Backend, 6-bob (o'zbekcha bayon). Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 139,
    "group": "Amaliyot va Node.js",
    "title": "Node.js: modullar va fayllar",
    "emoji": "🟢",
    "description": "Node nima, ESM va CommonJS, ichki modullar, fs, path, process, npm va package.json."
}

LESSONS = [
    {
        "id": "139.1",
        "title": 'Node asoslari',
        "body": [
            ('p', "**Node.js** — JavaScript'ni brauzersiz ishga tushiradi: server, buyruq qatori dasturlari, yig'uvchi vositalar (Vite ham Node'da ishlaydi). `document`, `window` **yo'q**, o'rniga fayl, tarmoq, jarayon bilan ishlash bor."),
            ('life', "Brauzer — akvarium: baliq (kod) xavfsiz, lekin tashqariga chiqolmaydi. Node — ochiq daryo: imkoniyat ko'p, ehtiyotkorlik ham."),
            ('h', 'Uch turdagi modul'),
            ("code", {
                "files": {'mat.mjs': '''export const PI = 3.14;
export const qosh = (a, b) => a + b;
''', 'eski.cjs': '''function kopaytir(a, b) {
  return a * b;
}
module.exports = { kopaytir };
''', 'salom.txt': '''Salom, Node!
'''},
                "code": '''import { readFileSync } from "node:fs";
import { qosh, PI } from "./mat.mjs";
import eski from "./eski.cjs";

console.log(qosh(2, 3), PI, eski.kopaytir(2, 3));
console.log(readFileSync("salom.txt", "utf8").trim());
console.log(import.meta.url.endsWith("misol.mjs"), typeof document);''',
                "out": '''5 3.14 6
Salom, Node!
true undefined''',
                "lines": [(1, "**Ichki** modul — `node:` old qo'shimchasi bilan: npm paketi bilan adashmaydi."), (2, "**O'zimizniki** — `./` va kengaytma **shart** (brauzerdagi kabi)."), (3, "Eski uslub (CommonJS): `module.exports` / `require`. Kitoblarda ko'p uchraydi; yangi kodda — `import`."), (7, "Joriy fayl manzili; DOM yo'q.")],
            }),
            ('h', "Fayllar va yo'llar"),
            ("code", {
                "code": 'import { readFile, writeFile, mkdir, readdir, rm } from "node:fs/promises";\nimport { join, extname, basename, resolve, sep } from "node:path";\n\nawait mkdir("data/rasm", { recursive: true });\nawait writeFile("data/a.json", JSON.stringify({ son: 1 }));\nawait writeFile("data/b.txt", "bir\\nikki\\n");\nconsole.log((await readdir("data")).sort());\n\nconst obyekt = JSON.parse(await readFile("data/a.json", "utf8"));\nconsole.log(obyekt.son + 1);\n\nconsole.log(extname("foto.tar.gz"), basename("/uy/foto.png", ".png"), join("a", "..", "b").replaceAll(sep, "/"));\n\nconst asos = resolve("data");\nconst xavfsiz = (nom) => resolve(asos, nom).startsWith(asos + sep);\nconsole.log(xavfsiz("a.json"), xavfsiz("../sir.txt"));\n\nawait readFile("yoq.txt").catch((x) => console.log(x.code));\nawait rm("data", { recursive: true });',
                "out": '''[ 'a.json', 'b.txt', 'rasm' ]
2
.gz foto b
true false
ENOENT''',
                "lines": [(1, "`fs/promises` — kutishda dasturni **to'xtatmaydi**. `readFileSync` esa serverda hammani kuttiradi."), (7, 'Tartib kafolatlanmagan — saralab olamiz.'), (12, "Yo'lni qo'lda `+` bilan ulamang: Windows'da `\\`, Linux'da `/`."), (15, 'Foydalanuvchi bergan fayl nomi papkadan **chiqib ketmasin** (path traversal).'), (18, "Xato turi `code` da: `ENOENT` — fayl yo'q.")],
            }),
            ('h', 'process: muhit va argumentlar'),
            ("code", {
                "code": '''import { parseArgs } from "node:util";

const { values, positionals } = parseArgs({
  args: ["salom", "--til", "uz", "-k"],
  options: { til: { type: "string" }, katta: { type: "boolean", short: "k" } },
  allowPositionals: true,
});
console.log(values.til, values.katta, positionals);

console.log(process.env.YOQ ?? "standart", process.argv.length >= 2);
process.on("exit", (kod) => console.log("chiqish kodi:", kod));
process.exitCode = 0;''',
                "out": '''uz true [ 'salom' ]
standart true
chiqish kodi: 0''',
                "lines": [(3, "Buyruq qatorini o'zimiz bo'laklamaymiz. Haqiqiy dasturda `args` yozilmaydi — o'zi oladi."), (10, 'Maxfiy kalitlar koddan emas, **muhitdan** (`process.env`) olinadi.'), (12, "`process.exit()` o'rniga `exitCode`: yozilayotgan fayl uzilib qolmaydi.")],
            }),
            ('h', 'npm va package.json'),
            ('shell', 'npm init -y\nnpm install express\nnpm install -D vite\nnpm run dev\nnpx cowsay salom'),
            ('table', [['Narsa', 'Vazifasi'], ['`dependencies`', 'Dasturga kerak'], ['`devDependencies`', 'Faqat ishlab chiqishda'], ['`scripts`', '`npm run nom` buyruqlari'], ['`"type": "module"`', '`.js` fayllar ESM'], ['`package-lock.json`', "Aniq versiyalar — git'ga qo'shiladi; serverda `npm ci`"], ['`^1.2.3`', "1.x ichida yangilansa bo'ladi; `~1.2.3` — 1.2.x"]]),
            ('summary', ["Node — brauzersiz JS; DOM yo'q, fs/tarmoq bor.", '`node:` ichki modul, `./fayl.mjs`, npm paketi; ESM va CommonJS.', "`fs/promises`, `path`; foydalanuvchi yo'lini tekshiring.", '`process.env`, `parseArgs`, `package.json`.']),
        ],
        "exercises": [("Ichki modul old qo'shimchasi?", ['node:']), ("Fayl yo'q xatosi kodi?", ['ENOENT']), ('Eski modul tizimida eksport: `module.____`', ['exports'])],
        "quiz": [("Node'da `document`?", ["Yo'q", 'Bor', 'Faqat Windows', 'import qilinadi'], 'Server.'), ('Serverda `readFileSync`?', ['Hammani kuttiradi', 'Tezroq', 'Majburiy', 'Xato'], 'Bloklaydi.'), ('`"type": "module"`?', ['.js — ESM', 'TypeScript', 'CommonJS', 'Test'], 'import.'), ('Maxfiy kalit?', ['process.env', 'Kodda', 'package.json', 'README'], 'Muhit.'), ('Path traversal?', ['Papkadan chiqib ketish', "Sekin yo'l", 'Xato kengaytma', 'Arxiv'], '../'), ("package-lock.json git'da?", ['Ha', "Yo'q", "Faqat CI'da", 'Farqsiz'], 'Aniq versiya.')],
    },
]

HOMEWORK = ["1) Papkadagi `.md` fayllarni sanab, so'zlar sonini chiqaruvchi dastur (`parseArgs` bilan).", "2) Fayl nomlarini tartiblovchi (`IMG_1.jpg` → `2026-11-26_1.jpg`), `--sinov` rejimi bilan (hech narsa o'zgartirmaydi).", '3) CSV → JSON aylantirgich: katta fayl uchun `readline` bilan qatorma-qator.']

EXTRA = [('Asinxron fayl moduli?', ['node:fs/promises', 'node:file', 'fs-sync', 'io'], 'Promis.'), ("Yo'l ulash?", ['path.join', '+', 'concat', 'URL'], 'OT farqi.'), ('devDependencies misoli?', ['vite', 'express', 'mongoose', 'pg'], 'Ishlab chiqish.'), ("Serverda o'rnatish?", ['npm ci', 'npm update', 'npm init', 'npx'], "Lock bo'yicha."), ('CommonJS import?', ['require', 'import', 'include', 'using'], 'Eski.')]
