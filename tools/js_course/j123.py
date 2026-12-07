"""123-mavzu: CORS va so'rov xavfsizligi.

STYLE = 2. Manbalar: Fetch Standard; OWASP; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 123,
    "group": "Tarmoq",
    "title": "CORS va so'rov xavfsizligi",
    "emoji": "🛡️",
    "description": "Manba (origin), CORS qoidalari, preflight, credentials va cookie, CSRF, nega server sozlanadi."
}

LESSONS = [
    {
        "id": "123.1",
        "title": 'CORS',
        "body": [
            ('p', "Brauzer bir saytdagi kodga **boshqa saytdan** javob o'qishga standart holda ruxsat bermaydi. Aks holda ochiq turgan bankingiz sahifasidan istalgan sayt ma'lumotingizni o'qib olardi."),
            ('life', 'Qo\'shni uyga borib "Alining xati bormi?" deb so\'rash mumkin, lekin xatni qo\'lingizga berishadimi — uy egasi (server) hal qiladi.'),
            ('p', '**Manba** (origin) = protokol + host + port. Bittasi farq qilsa — boshqa manba.'),
            ("code", {
                "code": '''const asos = "https://dars.uz";
for (const u of ["https://dars.uz/kitob", "http://dars.uz", "https://api.dars.uz", "https://dars.uz:8443", "https://dars.uz:443"]) {
  console.log(new URL(u).origin === asos, u);
}''',
                "out": '''true https://dars.uz/kitob
false http://dars.uz
false https://api.dars.uz
false https://dars.uz:8443
true https://dars.uz:443''',
                "lines": [(2, "Yo'l farq qilmaydi; protokol, poddomen va port — farq qiladi. 443 — https'ning standart porti, shuning uchun bir xil.")],
            }),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''900'''},
                "live": False,
                "code": '''const boshqa = "http://localhost:" + location.port;
console.log(boshqa !== location.origin);

async function sina(yol, sozlama) {
  try {
    const j = await fetch(boshqa + yol, sozlama);
    return j.type + " " + JSON.stringify(await j.json());
  } catch (x) {
    return x.name + ": " + x.message;
  }
}

console.log(await sina("/api/kitoblar"));
console.log(await sina("/api/ochiq"));
console.log(await sina("/api/kitoblar", { method: "PUT" }));
console.log(await sina("/api/ochiq-put", { method: "PUT", headers: { "X-Kalit": "1" } }));''',
                "out": '''true
TypeError: Failed to fetch
cors {"salom":"boshqa manba","metod":"GET"}
TypeError: Failed to fetch
cors {"salom":"boshqa manba","metod":"PUT"}''',
                "lines": [(1, '`localhost` va `127.0.0.1` — bitta kompyuter, lekin brauzer uchun **boshqa manba**.'), (13, "Server ruxsat bermagan: so'rov **bordi**, server javob ham berdi, lekin brauzer uni kodga ko'rsatmadi. Xabar ataylab umumiy — sabab DevTools konsolida."), (14, "Bu yo'l `Access-Control-Allow-Origin: *` sarlavhasini qo'shgan — o'qiy oldik."), (15, '`PUT` — "xavfli" metod: brauzer avval `OPTIONS` (preflight) bilan ruxsat so\'radi, ololmadi — so\'rovning o\'zi **yuborilmadi**.'), (16, "Preflight'ga server metod va sarlavhaga ruxsat berdi.")],
            }),
            ('table', [['', "Oddiy so'rov", 'Preflight bilan'], ['Metod', 'GET, HEAD, POST', 'PUT, PATCH, DELETE'], ['Content-Type', 'forma turlari, text/plain', '`application/json`'], ['Sarlavha', 'standart', "o'zingizniki (`X-Kalit`, `Authorization`)"]]),
            ('warn', 'CORS\'ni **brauzerda** "yoqib" bo\'lmaydi: server ruxsat berishi kerak (FastAPI 72: `CORSMiddleware`). `mode: "no-cors"` muammoni hal qilmaydi — javob bo\'sh (opaque) keladi.'),
            ('h', "Cookie bilan so'rov va CSRF"),
            ('table', [['`credentials`', 'Cookie ketadimi'], ['`omit`', 'Hech qachon'], ['`same-origin` (standart)', "Faqat o'z manbaga"], ['`include`', 'Boshqasiga ham; server `Allow-Credentials: true` va aniq manba (`*` emas) aytishi shart']]),
            ('p', "**CSRF**: yomon sayt sizning nomingizdan bankka forma yuboradi — brauzer bank cookie'sini qo'shib yuboradi. CORS buni **to'xtatmaydi** (forma javob o'qimaydi). Himoya: cookie'da `SameSite=Lax/Strict` (125) va CSRF tokeni."),
            ('summary', ['Manba = protokol + host + port.', "CORS — javobni **o'qishni** cheklaydi; ruxsatni server beradi.", "Preflight (`OPTIONS`) — PUT/DELETE/JSON/o'z sarlavhada.", "`credentials`; CSRF'dan `SameSite` + token."]),
        ],
        "exercises": [('Protokol + host + port birgalikda nima deyiladi?', ['origin', 'manba']), ("Preflight so'rovining metodi?", ['OPTIONS']), ('Cookie\'ni boshqa manbaga yuborish: `credentials: "____"`', ['include'])],
        "quiz": [("CORS'ni kim hal qiladi?", ['Server sarlavhasi', 'Frontend kodi', 'Foydalanuvchi', 'CSS'], 'Allow-Origin.'), ("CORS xatosida so'rov serverga bordimi (oddiy GET)?", ["Ha, faqat o'qilmadi", "Yo'q", 'Yarmi', 'Ikki marta'], 'Brauzer berkitdi.'), ('`no-cors` yechimmi?', ["Yo'q, javob bo'sh", 'Ha', 'Faqat GET', 'Faqat JSON'], 'opaque.'), ('JSON POST preflight?', ['Ha', "Yo'q", "Ba'zan", 'Faqat FF'], 'application/json.'), ("CORS CSRF'dan himoyalaydimi?", ["Yo'q", 'Ha', 'Faqat HTTPS', 'Faqat GET'], 'SameSite.'), ('http va https?', ['Boshqa manba', 'Bir manba', 'Port bir xil', "Farqi yo'q"], 'Protokol.')],
    },
]

HOMEWORK = ["1) Ikki portda ikki server ochib (frontend 5173, FastAPI 8000) CORS xatosini ko'ring va FastAPI'da tuzating.", "2) DevTools → Network da `OPTIONS` so'rovini toping va sarlavhalarini yozib oling.", '3) CSRF hujumi sxemasini chizing va qaysi himoya qayerda ishlashini belgilang.']

EXTRA = [('Origin tarkibi?', ['Protokol, host, port', 'Host', "Yo'l", 'Cookie'], 'Uchta.'), ('Ruxsat sarlavhasi?', ['Access-Control-Allow-Origin', 'X-Cors', 'Origin', 'Allow'], 'Server.'), ('Preflight?', ["OPTIONS so'rovi", 'GET', 'Kesh', 'Xato'], "Ruxsat so'rash."), ('`*` + credentials?', ['Ishlamaydi', 'Ishlaydi', 'Tezroq', 'Xavfsiz'], 'Aniq manba.'), ('CSRF himoyasi?', ['SameSite + token', 'CORS', 'HTTPS yetadi', 'Base64'], 'Cookie.')]
