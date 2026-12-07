"""21-mavzu: Javob status kodi (FastAPI hujjati: Response Status Code).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Response Status Code), MDN: HTTP response status codes.
Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 21,
    "group": "2-qism: Javoblar",
    "title": "Javob status kodi",
    "emoji": "🚦",
    "description": "status_code parametri, fastapi.status konstantalari, 201 Created va 204 No Content, status kod guruhlari va qaysi holatda qaysi kod ishlatiladi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 21.1
    {
        "id": "21.1",
        "title": "status_code: 201 va 204",
        "body": [
            ("p", "Hozirgacha muvaffaqiyatli javoblarimiz doim **200 OK** edi. Lekin HTTP'da \"muvaffaqiyat\"ning turlari bor: yangi narsa yaratilganda — **201 Created**, "
                  "javobda qaytaradigan hech narsa bo'lmasa (masalan, o'chirishda) — **204 No Content**. To'g'ri kod mijozga natija haqida qo'shimcha aniq ma'lumot beradi."),
            ("code", {
                "code": '''from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

KITOBLAR: dict[int, str] = {}


class Kitob(BaseModel):
    nom: str


@app.post("/kitoblar", status_code=status.HTTP_201_CREATED)
def yarat(k: Kitob):
    kid = len(KITOBLAR) + 1
    KITOBLAR[kid] = k.nom
    return {"id": kid, "nom": k.nom}


@app.delete("/kitoblar/{kid}", status_code=status.HTTP_204_NO_CONTENT)
def ochir(kid: int):
    KITOBLAR.pop(kid, None)''',
                "http": [("POST", "/kitoblar", {"json": {"nom": "Sarob"}}), ("DELETE", "/kitoblar/1")],
                "out": '''→ POST /kitoblar
  body: {"nom": "Sarob"}
← 201
{"id": 1, "nom": "Sarob"}

→ DELETE /kitoblar/1
← 204''',
                "lines": [(1, "`status` — barcha status kodlari nomli konstantalar ko'rinishida. `201` raqami o'rniga `status.HTTP_201_CREATED` yozish o'qishni osonlashtiradi va muharrir avtomatik to'ldiradi."),
                          (13, "`status_code=` — muvaffaqiyatli javob kodi. Bu dekorator parametri, funksiya parametri emas."),
                          (20, "204 — \"bajarildi, qaytaradigan narsa yo'q\". Javobda tana bo'lmaydi."),
                          (22, "Funksiya hech narsa qaytarmaydi (`None`) — 204 uchun aynan shu kerak.")],
            }),
            ("p", "204 javobida tana umuman yo'q — natijada `←` qatoridan keyin hech narsa chiqmadi. `/docs` ham har bir endpoint uchun ko'rsatilgan kodni hujjatda yozadi."),
            ("warn", "`status_code` faqat **muvaffaqiyatli** javob kodini belgilaydi. Xato bo'lganda (masalan, kitob topilmasa) boshqa kod qaytarish uchun `HTTPException` kerak — 26-mavzu. "
                     "Funksiya ichida kodni o'zgartirish usuli — 61-mavzuda."),
            ("summary", [
                "`@app.post(..., status_code=status.HTTP_201_CREATED)` — yaratishda 201.",
                "`status_code=204` — tanasiz javob; funksiya `None` qaytaradi.",
                "`from fastapi import status` — nomli konstantalar, raqamlardan ko'ra tushunarli.",
            ]),
        ],
        "exercises": [
            ("Yangi resurs yaratilganda qaytariladigan status kodi?", ["201"]),
            ("Tanasiz muvaffaqiyatli javob kodi?", ["204"]),
            ("Natija nima?\n`from fastapi import status`\n`print(status.HTTP_404_NOT_FOUND)`", ["404"], 'from fastapi import status\nprint(status.HTTP_404_NOT_FOUND)'),
        ],
        "quiz": [
            ("POST bilan yangi kitob yaratildi — eng to'g'ri kod?", ["201", "200", "204", "202"], "Created."),
            ("DELETE muvaffaqiyatli, qaytaradigan narsa yo'q?", ["204", "200", "201", "404"], "No Content."),
            ("`status_code=` qayerda yoziladi?", ["Dekoratorda", "Funksiya parametrida", "Return'da", "Modelda"], "Dekorator parametri."),
            ("`status.HTTP_201_CREATED` ning qiymati?", ["201", "\"Created\"", "200", "True"], "Oddiy int."),
            ("`status_code` xato holatlari kodini ham belgilaydimi?", ["Yo'q, faqat muvaffaqiyatli javob", "Ha", "Faqat 404", "Faqat 500"], "Xatolar — HTTPException."),
        ],
    },
    # ------------------------------------------------------------------ 21.2
    {
        "id": "21.2",
        "title": "Status kod guruhlari va mavzu xulosasi",
        "body": [
            ("p", "Status kodning birinchi raqami uning guruhini bildiradi. Kodni yodlash shart emas — guruhni bilsangiz, ma'nosini taxmin qila olasiz:"),
            ("table", [
                ["Guruh", "Ma'nosi", "Eng ko'p uchraydiganlari"],
                ["1xx", "Ma'lumot (jarayon davom etmoqda)", "`101 Switching Protocols` (WebSocket, 71-mavzu)"],
                ["2xx", "Muvaffaqiyat", "`200 OK`, `201 Created`, `204 No Content`"],
                ["3xx", "Yo'naltirish", "`307 Temporary Redirect` (3.4-dars), `304 Not Modified`"],
                ["4xx", "**Mijoz** xatosi", "`400`, `401`, `403`, `404`, `405`, `409`, `422`, `429`"],
                ["5xx", "**Server** xatosi", "`500 Internal Server Error`, `503 Service Unavailable`"],
            ]),
            ("p", "4xx kodlari orasidagi farqlar ayniqsa muhim — ular mijozga **nima qilish kerakligini** aytadi:"),
            ("table", [
                ["Kod", "Ma'nosi", "Misol holat"],
                ["`400 Bad Request`", "So'rov mantiqan noto'g'ri", "Chegirma kodi muddati o'tgan"],
                ["`401 Unauthorized`", "Kimligingiz noma'lum — tizimga kiring", "Token yo'q yoki yaroqsiz"],
                ["`403 Forbidden`", "Kimligingiz ma'lum, lekin ruxsat yo'q", "Oddiy foydalanuvchi admin sahifasida"],
                ["`404 Not Found`", "Resurs topilmadi", "`/kitoblar/999`"],
                ["`409 Conflict`", "Holat to'qnashuvi", "Bunday login allaqachon band"],
                ["`422 Unprocessable Entity`", "Ma'lumot tekshiruvdan o'tmadi", "FastAPI avtomatik qaytaradi"],
                ["`429 Too Many Requests`", "Juda ko'p so'rov", "Daqiqasiga 100 tadan ortiq"],
            ]),
            ("code", {
                "code": '''from fastapi import status

for nom in ["HTTP_200_OK", "HTTP_401_UNAUTHORIZED", "HTTP_403_FORBIDDEN", "HTTP_409_CONFLICT"]:
    print(nom, "=", getattr(status, nom))''',
                "out": "HTTP_200_OK = 200\nHTTP_401_UNAUTHORIZED = 401\nHTTP_403_FORBIDDEN = 403\nHTTP_409_CONFLICT = 409",
                "lines": [(3, "Konstanta nomlari bir xil qolipda: `HTTP_` + raqam + inglizcha nom."),
                          (4, "`getattr(obyekt, nom)` — atributni nomi (matn) bo'yicha olish.")],
            }),
            ("tip", "401 va 403 ni chalkashtirmang: 401 — \"siz kimsiz?\" (kirish kerak), 403 — \"sizni bilaman, lekin mumkin emas\". Xavfsizlik mavzularida (36–39) ikkalasini ham ishlatamiz."),
            ("summary", [
                "Birinchi raqam — guruh: 2xx muvaffaqiyat, 4xx mijoz xatosi, 5xx server xatosi.",
                "401 — kirish kerak, 403 — ruxsat yo'q, 404 — topilmadi, 409 — to'qnashuv, 422 — ma'lumot noto'g'ri.",
                "Keyingi mavzularda forma va fayllarni qabul qilamiz, 26-mavzuda esa xato kodlarini o'zimiz qaytaramiz.",
            ]),
        ],
        "exercises": [
            ("\"Kimligingiz ma'lum, lekin ruxsat yo'q\" holati uchun kod?", ["403"]),
            ("\"Bunday login allaqachon band\" holati uchun eng mos kod?", ["409"]),
        ],
        "quiz": [
            ("5xx guruhi kimning xatosi?", ["Serverning", "Mijozning", "Brauzerning", "DNS'ning"], "Server xatosi."),
            ("Token yo'q — kod?", ["401", "403", "404", "400"], "Kimligi noma'lum."),
            ("Oddiy foydalanuvchi admin sahifasini so'radi — kod?", ["403", "401", "404", "500"], "Ruxsat yo'q."),
            ("Daqiqasiga juda ko'p so'rov — kod?", ["429", "503", "400", "409"], "Too Many Requests."),
            ("307 qaysi guruh?", ["Yo'naltirish (3xx)", "Muvaffaqiyat", "Mijoz xatosi", "Server xatosi"], "Redirect."),
            ("422 ni odatda kim qaytaradi?", ["FastAPI avtomatik, tekshiruvdan o'tmaganda", "Faqat biz qo'lda", "Brauzer", "Nginx"], "Pydantic tekshiruvi."),
        ],
    },
]

HOMEWORK = [
    "1) Kurslar CRUD: `POST /kurslar` (201), `GET /kurslar/{id}` (200), `DELETE /kurslar/{id}` (204). Har birini TestClient bilan tekshirib, status kodlarini chiqaring.",
    "2) Quyidagi holatlar uchun kod tanlang va sababini yozing: parol noto'g'ri; kurs to'lgan; fayl juda katta; server bazaga ulana olmadi.",
]

EXTRA = [
    ("Yaratish uchun kod?", ["201", "200", "204", "301"], "Created."),
    ("Tanasiz javob?", ["204", "200", "201", "404"], "No Content."),
    ("Status konstantalari qayerdan?", ["`from fastapi import status`", "`import http_codes`", "`pydantic.status`", "`typing`"], "fastapi.status."),
    ("4xx nimani bildiradi?", ["Mijoz xatosi", "Server xatosi", "Muvaffaqiyat", "Yo'naltirish"], "Client error."),
    ("401 va 403 farqi?", ["401 — kirish kerak, 403 — ruxsat yo'q", "Bir xil", "401 — server xatosi", "403 — topilmadi"], "Autentifikatsiya va avtorizatsiya."),
]
