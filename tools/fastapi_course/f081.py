"""81-mavzu: OpenAPI'dan mijoz kodi (SDK) yaratish (FastAPI hujjati: Generating SDKs).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Generating SDKs), OpenAPI 3.1. Kichik generator misolda haqiqatan ishga tushiriladi;
tashqi generator (Hey API) buyrug'i namuna sifatida berilgan, bu yerda ishga tushirilmagan.
"""

STYLE = 2

TOPIC = {
    "id": 81,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "Mijoz kodi (SDK) yaratish",
    "emoji": "🏭",
    "description": "OpenAPI sxemasidan frontend yoki Python mijozini avtomatik yaratish: generator nimani o'qiydi, operationId nega muhim, o'z kichik generatorimiz va tayyor vositalar.",
}

LESSONS = [
    {
        "id": "81.1",
        "title": "Generator qanday ishlaydi: o'zimiz yozamiz",
        "body": [
            ("p", "Frontend dasturchi har bir endpoint uchun `fetch(\"/kitoblar/\" + id, ...)` yozadi: manzilda xato, maydon nomida xato, API o'zgarganda esa bilmay qoladi. "
                  "FastAPI'da butun API'ning aniq tavsifi bor — `/openapi.json`. Undan mijoz kodini **avtomatik** yaratish mumkin: tayyor funksiyalar to'plami — **SDK**. "
                  "Sehr yo'qligini ko'rish uchun kichik Python generatorini o'zimiz yozamiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI(generate_unique_id_function=lambda r: r.name)


class Kitob(BaseModel):
    nom: str
    narx: int


BAZA: dict[int, Kitob] = {}


@app.post("/kitoblar", status_code=201)
def kitob_yarat(kitob: Kitob) -> Kitob:
    BAZA[len(BAZA) + 1] = kitob
    return kitob


@app.get("/kitoblar/{kid}")
def kitob_ol(kid: int) -> Kitob:
    return BAZA[kid]


def generatsiya(sxema: dict) -> str:
    qatorlar = ["class Mijoz:", "    def __init__(self, http):", "        self.http = http"]
    for yol, metodlar in sxema["paths"].items():
        for metod, op in metodlar.items():
            args = [p["name"] for p in op.get("parameters", []) if p["in"] == "path"]
            tana = ", json=body" if "requestBody" in op else ""
            imzo = ", ".join(["self", *args, *(["body"] if tana else [])])
            qatorlar += ["", f"    def {op['operationId']}({imzo}):",
                         f"        return self.http.{metod}(f\\"{yol}\\"{tana}).json()"]
    return "\\n".join(qatorlar)


http = TestClient(app)
kod = generatsiya(http.get("/openapi.json").json())
print(kod)
print("-" * 30)

nomlar = {}
exec(kod, nomlar)
sdk = nomlar["Mijoz"](http)
print(sdk.kitob_yarat({"nom": "Sarob", "narx": 70000}))
print(sdk.kitob_ol(1))''',
                "out": '''class Mijoz:
    def __init__(self, http):
        self.http = http

    def kitob_yarat(self, body):
        return self.http.post(f"/kitoblar", json=body).json()

    def kitob_ol(self, kid):
        return self.http.get(f"/kitoblar/{kid}").json()
------------------------------
{'nom': 'Sarob', 'narx': 70000}
{'nom': 'Sarob', 'narx': 70000}''',
                "lines": [(6, "54-mavzudagi `generate_unique_id_function`: `operationId` — funksiyaning o'z nomi. Generator metod nomini aynan shundan oladi."),
                          (28, "Generator faqat `openapi.json` lug'atini o'qiydi — Python kodimizni ko'rmaydi. Shuning uchun generator istalgan tilda bo'lishi mumkin."),
                          (32, "Path parametrlari — metod argumentlari bo'ladi."),
                          (33, "`requestBody` bo'lsa, `body` argumenti qo'shiladi."),
                          (36, "Yo'l andozasi (`/kitoblar/{kid}`) tayyor f-string sifatida yoziladi."),
                          (46, "Yaratilgan kodni ishga tushirib, haqiqiy so'rov yuboramiz. (`exec` — faqat o'zimiz yaratgan kod uchun.)")],
            }),
            ("p", "Generatorimiz yaratgan klass haqiqatan ishladi. Tayyor vositalar ham xuddi shu ishni qiladi, faqat turlar, xatolar va query parametrlari bilan. "
                  "Generator `operationId` ga tayangani uchun, u chiroyli bo'lishi kerak: standart `kitob_ol_kitoblar__kid__get` o'rniga `kitob_ol`."),
            ("h3", "Tayyor generatorlar"),
            ("table", [
                ["Vosita", "Til"],
                ["Hey API (`@hey-api/openapi-ts`)", "TypeScript"],
                ["OpenAPI Generator", "Ko'p til (Java, Kotlin, Swift, Python...)"],
                ["`openapi-python-client`", "Python"],
            ]),
            ("p", "Frontend loyihasida Hey API bilan TypeScript SDK yaratish (backend ishlab turganda):"),
            ("shell", """npx @hey-api/openapi-ts -i http://localhost:8000/openapi.json -o src/client"""),
            ("tip", "Bu buyruq hujjatdan olingan namuna, kurs tayyorlashda ishga tushirilmagan. Vosita versiyalari tez o'zgaradi — o'zining hujjatini ham ko'ring."),
            ("warn", "Yaratilgan kodni qo'lda tahrirlamang — keyingi yaratishda o'zgarishlar yo'qoladi. To'g'ri tartib: backend'da API'ni o'zgartirish → SDK'ni qayta yaratish → TypeScript xatolari frontend'da nima buzilganini ko'rsatadi."),
            ("summary", [
                "SDK — `openapi.json` dan avtomatik yaratilgan mijoz kodi.",
                "Generator Python kodini emas, faqat sxemani o'qiydi — har qanday tilga.",
                "Metod nomlari `operationId` dan: `generate_unique_id_function` bilan qisqartiring.",
                "Yaratilgan kodni qo'lda tahrirlamang, qayta yarating.",
                "Keyingi mavzu: ilg'or Python tiplari.",
            ]),
        ],
        "exercises": [
            ("Generator metod nomini OpenAPI'ning qaysi maydonidan oladi?", ["operationId"]),
            ("Generator qaysi faylni (manzilni) o'qiydi?", ["/openapi.json", "openapi.json"]),
        ],
        "quiz": [
            ("SDK generatori nimani o'qiydi?", ["OpenAPI sxemasini", "Python kodini", "Bazani", "Log'larni"], "Tilga bog'liq emas."),
            ("Metod nomini chiroyli qilish?", ["generate_unique_id_function", "summary", "tags", "deprecated"], "operationId."),
            ("Yaratilgan kodni qo'lda o'zgartirsak?", ["Keyingi yaratishda yo'qoladi", "Saqlanadi", "Backend o'zgaradi", "Xato"], "Qayta yozadi."),
            ("Path parametri SDK'da?", ["Metod argumenti", "Global o'zgaruvchi", "Header", "Yo'qoladi"], "kid."),
            ("API o'zgarganda TypeScript SDK foydasi?", ["Kompilyator buzilgan joylarni ko'rsatadi", "Tezlik", "Avtomatik tuzatadi", "Foydasi yo'q"], "Turlar."),
        ],
    },
]

HOMEWORK = [
    "1) 81.1-darsdagi generatorga query parametrlarini qo'shing (`params={...}` bilan; majburiy bo'lmaganlari `None` standart qiymatli bo'lsin).",
    "2) Har metodga OpenAPI'dagi `summary` yoki `description` ni docstring sifatida qo'shing.",
]

EXTRA = [
    ("SDK nima?", ["Tayyor mijoz kodi", "Server", "Baza", "Test"], "Avtomatik."),
    ("Asos?", ["openapi.json", "main.py", "README", "requirements.txt"], "Sxema."),
    ("Metod nomi?", ["operationId", "summary", "tag", "path"], "54-mavzu."),
    ("TypeScript generatori?", ["Hey API", "Alembic", "Jinja2", "pytest"], "openapi-ts."),
    ("Qo'lda tahrirlash?", ["Yo'q — qayta yaratish", "Ha", "Majburiy", "Faqat nomlar"], "Yo'qoladi."),
]
