"""32-mavzu: Ichma-ich bog'liqliklar (FastAPI hujjati: Sub-dependencies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Sub-dependencies). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 32,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Ichma-ich bog'liqliklar",
    "emoji": "🪆",
    "description": "Bog'liqlik o'zi ham boshqa bog'liqlikka tayanishi mumkin: zanjir qurish, bir so'rov ichida natijani keshlash va use_cache=False.",
}

LESSONS = [
    # ------------------------------------------------------------------ 32.1
    {
        "id": "32.1",
        "title": "Bog'liqliklar zanjiri",
        "body": [
            ("p", "Bog'liqlik funksiyasining parametrlari endpoint parametrlari bilan bir xil qoidada o'qiladi. Demak bog'liqlikning o'zi ham `Depends(...)` parametrga ega bo'la oladi. "
                  "Shunday qilib kichik, bitta vazifali bo'laklardan zanjir yig'iladi. Misol: token o'qish → foydalanuvchini topish → admin ekanini tekshirish:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()

TOKENLAR = {"t-aziz": "aziz", "t-malika": "malika"}
ROLLAR = {"aziz": "talaba", "malika": "admin"}


def token_olish(x_token: Annotated[str, Header()]) -> str:
    return x_token


def foydalanuvchi(token: Annotated[str, Depends(token_olish)]) -> str:
    if token not in TOKENLAR:
        raise HTTPException(status_code=401, detail="Token yaroqsiz")
    return TOKENLAR[token]


def admin(login: Annotated[str, Depends(foydalanuvchi)]) -> str:
    if ROLLAR[login] != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin uchun")
    return login


@app.get("/men")
def men(login: Annotated[str, Depends(foydalanuvchi)]):
    return {"login": login}


@app.delete("/kurslar/{kid}")
def kurs_ochir(kid: int, login: Annotated[str, Depends(admin)]):
    return {"ochirildi": kid, "kim": login}''',
                "http": [("GET", "/men", {"headers": {"X-Token": "t-aziz"}}),
                         ("DELETE", "/kurslar/7", {"headers": {"X-Token": "t-aziz"}}),
                         ("DELETE", "/kurslar/7", {"headers": {"X-Token": "t-malika"}}),
                         ("DELETE", "/kurslar/7", {"headers": {"X-Token": "soxta"}}),
                         ("DELETE", "/kurslar/7")],
                "out": '''→ GET /men
  X-Token: t-aziz
← 200
{"login": "aziz"}

→ DELETE /kurslar/7
  X-Token: t-aziz
← 403
{"detail": "Faqat admin uchun"}

→ DELETE /kurslar/7
  X-Token: t-malika
← 200
{"ochirildi": 7, "kim": "malika"}

→ DELETE /kurslar/7
  X-Token: soxta
← 401
{"detail": "Token yaroqsiz"}

→ DELETE /kurslar/7
← 422
{"detail": [{"type": "missing", "loc": ["header", "x-token"], "msg": "Field required", "input": null}]}''',
                "lines": [(11, "Zanjirning birinchi bo'g'ini: faqat header'ni o'qiydi. Header yo'q bo'lsa — 422 (oxirgi so'rov)."),
                          (15, "Ikkinchi bo'g'in o'zi ham `Depends` ga tayanadi: token tayyor holda keladi, uni foydalanuvchiga aylantiradi."),
                          (21, "Uchinchi bo'g'in: foydalanuvchi tayyor, faqat rolni tekshiradi. Har bo'g'in bitta ish qiladi."),
                          (27, "`/men` ga faqat tizimga kirganlik kerak — zanjirning o'rtasidan ulanadi."),
                          (32, "`DELETE` uchun admin kerak — FastAPI butun zanjirni o'zi yechadi: `admin` → `foydalanuvchi` → `token_olish`.")],
            }),
            ("p", "To'rtta xato holat to'rt xil javob berdi va endpoint'larning ichida bitta ham `if` yo'q. 401 — \"kim ekaningizni bilmaymiz\", 403 — \"bilamiz, lekin ruxsat yo'q\" (21-mavzu). "
                  "Haqiqiy loyihada aynan shu zanjir (token → joriy foydalanuvchi → faol/admin tekshiruvi) 37–39-mavzularda quriladi."),
            ("summary", [
                "Bog'liqlik o'z parametrlarida `Depends(...)` ga ega bo'lishi mumkin — zanjir.",
                "Har bo'g'in bitta vazifa: o'qish, topish, ruxsatni tekshirish.",
                "Endpoint zanjirning kerakli bo'g'iniga ulanadi; FastAPI qolganini o'zi yechadi.",
            ]),
        ],
        "exercises": [
            ("Tizimga kirgan, lekin ruxsati yo'q foydalanuvchiga qaysi status kod?", ["403"]),
            ("Token umuman noma'lum bo'lsa qaysi status kod?", ["401"]),
        ],
        "quiz": [
            ("Bog'liqlik boshqa bog'liqlikka tayanishi mumkinmi?", ["Ha", "Yo'q", "Faqat klassda", "Faqat async'da"], "Zanjir."),
            ("Zanjirdagi birinchi bo'g'in `HTTPException` ko'tarsa?", ["Keyingi bo'g'inlar va endpoint chaqirilmaydi", "Hammasi chaqiriladi", "Faqat endpoint chaqiriladi", "500"], "To'xtaydi."),
            ("Kichik bo'g'inlarga bo'lishning foydasi?", ["Har bo'g'inni alohida qayta ishlatish", "Tezlik", "Kamroq so'rov", "Majburiy"], "/men va /kurslar."),
            ("Majburiy header yo'q bo'lsa?", ["422", "401", "403", "404"], "Tekshiruv xatosi."),
            ("401 va 403 farqi?", ["401 — kimligi noma'lum, 403 — ruxsat yo'q", "Farqi yo'q", "401 — ruxsat yo'q", "403 — server xatosi"], "21-mavzu."),
        ],
    },
    # ------------------------------------------------------------------ 32.2
    {
        "id": "32.2",
        "title": "Bir so'rovda kesh va use_cache=False",
        "body": [
            ("p", "Bitta bog'liqlik zanjirning bir necha joyida uchrashi mumkin: endpoint ham, uning boshqa bog'liqligi ham `foydalanuvchi` ni so'raydi. "
                  "Bazaga ikki marta murojaat qilish isrof bo'lardi. Shuning uchun FastAPI bir **so'rov** ichida bog'liqlik natijasini eslab qoladi va qayta chaqirmaydi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI()
chaqiruvlar = []


def foydalanuvchi() -> str:
    chaqiruvlar.append("foydalanuvchi")
    return "aziz"


def til_aniqla(login: Annotated[str, Depends(foydalanuvchi)]) -> str:
    return "uz" if login == "aziz" else "en"


def tasodifiy_id() -> int:
    chaqiruvlar.append("id")
    return len(chaqiruvlar)


@app.get("/profil")
def profil(
    login: Annotated[str, Depends(foydalanuvchi)],
    til: Annotated[str, Depends(til_aniqla)],
    a: Annotated[int, Depends(tasodifiy_id, use_cache=False)],
    b: Annotated[int, Depends(tasodifiy_id, use_cache=False)],
):
    return {"login": login, "til": til, "a": a, "b": b, "chaqiruvlar": chaqiruvlar}''',
                "http": [("GET", "/profil")],
                "out": '''→ GET /profil
← 200
{"login": "aziz", "til": "uz", "a": 2, "b": 3, "chaqiruvlar": ["foydalanuvchi", "id", "id"]}''',
                "lines": [(10, "Har chaqiruvni ro'yxatga yozamiz — `foydalanuvchi` necha marta ishlaganini ko'rish uchun."),
                          (14, "`til_aniqla` ham `foydalanuvchi` ga tayanadi — demak u so'rovda ikki joyda kerak."),
                          (25, "Endpoint'da ham `foydalanuvchi` bor. Lekin u faqat **bir marta** chaqiriladi, ikkinchi joyga eslab qolingan natija beriladi."),
                          (27, "`use_cache=False` — keshni o'chiradi: bog'liqlik har uchragan joyda qayta chaqiriladi. `a` va `b` turli qiymat oldi.")],
            }),
            ("p", "`chaqiruvlar` ro'yxatida `foydalanuvchi` bir marta, `id` esa ikki marta. Kesh faqat **bitta so'rov** davomida yashaydi: keyingi so'rovda hammasi qaytadan chaqiriladi. "
                  "Shuning uchun undan \"so'rovlar orasida saqlash\" uchun foydalanib bo'lmaydi — bu oddiy takrorni oldini olish."),
            ("tip", "`use_cache=False` kamdan-kam kerak bo'ladi: masalan, bog'liqlik har safar yangi qiymat (tasodifiy son, vaqt belgisi) berishi shart bo'lganda."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Holat", "Natija"],
                ["Bog'liqlik ichida `Depends`", "Zanjir; FastAPI tartibni o'zi aniqlaydi"],
                ["Bir bog'liqlik bir so'rovda bir necha joyda", "Bir marta chaqiriladi, natija qayta ishlatiladi"],
                ["`Depends(f, use_cache=False)`", "Har uchragan joyda qayta chaqiriladi"],
                ["Keyingi so'rov", "Kesh yo'q — hammasi qaytadan"],
            ]),
            ("summary", [
                "Bir so'rov ichida bog'liqlik natijasi keshlanadi.",
                "`use_cache=False` — har safar qayta chaqirish.",
                "Kesh so'rovlar orasida saqlanmaydi.",
                "Keyingi mavzu: qiymati kerak bo'lmagan bog'liqliklar — dekoratordagi `dependencies`.",
            ]),
        ],
        "exercises": [
            ("Bog'liqlikni har safar qayta chaqirish uchun `Depends` argumenti? (`...=False`)", ["use_cache", "use_cache=False"]),
            ("Bitta so'rovda ikki joyda kerak bo'lgan bog'liqlik (keshi yoqilgan) necha marta chaqiriladi?", ["1", "bir"]),
        ],
        "quiz": [
            ("Bog'liqlik keshi qancha yashaydi?", ["Bitta so'rov davomida", "Ilova ishlaguncha", "1 daqiqa", "Abadiy"], "So'rov ichida."),
            ("`use_cache=False` nima qiladi?", ["Har uchragan joyda qayta chaqiradi", "Keshni ilova darajasida yoqadi", "Bog'liqlikni o'chiradi", "Xato"], "Kesh o'chadi."),
            ("Kesh nima uchun foydali?", ["Bazaga takror murojaatni oldini oladi", "So'rovlar orasida saqlaydi", "Xavfsizlik", "Tezroq javob kodi"], "Bitta so'rovda."),
            ("Kesh standart holatda?", ["Yoqilgan", "O'chirilgan", "Faqat async'da", "Faqat klassda"], "use_cache=True."),
            ("Qachon `use_cache=False` kerak?", ["Har safar yangi qiymat kerak bo'lganda", "Har doim", "Hech qachon", "Faqat POST'da"], "Masalan tasodifiy son."),
        ],
    },
]

HOMEWORK = [
    "1) `til_olish` (header) → `tarjimon` (til bo'yicha lug'at) → endpoint zanjirini yozing. Til noma'lum bo'lsa 406 qaytsin.",
    "2) Bitta endpoint'da `foydalanuvchi` ni uch xil bog'liqlik orqali so'rang va u necha marta chaqirilganini hisoblang. Keyin `use_cache=False` bilan solishtiring.",
]

EXTRA = [
    ("Bog'liqlik ichida Depends?", ["Mumkin — zanjir", "Mumkin emas", "Faqat bitta", "Faqat klassda"], "Sub-dependency."),
    ("Kesh qancha yashaydi?", ["Bir so'rov", "Bir kun", "Abadiy", "Bir daqiqa"], "So'rov ichida."),
    ("`use_cache=False`?", ["Har safar chaqirish", "Keshni saqlash", "Xato", "Bir marta"], "Kesh o'chadi."),
    ("Zanjirda xato ko'tarilsa?", ["Qolgani chaqirilmaydi", "Davom etadi", "500", "Takrorlanadi"], "To'xtaydi."),
    ("403 qachon?", ["Ruxsat yo'q", "Kim ekani noma'lum", "Topilmadi", "Server xatosi"], "Forbidden."),
]
