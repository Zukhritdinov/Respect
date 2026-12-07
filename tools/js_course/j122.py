"""122-mavzu: So'rovni bekor qilish va jarayon.

STYLE = 2. Manbalar: DOM Standard (AbortController); MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 122,
    "group": "Tarmoq",
    "title": "So'rovni bekor qilish va jarayon",
    "emoji": "⏹️",
    "description": "AbortController, AbortSignal.timeout, oqim bilan yuklash foizi, eskirgan javoblar muammosi."
}

LESSONS = [
    {
        "id": "122.1",
        "title": 'Abort va progress',
        "body": [
            ('p', "Foydalanuvchi boshqa sahifaga o'tdi yoki yangi so'z yozdi — eski so'rov kerak emas. `AbortController` uni to'xtatadi."),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''1500'''},
                "live": False,
                "code": '''const b = new AbortController();
setTimeout(() => b.abort(), 100);

await fetch("/api/sekin", { signal: b.signal })
  .catch((x) => console.log(x.name));

await fetch("/api/sekin", { signal: AbortSignal.timeout(100) })
  .catch((x) => console.log(x.name));''',
                "out": '''AbortError
TimeoutError''',
                "lines": [(2, '100 ms dan keyin bekor qilamiz (server 1,5 soniya kutadi).'), (4, "Signal so'rovga bog'landi. Bitta signal bir nechta so'rovni ham to'xtatadi."), (5, '`AbortError` — bu xato emas, **bizning qarorimiz**: foydalanuvchiga "xato" deb ko\'rsatmang.'), (7, "Tayyor vaqt chegarasi. Xato nomi boshqa: `TimeoutError` — buni ko'rsatsa bo'ladi.")],
            }),
            ('h', 'Eskirgan javob muammosi'),
            ('p', '"o" deb so\'radik — sekin keldi, "olma" deb so\'radik — tez keldi. Keyin "o" ning javobi kelib, to\'g\'ri natijani **bosib** ketadi. Yechim: yangi so\'rovda eskisini bekor qilish.'),
            ("code", {
                "code": '''const server = (s, ms, signal) => new Promise((hal, rad) => {
  const t = setTimeout(() => hal("natija: " + s), ms);
  signal?.addEventListener("abort", () => {
    clearTimeout(t);
    rad(signal.reason);
  });
});

let ekran = "";
let oldingi;

async function xavfsizQidir(s, ms) {
  oldingi?.abort();
  oldingi = new AbortController();
  try {
    ekran = await server(s, ms, oldingi.signal);
  } catch (x) {
    if (x.name !== "AbortError") throw x;
  }
}
async function xatoQidir(s, ms) {
  ekran = await server(s, ms);
}

for (const qidir of [xatoQidir, xavfsizQidir]) {
  await Promise.all([qidir("o", 60), qidir("olma", 20)]);
  console.log(qidir.name, "->", ekran);
}''',
                "out": '''xatoQidir -> natija: o
xavfsizQidir -> natija: olma''',
                "lines": [(5, "O'z asinxron funksiyangizni ham bekor qilinadigan qilsa bo'ladi: `signal` ni tinglang."), (13, "Yangi so'rov — eskisi bekor."), (18, "Bekor qilish xatosini jimgina yutamiz, boshqasini — yo'q."), (27, 'Xato variantda ekranda eski "o" qoldi, xavfsizida — "olma".')],
            }),
            ('h', 'Yuklash foizi'),
            ("code", {
                "files": {'index.html': '''<progress></progress>'''},
                "live": False,
                "code": '''const javob = await fetch("/api/matn");
const jami = +javob.headers.get("content-length");
const bolaklar = [];
let keldi = 0;

for await (const b of javob.body) {
  keldi += b.length;
  bolaklar.push(b);
  document.querySelector("progress").value = keldi / jami;
}
const matn = await new Blob(bolaklar).text();
console.log(keldi === jami, matn.length, document.querySelector("progress").value);''',
                "out": '''true 12000 1''',
                "lines": [(2, 'Umumiy hajm. Server aytmasligi yoki siqilgan bo\'lishi mumkin — unda foiz emas, "keldi" ni ko\'rsating.'), (6, "`body` — oqim: bo'laklar (`Uint8Array`) kelishi bilan o'qiymiz."), (11, "Bo'laklarni yig'ib, matnga aylantirdik.")],
            }),
            ('tip', 'Yuborish (upload) foizi uchun `fetch` hali noqulay — eski `XMLHttpRequest` da `xhr.upload.onprogress` bor.'),
            ('summary', ['`AbortController` + `{signal}`; `AbortSignal.timeout(ms)`.', "`AbortError` — ko'rsatilmaydi, `TimeoutError` — ko'rsatiladi.", "Yangi qidiruvda eski so'rovni bekor qiling.", 'Foiz: `body` oqimi + `content-length`.']),
        ],
        "exercises": [("So'rovni bekor qiluvchi klass?", ['AbortController']), ('Tayyor vaqt chegarasi: `AbortSignal.____(ms)`', ['timeout']), ('Bekor qilingandagi xato nomi?', ['AbortError'])],
        "quiz": [('Eskirgan javob nima?', ["Oldingi so'rov keyin kelib bosib ketadi", 'Keshdan kelgan', '404', "Bo'sh"], 'Poyga.'), ("Bitta signal nechta so'rovga?", ['Istagancha', '1', '2', '0'], "Hammasi to'xtaydi."), ('`AbortError` ni foydalanuvchiga?', ["Ko'rsatilmaydi", "Ko'rsatiladi", 'alert', 'reload'], 'Qarorimiz.'), ('`javob.body`?', ['Oqim', 'Satr', 'Obyekt', 'Blob'], "Bo'laklar."), ("`content-length` yo'q bo'lsa?", ["Foiz emas, keldi ko'rsatiladi", 'Xato', '0', 'Bekor'], "Noma'lum."), ('Upload foizi?', ['XMLHttpRequest', 'fetch', 'FormData', 'Worker'], 'upload.onprogress.')],
    },
]

HOMEWORK = ['1) Qidiruv: debounce + bekor qilish + "topilmadi".', '2) Katta fayl yuklash oynasi: foiz, tezlik, "Bekor qilish".', "3) Komponent yopilganda (`remove`) uning hamma so'rovi va ishlovchilarini bitta signal bilan to'xtating."]

EXTRA = [('Bekor qilish?', ['controller.abort()', 'fetch.stop()', 'return', 'clearTimeout'], 'Signal.'), ('Ishlovchilarni ham signal bilan?', ['Ha', "Yo'q", 'Faqat click', 'Faqat fetch'], '106.'), ('Timeout xatosi?', ['TimeoutError', 'AbortError', 'TypeError', 'RangeError'], 'Nom.'), ("Oqimni o'qish?", ['for await', 'for in', 'map', 'while(body)'], 'Asinxron iterator.'), ('Poyga yechimi?', ['Eskisini bekor qilish', 'Kutish', 'Takrorlash', 'Worker'], 'abort.')]
