"""78-mavzu: Sozlamalar va muhit o'zgaruvchilari (FastAPI hujjati: Settings and Environment Variables).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Settings and Environment Variables), pydantic-settings hujjati.
Muhit o'zgaruvchilari va .env fayli misol ichida yaratilib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 78,
    "group": "13-qism: Ilg'or qo'llanma — sinov va sozlamalar",
    "title": "Sozlamalar va muhit o'zgaruvchilari",
    "emoji": "🎛️",
    "description": "pydantic-settings bilan BaseSettings: muhit o'zgaruvchilari va .env faylidan o'qish, turlarni tekshirish, SecretStr, lru_cache bilan bitta nusxa, Depends orqali berish va testlarda almashtirish.",
}

_ENV = """MAXFIY_KALIT=env-faylidagi-uzun-kalit-32-baytdan-ham-uzun
ADMIN_EMAIL=admin@misol.uz
DEBUG=true
RUXSAT_ETILGAN_ORIGINLAR=["https://respect.uz","http://localhost:5173"]
"""

LESSONS = [
    # ------------------------------------------------------------------ 78.1
    {
        "id": "78.1",
        "title": "BaseSettings: muhit o'zgaruvchilari va .env",
        "body": [
            ("p", "Kurs davomida bir necha marta \"kalitni kodda emas, muhit o'zgaruvchisida saqlang\" dedik (39, 41, 64). Endi buni to'g'ri qilamiz. **pydantic-settings** "
                  "(`pip install pydantic-settings`) Pydantic modeliga o'xshash `BaseSettings` klassini beradi: maydonlar muhit o'zgaruvchilaridan va `.env` faylidan o'qiladi va **turi tekshiriladi**:"),
            ("code", {
                "files": {".env": _ENV},
                "code": '''import os

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Sozlamalar(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    ilova_nomi: str = "Respect School API"
    maxfiy_kalit: SecretStr
    admin_email: str
    debug: bool = False
    tokenning_muddati_daqiqa: int = 30
    ruxsat_etilgan_originlar: list[str] = []


os.environ["TOKENNING_MUDDATI_DAQIQA"] = "15"
s = Sozlamalar()

print(s.ilova_nomi, "|", s.admin_email, "|", s.debug, type(s.debug).__name__)
print(s.tokenning_muddati_daqiqa, type(s.tokenning_muddati_daqiqa).__name__)
print(s.ruxsat_etilgan_originlar)
print(s.maxfiy_kalit, "|", len(s.maxfiy_kalit.get_secret_value()), "belgi")''',
                "out": '''Respect School API | admin@misol.uz | True bool
15 int
['https://respect.uz', 'http://localhost:5173']
********** | 44 belgi''',
                "lines": [(8, "`env_file=\".env\"` — muhit o'zgaruvchilari bilan birga shu fayldan ham o'qiladi. Muhit o'zgaruvchisi `.env` dagidan **ustun** turadi."),
                          (10, "Standart qiymatli maydon — o'zgaruvchi bo'lmasa, standart ishlatiladi."),
                          (11, "Standart qiymatsiz — majburiy. Topilmasa, ilova ishga tushmasdanoq `ValidationError` beradi (xatoni darhol ko'rasiz)."),
                          (13, "`DEBUG=true` matni `bool` ga aylantirildi — odatdagi Pydantic tekshiruvi."),
                          (15, "Ro'yxat muhit o'zgaruvchisida JSON ko'rinishida yoziladi."),
                          (18, "Muhit o'zgaruvchisi nomi maydon nomining katta harfli ko'rinishi (katta-kichik harf farqlanmaydi). Serverda bu o'zgaruvchilar Docker, systemd yoki hosting panelida beriladi."),
                          (24, "`SecretStr` — chop etilganda yoki log'ga tushganda `**********` ko'rinadi; haqiqiy qiymat faqat `get_secret_value()` bilan.")],
            }),
            ("warn", "`.env` faylini **hech qachon** git'ga qo'shmang — uni `.gitignore` ga yozing. Repozitoriyga o'rniga `.env.example` qo'yiladi: o'sha kalitlar, lekin soxta qiymatlar bilan."),
            ("summary", [
                "`class Sozlamalar(BaseSettings)` — maydonlar muhit o'zgaruvchilaridan (nom katta harfda) va `.env` dan.",
                "Turlar tekshiriladi; majburiy maydon yo'q bo'lsa, ilova ishga tushmaydi.",
                "Muhit o'zgaruvchisi `.env` dan ustun.",
                "Maxfiy qiymatlar — `SecretStr`; `.env` git'ga tushmasin.",
            ]),
        ],
        "exercises": [
            ("Muhit o'zgaruvchilaridan o'qiladigan sozlamalar klassi qaysi klassdan meros oladi?", ["BaseSettings"]),
            ("Chop etilganda yashiriladigan maxfiy matn turi?", ["SecretStr"]),
            ("`.env` faylini ko'rsatadigan `SettingsConfigDict` parametri?", ["env_file"]),
        ],
        "quiz": [
            ("`maxfiy_kalit` maydoni qaysi muhit o'zgaruvchisidan o'qiladi?", ["MAXFIY_KALIT", "maxfiy-kalit", "MaxfiyKalit", "SECRET"], "Katta harf (farqlanmaydi)."),
            ("Muhit o'zgaruvchisi va .env ikkalasida bo'lsa?", ["Muhit o'zgaruvchisi ustun", ".env ustun", "Xato", "Birinchi uchragan"], "Server sozlamasi yutadi."),
            ("Majburiy sozlama yo'q bo'lsa?", ["Ilova ishga tushmaydi (ValidationError)", "None", "Bo'sh matn", "Birinchi so'rovda xato"], "Erta xato."),
            ("`SecretStr` print qilinsa?", ["**********", "Haqiqiy qiymat", "Xato", "None"], "Yashiriladi."),
            ("`.env` git'ga?", ["Qo'shilmaydi — .env.example qo'shiladi", "Qo'shiladi", "Shifrlab qo'shiladi", "Farqi yo'q"], ".gitignore."),
        ],
    },
    # ------------------------------------------------------------------ 78.2
    {
        "id": "78.2",
        "title": "lru_cache, Depends va testlarda almashtirish, mavzu xulosasi",
        "body": [
            ("p", "Sozlamalarni har so'rovda qayta o'qish (`.env` faylni ochish) isrof. `functools.lru_cache` bilan ular **bir marta** yaratiladi. Sozlamalarni endpoint'larga `Depends` orqali bersangiz, "
                  "testda ularni 50.2-darsdagidek osongina almashtirish mumkin:"),
            ("code", {
                "code": '''from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from pydantic_settings import BaseSettings


class Sozlamalar(BaseSettings):
    ilova_nomi: str = "Respect School API"
    texnik_ishlar: bool = False


yaratildi = []


@lru_cache
def sozlamalar_olish() -> Sozlamalar:
    yaratildi.append(1)
    return Sozlamalar()


SozlamalarDep = Annotated[Sozlamalar, Depends(sozlamalar_olish)]
app = FastAPI()


@app.get("/holat")
def holat(s: SozlamalarDep):
    if s.texnik_ishlar:
        return {"holat": "texnik ishlar olib borilmoqda"}
    return {"holat": "ishlayapti", "ilova": s.ilova_nomi}


mijoz = TestClient(app)
print(mijoz.get("/holat").json(), mijoz.get("/holat").json()["holat"])
print("necha marta yaratildi:", len(yaratildi))

app.dependency_overrides[sozlamalar_olish] = lambda: Sozlamalar(texnik_ishlar=True)
print("testda:", mijoz.get("/holat").json())
app.dependency_overrides.clear()''',
                "out": '''{'holat': 'ishlayapti', 'ilova': 'Respect School API'} ishlayapti
necha marta yaratildi: 1
testda: {'holat': 'texnik ishlar olib borilmoqda'}''',
                "lines": [(17, "`@lru_cache` — funksiya birinchi chaqiruvda natijani eslab qoladi, keyingilarida o'shani qaytaradi. Sozlamalar bir marta o'qiladi."),
                          (23, "Taxallus (30-mavzu) — endpoint'larda qisqa yozuv."),
                          (36, "Ikki so'rov — lekin sozlamalar faqat bir marta yaratildi."),
                          (38, "Testda sozlamani almashtirish: muhit o'zgaruvchilariga tegmasdan \"texnik ishlar\" rejimini sinaymiz. Konstruktorga berilgan qiymat muhitdagidan ustun.")],
            }),
            ("tip", "Sozlamalarni modul darajasida `sozlamalar = Sozlamalar()` qilib yaratish ham mumkin va oddiyroq. Lekin unda testda almashtirish qiyinlashadi va modul import qilinishi bilanoq "
                    "`.env` talab qilinadi. `Depends(sozlamalar_olish)` + `lru_cache` — ikkala muammoni hal qiladi."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Sozlamalar klassi", "`class Sozlamalar(BaseSettings): ...`"],
                ["`.env` dan o'qish", "`model_config = SettingsConfigDict(env_file=\".env\")`"],
                ["Maxfiy qiymat", "`maxfiy_kalit: SecretStr` → `.get_secret_value()`"],
                ["Bir marta yaratish", "`@lru_cache def sozlamalar_olish(): return Sozlamalar()`"],
                ["Endpoint'ga berish", "`s: Annotated[Sozlamalar, Depends(sozlamalar_olish)]`"],
                ["Testda almashtirish", "`app.dependency_overrides[sozlamalar_olish] = lambda: Sozlamalar(...)`"],
            ]),
            ("summary", [
                "`@lru_cache` — sozlamalar bir marta o'qiladi.",
                "`Depends(sozlamalar_olish)` — endpoint'larga berish va testda almashtirish.",
                "Konstruktorga berilgan qiymat muhit o'zgaruvchisidan ustun.",
                "Keyingi mavzu: OpenAPI webhook'lari.",
            ]),
        ],
        "exercises": [
            ("Funksiya natijasini eslab qoladigan dekorator? (`@functools....`)", ["lru_cache", "@lru_cache", "cache"]),
            ("Testda sozlamalarni almashtirish uchun ishlatiladigan ilova atributi?", ["dependency_overrides"]),
        ],
        "quiz": [
            ("`@lru_cache` sozlamalarda nima beradi?", ["Bir marta yaratish", "Shifrlash", "Tekshiruv", "Muddati"], "Kesh."),
            ("Sozlamalarni Depends orqali berish foydasi?", ["Testda almashtirish oson", "Tezlik", "Xavfsizlik", "Majburiy"], "Override."),
            ("`Sozlamalar(texnik_ishlar=True)` va muhitda TEXNIK_ISHLAR=false?", ["Konstruktordagi True ustun", "Muhit ustun", "Xato", "Tasodifiy"], "Ustuvorlik."),
            ("Modul darajasida `Sozlamalar()` kamchiligi?", ["Import paytida .env kerak, testda almashtirish qiyin", "Ishlamaydi", "Sekin", "Yo'q"], "Tip."),
            ("Bir necha so'rovda lru_cache'li funksiya necha marta bajariladi?", ["1", "3", "0", "2"], "Kesh."),
        ],
    },
]

HOMEWORK = [
    "1) 39-mavzudagi JWT tizimini sozlamalarga o'tkazing: `MAXFIY_KALIT: SecretStr` (kamida 32 belgi — `Field(min_length=32)` bilan tekshirilsin) va `TOKEN_MUDDATI_DAQIQA`.",
    "2) `.env.example` yozing va loyihaning README'siga \"`.env.example` dan nusxa olib, qiymatlarni to'ldiring\" degan ko'rsatma qo'shing.",
]

EXTRA = [
    ("Sozlamalar klassi?", ["BaseSettings", "BaseModel", "Config", "Settings"], "pydantic-settings."),
    ("Maxfiy matn?", ["SecretStr", "str", "Password", "Hidden"], "**********."),
    ("Bir marta yaratish?", ["@lru_cache", "@property", "@staticmethod", "global"], "functools."),
    ("Ustuvorlik?", ["Muhit o'zgaruvchisi .env dan ustun", ".env ustun", "Standart ustun", "Tasodifiy"], "Server yutadi."),
    ("Git'ga?", [".env.example", ".env", "Ikkalasi", "Hech biri"], "Soxta qiymatlar."),
]
