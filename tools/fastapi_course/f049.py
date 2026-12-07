"""49-mavzu: Statik fayllar (FastAPI hujjati: Static Files).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Static Files), Starlette StaticFiles hujjati.
Misoldagi fayllar vaqtinchalik papkada yaratilib, TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 49,
    "group": "9-qism: Hujjat, frontend va sinov",
    "title": "Statik fayllar (StaticFiles)",
    "emoji": "🗂️",
    "description": "Rasmlar, CSS va JS fayllarni app.mount va StaticFiles bilan berish: mount nima, name va url_path_for, html=True rejimi, papkadan tashqariga chiqishdan himoya va keshlash header'lari.",
}

LESSONS = [
    # ------------------------------------------------------------------ 49.1
    {
        "id": "49.1",
        "title": "app.mount va StaticFiles",
        "body": [
            ("p", "Rasm, CSS, JavaScript, PDF — o'zgarmaydigan fayllar **statik** fayllar deyiladi. Har biri uchun endpoint yozish shart emas: `StaticFiles` butun papkani bitta manzilga ulaydi. "
                  "48-mavzuda uni frontend build'i uchun ishlatdik; endi batafsil ko'ramiz:"),
            ("code", {
                "files": {"static/css/asosiy.css": "body { color: #222; }\n", "static/rasm/logo.svg": "<svg xmlns=\"http://www.w3.org/2000/svg\"/>\n",
                          "maxfiy.txt": "parol=12345\n"},
                "code": '''from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def bosh():
    return {"logo": app.url_path_for("static", path="rasm/logo.svg")}''',
                "http": [("GET", "/"),
                         ("GET", "/static/css/asosiy.css", {"show_headers": ["content-type"]}),
                         ("GET", "/static/yoq.png")],
                "out": '''→ GET /
← 200
{"logo": "/static/rasm/logo.svg"}

→ GET /static/css/asosiy.css
← 200
  content-type: text/css; charset=utf-8
body { color: #222; }


→ GET /static/yoq.png
← 404
{"detail": "Not Found"}''',
                "lines": [(5, "`mount(yo'l, ilova, name=...)` — `/static` bilan boshlanadigan barcha so'rovlarni `StaticFiles` ga beradi. `directory` — ishga tushirilgan joyga nisbatan papka."),
                          (10, "`name=\"static\"` tufayli manzilni kodda qo'lda yozmasdan yasash mumkin: `url_path_for(\"static\", path=...)`. Prefiks o'zgarsa, havolalar o'zi yangilanadi.")],
            }),
            ("p", "Natijadagi muhim narsalar:"),
            ("list", [
                "`Content-Type` fayl kengaytmasidan aniqlandi (`.css` → `text/css`).",
                "`etag` va `last-modified` header'lari avtomatik qo'shildi — brauzer faylni keshlaydi va keyingi safar \"o'zgardimi?\" deb so'raydi (o'zgarmagan bo'lsa server 304 qaytaradi, fayl qayta yuklanmaydi).",
                "Yo'q fayl — 404.",
                "`StaticFiles` faqat o'z papkasi ichidagi fayllarni beradi: `../maxfiy.txt` kabi yo'l bilan papkadan tashqariga chiqib bo'lmaydi (misoldagi `maxfiy.txt` aynan shu sababli `static/` dan tashqarida turibdi).",
            ]),
            ("warn", "Statik papkaga faqat **ommaviy** fayllarni qo'ying: `StaticFiles` autentifikatsiya qilmaydi va papkadagi har bir faylni nomi bilan so'ragan har kimga beradi. "
                     "`.env`, zaxira nusxalar yoki foydalanuvchilar yuklagan shaxsiy fayllar u yerda bo'lmasin."),
            ("summary", [
                "`app.mount(\"/static\", StaticFiles(directory=\"static\"), name=\"static\")`.",
                "Content-Type kengaytmadan, keshlash header'lari (`etag`, `last-modified`) avtomatik.",
                "`url_path_for(\"static\", path=...)` — manzilni nom orqali yasash.",
                "Papkadan tashqariga chiqib bo'lmaydi, lekin papka ichidagi hamma narsa ochiq.",
            ]),
        ],
        "exercises": [
            ("Papkani manzilga ulaydigan ilova metodi?", ["mount"]),
            ("`StaticFiles` papkani ko'rsatuvchi parametr nomi?", ["directory"]),
            ("Fayl o'zgarmagan bo'lsa server qaytaradigan status kod?", ["304"]),
        ],
        "quiz": [
            ("`mount` qilingan yo'l ostidagi so'rovlarni kim boshqaradi?", ["Ulangan ilova (StaticFiles)", "Endpoint'lar", "Middleware", "Router"], "Alohida ilova."),
            ("`StaticFiles` autentifikatsiya qiladimi?", ["Yo'q", "Ha", "Faqat CSS uchun", "Sozlamaga qarab har doim"], "Hammaga ochiq."),
            ("`/static/../maxfiy.txt`?", ["Berilmaydi", "Beriladi", "500", "Yo'naltiriladi"], "Papkadan tashqari."),
            ("`etag` nima uchun?", ["Brauzer keshlashi uchun", "Xavfsizlik", "Siqish", "Yo'naltirish"], "304."),
            ("`name=\"static\"` foydasi?", ["url_path_for bilan manzil yasash", "Tezlik", "Majburiy", "Himoya"], "Havolalar."),
        ],
    },
    # ------------------------------------------------------------------ 49.2
    {
        "id": "49.2",
        "title": "html=True: oddiy sayt berish va mavzu xulosasi",
        "body": [
            ("p", "`html=True` rejimida `StaticFiles` oddiy veb-server kabi ishlaydi: papka manzili so'ralsa, undagi `index.html` beriladi, yo'q sahifa uchun esa (bor bo'lsa) `404.html` ko'rsatiladi. "
                  "Hujjat sayti yoki oddiy landing sahifa uchun qulay:"),
            ("code", {
                "files": {"sayt/index.html": "<h1>Bosh sahifa</h1>\n", "sayt/kurslar/index.html": "<h1>Kurslar</h1>\n", "sayt/404.html": "<h1>Sahifa topilmadi</h1>\n"},
                "code": '''from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()


@app.get("/api/salom")
def salom():
    return {"salom": "dunyo"}


app.mount("/", StaticFiles(directory="sayt", html=True), name="sayt")''',
                "http": [("GET", "/"), ("GET", "/kurslar/"), ("GET", "/kurslar", {"follow_redirects": False, "show_headers": ["location"]}), ("GET", "/yoq-sahifa"), ("GET", "/api/salom")],
                "out": '''→ GET /
← 200
<h1>Bosh sahifa</h1>


→ GET /kurslar/
← 200
<h1>Kurslar</h1>


→ GET /kurslar
← 307
  location: http://testserver/kurslar/

→ GET /yoq-sahifa
← 404
<h1>Sahifa topilmadi</h1>


→ GET /api/salom
← 200
{"salom": "dunyo"}''',
                "lines": [(7, "API endpoint'i `mount` dan **oldin** e'lon qilingan — yo'llar tartib bilan tekshiriladi, shuning uchun u ishlaydi."),
                          (12, "`/` ga mount — qolgan barcha so'rovlar shu papkaga. `html=True` — papka uchun `index.html`, yo'q sahifa uchun `404.html`.")],
            }),
            ("p", "`/kurslar` (oxirida `/` siz) so'ralganda server `/kurslar/` ga yo'naltirdi (307) — sahifadagi nisbiy havolalar to'g'ri ishlashi uchun. "
                  "`/yoq-sahifa` uchun status 404, lekin tana — bizning `404.html` sahifamiz."),
            ("warn", "`app.mount(\"/\", ...)` ni eng **oxirida** yozing. Undan keyin e'lon qilingan endpoint'lar ishlamaydi: so'rov ularga yetmasdan `StaticFiles` ga tushadi."),
            ("tip", "48-mavzudagi React/Vue ilovasi uchun `html=True` yetarli emas: mijoz yo'llari (`/kurs/5`) uchun `index.html` kerak, `html=True` esa `404.html` beradi. Shuning uchun u yerda SPA fallback endpoint'i yozdik."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Parametr", "Vazifasi"],
                ["`directory=\"static\"`", "Fayllar papkasi"],
                ["`html=True`", "`index.html` va `404.html` rejimi"],
                ["`check_dir=False`", "Papka hozircha yo'q bo'lsa ham xato bermaslik"],
                ["`name=\"...\"`", "`url_path_for` uchun nom"],
            ]),
            ("summary", [
                "`html=True` — papka uchun `index.html`, yo'q sahifa uchun `404.html` (status 404).",
                "Oxirida `/` siz papka manzili `/` li manzilga yo'naltiriladi.",
                "`mount(\"/\")` eng oxirida bo'lsin.",
                "Keyingi mavzu: ilovani testlash (`TestClient` va `pytest`).",
            ]),
        ],
        "exercises": [
            ("Papka manzili so'ralganda `index.html` berish uchun `StaticFiles` parametri? (`...=True`)", ["html", "html=True"]),
            ("`html=True` rejimida yo'q sahifa uchun beriladigan fayl nomi?", ["404.html"]),
        ],
        "quiz": [
            ("`html=True` va `/kurslar/` so'rovi?", ["sayt/kurslar/index.html beriladi", "404", "Papka ro'yxati", "500"], "index.html."),
            ("`mount(\"/\")` dan keyin e'lon qilingan endpoint?", ["Ishlamaydi", "Ishlaydi", "Ustun turadi", "Xato beradi"], "Tartib."),
            ("`/kurslar` (slashsiz)?", ["/kurslar/ ga yo'naltiriladi", "404", "index.html", "500"], "307."),
            ("`404.html` berilganda status?", ["404", "200", "302", "500"], "Tana — sahifa."),
            ("SPA (React Router) uchun html=True yetarlimi?", ["Yo'q — fallback endpoint kerak", "Ha", "Faqat Vue uchun", "Faqat dev'da"], "48-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) `static/` papkasiga CSS va rasm qo'yib, `/` endpoint'i `HTMLResponse` bilan ularga `url_path_for` orqali havola qiluvchi sahifa qaytarsin.",
    "2) Brauzer DevTools'ida (Network) faylni ikki marta yuklab, ikkinchi safar 304 kelishini kuzating.",
]

EXTRA = [
    ("Statik fayllar klassi?", ["StaticFiles", "FileResponse", "Static", "Files"], "fastapi.staticfiles."),
    ("Papkani ulash?", ["app.mount", "app.include_router", "app.static", "app.add"], "mount."),
    ("Statik papkada `.env`?", ["Bo'lmasligi kerak", "Mumkin", "Majburiy", "Farqi yo'q"], "Hammaga ochiq."),
    ("html=True?", ["index.html va 404.html rejimi", "HTML siqish", "HTML tekshirish", "Shablon"], "Veb-server."),
    ("Keshlash header'i?", ["etag", "x-cache", "cookie", "location"], "Avtomatik."),
]
