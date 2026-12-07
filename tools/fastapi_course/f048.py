"""48-mavzu: Frontend'ni FastAPI bilan berish (React/Vue/Vite build).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Static Files), Starlette StaticFiles hujjati. Misolda build papkasi vaqtinchalik
fayllar sifatida yaratiladi va TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 48,
    "group": "9-qism: Hujjat, frontend va sinov",
    "title": "Frontend'ni FastAPI bilan berish",
    "emoji": "🖥️",
    "description": "React/Vue/Vite build (dist papkasi) va API'ni bitta serverdan berish: API'ni /api ostiga ajratish, assets'ni StaticFiles bilan ulash va mijoz tomonidagi marshrutlar uchun index.html'ga qaytish (SPA fallback).",
}

_INDEX = """<!doctype html>
<html><head><title>Respect School</title><script src="/assets/app.js"></script></head>
<body><div id="root"></div></body></html>
"""

LESSONS = [
    # ------------------------------------------------------------------ 48.1
    {
        "id": "48.1",
        "title": "API + build papkasi bitta serverda (SPA fallback)",
        "body": [
            ("p", "React, Vue yoki Svelte ilovasi `npm run build` dan keyin oddiy fayllarga aylanadi: `dist/index.html` va `dist/assets/` dagi JS/CSS. "
                  "Ularni FastAPI'ning o'zi bera oladi — shunda frontend va API **bir xil origin**'da bo'ladi va CORS (41-mavzu) umuman kerak bo'lmaydi. "
                  "Uchta qoida bor: API `/api` ostida, statik fayllar `StaticFiles` bilan, qolgan barcha yo'llar esa `index.html` ga:"),
            ("code", {
                "files": {"dist/index.html": _INDEX, "dist/assets/app.js": "console.log('salom');\n"},
                "code": '''from pathlib import Path

from fastapi import APIRouter, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

DIST = Path("dist")

api = APIRouter(prefix="/api")


@api.get("/kurslar")
def kurslar():
    return ["Python", "FastAPI"]


app = FastAPI()
app.include_router(api)
app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="assets")


@app.get("/{yol:path}", include_in_schema=False)
def spa(yol: str):
    if yol.startswith("api/"):
        raise HTTPException(status_code=404, detail="API manzili topilmadi")
    return FileResponse(DIST / "index.html")''',
                "http": [("GET", "/api/kurslar"),
                         ("GET", "/assets/app.js", {"show_headers": ["content-type"]}),
                         ("GET", "/kurs/fastapi/dars/48.1", {"show_headers": ["content-type"]}),
                         ("GET", "/api/yoq")],
                "out": '''→ GET /api/kurslar
← 200
["Python", "FastAPI"]

→ GET /assets/app.js
← 200
  content-type: text/javascript; charset=utf-8
console.log('salom');


→ GET /kurs/fastapi/dars/48.1
← 200
  content-type: text/html; charset=utf-8
<!doctype html>
<html><head><title>Respect School</title><script src="/assets/app.js"></script></head>
<body><div id="root"></div></body></html>


→ GET /api/yoq
← 404
{"detail": "API manzili topilmadi"}''',
                "lines": [(9, "Barcha API endpoint'lari `/api` prefiksi ostida (43-mavzu) — ular frontend yo'llari bilan aralashmaydi."),
                          (19, "`mount` — butun papkani bitta manzilga ulaydi: `/assets/app.js` → `dist/assets/app.js`. Fayl turi (`Content-Type`) kengaytmadan aniqlanadi."),
                          (22, "`{yol:path}` — `/` belgilarini ham o'z ichiga oluvchi \"hammasini ushla\" yo'li. U eng oxirida e'lon qilinadi — avvalgi yo'llar birinchi tekshiriladi."),
                          (24, "Yo'q API manziliga `index.html` emas, haqiqiy 404 qaytarish kerak — aks holda API xatolari HTML sahifa bo'lib qaytadi va frontend'da tushunarsiz xato chiqadi."),
                          (26, "Qolgan har qanday yo'l (`/kurs/fastapi/dars/48.1`) — `index.html`. Sahifani React Router yoki Vue Router brauzerda o'zi chizadi.")],
            }),
            ("p", "Nega oxirgi qoida kerak? Frontend marshrutlari (`/kurs/fastapi/dars/48.1`) server uchun mavjud emas — ular brauzerdagi JavaScript ichida. "
                  "Foydalanuvchi sahifani yangilasa yoki havolani to'g'ridan-to'g'ri ochsa, so'rov serverga keladi; `index.html` qaytmasa, u 404 ko'radi. "
                  "Bu usul **SPA fallback** deyiladi."),
            ("table", [
                ["So'rov", "Kim javob beradi", "Natija"],
                ["`/api/kurslar`", "API routeri", "JSON"],
                ["`/assets/app.js`", "`StaticFiles`", "Fayl (`text/javascript`)"],
                ["`/kurs/...`, `/`", "`spa` endpoint'i", "`index.html`"],
                ["`/api/yoq`", "`spa` endpoint'idagi tekshiruv", "404 JSON"],
            ]),
            ("tip", "Ishlab chiqishda frontend odatda o'z serverida (Vite, `localhost:5173`) ishlaydi va so'rovlarni API'ga proksi qiladi yoki CORS orqali yuboradi. "
                    "Yuqoridagi usul — tayyor build'ni serverga joylash uchun. `StaticFiles` ning batafsil sozlamalari — keyingi mavzuda."),
            ("summary", [
                "Build fayllari va API bitta serverdan — bir xil origin, CORS kerak emas.",
                "API — `/api` ostida; `assets` — `app.mount(\"/assets\", StaticFiles(directory=...))`.",
                "Oxirida `/{yol:path}` → `index.html` (SPA fallback); `api/` bilan boshlanganlariga 404.",
                "Keyingi dars: FastAPI'ning tayyor `app.frontend()` metodi.",
            ]),
        ],
        "exercises": [
            ("Papkani bitta manzilga ulaydigan ilova metodi? (`app....(\"/assets\", ...)`)", ["mount"]),
            ("`/` belgilarini ham ushlaydigan path parametr turi? (`{yol:...}`)", ["path"]),
            ("Frontend marshrutlari uchun `index.html` qaytarish usuli qanday ataladi? (inglizcha, ikki so'z)", ["SPA fallback", "spa fallback"]),
        ],
        "quiz": [
            ("Frontend va API bitta serverdan berilsa CORS?", ["Kerak emas — bir xil origin", "Majburiy", "Faqat POST uchun", "Faqat cookie uchun"], "41-mavzu."),
            ("`/{yol:path}` endpoint'i qayerda e'lon qilinadi?", ["Eng oxirida", "Eng boshida", "Farqi yo'q", "Router ichida"], "Avvalgi yo'llar birinchi."),
            ("Sahifa yangilanganda 404 chiqsa sabab?", ["SPA fallback yo'q", "CORS", "JWT", "Middleware"], "index.html qaytmaydi."),
            ("Yo'q API manziliga nima qaytishi kerak?", ["404 JSON", "index.html", "200", "302"], "Aks holda HTML xato."),
            ("`StaticFiles` fayl turini qanday aniqlaydi?", ["Kengaytmadan", "Tarkibidan", "So'rovdan", "Aniqlamaydi"], ".js → text/javascript."),
        ],
    },
    # ------------------------------------------------------------------ 48.2
    {
        "id": "48.2",
        "title": "app.frontend(): tayyor yechim va mavzu xulosasi",
        "body": [
            ("p", "48.1-darsdagi uch qadamni (assets, hammasini ushlovchi yo'l, `index.html`) qo'lda yozdik. Yangi FastAPI'da buning uchun tayyor metod bor — `app.frontend()`. "
                  "U build papkasini **past ustuvorlikda** ulaydi: avval oddiy endpoint'lar tekshiriladi, mos kelmasa — fayllar, u ham bo'lmasa — `index.html`:"),
            ("code", {
                "files": {"dist/index.html": _INDEX, "dist/assets/app.js": "console.log('salom');\n"},
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
app.frontend("/", directory="dist")


@app.get("/api/kurslar")
def kurslar():
    return ["Python", "FastAPI"]


mijoz = TestClient(app)
sahifa, json_ = {"Accept": "text/html"}, {"Accept": "application/json"}
sinovlar = [("GET", "/api/kurslar", json_), ("GET", "/assets/app.js", {}), ("GET", "/kurs/5", sahifa),
            ("GET", "/kurs/5", json_), ("GET", "/assets/yoq.js", {}), ("GET", "/api/yoq", json_), ("GET", "/api/yoq", sahifa), ("POST", "/kurs/5", sahifa)]
for metod, yol, h in sinovlar:
    r = mijoz.request(metod, yol, headers=h)
    print(f"{metod:<4} {yol:<15} {h.get('Accept', '-'):<17} -> {r.status_code} {r.headers['content-type'].split(';')[0]}")''',
                "out": '''GET  /api/kurslar    application/json  -> 200 application/json
GET  /assets/app.js  -                 -> 200 text/javascript
GET  /kurs/5         text/html         -> 200 text/html
GET  /kurs/5         application/json  -> 404 application/json
GET  /assets/yoq.js  -                 -> 404 application/json
GET  /api/yoq        application/json  -> 404 application/json
GET  /api/yoq        text/html         -> 200 text/html
POST /kurs/5         text/html         -> 404 application/json''',
                "lines": [(5, "Bitta qator: `/` yo'lidan boshlab `dist` papkasini berish. `fallback=\"auto\"` standart: `404.html` bo'lsa — o'sha, bo'lmasa `index.html`."),
                          (8, "Endpoint `frontend` dan **keyin** e'lon qilingan, lekin baribir ishlaydi — `mount(\"/\")` dan (49.2) muhim farqi shu."),
                          (14, "`Accept` header'i muhim: brauzer sahifa so'raganda `text/html` yuboradi, `fetch` esa odatda yo'q."),
                          (18, "Sahifa so'rovi `index.html` oladi; JSON so'rovi, yo'q fayl va `POST` — 404.")],
            }),
            ("warn", "Oxirgi qatorlarga qarang: brauzer manzil qatoriga `/api/yoq` yozilsa (`Accept: text/html`), 404 emas, `index.html` qaytadi. Dasturdan (`fetch`) yuborilgan so'rovda esa to'g'ri 404. "
                     "Buni ham 404 qilish kerak bo'lsa, 48.1-darsdagi qo'lda yozilgan usul mos."),
            ("table", [
                ["", "Qo'lda (48.1)", "`app.frontend()` (48.2)"],
                ["Kod", "mount + ushlovchi endpoint", "Bitta qator"],
                ["E'lon qilish tartibi", "Muhim (oxirida)", "Muhim emas"],
                ["Sahifa va API so'rovini ajratish", "Yo'l bo'yicha (`api/`)", "`Accept` header'i bo'yicha"],
                ["Qachon", "Nozik boshqaruv kerak bo'lsa", "Odatiy React/Vue/Vite loyihasi"],
            ]),
            ("tip", "Papka yo'q bo'lsa, ilova ishga tushishda xato beradi — build qilishni unutganingiz darhol bilinadi. `fastapi dev` rejimida (85-mavzu) esa faqat ogohlantiradi: ishlab chiqishda frontend odatda Vite serverida turadi."),
            ("summary", [
                "`app.frontend(\"/\", directory=\"dist\")` — build'ni past ustuvorlikda berish.",
                "`index.html` faqat sahifa so'rovlariga (`Accept: text/html`, GET/HEAD).",
                "Endpoint'lar tartibidan qat'i nazar ustun.",
                "Keyingi mavzu: statik fayllar (`StaticFiles`) batafsil.",
            ]),
        ],
        "exercises": [
            ("Frontend build papkasini ulaydigan tayyor metod? (`app....(\"/\", directory=...)`)", ["frontend", "app.frontend"]),
            ("`index.html` qaytishi uchun so'rovning qaysi header'i `text/html` bo'lishi kerak?", ["Accept", "accept"]),
        ],
        "quiz": [
            ("`app.frontend` dan keyin e'lon qilingan endpoint?", ["Ishlaydi — endpoint'lar ustun", "Ishlamaydi", "Xato beradi", "Faqat GET"], "Past ustuvorlik."),
            ("`fetch` bilan (`Accept: application/json`) yo'q yo'l?", ["404", "index.html", "200 bo'sh", "500"], "Sahifa so'rovi emas."),
            ("Yo'q `.js` fayl so'ralsa?", ["404", "index.html", "Bo'sh fayl", "307"], "Sahifa emas."),
            ("`POST /kurs/5`?", ["404", "index.html", "200", "201"], "Faqat GET/HEAD."),
            ("Standart `fallback`?", ["\"auto\"", "None", "\"404.html\"", "\"index.html\""], "404.html yoki index.html."),
        ],
    },
]

HOMEWORK = [
    "1) Kichik Vite + React loyiha yarating, `npm run build` qiling va `dist` ni 48.1-darsdagi usul bilan FastAPI orqali bering. Sahifani `/profil` manzilida yangilab ko'ring.",
    "2) `index.html` uchun `Cache-Control: no-cache` header'ini qo'shing (yangi build darhol ko'rinishi uchun), `assets` fayllari esa uzoq keshlansin — buni qanday qilish mumkinligini o'ylab, amalga oshiring.",
]

EXTRA = [
    ("Papkani ulash?", ["app.mount", "app.include_router", "app.add_route", "app.static"], "StaticFiles."),
    ("Hammasini ushlovchi yo'l?", ["/{yol:path}", "/*", "/{yol}", "/**"], "path turi."),
    ("SPA fallback?", ["Noma'lum yo'llarga index.html", "API'ga yo'naltirish", "404", "Kesh"], "Frontend marshrutlari."),
    ("API prefiksi nega?", ["Frontend yo'llari bilan aralashmasligi uchun", "Majburiy", "Tezlik", "CORS"], "Ajratish."),
    ("Bir serverda frontend+API — CORS?", ["Kerak emas", "Kerak", "Faqat dev'da", "Faqat GET"], "Bir origin."),
]
