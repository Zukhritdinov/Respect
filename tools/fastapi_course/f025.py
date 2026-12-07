"""25-mavzu: Forma va fayllar birga (FastAPI hujjati: Request Forms and Files).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Request Forms and Files). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 25,
    "group": "3-qism: Forma va fayllar",
    "title": "Forma va fayllar birga",
    "emoji": "📝",
    "description": "Bitta multipart so'rovda matnli forma maydonlari va fayllarni birga qabul qilish; amaliyot: e'lon joylash formasi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 25.1
    {
        "id": "25.1",
        "title": "Amaliyot: e'lon joylash (maydonlar + rasmlar)",
        "body": [
            ("p", "Haqiqiy formalarda fayl yolg'iz kelmaydi: e'lon joylashda sarlavha, narx, tavsif **va** rasmlar birga yuboriladi. `multipart/form-data` buni bitta so'rovda qiladi, "
                  "FastAPI'da esa `Form()` va `UploadFile` parametrlari bir funksiyada erkin aralashadi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Form, UploadFile

app = FastAPI()


@app.post("/elonlar")
async def elon(
    sarlavha: Annotated[str, Form(min_length=5, max_length=80)],
    narx: Annotated[int, Form(gt=0)],
    rasmlar: list[UploadFile],
    tavsif: Annotated[str, Form()] = "",
    kelishiladi: Annotated[bool, Form()] = False,
):
    jami_hajm = sum(r.size for r in rasmlar)
    return {
        "sarlavha": sarlavha,
        "narx": narx,
        "kelishiladi": kelishiladi,
        "rasmlar": [r.filename for r in rasmlar],
        "jami_hajm": jami_hajm,
        "tavsif_bor": bool(tavsif),
    }''',
                "http": [("POST", "/elonlar", {"data": {"sarlavha": "Velosiped sotiladi", "narx": "1200000", "kelishiladi": "on"},
                                               "files": [("rasmlar", ("old.jpg", b"\xff\xd8\xff" + b"0" * 7, "image/jpeg")), ("rasmlar", ("yon.jpg", b"\xff\xd8\xff" + b"0" * 17, "image/jpeg"))]}),
                         ("POST", "/elonlar", {"data": {"sarlavha": "Velo", "narx": "0"}})],
                "out": '''→ POST /elonlar
  forma: sarlavha=Velosiped sotiladi, narx=1200000, kelishiladi=on
  fayl: rasmlar = old.jpg (10 bayt, image/jpeg)
  fayl: rasmlar = yon.jpg (20 bayt, image/jpeg)
← 200
{"sarlavha": "Velosiped sotiladi", "narx": 1200000, "kelishiladi": true, "rasmlar": ["old.jpg", "yon.jpg"], "jami_hajm": 30, "tavsif_bor": false}

→ POST /elonlar
  forma: sarlavha=Velo, narx=0
← 422
{"detail": [{"type": "string_too_short", "loc": ["body", "sarlavha"], "msg": "String should have at least 5 characters", "input": "Velo", "ctx": {"min_length": 5}}, {"type": "greater_than", "loc": ["body", "narx"], "msg": "Input should be greater than 0", "input": "0", "ctx": {"gt": 0}}, {"type": "missing", "loc": ["body", "rasmlar"], "msg": "Field required", "input": null}]}''',
                "lines": [(10, "Matnli maydonlar — `Form()` bilan, qoidalari bilan."),
                          (12, "Rasmlar — majburiy, kamida bitta. Fayllar va forma maydonlari bitta `multipart` so'rov tanasida keladi."),
                          (13, "Ixtiyoriy matn maydoni va checkbox — standart qiymatlar bilan."),
                          (16, "Har bir `UploadFile` ning `size` atributi bor — jami hajmni hisoblaymiz.")],
            }),
            ("p", "Ikkinchi so'rovda uchta muammo birdan ko'rsatildi: sarlavha qisqa, narx 0, rasm yo'q. Forma maydonlari va fayllar bir xil `body` manbasida tekshiriladi."),
            ("warn", "Forma va fayllar bilan birga JSON body yuborib bo'lmaydi (22.1-dars). Murakkab tuzilmali ma'lumot (masalan, xususiyatlar ro'yxati) kerak bo'lsa, uni bitta forma maydonida JSON matn sifatida yuborib, "
                     "serverda `Model.model_validate_json(maydon)` bilan tekshirish mumkin."),
            ("table", [
                ["Parametr", "Manba"],
                ["`x: Annotated[str, Form()]`", "multipart/urlencoded forma maydoni"],
                ["`f: UploadFile`", "multipart fayl bo'lagi"],
                ["`f: list[UploadFile]`", "bir xil nomli bir nechta fayl"],
                ["`m: Annotated[Model, Form()]`", "forma maydonlari modeli (23-mavzu)"],
            ]),
            ("summary", [
                "`Form()` maydonlari va `UploadFile` bitta endpoint'da erkin aralashadi.",
                "Hammasi bitta `multipart/form-data` so'rov tanasida keladi va `body` manbasida tekshiriladi.",
                "JSON body bilan aralashtirib bo'lmaydi; murakkab ma'lumotni JSON matnli forma maydonida yuborish mumkin.",
                "Keyingi mavzu: xatolarni to'g'ri status kodlari bilan qaytarish (`HTTPException`).",
            ]),
        ],
        "exercises": [
            ("Forma maydonlari va fayllar birga qaysi Content-Type bilan yuboriladi?", ["multipart/form-data"]),
            ("JSON matnni Pydantic modeliga tekshirib o'giradigan metod? (`Model....(matn)`)", ["model_validate_json"]),
        ],
        "quiz": [
            ("`Form()` va `UploadFile` bitta endpoint'da bo'ladimi?", ["Ha", "Yo'q", "Faqat async", "Faqat bitta fayl bilan"], "multipart ikkalasini olib keladi."),
            ("Forma + fayl + JSON body birga?", ["Mumkin emas", "Mumkin", "Faqat PUT", "Faqat kichik JSON"], "Body bitta formatda."),
            ("Fayl yo'q, `rasmlar: list[UploadFile]` majburiy — xato?", ["422 missing", "200 bo'sh ro'yxat", "None", "500"], "Majburiy."),
            ("Fayl va forma xatolari qaysi manbada?", ["body", "form", "files", "query"], "Bitta tana."),
            ("Forma ichida murakkab tuzilma yuborish usuli?", ["JSON matnli maydon + model_validate_json", "Mumkin emas", "Query", "Header"], "Amaliy yechim."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /rezyume` — `ism`, `kasb`, `tajriba_yil` (0–50) forma maydonlari va `fayl` (faqat PDF, 24.3-darsdagi tekshiruv bilan) hamda ixtiyoriy `rasm`.",
    "2) `xususiyatlar` maydonida JSON matn (`[{\"nom\": \"rang\", \"qiymat\": \"qizil\"}]`) qabul qilib, `model_validate_json` bilan tekshiring.",
]

EXTRA = [
    ("Forma + fayl birga?", ["multipart/form-data", "application/json", "text/plain", "urlencoded"], "Bo'laklar."),
    ("Bitta endpoint'da Form va UploadFile?", ["Mumkin", "Mumkin emas", "Faqat GET", "Faqat sinxron"], "Erkin aralashadi."),
    ("Forma bilan JSON body?", ["Aralashmaydi", "Aralashadi", "Faqat PATCH", "Faqat async"], "Bitta format."),
    ("`UploadFile.size`?", ["Baytlardagi hajm", "Kengligi", "Nomi uzunligi", "Bo'laklar soni"], "Hajm."),
    ("Forma maydoni xatosida `loc`?", ["[\"body\", nom]", "[\"form\", nom]", "[\"file\", nom]", "[nom]"], "Body."),
]
