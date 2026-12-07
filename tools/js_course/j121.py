"""121-mavzu: FormData va fayllar yuborish.

STYLE = 2. Manbalar: File API; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 121,
    "group": "Tarmoq",
    "title": "FormData va fayllar yuborish",
    "emoji": "📎",
    "description": "Blob va File, fayl tanlash va tekshirish, FormData bilan yuborish, oldindan ko'rish, yuklab berish."
}

LESSONS = [
    {
        "id": "121.1",
        "title": 'Fayllar',
        "body": [
            ('p', "`Blob` — ikkilik ma'lumot bo'lagi (turi va hajmi bor). `File` — nomi ham bor Blob: foydalanuvchi tanlagan fayl."),
            ("code", {
                "code": 'const f = new File(["ism,yosh\\nAli,20\\n"], "odamlar.csv", { type: "text/csv" });\nconsole.log(f.name, f.type, f.size, f instanceof Blob);\nconsole.log(JSON.stringify(await f.text()));\nconsole.log(await f.slice(0, 3).text());\n\nconst b = new Blob(["salom"], { type: "text/plain" });\nconsole.log([...new Uint8Array(await b.arrayBuffer())]);',
                "out": 'odamlar.csv text/csv 16 true\n"ism,yosh\\nAli,20\\n"\nism\n[ 115, 97, 108, 111, 109 ]',
                "lines": [(1, 'Sinov uchun faylni koddan yasadik. Aslida u `<input type="file">` dan keladi.'), (2, "`size` — **baytlarda**. `o'` kabi belgilar 1 baytdan ko'p bo'lishi mumkin."), (3, '`text()` — matn, `arrayBuffer()` — baytlar. Ikkalasi ham promis.'), (4, "Katta faylning faqat boshini o'qish.")],
            }),
            ('h', 'Tanlash, tekshirish, yuborish'),
            ("code", {
                "files": {'index.html': '''<form>
  <input name="izoh" value="rasmlarim">
  <input name="rasm" type="file" accept="image/*" multiple>
  <button>Yubor</button>
</form>'''},
                "live": False,
                "code": '''const forma = document.forms[0];

function xato(f) {
  if (!["image/png", "image/jpeg"].includes(f.type)) return `${f.name}: faqat rasm`;
  if (f.size > 1_000_000) return `${f.name}: 1 MB dan katta`;
  return null;
}

forma.addEventListener("submit", async (e) => {
  e.preventDefault();
  const fayllar = [...forma.elements.rasm.files];
  const xatolar = fayllar.map(xato).filter(Boolean);
  if (xatolar.length) return console.log(xatolar);

  const javob = await fetch("/api/fayl", { method: "POST", body: new FormData(forma) });
  console.log(await javob.json());
});

function tanla(...nomlar) {
  const d = new DataTransfer();
  for (const [nom, tur] of nomlar) d.items.add(new File(["..."], nom, { type: tur }));
  forma.elements.rasm.files = d.files;
  forma.requestSubmit();
}
tanla(["uy.png", "image/png"], ["virus.exe", "application/x-msdownload"]);
tanla(["uy.png", "image/png"], ["bog.jpg", "image/jpeg"]);''',
                "out": '''["virus.exe: faqat rasm"]
{tur: "multipart/form-data", nomlar: ["izoh", "rasm", "uy.png", "rasm", "bog.jpg"], fayllar: ["uy.png", "bog.jpg"]}''',
                "lines": [(4, "`type` fayl **kengaytmasidan** olinadi — uni soxtalashtirish oson. Server mazmunni o'zi tekshirishi shart (FastAPI 45)."), (11, '`files` — `FileList`, massivga aylantirdik.'), (15, "`FormData` yuborilsa, `Content-Type` ni **yozmang**: brauzer `multipart/form-data` va chegara satrini o'zi qo'yadi."), (22, "Sinov uchun fayl tanlashni taqlid qildik (foydalanuvchi o'zi tanlaydi).")],
            }),
            ('h', "Oldindan ko'rish"),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''function korsat(fayl) {
  const manzil = URL.createObjectURL(fayl);
  const rasm = new Image();
  rasm.onload = () => {
    console.log("ko'rindi:", rasm.naturalWidth, "x", rasm.naturalHeight);
    URL.revokeObjectURL(manzil);
  };
  rasm.onerror = () => console.log("bu rasm emas");
  rasm.src = manzil;
  document.body.append(rasm);
  return manzil.slice(0, 5);
}

const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="60" height="40"/>';
console.log(korsat(new Blob([svg], { type: "image/svg+xml" })));
korsat(new Blob(["salom"], { type: "image/png" }));''',
                "out": '''blob:
ko'rindi: 60 x 40
bu rasm emas''',
                "lines": [(2, "Faylga vaqtinchalik manzil (`blob:...`) — serverga yubormay ko'rsatamiz."), (6, "Kerak bo'lmagach, xotirani bo'shatamiz."), (16, 'Turi "png" deb yozilgan, lekin ichi matn — brauzer rasm sifatida ocholmadi. `type` ga ishonmaslikning dalili.')],
            }),
            ('h', 'Foydalanuvchiga fayl yuklab berish'),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": 'function yuklabBer(matn, nom, tur = "text/plain") {\n  const manzil = URL.createObjectURL(new Blob([matn], { type: tur }));\n  const a = Object.assign(document.createElement("a"), { href: manzil, download: nom });\n  a.click();\n  setTimeout(() => URL.revokeObjectURL(manzil), 1000);\n  return a.download;\n}\n\nconst csv = "\\ufeff" + [["ism", "baho"], ["Ali", 5]].map((q) => q.join(",")).join("\\n");\nconsole.log(yuklabBer(csv, "baholar.csv", "text/csv"), csv.length);',
                "out": '''baholar.csv 15''',
                "lines": [(3, "`download` atributi — brauzer o'tmaydi, saqlaydi."), (9, "Boshidagi `\\ufeff` (BOM) bo'lsa, Excel o'zbekcha harflarni to'g'ri ochadi.")],
            }),
            ('summary', ['`File` — nomli `Blob`: `name`, `type`, `size`, `text()`, `arrayBuffer()`.', '`FormData` yuborganda `Content-Type` yozilmaydi.', "`URL.createObjectURL` — ko'rish va yuklab berish; `revoke` bilan bo'shating.", '`type` va hajm tekshiruvi — qulaylik, server qayta tekshiradi.']),
        ],
        "exercises": [('Faylga vaqtinchalik manzil: `URL.____`', ['createObjectURL', 'createObjectURL()']), ('Fayl hajmi (bayt) xossasi?', ['size']), ("Tanlangan fayllar xossasi (input'da)?", ['files'])],
        "quiz": [('`FormData` bilan Content-Type?', ['Yozilmaydi', 'application/json', "multipart qo'lda", 'text/plain'], 'Chegara.'), ('`File` va `Blob`?', ['File — nomli Blob', 'Bir xil', 'Blob — nomli File', 'Aloqasiz'], 'Meros.'), ("`f.type` ga ishonsa bo'ladimi?", ["Yo'q", 'Ha', 'Faqat rasmda', "HTTPS'da"], 'Kengaytmadan.'), ('`revokeObjectURL` nega?', ['Xotira', 'Tezlik', 'Xavfsizlik', 'Majburiy emas'], "Bo'shatish."), ('Fayl yuklab berish?', ['a[download] + click', 'window.save', 'fetch', 'alert'], 'Havola.'), ('Excel uchun BOM?', ["O'zbekcha harflar to'g'ri ochiladi", 'Tezlik', 'Rang', 'Majburiy'], 'UTF-8 belgisi.')],
    },
]

HOMEWORK = ["1) Rasm yuklash oynasi: sudrab tashlash (drop), oldindan ko'rish, o'chirish, tekshiruv.", "2) Brauzerda CSV fayl o'qib, jadval ko'rsating va o'rtachasini hisoblang.", "3) Formani JSON fayl qilib yuklab berish va qaytadan o'qib to'ldirish."]

EXTRA = [("Ikkilik ma'lumot?", ['Blob', 'String', 'Map', 'Date'], "Bo'lak."), ("Fayl matnini o'qish?", ['await f.text()', 'f.value', 'f.read', 'JSON.parse(f)'], 'Promis.'), ("Ko'rsatish manzili?", ['blob:', 'http:', 'file:', 'data: shart'], 'createObjectURL.'), ("Ko'p fayl tanlash atributi?", ['multiple', 'many', 'files', 'list'], 'multiple.'), ('Fayl haqiqiy turini kim tekshiradi?', ['Server', 'Brauzer', 'CSS', 'Foydalanuvchi'], 'Mazmun.')]
