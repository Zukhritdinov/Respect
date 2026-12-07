"""125-mavzu: Cookie.

STYLE = 2. Manbalar: RFC 6265bis; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 125,
    "group": "Saqlash",
    "title": "Cookie",
    "emoji": "🍪",
    "description": "document.cookie, muddat, path, SameSite, Secure, HttpOnly; nega token JS'dan ko'rinmasligi kerak."
}

LESSONS = [
    {
        "id": "125.1",
        "title": 'Cookie bilan ishlash',
        "body": [
            ('p', "**Cookie** — brauzer saqlaydigan kichik satr; u har so'rovda serverga **o'zi** qo'shib yuboriladi. Odatda server qo'yadi (kirish sessiyasi)."),
            ('life', "Garderob raqamchasi: palto (ma'lumot) omborda, sizda faqat raqamcha. Har kelganda ko'rsatasiz."),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''document.cookie = "til=uz; path=/; max-age=3600; SameSite=Lax";
document.cookie = "ism=" + encodeURIComponent("Ali; Vali") + "; path=/";
console.log(document.cookie);

const cookielar = Object.fromEntries(document.cookie.split("; ").map((q) => q.split("=").map(decodeURIComponent)));
console.log(cookielar);

document.cookie = "til=; path=/; max-age=0";
console.log(document.cookie);

const j = await fetch("/api/aks");
console.log((await j.json()).cookie);''',
                "out": '''til=uz; ism=Ali%3B%20Vali
{til: "uz", ism: "Ali; Vali"}
ism=Ali%3B%20Vali
ism=Ali%3B%20Vali''',
                "lines": [(1, "G'alati yozuv: `=` butun cookie'ni almashtirmaydi, faqat **bittasini** qo'shadi/yangilaydi. `max-age` — soniyada; yozilmasa, brauzer yopilguncha."), (2, "`;` va bo'sh joy ajratuvchi — qiymatni kodlang."), (3, "O'qishda faqat nom=qiymat; muddat va boshqa sozlamalar **ko'rinmaydi**."), (8, "O'chirish — muddatini 0 qilish. `path` ayni o'sha bo'lishi shart."), (11, "So'rovga cookie o'zi qo'shildi.")],
            }),
            ('table', [['Sozlama', 'Vazifasi'], ['`path`, `domain`', "Qaysi yo'l/poddomenlarga yuborilsin"], ['`max-age`, `expires`', 'Muddat'], ['`Secure`', 'Faqat HTTPS'], ['`HttpOnly`', "JavaScript **ko'rmaydi** — faqat server qo'ya oladi"], ['`SameSite=Lax`', 'Boshqa saytdan faqat havola bosilganda (standart)'], ['`SameSite=Strict`', 'Boshqa saytdan hech qachon'], ['`SameSite=None; Secure`', 'Hamma joydan (masalan, ichki iframe)']]),
            ("code", {
                "files": {'index.html': ''''''},
                "live": False,
                "code": '''document.cookie = "sir=1; HttpOnly; path=/";
console.log(document.cookie.includes("sir"));
document.cookie = "katta=" + "x".repeat(5000) + "; path=/";
console.log(document.cookie.includes("katta"));''',
                "out": '''false
false''',
                "lines": [(1, "JS `HttpOnly` cookie **qo'ya olmaydi** — butunlay e'tiborsiz qoldi."), (3, 'Bitta cookie taxminan 4 KB gacha: kattasi jimgina tashlandi.')],
            }),
            ('warn', "Kirish tokenini JS o'qiy oladigan joyda (oddiy cookie, localStorage) saqlamang: saytga bitta XSS (137) tushsa, token o'g'irlanadi. Eng yaxshisi — server qo'ygan `HttpOnly; Secure; SameSite=Lax` cookie."),
            ('tip', 'Yangi API: `cookieStore.get("til")` — promis qaytaradi va qulayroq, lekin hamma brauzerda yo\'q. Cookie so\'rovi (GDPR kabi) — statistika/reklama cookie\'lari uchun foydalanuvchi roziligi kerak bo\'lishi mumkin.'),
            ('summary', ["Cookie har so'rovda serverga ketadi; ~4 KB.", "`document.cookie =` bittasini yangilaydi; o'chirish — `max-age=0`.", "`HttpOnly` (JS ko'rmaydi), `Secure`, `SameSite`.", "Token — `HttpOnly` cookie'da."]),
        ],
        "exercises": [("JS'dan ko'rinmaydigan cookie sozlamasi?", ['HttpOnly']), ('Boshqa saytdan yuborilishini cheklovchi sozlama?', ['SameSite']), ("O'chirish uchun: `max-age=____`", ['0'])],
        "quiz": [('`document.cookie = "a=1"`?', ["a ni qo'shadi/yangilaydi", 'Hammasini almashtiradi', "O'chiradi", 'Xato'], 'Bitta.'), ('Cookie qayerga ketadi?', ["Har so'rovda serverga", "Faqat JS'ga", 'Hech qayerga', 'Boshqa saytlarga'], "O'zi."), ("JS HttpOnly qo'ya oladimi?", ["Yo'q", 'Ha', "HTTPS'da", 'Faqat Chrome'], 'Server.'), ('Hajm chegarasi?', ['~4 KB', '5 MB', '1 GB', 'Cheksiz'], 'Bitta cookie.'), ('max-age yozilmasa?', ["Sessiya cookie'si", 'Abadiy', '1 soat', 'Xato'], 'Yopilguncha.'), ('Token uchun?', ['HttpOnly cookie', 'localStorage', 'URL', 'DOM'], 'XSS.')],
    },
]

HOMEWORK = ["1) Til tanlash: cookie'da 1 yil saqlansin, sahifa ochilganda o'qilsin.", '2) `cookie.js`: `ol`, `qoy(nom, qiymat, sozlama)`, `ochir` — testlar bilan.', "3) Cookie roziligi oynasi: rad etish rozi bo'lishdek oson bo'lsin."]

EXTRA = [("Cookie'ni kim ko'proq qo'yadi?", ['Server', 'CSS', 'Foydalanuvchi', 'HTML'], 'Set-Cookie.'), ('Maxsus belgilar?', ['encodeURIComponent', 'base64 shart', 'Shundoq', "escape yo'q"], 'Kodlash.'), ('`Secure`?', ['Faqat HTTPS', 'Shifrlangan', "JS'siz", 'Parolli'], 'Tarmoq.'), ('Strict?', ['Boshqa saytdan hech qachon', 'Doim', 'Havolada', "HTTPS'da"], 'Qattiq.'), ("O'qishda muddat ko'rinadimi?", ["Yo'q", 'Ha', "Faqat server cookie'si", 'cookie.expires'], 'nom=qiymat.')]
