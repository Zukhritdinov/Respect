"""84-mavzu: Qat'iy Content-Type tekshiruvi (FastAPI hujjati: Strict Content-Type).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Strict Content-Type), fastapi/applications.py (strict_content_type), MDN: CORS simple requests.
Server tomoni ishga tushirib tekshiriladi; brauzer xatti-harakati hujjatlarga asoslangan.
"""

STYLE = 2

TOPIC = {
    "id": 84,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "Qat'iy Content-Type tekshiruvi",
    "emoji": "📮",
    "description": "Nega JSON so'rovda Content-Type header'i shart: CSRF hujumining bir turi, strict_content_type sozlamasi, qaysi turlar JSON hisoblanadi va qachon o'chirish mumkin.",
}

LESSONS = [
    {
        "id": "84.1",
        "title": "strict_content_type va CSRF",
        "body": [
            ("p", "So'rov tanasi JSON ekanini server `Content-Type: application/json` header'idan biladi. FastAPI standart holatda **qat'iy**: header bo'lmasa, tana JSON sifatida o'qilmaydi — hatto ichida to'g'ri JSON bo'lsa ham. To'rt holatni solishtiramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Buyruq(BaseModel):
    matn: str


def ilova(qatiy: bool) -> TestClient:
    app = FastAPI(strict_content_type=qatiy)

    @app.post("/buyruq")
    def buyruq(b: Buyruq):
        return {"bajarildi": b.matn}

    return TestClient(app)


turlar = [None, "text/plain", "application/json", "application/vnd.api+json"]
for qatiy in (True, False):
    mijoz = ilova(qatiy)
    for tur in turlar:
        h = {"Content-Type": tur} if tur else {}
        r = mijoz.post("/buyruq", content=b'{"matn": "salom"}', headers=h)
        print(f"qat'iy={qatiy!s:<5} {str(tur):<25} -> {r.status_code}")''',
                "out": '''qat'iy=True  None                      -> 422
qat'iy=True  text/plain                -> 422
qat'iy=True  application/json          -> 200
qat'iy=True  application/vnd.api+json  -> 200
qat'iy=False None                      -> 200
qat'iy=False text/plain                -> 422
qat'iy=False application/json          -> 200
qat'iy=False application/vnd.api+json  -> 200''',
                "lines": [(11, "`strict_content_type` — ilova sozlamasi. Standart qiymati `True`; bu yerda solishtirish uchun ikkalasi."),
                          (20, "`None` — header umuman yuborilmaydi. `application/vnd.api+json` — oxiri `+json` bilan tugaydigan maxsus JSON turi."),
                          (25, "Tana hamma so'rovda bir xil va to'g'ri JSON.")],
            }),
            ("p", "Farq bitta qatorda: header **yo'q** so'rov qat'iy rejimda 422, qat'iy bo'lmaganda 200. `text/plain` ikkala rejimda ham rad etiladi, `+json` turlari esa ikkalasida ham qabul qilinadi."),
            ("h3", "Nega bu xavfsizlik masalasi?"),
            ("steps", [
                "Siz kompyuteringizda autentifikatsiyasiz mahalliy API ishlatasiz (`http://localhost:8000`) — \"faqat o'zim kiraman\" deb.",
                "Brauzerda zararli saytni ochasiz. Undagi JavaScript `http://localhost:8000/buyruq` ga so'rov yuboradi.",
                "Agar so'rovda `Content-Type: application/json` bo'lsa, brauzer avval preflight (41.2) yuboradi va API ruxsat bermagani uchun so'rov **ketmaydi**.",
                "Lekin `Content-Type` **siz** so'rov brauzer uchun \"oddiy\" hisoblanadi — preflight yo'q, so'rov to'g'ridan-to'g'ri ketadi.",
                "Server uni JSON deb o'qisa — buyruq bajariladi. Javobni sayt o'qiy olmaydi, lekin ish bo'lib o'tgan. Qat'iy rejim aynan shu qadamda to'xtatadi.",
            ]),
            ("warn", "Qat'iy rejim CSRF'ning faqat **shu turidan** himoya qiladi. U autentifikatsiya o'rnini bosmaydi: cookie bilan ishlaydigan API'da `samesite` (59), token va CORS sozlamalari (41) baribir kerak."),
            ("tip", "`strict_content_type=False` faqat `Content-Type` yubora olmaydigan eski qurilma yoki mijozlar bo'lganda kerak — va API autentifikatsiya bilan himoyalangan bo'lsin. Eng yaxshisi — mijozni tuzatish."),
            ("summary", [
                "Standart: `Content-Type` siz so'rov tanasi JSON deb o'qilmaydi (422).",
                "`application/json` va `...+json` qabul qilinadi; `text/plain` — yo'q.",
                "Maqsad — preflight'siz yuboriladigan so'rovlar orqali CSRF'dan himoya (ayniqsa localhost API'lar).",
                "`strict_content_type=False` — faqat eski mijozlar uchun.",
                "Keyingi mavzu: FastAPI buyruq qatori (CLI).",
            ]),
        ],
        "exercises": [
            ("Qat'iy tekshiruvni boshqaradigan `FastAPI(...)` parametri?", ["strict_content_type"]),
            ("`Content-Type` siz JSON so'rovi standart holatda qaysi status kodni oladi?", ["422"]),
        ],
        "quiz": [
            ("`strict_content_type` standart qiymati?", ["True", "False", "None", "\"json\""], "Qat'iy."),
            ("`application/vnd.api+json` qabul qilinadimi?", ["Ha", "Yo'q", "Faqat qat'iy bo'lmaganda", "Faqat GET"], "+json."),
            ("Nega `Content-Type` siz so'rov xavfli?", ["Brauzer uni preflight'siz yuboradi", "Sekin", "Katta", "Xavfli emas"], "Oddiy so'rov."),
            ("`text/plain` bilan JSON matni?", ["Ikkala rejimda ham 422", "Qat'iy bo'lmaganda 200", "Har doim 200", "404"], "JSON turi emas."),
            ("Qat'iy rejim autentifikatsiya o'rnini bosadimi?", ["Yo'q", "Ha", "Localhost'da ha", "Cookie bilan ha"], "Faqat bir tur hujum."),
            ("Qaysi ilovalar eng ko'p xavf ostida?", ["Autentifikatsiyasiz mahalliy API'lar", "JWT'li API'lar", "Statik saytlar", "Mobil ilovalar"], "localhost."),
        ],
    },
]

HOMEWORK = [
    "1) `fetch` bilan ikki so'rov yozing: biri `headers: {\"Content-Type\": \"application/json\"}` bilan, biri `Blob` tana bilan header'siz. DevTools → Network'da qaysi birida OPTIONS so'rovi ketishini kuzating.",
    "2) Mahalliy ilovangizga oddiy himoya qo'shing: `X-Mahalliy-Kalit` header'i majburiy (33). Bu header nega brauzerni preflight yuborishga majbur qilishini tushuntiring.",
]

EXTRA = [
    ("Header yo'q, qat'iy rejim?", ["422", "200", "415", "404"], "JSON emas."),
    ("Header yo'q, qat'iy emas?", ["200", "422", "415", "500"], "JSON deb o'qiladi."),
    ("+json turlari?", ["Qabul qilinadi", "Rad etiladi", "Faqat GET", "Xato"], "JSON oilasi."),
    ("Hujum turi?", ["CSRF", "XSS", "SQL injection", "SSRF"], "Preflight'siz."),
    ("Sozlama?", ["strict_content_type", "json_only", "check_type", "content_strict"], "FastAPI(...)."),
]
