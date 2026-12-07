"""83-mavzu: JSON ichida baytlar — Base64 (FastAPI hujjati: JSON with Bytes as Base64).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — JSON with Bytes as Base64), Pydantic hujjati (val_json_bytes, ser_json_bytes).
Barcha misollar ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 83,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "JSON ichida baytlar (Base64)",
    "emoji": "📦",
    "description": "JSON faqat matn tashiydi: bytes maydon standart holatda qanday o'qiladi, val_json_bytes va ser_json_bytes bilan Base64, javobdagi URL-xavfsiz alifbo tuzog'i va hajm narxi.",
}

LESSONS = [
    {
        "id": "83.1",
        "title": "val_json_bytes va ser_json_bytes",
        "body": [
            ("p", "JSON — faqat matn. Rasm, imzo yoki shifrlangan ma'lumot esa baytlar. Ularni JSON ichida yuborish **shart** bo'lsa, Base64 matniga aylantiriladi. "
                  "Pydantic'da `bytes` maydon bor, lekin standart holatda u Base64'ni **ochmaydi** — matnni shundayligicha baytga aylantiradi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Oddiy(BaseModel):
    data: bytes


class Base64li(BaseModel):
    model_config = {"val_json_bytes": "base64", "ser_json_bytes": "base64"}
    data: bytes


@app.post("/oddiy")
def oddiy(b: Oddiy):
    return {"uzunligi": len(b.data), "ichida": repr(b.data)}


@app.post("/base64")
def base64li(b: Base64li):
    return {"uzunligi": len(b.data), "ichida": repr(b.data)}''',
                "http": [("POST", "/oddiy", {"json": {"data": "c2Fsb20="}}),
                         ("POST", "/base64", {"json": {"data": "c2Fsb20="}}),
                         ("POST", "/base64", {"json": {"data": "!!!"}})],
                "out": '''→ POST /oddiy
  body: {"data": "c2Fsb20="}
← 200
{"uzunligi": 8, "ichida": "b'c2Fsb20='"}

→ POST /base64
  body: {"data": "c2Fsb20="}
← 200
{"uzunligi": 5, "ichida": "b'salom'"}

→ POST /base64
  body: {"data": "!!!"}
← 422
{"detail": [{"type": "bytes_invalid_encoding", "loc": ["body", "data"], "msg": "Data should be valid base64: Invalid symbol 33, offset 0.", "input": "!!!", "ctx": {"encoding": "base64", "encoding_error": "Invalid symbol 33, offset 0."}}]}''',
                "lines": [(8, "Standart: `\"c2Fsb20=\"` matni 8 baytga aylandi — Base64 ochilmadi."),
                          (12, "`val_json_bytes=\"base64\"` — kirishda Base64'ni ochish; `ser_json_bytes=\"base64\"` — javobda Base64'ga o'rash."),
                          (23, "Endpoint'ga tayyor baytlar keldi (`salom`, 5 bayt). Noto'g'ri Base64 — 422.")],
            }),
            ("h3", "Tuzoq: javobdagi alifbo boshqacha"),
            ("p", "Base64'ning ikki alifbosi bor: **standart** (`+` va `/`) va **URL-xavfsiz** (`-` va `_`). Pydantic kirishda ikkalasini ham qabul qiladi, javobda esa **URL-xavfsiz** alifboni ishlatadi:"),
            ("code", {
                "code": '''import base64

from pydantic import BaseModel


class Fayl(BaseModel):
    model_config = {"val_json_bytes": "base64", "ser_json_bytes": "base64"}
    data: bytes


jpeg_boshi = bytes([0xFF, 0xD8, 0xFF, 0xE0])
print("standart:    ", base64.b64encode(jpeg_boshi).decode())
print("URL-xavfsiz: ", base64.urlsafe_b64encode(jpeg_boshi).decode())

standart = Fayl.model_validate_json('{"data": "/9j/4A=="}')
url_xavfsiz = Fayl.model_validate_json('{"data": "_9j_4A=="}')
print("ikkalasi bir xil o'qildi:", standart == url_xavfsiz)
print("javobda:", standart.model_dump_json())

hajm = 300_000
print("300 KB rasm Base64'da:", len(base64.b64encode(bytes(hajm))), "belgi")''',
                "out": '''standart:     /9j/4A==
URL-xavfsiz:  _9j_4A==
ikkalasi bir xil o'qildi: True
javobda: {"data":"_9j_4A=="}
300 KB rasm Base64'da: 400000 belgi''',
                "lines": [(12, "Standart alifboda `/` bor — URL va fayl nomlarida muammo tug'diradi."),
                          (13, "URL-xavfsiz alifboda `/` → `_`, `+` → `-`."),
                          (18, "Javob URL-xavfsiz alifboda. Brauzerdagi `atob()` esa faqat standart alifboni tushunadi — frontend avval `-` ni `+` ga, `_` ni `/` ga almashtirishi kerak."),
                          (21, "Base64 hajmni uchdan bir qismga (33%) oshiradi.")],
            }),
            ("warn", "Katta fayllarni Base64'da yubormang: hajm 33% ortadi va butun fayl xotiraga yuklanadi. Yuklash uchun `UploadFile` (24), yuborish uchun `FileResponse` (53) ishlating. Base64 — faqat kichik ma'lumot JSON ichida bo'lishi **shart** bo'lsa."),
            ("table", [
                ["Sozlama", "Qachon", "Standart"],
                ["`val_json_bytes`", "Kirish: JSON → baytlar", "`utf8` (Base64 ochilmaydi)"],
                ["`ser_json_bytes`", "Javob: baytlar → JSON", "`utf8` (UTF-8 bo'lmagan baytlarda xato)"],
                ["`\"base64\"`", "Ikkalasi uchun", "Kirish: ikkala alifbo; javob: URL-xavfsiz"],
            ]),
            ("summary", [
                "Standart `bytes` maydon Base64'ni ochmaydi.",
                "`model_config = {\"val_json_bytes\": \"base64\", \"ser_json_bytes\": \"base64\"}`.",
                "Javob URL-xavfsiz alifboda (`-`, `_`) — brauzer `atob()` uchun almashtirish kerak.",
                "Hajm +33%; katta fayllar uchun `UploadFile`/`FileResponse`.",
                "Keyingi mavzu: qat'iy Content-Type tekshiruvi.",
            ]),
        ],
        "exercises": [
            ("JSON'dan o'qishda Base64'ni ochadigan sozlama nomi?", ["val_json_bytes"]),
            ("Javobda baytlarni Base64'ga o'raydigan sozlama nomi?", ["ser_json_bytes"]),
            ("Natija nima?\n`import base64`\n`print(base64.b64encode(b\"abc\").decode())`", ["YWJj"], 'import base64\nprint(base64.b64encode(b"abc").decode())'),
        ],
        "quiz": [
            ("Standart `data: bytes` ga `\"c2Fsb20=\"` kelsa?", ["8 bayt — matn shundayligicha", "5 bayt — ochiladi", "422", "None"], "utf8."),
            ("Base64 hajmni qancha oshiradi?", ["Taxminan 33%", "Oshirmaydi", "2 baravar", "10%"], "3 bayt → 4 belgi."),
            ("Pydantic javobda qaysi alifboni ishlatadi?", ["URL-xavfsiz (- va _)", "Standart (+ va /)", "Tasodifiy", "Hex"], "atob tuzog'i."),
            ("Noto'g'ri Base64 kelsa?", ["422", "500", "Bo'sh baytlar", "200"], "bytes_invalid_encoding."),
            ("10 MB rasm yuborish uchun?", ["UploadFile", "Base64 JSON", "Query", "Header"], "24-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) Foydalanuvchi imzosi (kichik PNG, 20 KB gacha) JSON ichida Base64'da kelsin: PNG ekanini birinchi baytlardan (24.3) va hajmini tekshiring.",
    "2) JavaScript funksiyasini yozing: URL-xavfsiz Base64'ni `atob()` tushunadigan ko'rinishga aylantirsin.",
]

EXTRA = [
    ("Kirish sozlamasi?", ["val_json_bytes", "ser_json_bytes", "json_bytes", "base64_in"], "Validatsiya."),
    ("Chiqish sozlamasi?", ["ser_json_bytes", "val_json_bytes", "json_out", "base64_out"], "Seriyalash."),
    ("Javob alifbosi?", ["URL-xavfsiz", "Standart", "Hex", "Base32"], "- va _."),
    ("Hajm narxi?", ["+33%", "0%", "+100%", "-33%"], "3 → 4."),
    ("Katta fayl?", ["UploadFile", "Base64", "bytes maydon", "Header"], "Samarali."),
]
