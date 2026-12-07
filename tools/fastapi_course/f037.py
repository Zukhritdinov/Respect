"""37-mavzu: Joriy foydalanuvchini olish (FastAPI hujjati: Get Current User).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Get Current User). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 37,
    "group": "6-qism: Xavfsizlik",
    "title": "Joriy foydalanuvchini olish",
    "emoji": "👤",
    "description": "Tokendan foydalanuvchi modeliga: get_current_user bog'liqligi, yaroqsiz tokenga to'g'ri 401 javobi va JoriyFoydalanuvchi taxallusi bilan himoyalangan endpoint'lar.",
}

LESSONS = [
    # ------------------------------------------------------------------ 37.1
    {
        "id": "37.1",
        "title": "get_current_user: tokendan foydalanuvchiga",
        "body": [
            ("p", "36-mavzuda endpoint'ga token matni keldi. Lekin endpoint'ga token emas, **foydalanuvchi** kerak: ismi, roli, holati. 32-mavzudagi zanjir g'oyasini qo'llaymiz: "
                  "`oauth2_sxema` → `joriy_foydalanuvchi` → endpoint. Hozircha token sifatida oddiy jadvaldagi kalitlardan foydalanamiz — haqiqiy, imzolangan token (JWT) 39-mavzuda:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

app = FastAPI()
oauth2_sxema = OAuth2PasswordBearer(tokenUrl="token")


class Foydalanuvchi(BaseModel):
    login: str
    ism: str
    rol: str = "talaba"


TOKENLAR = {"tok-aziz-7f3a": "aziz"}
BAZA = {"aziz": Foydalanuvchi(login="aziz", ism="Aziz Karimov")}


def joriy_foydalanuvchi(token: Annotated[str, Depends(oauth2_sxema)]) -> Foydalanuvchi:
    login = TOKENLAR.get(token)
    if login is None or login not in BAZA:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token yaroqsiz yoki muddati o'tgan",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return BAZA[login]


JoriyFoydalanuvchi = Annotated[Foydalanuvchi, Depends(joriy_foydalanuvchi)]


@app.get("/men")
def men(f: JoriyFoydalanuvchi):
    return f


@app.get("/kurslarim")
def kurslarim(f: JoriyFoydalanuvchi):
    return {"egasi": f.login, "kurslar": ["Python", "FastAPI"]}''',
                "http": [("GET", "/men", {"headers": {"Authorization": "Bearer tok-aziz-7f3a"}}),
                         ("GET", "/kurslarim", {"headers": {"Authorization": "Bearer soxta"}, "show_headers": ["www-authenticate"]}),
                         ("GET", "/kurslarim")],
                "out": '''→ GET /men
  Authorization: Bearer tok-aziz-7f3a
← 200
{"login": "aziz", "ism": "Aziz Karimov", "rol": "talaba"}

→ GET /kurslarim
  Authorization: Bearer soxta
← 401
  www-authenticate: Bearer
{"detail": "Token yaroqsiz yoki muddati o'tgan"}

→ GET /kurslarim
← 401
{"detail": "Not authenticated"}''',
                "lines": [(21, "Zanjirning ikkinchi bo'g'ini: tokenni `OAuth2PasswordBearer` dan oladi va uni foydalanuvchiga aylantiradi."),
                          (22, "Token bo'yicha foydalanuvchini topamiz. JWT bo'lganda bu yerda imzo va muddat tekshiriladi (39-mavzu)."),
                          (23, "Token noma'lum **yoki** foydalanuvchi o'chirilgan bo'lsa — bir xil javob. Tafsilotni oshkor qilmaymiz."),
                          (27, "Standart talabi: 401 javobida `WWW-Authenticate` header'i bo'lishi kerak. `OAuth2PasswordBearer` o'zi buni qo'shadi, biz ham qo'shamiz."),
                          (32, "Taxallus: endi har himoyalangan endpoint'da faqat `f: JoriyFoydalanuvchi` yoziladi."),
                          (36, "Endpoint'ga tayyor `Foydalanuvchi` obyekti keladi — avtokomplit bilan, tekshiruvsiz.")],
            }),
            ("p", "Uch holat: to'g'ri token — foydalanuvchi ma'lumoti, soxta token — bizning 401 xabarimiz, token umuman yo'q — `OAuth2PasswordBearer` ning standart 401 xabari. "
                  "Endpoint'larning ichida birorta ham tekshiruv yo'q — hammasini bog'liqlik bajaradi."),
            ("tip", "`status.HTTP_401_UNAUTHORIZED` — `401` sonining nomlangan ko'rinishi (21-mavzu). Kodni o'qiyotgan odam son nimani anglatishini darhol tushunadi."),
            ("p", "Bu tuzilmaning kuchi — **almashtirish osonligi**. Ertaga token turini o'zgartirsangiz (oddiy kalitdan JWT ga), faqat `joriy_foydalanuvchi` funksiyasi o'zgaradi. "
                  "Yuzta endpoint'ning birortasiga ham tegish shart emas."),
            ("summary", [
                "`joriy_foydalanuvchi` bog'liqligi: token → foydalanuvchi modeli yoki 401.",
                "401 javobiga `headers={\"WWW-Authenticate\": \"Bearer\"}` qo'shing.",
                "Noma'lum token va o'chirilgan foydalanuvchiga bir xil javob — tafsilot oshkor qilinmaydi.",
                "`JoriyFoydalanuvchi = Annotated[...]` taxallusi — himoyalangan endpoint'lar uchun bitta qisqa yozuv.",
                "Keyingi mavzu: login va parol bilan haqiqiy `/token` endpoint'i.",
            ]),
        ],
        "exercises": [
            ("401 javobiga standart bo'yicha qaysi header qo'shiladi?", ["WWW-Authenticate", "www-authenticate"]),
            ("`status.HTTP_401_UNAUTHORIZED` qaysi son?", ["401"]),
        ],
        "quiz": [
            ("`joriy_foydalanuvchi` nimaga tayanadi?", ["`oauth2_sxema` bog'liqligiga", "Middleware'ga", "Global o'zgaruvchiga", "Cookie'ga"], "Zanjir."),
            ("Token yaroqsiz bo'lsa qaysi status?", ["401", "403", "404", "422"], "Kimligi noma'lum."),
            ("Nega noma'lum token va o'chirilgan foydalanuvchiga bir xil javob?", ["Tafsilot oshkor bo'lmasligi uchun", "Qulaylik", "FastAPI talabi", "Tezlik"], "Hujumchiga ma'lumot bermaslik."),
            ("Token turini o'zgartirsak nimani o'zgartiramiz?", ["Faqat `joriy_foydalanuvchi` ni", "Barcha endpoint'larni", "Modelni", "Hech narsani"], "Bir joy."),
            ("`JoriyFoydalanuvchi` taxallusi nima beradi?", ["Endpoint'larda qisqa yozuv", "Tezlik", "Xavfsizlik", "Kesh"], "Takrorlanmaslik."),
        ],
    },
]

HOMEWORK = [
    "1) 37.1-darsdagi misolga `admin_kerak` bog'liqligini qo'shing (`JoriyFoydalanuvchi` ga tayansin): rol `admin` bo'lmasa 403 qaytarsin. `/admin/statistika` endpoint'ida ishlating.",
    "2) Foydalanuvchiga `bloklangan: bool = False` maydonini qo'shing. Bloklangan foydalanuvchining tokeni bilan kelgan so'rovga qanday status qaytarish to'g'ri ekanini o'ylab, amalga oshiring.",
]

EXTRA = [
    ("Token → foydalanuvchi qayerda?", ["Bog'liqlikda", "Har endpoint'da", "Middleware'da", "Modelda"], "get_current_user."),
    ("Yaroqsiz token?", ["401", "403", "200", "500"], "Unauthorized."),
    ("401 header'i?", ["WWW-Authenticate", "Location", "Retry-After", "ETag"], "Standart."),
    ("Taxallus foydasi?", ["Qisqa va bir xil yozuv", "Tezlik", "Majburiy", "Shifrlash"], "Annotated."),
    ("Ruxsat yo'q (rol mos emas)?", ["403", "401", "404", "422"], "Forbidden."),
]
