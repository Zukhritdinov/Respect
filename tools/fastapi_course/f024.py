"""24-mavzu: Fayl yuklash (FastAPI hujjati: Request Files).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Request Files), OWASP File Upload Cheat Sheet (xavfsizlik).
Talab: `python-multipart`. Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 24,
    "group": "3-qism: Forma va fayllar",
    "title": "Fayl yuklash",
    "emoji": "📸",
    "description": "multipart/form-data, File() va bytes, UploadFile va uning atributlari, bir nechta fayl, ixtiyoriy fayl va fayl yuklashda xavfsizlik qoidalari.",
}

LESSONS = [
    # ------------------------------------------------------------------ 24.1
    {
        "id": "24.1",
        "title": "UploadFile: faylni qabul qilish",
        "body": [
            ("p", "Fayl (rasm, PDF, Excel) JSON ichida yuborilmaydi — buning uchun formaning maxsus turi **`multipart/form-data`** ishlatiladi. U bitta so'rovda matnli maydonlarni ham, fayllarni ham "
                  "\"bo'laklar\" (parts) ko'rinishida olib keladi. HTML'da bu `<form enctype=\"multipart/form-data\">` va `<input type=\"file\">` bilan yoziladi."),
            ("p", "FastAPI'da faylni qabul qilishning asosiy usuli — `UploadFile` turi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, UploadFile

app = FastAPI()


@app.post("/yuklash")
async def yuklash(fayl: UploadFile):
    mazmun = await fayl.read()
    return {"nom": fayl.filename, "turi": fayl.content_type, "hajm": fayl.size, "boshi": mazmun[:5].decode()}''',
                "http": [("POST", "/yuklash", {"files": {"fayl": ("eslatma.txt", b"Salom, dunyo!", "text/plain")}}), ("POST", "/yuklash")],
                "out": '''→ POST /yuklash
  fayl: fayl = eslatma.txt (13 bayt, text/plain)
← 200
{"nom": "eslatma.txt", "turi": "text/plain", "hajm": 13, "boshi": "Salom"}

→ POST /yuklash
← 422
{"detail": [{"type": "missing", "loc": ["body", "fayl"], "msg": "Field required", "input": null}]}''',
                "lines": [(1, "`UploadFile` — FastAPI'dan import qilinadi. Uning uchun alohida `File()` belgisi shart emas — tur izohining o'zi yetarli."),
                          (6, "`async def` — chunki faylni o'qish asinxron (`await`) amal. Asinxronlik 2-mavzuda tushuntirilgan."),
                          (7, "`await fayl.read()` — fayl mazmuni baytlar (`bytes`) ko'rinishida."),
                          (8, "`filename` — mijoz kompyuteridagi fayl nomi, `content_type` — fayl turi (MIME), `size` — baytlardagi hajm.")],
            }),
            ("table", [
                ["Atribut / metod", "Nima beradi"],
                ["`filename`", "Mijoz yuborgan fayl nomi (`rasm.png`)"],
                ["`content_type`", "MIME turi (`image/png`, `application/pdf`)"],
                ["`size`", "Hajm (baytlarda)"],
                ["`await read()`", "Butun mazmun (`bytes`)"],
                ["`await seek(0)`", "O'qish joyini boshiga qaytarish"],
                ["`file`", "Python fayl obyekti (sinxron kodda ishlatish uchun)"],
            ]),
            ("tip", "`UploadFile` faylni xotirada ma'lum hajmgacha saqlaydi, undan kattasini esa vaqtinchalik faylga yozadi (\"spooled\" fayl). Shuning uchun katta fayllar ham serverning operativ xotirasini to'ldirib yubormaydi."),
            ("summary", [
                "Fayllar `multipart/form-data` bilan yuboriladi.",
                "`fayl: UploadFile` — fayl nomi, turi, hajmi va mazmuni (`await fayl.read()`).",
                "Fayl yuborilmasa — 422 `missing`.",
            ]),
        ],
        "exercises": [
            ("Fayl yuborish uchun forma turi (Content-Type)?", ["multipart/form-data"]),
            ("`UploadFile` ning fayl nomini beradigan atributi?", ["filename"]),
            ("Fayl mazmunini o'qish uchun nima yoziladi? (`await fayl....()`)", ["read", "await fayl.read()", "fayl.read()"]),
        ],
        "quiz": [
            ("Faylni JSON ichida yuborish to'g'rimi?", ["Yo'q, multipart/form-data ishlatiladi", "Ha", "Faqat rasm", "Faqat kichik fayl"], "Fayl — multipart."),
            ("`fayl.content_type` nima?", ["MIME turi (image/png)", "Fayl nomi", "Hajm", "Mazmun"], "Tur."),
            ("Nega `async def`?", ["`await fayl.read()` asinxron amal", "Majburiy sintaksis", "Tezlik uchun", "Fayl katta bo'lgani uchun"], "await."),
            ("Katta fayl serverda qayerda saqlanadi?", ["Ma'lum hajmdan keyin vaqtinchalik faylda", "Doim xotirada", "Bazada", "Hech qayerda"], "Spooled fayl."),
            ("`UploadFile` uchun `File()` belgisi shartmi?", ["Yo'q", "Ha", "Faqat async", "Faqat bir nechta fayl"], "Tur izohi yetarli."),
        ],
    },
    # ------------------------------------------------------------------ 24.2
    {
        "id": "24.2",
        "title": "bytes, bir nechta va ixtiyoriy fayllar",
        "body": [
            ("p", "Kichik fayllar uchun soddaroq usul bor: parametr turi `bytes` va belgi `File()`. FastAPI faylni to'liq o'qib, mazmunini to'g'ridan-to'g'ri beradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, File, UploadFile

app = FastAPI()


@app.post("/kichik")
def kichik(fayl: Annotated[bytes, File()]):
    return {"hajm": len(fayl)}


@app.post("/galereya")
async def galereya(rasmlar: list[UploadFile]):
    return [{"nom": r.filename, "hajm": r.size} for r in rasmlar]


@app.post("/avatar")
async def avatar(rasm: UploadFile | None = None):
    if rasm is None:
        return {"avatar": "standart.png"}
    return {"avatar": rasm.filename}''',
                "http": [("POST", "/kichik", {"files": {"fayl": ("a.txt", b"salom", "text/plain")}}),
                         ("POST", "/galereya", {"files": [("rasmlar", ("1.jpg", b"aaaa", "image/jpeg")), ("rasmlar", ("2.jpg", b"bbbbbb", "image/jpeg"))]}),
                         ("POST", "/avatar")],
                "out": '''→ POST /kichik
  fayl: fayl = a.txt (5 bayt, text/plain)
← 200
{"hajm": 5}

→ POST /galereya
  fayl: rasmlar = 1.jpg (4 bayt, image/jpeg)
  fayl: rasmlar = 2.jpg (6 bayt, image/jpeg)
← 200
[{"nom": "1.jpg", "hajm": 4}, {"nom": "2.jpg", "hajm": 6}]

→ POST /avatar
← 200
{"avatar": "standart.png"}''',
                "lines": [(9, "`bytes` + `File()` — butun fayl xotiraga o'qiladi. Fayl nomi va turi haqida ma'lumot **yo'q**. Faqat kichik fayllar uchun."),
                          (14, "`list[UploadFile]` — bir xil nomli bir nechta fayl (HTML'da `<input type=\"file\" multiple>`)."),
                          (19, "Ixtiyoriy fayl: `UploadFile | None = None`. Yuborilmasa — `None`.")],
            }),
            ("table", [
                ["", "`bytes` + `File()`", "`UploadFile`"],
                ["Xotira", "Butun fayl xotirada", "Kattasi diskda vaqtinchalik"],
                ["Fayl nomi, turi", "Yo'q", "Bor"],
                ["Funksiya", "Oddiy `def` ham bo'ladi", "O'qish uchun `async def` + `await`"],
                ["Qachon", "Juda kichik fayllar", "Deyarli har doim"],
            ]),
            ("summary", [
                "`bytes` + `File()` — sodda, lekin butun fayl xotirada va metadata yo'q.",
                "`list[UploadFile]` — bir nechta fayl; `UploadFile | None = None` — ixtiyoriy fayl.",
                "Odatda `UploadFile` afzal.",
            ]),
        ],
        "exercises": [
            ("Bir nechta faylni qabul qilish uchun tur izohi?", ["list[UploadFile]"]),
            ("Ixtiyoriy fayl uchun tur izohi va standart qiymat? (`rasm: ...`)", ["UploadFile | None = None", "UploadFile|None=None"]),
        ],
        "quiz": [
            ("`bytes` + `File()` ning kamchiligi?", ["Butun fayl xotirada, nomi va turi yo'q", "Ishlamaydi", "Faqat async", "Faqat rasm"], "Kichik fayllar uchun."),
            ("Bir nechta fayl?", ["`list[UploadFile]`", "`UploadFile[]`", "`set[UploadFile]`", "Mumkin emas"], "Ro'yxat."),
            ("`rasm: UploadFile | None = None` yuborilmasa?", ["None", "422", "Bo'sh fayl", "500"], "Ixtiyoriy."),
            ("Katta video uchun qaysi tur?", ["UploadFile", "bytes", "str", "Form"], "Xotirani to'ldirmaydi."),
            ("`bytes` bilan oddiy `def` ishlatish mumkinmi?", ["Ha", "Yo'q", "Faqat Python 3.14", "Faqat GET"], "await kerak emas."),
        ],
    },
    # ------------------------------------------------------------------ 24.3
    {
        "id": "24.3",
        "title": "Fayl yuklashda xavfsizlik va mavzu xulosasi",
        "body": [
            ("p", "Fayl yuklash — eng xavfli imkoniyatlardan biri. Mijoz yuborgan **hamma narsa** — fayl nomi, `content_type`, hatto kengaytma — soxta bo'lishi mumkin. Quyidagi misolda "
                  "\"rasm\" aslida rasm emas, lekin `content_type` va nomi rasmdek ko'rinadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, UploadFile

app = FastAPI()

RASM_IMZOLARI = {b"\\x89PNG": "image/png", b"\\xff\\xd8\\xff": "image/jpeg"}
MAKS_HAJM = 2 * 1024 * 1024


@app.post("/avatar")
async def avatar(rasm: UploadFile):
    mazmun = await rasm.read(MAKS_HAJM + 1)
    if len(mazmun) > MAKS_HAJM:
        return {"xato": "fayl 2 MB dan katta"}
    haqiqiy = next((tur for imzo, tur in RASM_IMZOLARI.items() if mazmun.startswith(imzo)), None)
    return {"aytilgan_tur": rasm.content_type, "haqiqiy_tur": haqiqiy, "qabul": haqiqiy is not None}''',
                "http": [("POST", "/avatar", {"files": {"rasm": ("men.png", b"\x89PNG\r\n\x1a\n...", "image/png")}}),
                         ("POST", "/avatar", {"files": {"rasm": ("men.png", b"<script>alert(1)</script>", "image/png")}})],
                "out": '''→ POST /avatar
  fayl: rasm = men.png (11 bayt, image/png)
← 200
{"aytilgan_tur": "image/png", "haqiqiy_tur": "image/png", "qabul": true}

→ POST /avatar
  fayl: rasm = men.png (25 bayt, image/png)
← 200
{"aytilgan_tur": "image/png", "haqiqiy_tur": null, "qabul": false}''',
                "lines": [(5, "Fayl turini mazmunning **birinchi baytlari** (\"sehrli raqamlar\", magic bytes) bo'yicha aniqlaymiz: PNG doim `\\x89PNG`, JPEG — `\\xff\\xd8\\xff` bilan boshlanadi."),
                          (6, "Maksimal hajm — 2 MB. Chegara bo'lmasa, kimdir gigabaytli fayl yuborib serverni to'ldirishi mumkin."),
                          (11, "Ko'pi bilan `MAKS + 1` bayt o'qiymiz: katta faylni butunlay xotiraga yuklamasdan, chegaradan oshganini bilib olamiz."),
                          (13, "Hozircha xatoni lug'at bilan qaytaramiz; to'g'ri usul — 413 yoki 422 status kodli `HTTPException` (26-mavzu)."),
                          (14, "Mazmun qaysi imzo bilan boshlansa, o'sha tur; hech biriga mos kelmasa — `None`."),
                          (15, "Ikkinchi so'rovda mijoz `image/png` deb aytdi, lekin mazmun — HTML/JavaScript. Biz uni rad etdik.")],
            }),
            ("warn", "Fayl yuklashning asosiy qoidalari: (1) hajmni cheklang; (2) turni `content_type` ga emas, mazmunga qarab tekshiring; (3) mijoz yuborgan `filename` ni diskda **ishlatmang** — "
                     "`../../etc/passwd` kabi nom bilan boshqa papkaga yozib yuborish mumkin, o'zingiz yangi nom yarating (masalan, `uuid4().hex + \".png\"`); "
                     "(4) yuklangan fayllarni kod bajariladigan papkada saqlamang."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Bitta fayl", "`fayl: UploadFile`"],
                ["Kichik fayl baytlari", "`fayl: Annotated[bytes, File()]`"],
                ["Bir nechta fayl", "`fayllar: list[UploadFile]`"],
                ["Ixtiyoriy fayl", "`fayl: UploadFile | None = None`"],
                ["Mazmunni o'qish", "`await fayl.read()` (`async def` ichida)"],
            ]),
            ("summary", [
                "Fayl nomi va `content_type` — mijoz kiritgan ma'lumot, ularga ishonmang.",
                "Hajmni cheklang, turni mazmun boshidagi baytlar bo'yicha tekshiring, nomni o'zingiz yarating.",
                "Keyingi mavzu: fayl va forma maydonlarini bitta so'rovda birga qabul qilish.",
            ]),
        ],
        "exercises": [
            ("PNG fayl mazmuni qaysi to'rt belgi bilan boshlanadi? (birinchi bayt `\\x89` dan keyingi uchta harf)", ["PNG"]),
            ("Mijoz yuborgan fayl nomini diskda to'g'ridan-to'g'ri ishlatish xavfsizmi? (ha/yo'q)", ["yo'q", "yoq"]),
        ],
        "quiz": [
            ("`content_type: image/png` bo'lsa, fayl haqiqatan rasmmi?", ["Kafolat yo'q — mijoz soxtalashtira oladi", "Ha", "Faqat HTTPS da", "Faqat PNG bo'lsa"], "Mazmunni tekshiring."),
            ("Fayl turini ishonchliroq aniqlash usuli?", ["Mazmun boshidagi \"sehrli\" baytlar", "Kengaytma", "content_type", "Fayl nomi"], "Magic bytes."),
            ("`filename = \"../../etc/passwd\"` xavfi?", ["Boshqa papkaga yozib yuborish (path traversal)", "Sekinlik", "422", "Xavfi yo'q"], "Nomni o'zingiz yarating."),
            ("Hajm chegarasi nega kerak?", ["Katta fayllar bilan serverni to'ldirishning oldini olish", "Tezlik uchun", "Majburiy", "Chiroyli"], "Resurs himoyasi."),
            ("`await rasm.read(MAKS + 1)` nega `+1`?", ["Chegaradan oshganini butun faylni o'qimasdan bilish uchun", "Xato", "Tasodif", "Majburiy"], "Bitta ortiqcha bayt."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /hujjatlar` — faqat PDF qabul qilsin (mazmun `%PDF` bilan boshlanishi kerak), 5 MB gacha. Faylni `uuid4().hex + \".pdf\"` nomi bilan vaqtinchalik papkaga saqlang.",
    "2) `POST /galereya` — 1 dan 5 tagacha rasm qabul qilsin; har birining haqiqiy turini aniqlab qaytarsin.",
]

EXTRA = [
    ("Fayllar qanday formatda yuboriladi?", ["multipart/form-data", "application/json", "text/plain", "x-www-form-urlencoded"], "Bo'laklar."),
    ("Faylni qabul qilishning asosiy turi?", ["UploadFile", "bytes", "str", "File"], "Metadata bilan."),
    ("Bir nechta fayl?", ["`list[UploadFile]`", "`UploadFiles`", "`File(many=True)`", "Mumkin emas"], "Ro'yxat."),
    ("`content_type` ga ishonish mumkinmi?", ["Yo'q", "Ha", "PNG bo'lsa", "Kichik bo'lsa"], "Mijoz kiritadi."),
    ("Fayl nomini qanday saqlash kerak?", ["O'zingiz yaratgan nom bilan (uuid)", "Mijoz nomi bilan", "Nomsiz", "Kengaytmasiz"], "Path traversal."),
]
