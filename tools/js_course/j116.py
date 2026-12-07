"""116-mavzu: Sahifa yuklanishi.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 116,
    "group": "Yuklanish va kuzatish",
    "title": "Sahifa yuklanishi",
    "emoji": "⏳",
    "description": "DOMContentLoaded, load, beforeunload, visibilitychange; skriptlar: defer, async, dinamik yuklash, onload va onerror."
}

LESSONS = [
    {
        "id": "116.1",
        "title": 'Yuklanish hodisalari',
        "body": [
            ('p', "Sahifa bir zumda paydo bo'lmaydi: avval HTML o'qiladi, keyin rasmlar, stillar yuklanadi. JavaScript qaysi bosqichda ishlashini bilish kerak — element hali **yo'q** bo'lsa, uni topib bo'lmaydi."),
            ('life', "Restoran ochilishi: avval stol-stullar qo'yiladi (DOM tayyor), keyin taomlar keladi (rasmlar). Mijozni o'tqazish uchun stollar yetarli — taomni kutish shart emas."),
            ('table', [['Hodisa', 'Qachon'], ['`DOMContentLoaded` (document)', "HTML o'qib bo'lindi, DOM tayyor. Rasmlar hali bo'lmasligi mumkin"], ['`load` (window)', 'Rasm va stillar bilan hammasi yuklandi'], ['`beforeunload` (window)', "Chiqib ketmoqda — saqlanmaganini so'rash mumkin"], ['`visibilitychange` (document)', "Boshqa oynaga o'tdi yoki qaytdi"]]),
            ("code", {
                "files": {'index.html': '''<p>salom</p>'''},
                "code": '''console.log("skript:", document.readyState, document.querySelectorAll("p").length);

document.addEventListener("readystatechange", () => console.log("holat:", document.readyState));
document.addEventListener("DOMContentLoaded", () => console.log("DOMContentLoaded"));
window.addEventListener("load", () => console.log("load"));''',
                "out": '''skript: loading 1
holat: interactive
DOMContentLoaded
holat: complete
load''',
                "lines": [(1, "Skript ishlayotganda holat `loading` — HTML hali to'liq o'qilmagan. `<p>` esa skriptdan yuqorida turgani uchun topildi."), (3, '`readyState` uch xil: `loading` → `interactive` (DOM tayyor) → `complete` (hammasi).'), (4, "Amalda eng ko'p kerak bo'ladigani shu: DOM tayyor, endi elementlarni topsa bo'ladi.")],
            }),
            ('h', 'Skript kechikib kelsa'),
            ('p', "Skript `DOMContentLoaded` dan **keyin** ishga tushsa, hodisani kutish foydasiz — u o'tib ketgan. Universal yordamchi:"),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''function tayyorBolganda(f) {
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", f);
  else f();
}

tayyorBolganda(() => console.log("1: holat", document.readyState));
window.addEventListener("load", () => {
  tayyorBolganda(() => console.log("2: holat", document.readyState));
});''',
                "out": '''1: holat interactive
2: holat complete''',
                "lines": [(2, 'Hali yuklanyapti — kutamiz.'), (3, 'Allaqachon tayyor — darrov bajaramiz. Busiz ikkinchi funksiya hech qachon ishlamasdi.')],
            }),
            ('h', "Chiqishdan oldin va ko'rinmay qolganda"),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''let saqlanmagan = true;

window.addEventListener("beforeunload", (e) => {
  if (saqlanmagan) e.preventDefault();
});
document.addEventListener("visibilitychange", () => {
  console.log("ko'rinish:", document.visibilityState);
  if (document.hidden) navigator.sendBeacon("/api/aks", "vaqt=42");
});

const h = new Event("beforeunload", { cancelable: true });
window.dispatchEvent(h);
console.log("so'raladimi:", h.defaultPrevented, "| hozir:", document.visibilityState);''',
                "out": '''so'raladimi: true | hozir: visible''',
                "lines": [(4, 'Brauzer "Saytdan chiqasizmi?" deb so\'raydi. Matnni o\'zgartirib bo\'lmaydi — firibgarlikdan himoya.'), (8, "`sendBeacon` — sahifa yopilayotganda ham yetib boradigan so'rov. Statistikani `beforeunload` da emas, aynan shu yerda yuborish ishonchli: telefonda ilova shunchaki yopib qo'yiladi."), (11, 'Hodisani taqlid qilib tekshiramiz: standart harakat bekor qilindi, demak oyna chiqadi.')],
            }),
            ('summary', ['`DOMContentLoaded` — DOM tayyor; `load` — hammasi yuklandi.', '`readyState`: loading, interactive, complete.', 'Kechikkan skript uchun `readyState` ni tekshiring.', "`beforeunload` — saqlanmagan ma'lumot; `visibilitychange` + `sendBeacon`."]),
        ],
        "exercises": [("DOM tayyor bo'lganda chiqadigan hodisa?", ['DOMContentLoaded']), ('Yuklanish holati qaysi xossada?', ['document.readyState', 'readyState']), ("Sahifa yopilayotganda ham yetib boradigan so'rov metodi?", ['sendBeacon', 'navigator.sendBeacon'])],
        "quiz": [('Rasmlarni ham kutadigan hodisa?', ['load', 'DOMContentLoaded', 'ready', 'beforeunload'], 'Hammasi.'), ('`readyState` `interactive`?', ['DOM tayyor', 'Rasmlar tayyor', 'Hali yuklanyapti', 'Yopilyapti'], "O'rtadagi."), ("DOMContentLoaded'dan keyin qo'shilgan ishlovchi?", ['Ishlamaydi', 'Darrov ishlaydi', 'Xato', 'Ikki marta'], "O'tib ketgan."), ("`beforeunload` matnini o'zgartirish?", ['Mumkin emas', 'returnValue bilan', 'alert bilan', 'CSS bilan'], 'Himoya.'), ("Boshqa oynaga o'tganini bilish?", ['visibilitychange', 'blur', 'unload', 'scroll'], 'document.hidden.')],
    },
    {
        "id": "116.2",
        "title": 'Skriptlar: defer, async, dinamik',
        "body": [
            ('p', "Oddiy `<script src>` HTML o'qilishini **to'xtatadi**: brauzer skriptni yuklab, bajarib bo'lguncha sahifa kutadi."),
            ('table', [['Yozuv', "HTML'ni to'xtatadimi", 'Qachon bajariladi', 'Tartib'], ['`<script>`', 'Ha', 'Darrov', 'Yozilgan tartibda'], ['`<script defer>`', "Yo'q", "DOM tayyor bo'lgach, `DOMContentLoaded` dan oldin", 'Saqlanadi'], ['`<script async>`', "Yo'q", 'Yuklanishi bilan', 'Kim oldin kelsa'], ['`<script type="module">`', "Yo'q", 'defer kabi', 'Saqlanadi']]),
            ("code", {
                "files": {'bir.js': '''console.log("defer: bir");
''', 'ikki.js': '''console.log("defer: ikki");
''', 'index.html': '''<script defer src="bir.js"></script>
<script defer src="ikki.js"></script>'''},
                "live": False,
                "code": '''console.log("oddiy skript");
document.addEventListener("DOMContentLoaded", () => console.log("DOMContentLoaded"));''',
                "out": '''oddiy skript
defer: bir
defer: ikki
DOMContentLoaded''',
                "lines": [(1, "Fayllar HTML'da yuqorida yozilgan, lekin oddiy skript birinchi ishladi: `defer` lilar DOM tayyor bo'lishini kutdi."), (2, '`defer` skriptlar shu hodisadan **oldin**, yozilgan tartibda bajarildi.')],
            }),
            ('tip', 'Standart tanlov: `<script type="module">` yoki `defer`. `async` — hech kimga bog\'liq bo\'lmagan mustaqil skript uchun (statistika, reklama).'),
            ('h', 'Dinamik yuklash: onload va onerror'),
            ("code", {
                "files": {'kutubxona.js': '''function kop(a, b) {
  return a * b;
}
''', 'index.html': ''''''},
                "live": False,
                "code": '''function skript(manzil) {
  return new Promise((hal, rad) => {
    const s = document.createElement("script");
    s.src = manzil;
    s.onload = () => hal(s);
    s.onerror = () => rad(new Error("yuklanmadi: " + manzil));
    document.head.append(s);
  });
}

skript("kutubxona.js")
  .then(() => console.log("tayyor:", kop(6, 7)))
  .then(() => skript("yoq.js"))
  .catch((x) => console.log(x.message));''',
                "out": '''tayyor: 42
yuklanmadi: yoq.js''',
                "lines": [(5, "`onload` — yuklandi **va bajarildi**. Endi undagi funksiyalarni ishlatsa bo'ladi."), (6, '`onerror` — fayl topilmadi yoki tarmoq uzildi.'), (7, "Hujjatga qo'shilgandagina yuklash boshlanadi."), (13, 'Server 404 qaytardi — `onerror` ishladi.')],
            }),
            ("code", {
                "files": {'belgi.svg': '''<svg xmlns="http://www.w3.org/2000/svg" width="40" height="30"><rect width="40" height="30" fill="green"/></svg>''', 'index.html': ''''''},
                "live": False,
                "code": '''const rasm = new Image();
rasm.onload = () => console.log("o'lchami:", rasm.naturalWidth, rasm.naturalHeight);
rasm.onerror = () => console.log("rasm yuklanmadi");
rasm.src = "belgi.svg";

const buzuq = new Image();
buzuq.onerror = () => {
  console.log("o'rniga zaxira qo'yildi");
};
buzuq.src = "yoq.png";''',
                "out": '''o'lchami: 40 30
o'rniga zaxira qo'yildi''',
                "lines": [(1, "`new Image()` — sahifaga qo'shilmagan rasm. Oldindan yuklab olish uchun qulay."), (4, "Rasm `src` berilishi bilan yuklana boshlaydi — hujjatga qo'shish shart emas (skriptdan farqi)."), (7, "Rasm topilmasa, `onerror` da zaxira rasm yoki matn qo'yiladi.")],
            }),
            ('summary', ["Oddiy `<script>` HTML'ni to'xtatadi; `defer`/`module` — yo'q va tartib saqlanadi.", '`async` — mustaqil skriptlarga.', 'Dinamik skript: `createElement`, `onload`, `onerror`.', 'Rasm `src` berilishi bilan yuklanadi.']),
        ],
        "exercises": [("HTML'ni to'xtatmaydigan va tartibni saqlaydigan atribut?", ['defer']), ('Mustaqil skriptlar uchun atribut?', ['async']), ('Yuklanish xatosi hodisasi?', ['onerror', 'error'])],
        "quiz": [('`async` tartibi?', ['Kim oldin kelsa', 'Yozilgan', 'Teskari', 'Alifbo'], "Kafolat yo'q."), ('`defer` qachon bajariladi?', ["DOM tayyor, DOMContentLoaded'dan oldin", "load'dan keyin", 'Darrov', 'Hech qachon'], 'Oldin.'), ('Dinamik skript qachon yuklanadi?', ["Hujjatga qo'shilganda", "createElement'da", 'src berilganda', "onload'da"], 'append.'), ("`type=module` nimaga o'xshash?", ['defer', 'async', 'oddiy', 'preload'], "To'xtatmaydi."), ('Rasm qachon yuklanadi?', ['src berilganda', "append'da", "load'da", "click'da"], 'Darrov.')],
    },
]

HOMEWORK = ["1) Sahifa ochilishidagi vaqtlarni o'lchang: skript, DOMContentLoaded, load (`performance.now()`).", "2) `skript()` ni kengaytiring: bir manzil ikki marta so'ralsa, bir marta yuklansin (keshlash).", '3) Rasmlar galereyasi: hammasi yuklanguncha "Yuklanmoqda 3/10", yuklanmaganining o\'rniga matn.']

EXTRA = [('DOM tayyor hodisasi?', ['DOMContentLoaded', 'load', 'ready', 'start'], 'document.'), ("HTML'ni to'xtatadi?", ['Oddiy script', 'defer', 'async', 'module'], 'Kutadi.'), ("Oynadan chiqishni so'rash?", ['beforeunload', 'unload', 'close', 'exit'], 'preventDefault.'), ('Kutubxonani dinamik yuklash natijasi?', ['onload', 'onclick', 'onready', 'oninput'], 'Bajarilgach.'), ('Statistika skripti?', ['async', 'defer', 'oddiy', 'module shart'], 'Mustaqil.')]
