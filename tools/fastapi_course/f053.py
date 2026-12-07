"""53-mavzu: Ma'lumotni oqim sifatida yuborish — StreamingResponse (FastAPI hujjati: Stream Data, Custom Response).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Stream Data, Custom Response: StreamingResponse, FileResponse). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 53,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Oqimli javob (StreamingResponse)",
    "emoji": "📦",
    "description": "Bayt va matn oqimlari: StreamingResponse, generator va media_type, CSV eksport, Content-Disposition bilan yuklab olish, fayldan bo'laklab o'qish va JSON Lines/SSE bilan farqi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 53.1
    {
        "id": "53.1",
        "title": "StreamingResponse: generator va media_type",
        "body": [
            ("p", "44–45-mavzularda FastAPI'ning o'zi elementlarni JSON Lines yoki SSE formatiga aylantirdi. Ba'zan esa yuboriladigan narsa JSON emas: CSV jadval, matnli log, video, arxiv. "
                  "Bunday **ixtiyoriy** baytlar oqimi uchun `StreamingResponse` bor — unga baytlar yoki matn bo'laklarini beradigan generator va javob turi (`media_type`) beriladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

BUYURTMALAR = [(1, "Aziz", 150000), (2, "Malika", 89000), (3, "Olim", 240000)]


def csv_qatorlar():
    yield "id,mijoz,summa\\n"
    for bid, mijoz, summa in BUYURTMALAR:
        print(f"{bid}-qator yuborildi")
        yield f"{bid},{mijoz},{summa}\\n"


@app.get("/hisobot.csv")
def hisobot():
    return StreamingResponse(
        csv_qatorlar(),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="buyurtmalar.csv"'},
    )''',
                "http": [("GET", "/hisobot.csv", {"show_headers": ["content-type", "content-disposition"]})],
                "out": '''1-qator yuborildi
2-qator yuborildi
3-qator yuborildi
→ GET /hisobot.csv
← 200
  content-type: text/csv; charset=utf-8
  content-disposition: attachment; filename="buyurtmalar.csv"
id,mijoz,summa
1,Aziz,150000
2,Malika,89000
3,Olim,240000''',
                "lines": [(9, "Generator bo'laklarni bittadan beradi — butun hisobot xotirada yig'ilmaydi. Matn (`str`) ham, bayt (`bytes`) ham bo'lishi mumkin."),
                          (18, "`StreamingResponse` — har `yield` bo'lagini kelishi bilan mijozga yuboradi."),
                          (20, "`media_type` — `Content-Type`. FastAPI baytlar ichiga qaramaydi, shuning uchun turini o'zingiz aytasiz."),
                          (21, "`Content-Disposition: attachment` — brauzer faylni ko'rsatmasdan **yuklab oladi**, `filename` — saqlanadigan nom.")],
            }),
            ("table", [
                ["Vosita", "Element nima", "Format", "Qachon"],
                ["`yield` + `Iterable[Model]` (44)", "Pydantic modeli / qiymat", "JSON Lines", "Dastur uchun ma'lumot oqimi"],
                ["`EventSourceResponse` (45)", "Model / `ServerSentEvent`", "SSE", "Brauzerga jonli xabarlar"],
                ["`StreamingResponse` (53)", "`bytes` yoki `str`", "Siz belgilaysiz", "CSV, log, video, arxiv"],
            ]),
            ("warn", "`StreamingResponse` ichidagi ma'lumot `response_model` orqali tekshirilmaydi va hujjatga ham yozilmaydi — u xom baytlar. Tuzilmali ma'lumot uchun 44-mavzudagi usul afzal."),
            ("summary", [
                "`StreamingResponse(generator, media_type=...)` — ixtiyoriy bayt/matn oqimi.",
                "Generator bo'laklarni bittadan beradi — server xotirasi tejaladi.",
                "`Content-Disposition: attachment; filename=...` — yuklab olish.",
            ]),
        ],
        "exercises": [
            ("Ixtiyoriy baytlar oqimini yuboradigan javob klassi?", ["StreamingResponse"]),
            ("Brauzer faylni yuklab olishi uchun qaysi javob header'i ishlatiladi?", ["Content-Disposition", "content-disposition"]),
            ("CSV uchun `media_type` qiymati?", ["text/csv"]),
        ],
        "quiz": [
            ("StreamingResponse'ga nima beriladi?", ["Bayt yoki matn beruvchi generator", "Pydantic modeli", "Lug'at", "Fayl nomi"], "Iterator."),
            ("`media_type` kim belgilaydi?", ["Dasturchi", "FastAPI avtomatik", "Brauzer", "Pydantic"], "Baytlarga qaralmaydi."),
            ("`attachment` nima qiladi?", ["Faylni yuklab oldiradi", "Sahifada ko'rsatadi", "Siqadi", "Shifrlaydi"], "Content-Disposition."),
            ("StreamingResponse ma'lumoti response_model bilan tekshiriladimi?", ["Yo'q", "Ha", "Faqat CSV", "Faqat JSON"], "Xom baytlar."),
            ("Tuzilmali JSON oqimi uchun afzalroq?", ["yield + Iterable[Model] (JSON Lines)", "StreamingResponse", "FileResponse", "HTMLResponse"], "44-mavzu."),
        ],
    },
    # ------------------------------------------------------------------ 53.2
    {
        "id": "53.2",
        "title": "Fayldan bo'laklab o'qish, FileResponse va mavzu xulosasi",
        "body": [
            ("p", "Katta faylni (masalan, 2 GB video) `open(...).read()` bilan to'liq o'qib yuborish serverni xotirasiz qoldiradi. To'g'ri yo'l — faylni **bo'laklab** o'qib, oqim sifatida berish. "
                  "Diskdagi tayyor fayl uchun esa `FileResponse` qulayroq: u bo'laklab o'qishni, hajm va turni o'zi bajaradi:"),
            ("code", {
                "files": {"video.bin": "0123456789" * 3},
                "code": '''from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse

app = FastAPI()
BOLAK = 8


def bolaklab(yol: str):
    with open(yol, "rb") as f:
        while bolak := f.read(BOLAK):
            print("bo'lak:", len(bolak), "bayt")
            yield bolak


@app.get("/oqim")
def oqim():
    return StreamingResponse(bolaklab("video.bin"), media_type="application/octet-stream")


@app.get("/fayl")
def fayl():
    return FileResponse("video.bin", media_type="application/octet-stream", filename="dars.bin")''',
                "http": [("GET", "/oqim", {"show_headers": ["content-length"]}),
                         ("GET", "/fayl", {"show_headers": ["content-length", "content-disposition"]})],
                "out": '''bo'lak: 8 bayt
bo'lak: 8 bayt
bo'lak: 8 bayt
bo'lak: 6 bayt
→ GET /oqim
← 200
012345678901234567890123456789

→ GET /fayl
← 200
  content-length: 30
  content-disposition: attachment; filename="dars.bin"
012345678901234567890123456789''',
                "lines": [(5, "Bo'lak hajmi misolda 8 bayt; haqiqiy loyihada odatda 64 KB – 1 MB."),
                          (9, "`with` — oqim tugagach (yoki uzilsa) fayl albatta yopiladi."),
                          (10, "`f.read(BOLAK)` bo'sh bayt qaytarganda (fayl oxiri) sikl to'xtaydi. `:=` — o'qib, darhol tekshirish."),
                          (16, "Oqim hajmi oldindan noma'lum, shuning uchun `content-length` yo'q — javob bo'laklab (chunked) yuboriladi."),
                          (21, "`FileResponse` — diskdagi fayl uchun tayyor yechim: hajmni (`content-length`) biladi, `filename` berilsa `Content-Disposition` ni o'zi qo'shadi.")],
            }),
            ("tip", "Faylni brauzerda **ochish** kerak bo'lsa (PDF, rasm), `FileResponse(..., content_disposition_type=\"inline\")` ishlating; standart holatda `filename` berilsa yuklab olinadi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Vaziyat", "Yechim"],
                ["Generatsiya qilinadigan matn/bayt (CSV, log)", "`StreamingResponse(gen(), media_type=...)`"],
                ["Diskdagi tayyor fayl", "`FileResponse(yol, filename=...)`"],
                ["Katta faylni o'z mantiqingiz bilan", "bo'laklab o'qiydigan generator + `StreamingResponse`"],
                ["Tuzilmali ma'lumot oqimi", "`yield` + `Iterable[Model]` (44)"],
            ]),
            ("summary", [
                "Katta faylni to'liq o'qimang — bo'laklab `yield` qiling.",
                "Oqimda `content-length` yo'q; `FileResponse` esa hajmni biladi.",
                "`FileResponse(..., filename=...)` — yuklab olish nomi bilan.",
                "Keyingi mavzu: endpoint'ning ilg'or OpenAPI sozlamalari.",
            ]),
        ],
        "exercises": [
            ("Diskdagi faylni javob sifatida qaytaradigan klass?", ["FileResponse"]),
            ("Faylni brauzerda ochish uchun `content_disposition_type` qiymati?", ["inline", "\"inline\""]),
        ],
        "quiz": [
            ("2 GB faylni `read()` bilan to'liq o'qish?", ["Xotirani to'ldiradi — bo'laklab o'qish kerak", "Normal", "Tezroq", "Xavfsizroq"], "Bo'laklar."),
            ("StreamingResponse'da content-length?", ["Odatda yo'q", "Har doim bor", "Faqat CSV'da", "Xato"], "Hajm noma'lum."),
            ("`FileResponse(filename=...)` qo'shadigan header?", ["Content-Disposition", "Location", "ETag faqat", "Set-Cookie"], "Yuklab olish."),
            ("Fayl yopilishini kafolatlash?", ["with open(...)", "f.close() oxirida", "del f", "Kerak emas"], "Kontekst."),
            ("`while bolak := f.read(n):` qachon to'xtaydi?", ["Fayl oxirida bo'sh bayt kelganda", "Hech qachon", "Birinchi bo'lakda", "Xatoda"], "Bo'sh = False."),
        ],
    },
]

HOMEWORK = [
    "1) 42-mavzudagi kitoblar bazasidan CSV eksport yozing: `select(Kitob)` natijasini qatorma-qator `yield` qiling va `kitoblar.csv` nomi bilan yuklab olinsin.",
    "2) `/sertifikat/{id}` endpoint'i diskdagi PDF'ni `FileResponse` bilan brauzerda ochsin (`inline`), `?yuklab=1` bo'lsa esa yuklab olinsin.",
]

EXTRA = [
    ("Ixtiyoriy oqim?", ["StreamingResponse", "JSONResponse", "HTMLResponse", "RedirectResponse"], "Baytlar."),
    ("Diskdagi fayl?", ["FileResponse", "StreamingResponse", "Response", "StaticFiles"], "Tayyor."),
    ("Yuklab olish header'i?", ["Content-Disposition", "Content-Type", "Location", "Accept"], "attachment."),
    ("Katta fayl?", ["Bo'laklab o'qish", "read() bilan", "base64", "JSON'ga aylantirish"], "Xotira."),
    ("CSV media_type?", ["text/csv", "application/json", "text/html", "image/png"], "Jadval."),
]
