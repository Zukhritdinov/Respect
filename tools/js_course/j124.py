"""124-mavzu: SSE va WebSocket.

STYLE = 2. Manbalar: HTML Standard (SSE, WebSocket); MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 124,
    "group": "Tarmoq",
    "title": "SSE va WebSocket",
    "emoji": "📶",
    "description": "Server o'zi xabar yuborishi: EventSource, WebSocket, qayta ulanish, qachon qaysi biri."
}

LESSONS = [
    {
        "id": "124.1",
        "title": 'Jonli aloqa',
        "body": [
            ('p', "`fetch` — biz so'raymiz, server javob beradi. Chat yoki kurs narxida esa **server o'zi** xabar yuborishi kerak. Ikki yo'l bor: **SSE** (bir tomonlama) va **WebSocket** (ikki tomonlama)."),
            ('table', [['', 'SSE (`EventSource`)', 'WebSocket'], ["Yo'nalish", 'Server → brauzer', 'Ikki tomon'], ['Protokol', 'Oddiy HTTP', '`ws://`, `wss://`'], ['Qayta ulanish', "O'zi", "O'zingiz yozasiz"], ["Ma'lumot", 'Faqat matn', 'Matn va baytlar'], ['Misol', 'Yangiliklar, jarayon foizi, AI javobi', "Chat, o'yin, birga tahrirlash"]]),
            ('h', 'SSE'),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''900'''},
                "live": False,
                "code": '''const oqim = new EventSource("/api/oqim");

oqim.onmessage = (e) => console.log("xabar:", e.data);
oqim.addEventListener("yangi", (e) => console.log("yangi:", JSON.parse(e.data).id));
oqim.addEventListener("tamom", () => {
  oqim.close();
  console.log("yopildi:", oqim.readyState === EventSource.CLOSED);
});''',
                "out": '''xabar: birinchi
yangi: 7
xabar: oxirgi
yopildi: true''',
                "lines": [(3, 'Nomsiz xabarlar (`data: ...`) shu yerga.'), (4, 'Nomli hodisa: serverda `event: yangi`.'), (6, "Yopmasangiz, oqim tugagach brauzer **o'zi qayta ulanadi** va xabarlar boshidan keladi.")],
            }),
            ('h', 'WebSocket'),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''900'''},
                "live": False,
                "code": '''const ws = new WebSocket("ws://" + location.host + "/ws");

ws.onopen = () => {
  console.log("ochildi:", ws.readyState === WebSocket.OPEN);
  ws.send("salom");
  ws.send(JSON.stringify({ tur: "xabar", matn: "qalaysiz" }));
  ws.send("xayr");
};
ws.onmessage = (e) => console.log(e.data);
ws.onerror = () => console.log("xato");
ws.onclose = (e) => console.log("yopildi:", e.code, e.reason);''',
                "out": '''ochildi: true
aks: salom
aks: {"tur":"xabar","matn":"qalaysiz"}
yopildi: 1000 kelishildi''',
                "lines": [(1, "Sahifa `https` bo'lsa, **`wss://`** shart."), (5, "`onopen` dan oldin `send` qilinsa — xato. Yuborish sinxron emas: navbatga qo'yiladi."), (6, "Faqat matn yoki baytlar; obyektni JSON qiling va `tur` maydonini qo'ying."), (11, 'Kod va sabab: 1000 — odatdagi yopilish, 1006 — uzilib qoldi.')],
            }),
            ('h', 'Qayta ulanadigan mijoz'),
            ("code", {
                "code": '''class Ulanish {
  #urinish = 0;
  #toxtadi = false;

  constructor(yarat, { eng = 30_000, kutish = (f, ms) => setTimeout(f, ms) } = {}) {
    Object.assign(this, { yarat, eng, kutish });
    this.ula();
  }

  ula() {
    const ws = this.yarat();
    ws.onopen = () => (this.#urinish = 0);
    ws.onclose = () => {
      if (this.#toxtadi) return;
      const ms = Math.min(1000 * 2 ** this.#urinish++, this.eng);
      console.log("qayta ulanish:", ms, "ms");
      this.kutish(() => this.ula(), ms);
    };
    this.ws = ws;
  }

  toxtat() {
    this.#toxtadi = true;
    this.ws.onclose();
  }
}

let n = 0;
const u = new Ulanish(() => ({}), { eng: 5000, kutish: (f) => n++ < 5 && f() });
for (let i = 0; i < 5; i++) u.ws.onclose();
u.ws.onopen();
u.ws.onclose();
u.toxtat();''',
                "out": '''qayta ulanish: 1000 ms
qayta ulanish: 2000 ms
qayta ulanish: 4000 ms
qayta ulanish: 5000 ms
qayta ulanish: 5000 ms
qayta ulanish: 1000 ms''',
                "lines": [(15, "1, 2, 4... soniya, eng ko'pi 5: server yiqilganda minglab mijoz birdan yopirilmasin. Haqiqatda ustiga biroz **tasodif** qo'shiladi."), (12, 'Ulanish tiklandi — hisob noldan.'), (22, "O'zimiz yopsak, qayta ulanmaydi."), (29, "Haqiqiy `WebSocket` o'rniga soxta obyekt berdik — mantiqni tarmoqsiz sinash uchun (dependency injection).")],
            }),
            ('warn', "WebSocket'da CORS **yo'q**: server `Origin` sarlavhasini o'zi tekshirishi kerak. Tokenni manzilga (`?token=`) qo'ymang — jurnallarda qoladi (FastAPI 108: birinchi xabarda)."),
            ('summary', ["SSE — serverdan oqim, o'zi qayta ulanadi; `close()` ni unutmang.", 'WebSocket — ikki tomonlama; `wss://`, JSON + `tur`.', 'Qayta ulanish: ortib boruvchi kutish + tasodif.', "WS'da `Origin` ni server tekshiradi."]),
        ],
        "exercises": [('SSE uchun brauzer klassi?', ['EventSource']), ('Xavfsiz WebSocket protokoli?', ['wss', 'wss://']), ('Odatdagi yopilish kodi?', ['1000'])],
        "quiz": [('Server → brauzer bir tomonlama?', ['SSE', 'WebSocket shart', 'fetch POST', 'FormData'], 'Oddiy.'), ('SSE uzilsa?', ["O'zi qayta ulanadi", 'Yopiladi', 'Xato', 'Sahifa yangilanadi'], 'Avtomatik.'), ("`ws.send` onopen'dan oldin?", ['Xato', 'Kutadi', 'Yuboradi', 'Yopiladi'], 'CONNECTING.'), ('WS va CORS?', ["CORS yo'q", 'Bor', 'Faqat wss', 'Preflight'], 'Origin tekshiruvi.'), ('Qayta ulanishda nega kutish ortadi?', ["Serverni bosib qo'ymaslik", 'Chiroyli', 'Majburiy', 'Tezlik'], 'backoff.'), ('Token qayerda yuborilmasin?', ['Manzilda', 'Birinchi xabarda', "Cookie'da", 'Sarlavhada'], 'Jurnal.')],
    },
]

HOMEWORK = ["1) SSE bilan uzoq ish jarayoni foizini ko'rsating (FastAPI StreamingResponse).", '2) Oddiy chat: WebSocket + qayta ulanish + "ulanmagan" belgisi.', "3) Uzilganda yozilgan xabarlarni navbatga qo'yib, ulanganda yuboring."]

EXTRA = [('Ikki tomonlama?', ['WebSocket', 'SSE', 'fetch', 'cookie'], 'Chat.'), ("SSE ma'lumoti?", ['Matn', 'Bayt', 'Fayl', 'DOM'], 'data:'), ('1006 kodi?', ['Uzilib qoldi', 'Odatdagi', 'Xato token', 'Vaqt'], 'Noodatiy.'), ('https sahifada ws://?', ['Bloklanadi', 'Ishlaydi', 'Tezroq', 'Kesh'], 'wss kerak.'), ("AI javobini bo'lib ko'rsatish?", ['SSE/oqim', 'alert', 'IndexedDB', 'Worker'], 'Bir tomonlama.')]
