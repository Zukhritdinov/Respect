"""20-mavzu: Qo'shimcha modellar (FastAPI hujjati: Extra Models).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Extra Models), Lubanovich (web/service/data qatlamlari —
har qatlam o'z modeli). Eskirgan joy: `.dict()` → `.model_dump()`. Barcha misollar TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 20,
    "group": "2-qism: Javoblar",
    "title": "Qo'shimcha modellar",
    "emoji": "🧬",
    "description": "Bitta ma'lumot uchun bir nechta model (kirish, chiqish, baza), merosxo'rlik bilan takrorni kamaytirish, **model_dump() bilan modeldan modelga o'tish, Union va lug'at javoblar.",
}

LESSONS = [
    # ------------------------------------------------------------------ 20.1
    {
        "id": "20.1",
        "title": "Kirish, chiqish va baza modellari",
        "body": [
            ("p", "Bitta \"foydalanuvchi\" tushunchasi ilovada uch xil ko'rinishda yashaydi:"),
            ("table", [
                ["Model", "Qayerda", "Parol bilan nima"],
                ["`FoydalanuvchiKirish`", "Mijoz yuboradi", "Ochiq parol bor"],
                ["`FoydalanuvchiJavob`", "Mijozga qaytadi", "Parol **yo'q**"],
                ["`FoydalanuvchiBaza`", "Bazada saqlanadi", "Faqat parol **xeshi**"],
            ]),
            ("p", "Uchta model uchta joyda `login`, `email` maydonlarini takrorlamasligi uchun umumiy qismni asosiy modelga chiqarib, qolganlari undan meros oladi:"),
            ("code", {
                "code": '''import hashlib

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class FoydalanuvchiAsos(BaseModel):
    login: str
    ism: str | None = None


class FoydalanuvchiKirish(FoydalanuvchiAsos):
    parol: str


class FoydalanuvchiJavob(FoydalanuvchiAsos):
    pass


class FoydalanuvchiBaza(FoydalanuvchiAsos):
    parol_xeshi: str


def bazaga_saqla(f: FoydalanuvchiKirish) -> FoydalanuvchiBaza:
    xesh = hashlib.sha256(f.parol.encode()).hexdigest()[:12]
    return FoydalanuvchiBaza(**f.model_dump(), parol_xeshi=xesh)


@app.post("/foydalanuvchilar", response_model=FoydalanuvchiJavob)
def yarat(f: FoydalanuvchiKirish):
    saqlangan = bazaga_saqla(f)
    print("bazada:", saqlangan)
    return saqlangan''',
                "http": [("POST", "/foydalanuvchilar", {"json": {"login": "aziz", "ism": "Aziz", "parol": "maxfiy123"}})],
                "out": '''bazada: login='aziz' ism='Aziz' parol_xeshi='e4db33cb2196'
→ POST /foydalanuvchilar
  body: {"login": "aziz", "ism": "Aziz", "parol": "maxfiy123"}
← 200
{"login": "aziz", "ism": "Aziz"}''',
                "lines": [(9, "Asosiy model — hamma variantlarda bor maydonlar bir joyda."),
                          (14, "Kirish modeli asosiy maydonlarga parolni qo'shadi."),
                          (18, "Javob modeli asosiy model bilan bir xil — `pass` (yangi maydon yo'q). Alohida nom esa hujjatni tushunarli qiladi."),
                          (26, "Parolni hech qachon ochiq saqlamang. Bu yerda soddalik uchun sha256 — haqiqiy loyihada maxsus algoritm (bcrypt/argon2) ishlatiladi, 39-mavzu."),
                          (27, "`**f.model_dump()` — kirish modelining barcha maydonlari kalit so'zli argument bo'lib yoyiladi, ustiga `parol_xeshi` qo'shiladi. Ortiqcha `parol` maydoni baza modelida yo'q, u tashlab yuboriladi."),
                          (34, "Baza modelini qaytaramiz, lekin `response_model` uni javob modeliga filtrlaydi — xesh ham mijozga ketmaydi.")],
            }),
            ("p", "Terminaldagi birinchi qator — funksiya ichidagi `print`: bazada xesh saqlangan. Mijoz esa faqat login va ismni oldi. "
                  "Shu tarzda har bir qatlam (veb, servis, baza) o'z modeliga ega — Lubanovich kitobida tavsiya etilgan tuzilma."),
            ("warn", "`**f.model_dump()` bilan yaratishda baza modelida `parol` maydoni yo'qligi uchun u jimgina tashlab yuborildi (Pydantic standart rejimi). "
                     "Bu qulay, lekin `extra=\"forbid\"` li modelda xato beradi — bunday holatda `f.model_dump(exclude={\"parol\"})` ishlating."),
            ("summary", [
                "Bitta tushuncha uchun bir nechta model: kirish, javob, baza.",
                "Umumiy maydonlar asosiy modelda, variantlar undan meros oladi.",
                "Modeldan modelga: `Yangi(**eski.model_dump(), qoshimcha=...)`.",
                "Parol faqat xesh sifatida saqlanadi va hech qachon javobga chiqmaydi.",
            ]),
        ],
        "exercises": [
            ("Bir modelning maydonlarini boshqa modelga kalit so'zli argument sifatida yoyish uchun `model_dump()` oldidan qaysi belgi yoziladi?", ["**"]),
            ("Natija nima?\n`from pydantic import BaseModel`\n`class A(BaseModel):`\n`    x: int`\n`class B(A):`\n`    y: int`\n`a = A(x=1)`\n`print(B(**a.model_dump(), y=2))`", ["x=1 y=2"],
             'from pydantic import BaseModel\nclass A(BaseModel):\n    x: int\nclass B(A):\n    y: int\na = A(x=1)\nprint(B(**a.model_dump(), y=2))'),
        ],
        "quiz": [
            ("Bazada parol qanday saqlanadi?", ["Xesh ko'rinishida", "Ochiq matn", "Shifrlangan va javobda", "Saqlanmaydi"], "39-mavzu."),
            ("Umumiy maydonlarni takrorlamaslik usuli?", ["Asosiy modeldan meros olish", "Nusxa ko'chirish", "Global o'zgaruvchi", "Bitta model hamma joyda"], "Merosxo'rlik."),
            ("`FoydalanuvchiBaza(**kirish.model_dump(), parol_xeshi=x)` da `parol` maydoni?", ["Tashlab yuboriladi (modelda yo'q)", "Saqlanadi", "Xato", "Xeshlanadi"], "Standart rejim."),
            ("`class Javob(Asos): pass` nega kerak?", ["Hujjatda aniq nom bo'lishi va kelajakda farqlanishi uchun", "Majburiy", "Tezlik uchun", "Keraksiz"], "Tushunarlilik."),
            ("`extra=\"forbid\"` li modelga ortiqcha maydon bilan yaratsa?", ["Xato — `exclude` bilan olib tashlash kerak", "Jim o'tadi", "Avtomatik o'chadi", "Ogohlantirish"], "Qat'iy rejim."),
        ],
    },
    # ------------------------------------------------------------------ 20.2
    {
        "id": "20.2",
        "title": "Union javoblar va mavzu xulosasi",
        "body": [
            ("p", "Ba'zan endpoint holatga qarab ikki xil shakldagi javob qaytaradi. Masalan, uy hayvonlari katalogida mushukning zoti yo'q, itning esa bor. Qaytish turini `A | B` qilib yozish mumkin:"),
            ("code", {
                "code": '''from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mushuk(BaseModel):
    tur: Literal["mushuk"]
    ism: str


class It(BaseModel):
    tur: Literal["it"]
    ism: str
    zot: str


HAYVONLAR = {1: {"tur": "it", "ism": "Bars", "zot": "alabay"}, 2: {"tur": "mushuk", "ism": "Mosh"}}


@app.get("/hayvonlar/{hid}")
def hayvon(hid: int) -> It | Mushuk:
    return HAYVONLAR[hid]''',
                "http": [("GET", "/hayvonlar/1"), ("GET", "/hayvonlar/2")],
                "out": '''→ GET /hayvonlar/1
← 200
{"tur": "it", "ism": "Bars", "zot": "alabay"}

→ GET /hayvonlar/2
← 200
{"tur": "mushuk", "ism": "Mosh"}''',
                "lines": [(10, "`tur` maydoni — \"belgi\": har bir model faqat bitta aniq qiymatni qabul qiladi. Shu orqali Pydantic qaysi model mos kelishini aniq ajratadi."),
                          (23, "`It | Mushuk` — javob ikki modeldan biriga mos kelishi kerak. `/docs` da ikkala sxema ham \"anyOf\" bo'lib ko'rsatiladi.")],
            }),
            ("tip", "Union'da tartib muhim bo'lishi mumkin: Pydantic avval aniqroq mos keladigan modelni tanlashga harakat qiladi, lekin modellar o'xshash bo'lsa, `Literal` belgisi kabi ajratuvchi maydon qo'shish ishonchli yo'l. "
                    "Murakkabroq holatlar uchun Pydantic'da \"discriminated union\" (`Field(discriminator=\"tur\")`) bor."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Vazifa", "Yechim"],
                ["Kirish/chiqish/baza farqi", "Asosiy model + meros olgan variantlar"],
                ["Modeldan modelga o'tish", "`Yangi(**eski.model_dump(), ...)`"],
                ["Maxfiy maydonni yashirish", "Javob modelida bo'lmasin + `response_model`"],
                ["Ikki xil javob", "`-> A | B`, ajratuvchi `Literal` maydon bilan"],
                ["Ro'yxat / lug'at javob", "`-> list[A]`, `-> dict[str, float]`"],
            ]),
            ("summary", [
                "Union javob: `-> It | Mushuk`; ajratuvchi `Literal` maydon tanlovni aniq qiladi.",
                "Har bir qatlam o'z modeliga ega — kod xavfsizroq va tushunarliroq.",
                "Keyingi mavzu: javob status kodlari (201, 204, 404...).",
            ]),
        ],
        "exercises": [
            ("Ikki modeldan biri qaytishi mumkin bo'lgan qaytish turi qanday yoziladi? (`It` va `Mushuk`)", ["It | Mushuk", "Mushuk | It"]),
            ("Union'da modellarni ajratish uchun qulay maydon turi? (`typing` dan)", ["Literal"]),
        ],
        "quiz": [
            ("`-> It | Mushuk` va `{\"tur\": \"mushuk\", \"ism\": \"Mosh\"}`?", ["Mushuk sifatida qaytadi", "422", "500", "It sifatida"], "Literal belgi."),
            ("Union javob `/docs` da qanday ko'rinadi?", ["anyOf — ikkala sxema", "Faqat birinchisi", "Ko'rinmaydi", "Bitta birlashgan model"], "OpenAPI anyOf."),
            ("Modellarni ishonchli ajratish usuli?", ["Literal ajratuvchi maydon (discriminator)", "Maydonlar tartibi", "Model nomi", "Tasodif"], "Aniq tanlov."),
            ("Qatlamlar bo'yicha alohida modellar foydasi?", ["Xavfsizlik va tushunarlilik", "Tezlik", "Kamroq fayl", "Majburiy"], "Lubanovich tavsiyasi."),
            ("Hech biriga mos kelmasa?", ["500 (ResponseValidationError)", "422", "200", "None"], "Javob xatosi."),
        ],
    },
]

HOMEWORK = [
    "1) `Kurs` uchun uch model: `KursYaratish` (nom, narx, ichki_izoh), `KursJavob` (id, nom, narx), `KursBaza` (id, nom, narx, ichki_izoh, yaratilgan). `POST /kurslar` javobda `ichki_izoh` chiqmasin.",
    "2) `GET /tolovlar/{id}` — `Karta | Naqd` qaytarsin (`usul: Literal[...]` ajratuvchi bilan; kartada `oxirgi_4_raqam` bor).",
]

EXTRA = [
    ("Umumiy maydonlar qayerda?", ["Asosiy modelda", "Har bir modelda takror", "Global lug'atda", "Dekoratorda"], "Meros."),
    ("Modeldan modelga o'tish?", ["`Yangi(**eski.model_dump())`", "`Yangi(eski)`", "`eski.to(Yangi)`", "`copy(eski)`"], "Yoyish."),
    ("Parol javobda bo'lishi kerakmi?", ["Hech qachon", "Ha", "Xeshi bo'lsa", "Faqat admin uchun"], "Maxfiy."),
    ("Ikki xil javob turi?", ["`-> A | B`", "`-> A, B`", "`-> [A, B]`", "Mumkin emas"], "Union."),
    ("Pydantic v2 da `.dict()` o'rniga?", ["`.model_dump()`", "`.to_dict()`", "`.json()`", "`.asdict()`"], "v2 nomi."),
]
