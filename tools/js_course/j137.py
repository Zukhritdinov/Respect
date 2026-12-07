"""137-mavzu: Sahifa xavfsizligi.

STYLE = 2. Manbalar: OWASP XSS/Clickjacking; CSP3; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 137,
    "group": "Regex va xavfsizlik",
    "title": "Sahifa xavfsizligi",
    "emoji": "🔐",
    "description": "XSS va himoya, CSP, iframe va sandbox, postMessage, clickjacking, bog'liqliklar."
}

LESSONS = [
    {
        "id": "137.1",
        "title": 'XSS va ichki oynalar',
        "body": [
            ('p', "**XSS** — begona kod sizning sahifangizda bajarilishi. Masalan, sharhga yozilgan `<img onerror=...>` boshqa o'quvchining brauzerida ishlaydi va uning nomidan so'rov yuboradi."),
            ('life', "E'lonlar taxtasiga kimdir qog'oz ilib ketdi. Siz uni e'lon deb o'qiysiz — zarari yo'q. Lekin **buyruq** deb bajarsangiz — tamom. Matn matnligicha qolishi kerak."),
            ("code", {
                "files": {'index.html': '''<p id="xato"></p>
<p id="togri"></p>''', '__kutish': '''900'''},
                "code": '''const sharh = `<img src="x" onerror="console.log('XSS! begona kod ishladi')">Zo'r kitob`;

document.querySelector("#xato").innerHTML = sharh;
document.querySelector("#togri").textContent = sharh;

setTimeout(() => {
  console.log(document.querySelector("#xato img") !== null, document.querySelector("#togri img") === null);
}, 200);''',
                "out": '''XSS! begona kod ishladi
true true''',
                "lines": [(1, 'Foydalanuvchi yozgan "sharh".'), (3, "`innerHTML` uni **HTML** deb o'qidi: rasm topilmadi, `onerror` ishladi — begona kod bajarildi."), (4, '`textContent` — matn. Teglar shunchaki yozuv.')],
            }),
            ('table', [['Xavfli', "O'rniga"], ['`el.innerHTML = matn`', '`el.textContent = matn` yoki `template`'], ['`a.href = foydalanuvchi`', 'Protokolni tekshirish (quyida)'], ['`eval(matn)`, `setTimeout("matn")`', 'Funksiya'], ['`document.write`', 'DOM metodlari'], ["HTML kerak bo'lsa", 'DOMPurify kabi tozalovchi']]),
            ("code", {
                "code": 'function xavfsizHavola(matn) {\n  if (!URL.canParse(matn, "https://dars.uz")) return "#";\n  const u = new URL(matn, "https://dars.uz");\n  return ["https:", "http:", "mailto:"].includes(u.protocol) ? u.href : "#";\n}\nfor (const h of ["https://a.uz", "/kitob", "javascript:alert(1)", " JAVA\\nscript:alert(1)", "data:text/html,x"]) {\n  console.log(JSON.stringify(h).padEnd(28), xavfsizHavola(h));\n}',
                "out": '"https://a.uz"               https://a.uz/\n"/kitob"                     https://dars.uz/kitob\n"javascript:alert(1)"        #\n" JAVA\\nscript:alert(1)"     #\n"data:text/html,x"           #',
                "lines": [(4, 'Ruxsat etilganlar ro\'yxati. "javascript: bilan boshlanmasin" degan tekshiruv **yetmaydi**: katta harf, yangi qator bilan aldab o\'tiladi (to\'rtinchi misol).')],
            }),
            ('h', 'CSP — ikkinchi qatlam'),
            ("code", {
                "files": {'index.html': '''<div id="q"></div>''', '__kutish': '''1200'''},
                "live": False,
                "code": '''setTimeout(() => {
  const s = document.createElement("script");
  s.textContent = "console.log('begona skript ishladi')";
  document.body.append(s);
  document.querySelector("#q").innerHTML = '<img src="x" onerror="console.log(1)">';
}, 50);
document.addEventListener("securitypolicyviolation", (e) => console.log("bloklandi:", e.effectiveDirective));
const meta = document.createElement("meta");
meta.httpEquiv = "Content-Security-Policy";
meta.content = "script-src 'self'";
document.head.append(meta);''',
                "out": '''bloklandi: script-src-elem
bloklandi: script-src-attr''',
                "lines": [(3, 'Sahifaga tushib qolgan begona skript...'), (5, '...va zararli hodisa atributi (`onerror`).'), (7, 'Brauzer ikkalasini ham **bajarmadi** va xabar berdi.'), (10, "Faqat o'z domenimizdagi skript fayllari. Odatda bu meta emas, **server sarlavhasi** bo'ladi (FastAPI 90).")],
            }),
            ('h', 'iframe: sandbox va postMessage'),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''1200'''},
                "code": 'addEventListener("message", (e) => {\n  if (e.source !== oyna.contentWindow) return;\n  console.log("xabar:", e.data.matn, "| manba:", e.origin);\n});\n\nconst oyna = document.createElement("iframe");\noyna.setAttribute("sandbox", "allow-scripts");\noyna.srcdoc = `<script>\n  let holat = "ochiq";\n  try { parent.document.title } catch (x) { holat = x.name }\n  parent.postMessage({ matn: "ota sahifa: " + holat }, "*");\n<\\/script>`;\ndocument.body.append(oyna);',
                "out": '''xabar: ota sahifa: SecurityError | manba: null''',
                "lines": [(2, '**Kimdan** kelganini tekshiring (`source` yoki `origin`). Istalgan sayt bizga xabar yuborishi mumkin.'), (3, "Qumdondagi oynaning manbasi yo'q — `null`."), (7, "`sandbox` — hamma narsa taqiqlangan; kerakligini qo'shasiz. `allow-same-origin` bilan `allow-scripts` ni **birga** bermang — qumdon foydasiz bo'lib qoladi."), (11, 'Bu darslardagi "Ishga tushirish" tugmasi ham xuddi shunday ishlaydi: kodingiz saytga tega olmaydi.')],
            }),
            ('h', 'Clickjacking'),
            ('p', 'Yomon sayt sizning sahifangizni **ko\'rinmas** iframe qilib, ustiga o\'z tugmasini qo\'yadi: odam "Sovg\'ani olish" ni bosdim deb, aslida sizning "O\'chirish" tugmangizni bosadi. Himoya — server sarlavhasi: `Content-Security-Policy: frame-ancestors \'none\'` (eskisi: `X-Frame-Options: DENY`).'),
            ('list', ['Tashqi kutubxonani aniq versiya va `integrity` (SRI) bilan ulang.', '`target="_blank"` havolalarda `rel="noopener"` (zamonaviy brauzerda standart).', "Paketlarni `npm audit` bilan tekshiring, keraksizini o'rnatmang.", "Maxfiy kalit frontend kodida **bo'lmaydi**: u yerdagi hamma narsa ko'rinadi."]),
            ('summary', ["XSS: `textContent`, protokol ro'yxati, `eval` yo'q.", "CSP — bitta xato o'tib ketsa, ikkinchi to'siq.", '`iframe sandbox` + `postMessage` (manbani tekshirib).', "Clickjacking — `frame-ancestors`; kalit frontendda bo'lmaydi."]),
        ],
        "exercises": [("Matnni xavfsiz qo'yuvchi xossa?", ['textContent']), ("iframe'ni cheklovchi atribut?", ['sandbox']), ('Oynalar orasida xabar yuborish metodi?', ['postMessage', 'postMessage()'])],
        "quiz": [('XSS nima?', ['Begona kod sahifada bajarilishi', 'Serverga hujum', 'Parol taxmin qilish', 'Virus fayl'], 'innerHTML.'), ("`javascript:` havolani to'sish?", ["Ruxsatlar ro'yxati", 'startsWith tekshiruvi', 'replace', 'CSS'], 'Protokol.'), ('CSP qayerda yoziladi?', ['Server sarlavhasida', "localStorage'da", "CSS'da", "cookie'da"], 'Yoki meta.'), ('`message` hodisasida nima shart?', ['Manbani tekshirish', 'alert', 'JSON.parse', 'Hech narsa'], 'origin/source.'), ("sandbox'da birga berilmaydi?", ['allow-scripts va allow-same-origin', 'allow-forms va allow-scripts', 'Hech qaysi', 'allow-popups'], 'Qumdon foydasiz.'), ('Clickjacking himoyasi?', ['frame-ancestors', 'innerHTML', 'CORS', 'SameSite yetadi'], 'iframe taqiqi.')],
    },
]

HOMEWORK = ["1) O'z loyihangizda `innerHTML`, `eval`, `document.write` ni qidirib, har birini baholang.", "2) Sharhlar bo'limi: foydalanuvchi matni + havolalar (xavfsiz), 5 ta hujum namunasi bilan sinov.", "3) FastAPI'da CSP, `frame-ancestors` sarlavhalarini qo'shib, konsoldagi xabarlarni tuzating."]

EXTRA = [('Eng oson XSS manbai?', ['innerHTML + foydalanuvchi matni', 'textContent', 'CSS klass', 'data-*'], 'HTML.'), ("HTML rostdan kerak bo'lsa?", ['DOMPurify', 'eval', 'replace(<)', 'regex'], 'Tozalash.'), ('Maxfiy kalit frontendda?', ["Bo'lmaydi", 'Base64 bilan', 'Minify bilan', 'const bilan'], "Ko'rinadi."), ('`integrity` atributi?', ["Fayl o'zgarmaganini tekshiradi", 'Tezlik', 'Til', 'Kesh'], 'SRI.'), ('postMessage 2-parametri?', ["Kimga mo'ljallangan manba", 'Vaqt', 'Tur', 'Callback'], 'targetOrigin.')]
