"""97-mavzu: O'z Request va APIRoute klassingiz (FastAPI hujjati: Custom Request and APIRoute class).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Custom Request and APIRoute class). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 97,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "O'z Request va APIRoute klassingiz",
    "emoji": "🛃",
    "description": "So'rov tanasini FastAPI o'qishidan oldin o'zgartirish (gzip), hajmni cheklash, xatoda tanani ko'rish (maxfiy maydonlarni yashirib) va route_class ni faqat bitta routerga qo'llash.",
}

LESSONS = [
    {
        "id": "97.1",
        "title": "get_route_handler: so'rovni yo'lda o'zgartirish",
        "body": [
            ("p", "Middleware (40) — butun ilovaning darvozasi. `APIRoute` esa **bitta endpoint**ning darvozasi: undan meros olib, so'rov FastAPI'ga yetib borishidan oldin o'zgartirish mumkin. "
                  "Misol: mijoz katta JSON'ni gzip bilan siqib yuboradi. FastAPI uni JSON deb o'qiy olmaydi — avval ochish kerak:"),
            ("code", {
                "code": '''import gzip
import zlib
from typing import Annotated

from fastapi import Body, FastAPI, HTTPException, Request, Response
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

ENG_KOP = 1_000_000


def och(siqilgan: bytes) -> bytes:
    ochuvchi = zlib.decompressobj(wbits=31)
    try:
        natija = ochuvchi.decompress(siqilgan, ENG_KOP + 1)
    except zlib.error:
        raise HTTPException(status_code=400, detail="gzip buzuq")
    if len(natija) > ENG_KOP:
        raise HTTPException(status_code=413, detail="Ochilgan tana juda katta")
    return natija


class GzipSorov(Request):
    async def body(self) -> bytes:
        if not hasattr(self, "_body"):
            tana = await super().body()
            if "gzip" in self.headers.getlist("Content-Encoding"):
                tana = och(tana)
            self._body = tana
        return self._body


class GzipYol(APIRoute):
    def get_route_handler(self):
        asl = super().get_route_handler()

        async def ishlov(request: Request) -> Response:
            return await asl(GzipSorov(request.scope, request.receive))

        return ishlov


app = FastAPI()
app.router.route_class = GzipYol


@app.post("/yigindi")
def yigindi(sonlar: Annotated[list[int], Body()]):
    return {"yigindi": sum(sonlar)}


mijoz = TestClient(app)
gz = {"Content-Encoding": "gzip", "Content-Type": "application/json"}
bomba = gzip.compress(b"[" + b"0," * 5_000_000 + b"0]")
print("oddiy:", mijoz.post("/yigindi", json=[1, 2, 3]).json())
print("gzip:", mijoz.post("/yigindi", content=gzip.compress(b"[10, 20]"), headers=gz).json())
print("buzuq:", mijoz.post("/yigindi", content=b"gzip emas", headers=gz).status_code)
print("bomba:", len(bomba) // 1000, "KB ->", mijoz.post("/yigindi", content=bomba, headers=gz).status_code)''',
                "out": '''oddiy: {'yigindi': 6}
gzip: {'yigindi': 30}
buzuq: 400
bomba: 9 KB -> 413''',
                "lines": [(15, "Ochilgan hajm **chegara bilan** ochiladi. Oddiy `gzip.decompress` chegarasiz: kichik fayl gigabaytlarga ochilib, server xotirasini to'ldirishi mumkin (\"zip bomba\")."),
                          (23, "`Request` dan meros: `body()` ni almashtiramiz. `_body` da saqlash — tana faqat bir marta o'qiladi va ochiladi."),
                          (34, "`get_route_handler()` — endpoint'ni bajaradigan funksiyani qaytaradi. Biz uni o'raymiz."),
                          (38, "Yangi so'rov obyekti uchun `scope` va `receive` (67.2) yetarli. FastAPI ochilgan tanani oladi va odatdagidek tekshiradi."),
                          (44, "Shu qatordan **keyin** e'lon qilingan endpoint'lar yangi klassdan foydalanadi."),
                          (58, "10 KB atrofidagi fayl 10 MB ga ochilishi kerak edi — 413 bilan to'xtatildi.")],
            }),
            ("tip", "Javoblarni siqish uchun bu kerak emas — `GZipMiddleware` (67.1) bor. Bu yerdagi misol **so'rovni** ochish uchun; undan ko'ra muhimi — usulning o'zi: JSON bo'lmagan tanani (msgpack, YAML) JSON'ga aylantirishda ham xuddi shunday ishlatiladi."),
            ("summary", [
                "`APIRoute.get_route_handler()` — endpoint atrofini o'rash.",
                "`Request` avlodida `body()` ni almashtirib, tanani oldindan o'zgartirish.",
                "Siqilgan tanani doim chegara bilan oching (zip bomba).",
                "`app.router.route_class = ...` — endpoint'lardan oldin.",
            ]),
        ],
        "exercises": [
            ("Endpoint bajaruvchisini o'rash uchun `APIRoute` ning qaysi metodi almashtiriladi?", ["get_route_handler"]),
            ("Juda kichik, lekin ochilganda ulkan bo'ladigan siqilgan fayl nomi?", ["zip bomba", "zip bomb"]),
            ("Ochilgan tana juda katta bo'lsa qaytariladigan status?", ["413"]),
        ],
        "quiz": [
            ("APIRoute va middleware farqi?", ["APIRoute — bitta endpoint/router, middleware — butun ilova", "Farqi yo'q", "Middleware faqat GET", "APIRoute tezroq"], "Qamrov."),
            ("Nega tana `_body` da saqlanadi?", ["Faqat bir marta o'qilib, ochilsin", "Tezlik uchun shart emas", "Log uchun", "Majburiy emas"], "Kesh."),
            ("Chegarasiz `gzip.decompress` xavfi?", ["Xotira to'lishi (zip bomba)", "Sekin", "Xato matn", "Xavf yo'q"], "Kichik → ulkan."),
            ("`route_class` qachon o'rnatiladi?", ["Endpoint'lardan oldin", "Keyin", "Farqi yo'q", "Faqat testda"], "Keyingilariga ta'sir."),
            ("Yangi Request yasash uchun?", ["scope va receive", "url va body", "headers", "app"], "ASGI."),
        ],
    },
    {
        "id": "97.2",
        "title": "Bitta router uchun: vaqt o'lchash va xatoni yozib olish",
        "body": [
            ("p", "`APIRouter(route_class=...)` bilan maxsus klass faqat shu guruhga qo'llanadi. Quyida ikki foydali misol bitta klassda: sekin endpoint'ni o'lchash va 422 xatosida **qanday tana kelganini** yozib olish. "
                  "Tanada parol bo'lishi mumkin, shuning uchun maxfiy maydonlar yashiriladi:"),
            ("code", {
                "code": '''import json
import time

from fastapi import APIRouter, FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from pydantic import BaseModel

MAXFIY = {"parol", "token"}
JURNAL = []


def yashir(tana: bytes) -> str:
    try:
        malumot = json.loads(tana)
    except ValueError:
        return f"<JSON emas, {len(tana)} bayt>"
    if isinstance(malumot, dict):
        malumot = {k: "***" if k in MAXFIY else v for k, v in malumot.items()}
    return json.dumps(malumot)


class KuzatuvYoli(APIRoute):
    def get_route_handler(self):
        asl = super().get_route_handler()

        async def ishlov(request: Request) -> Response:
            boshlanish = time.perf_counter()
            try:
                javob = await asl(request)
            except RequestValidationError as e:
                JURNAL.append((request.url.path, [x["loc"][-1] for x in e.errors()], yashir(await request.body())))
                raise
            javob.headers["X-Vaqt-Ms"] = f"{(time.perf_counter() - boshlanish) * 1000:.0f}"
            return javob

        return ishlov


class Kirish(BaseModel):
    login: str
    parol: str
    yosh: int


app = FastAPI()
router = APIRouter(route_class=KuzatuvYoli)


@router.post("/kirish")
def kirish(k: Kirish):
    return {"salom": k.login}


@app.get("/oddiy")
def oddiy():
    return {}


app.include_router(router)

mijoz = TestClient(app)
r = mijoz.post("/kirish", json={"login": "aziz", "parol": "maxfiy123", "yosh": 20})
print("kirish:", r.status_code, "x-vaqt-ms" in r.headers)
print("oddiy:", "x-vaqt-ms" in mijoz.get("/oddiy").headers)
print("xato:", mijoz.post("/kirish", json={"login": "aziz", "parol": "maxfiy123", "yosh": "yigirma"}).status_code)
print("buzuq:", mijoz.post("/kirish", content=b"{salom", headers={"Content-Type": "application/json"}).status_code)
for yozuv in JURNAL:
    print(yozuv)''',
                "out": '''kirish: 200 True
oddiy: False
xato: 422
buzuq: 422
('/kirish', ['yosh'], '{"login": "aziz", "parol": "***", "yosh": "yigirma"}')
('/kirish', [1], '<JSON emas, 6 bayt>')''',
                "lines": [(33, "Xato paytida ham tana qo'limizda: u shu so'rov obyektida saqlangan."),
                          (34, "`raise` — xatoni qayta ko'tarish: mijoz odatdagi 422 javobini oladi, biz faqat yozib oldik."),
                          (48, "`route_class` faqat shu routerga. `/oddiy` da `X-Vaqt-Ms` yo'q."),
                          (70, "Jurnalda qaysi maydon xato va tana bor, lekin `parol` o'rnida `***`.")],
            }),
            ("warn", "So'rov tanasini jurnalga yozish — xavfli odat: parol, karta raqami, shaxsiy ma'lumot log'da yillab qoladi. Faqat kerakli endpoint'da, maxfiy maydonlarni yashirib va qisqa muddatga yozing. "
                     "Pydantic'ning o'z xato xabarida (`input`) ham kelgan qiymat bo'lishini unutmang."),
            ("table", [
                ["Vazifa", "Vosita"],
                ["Barcha so'rovlar, 404 ham", "Middleware (40, 67)"],
                ["Bitta guruh, tana va xato bilan ishlash", "`APIRoute` avlodi"],
                ["Qiymat berish, ruxsat tekshirish", "Bog'liqlik (30)"],
                ["Xato javobi shaklini o'zgartirish", "`exception_handler` (26.3)"],
            ]),
            ("summary", [
                "`APIRouter(route_class=K)` — faqat shu guruh.",
                "`except RequestValidationError ... raise` — xatoni yozib olib, o'zgartirmasdan o'tkazish.",
                "Tanani jurnalga yozsangiz, maxfiy maydonlarni yashiring.",
                "Keyingi mavzu: hujjatni sozlamadan boshqarish.",
            ]),
        ],
        "exercises": [
            ("Maxsus APIRoute klassini bitta routerga beruvchi parametr?", ["route_class"]),
            ("So'rov tekshiruvi xatosi istisnosi?", ["RequestValidationError"]),
        ],
        "quiz": [
            ("`route_class` routerga berilsa, boshqa endpoint'lar?", ["Ta'sirlanmaydi", "Hammasi", "Faqat GET", "Xato"], "Faqat guruh."),
            ("`except` dan keyin `raise` nega?", ["Mijoz odatdagi 422 ni olsin", "Majburiy emas", "500 uchun", "Log uchun"], "Qayta ko'tarish."),
            ("Tanani log'ga yozishda?", ["Maxfiy maydonlar yashiriladi", "Hammasi yoziladi", "Faqat parol", "Shifrlanmaydi"], "***."),
            ("404 larni ham ushlash kerak bo'lsa?", ["Middleware", "APIRoute", "Depends", "Model"], "Endpoint'gacha yetmaydi."),
            ("Xato javobi shaklini o'zgartirish?", ["exception_handler", "route_class", "middleware", "CORS"], "26.3."),
        ],
    },
]

HOMEWORK = [
    "1) `AuditYoli` yozing: admin routeridagi har `POST/PUT/DELETE` so'rovida kim, qachon, qaysi yo'l va status kodini jurnalga yozsin.",
    "2) 97.1-darsdagi usul bilan YAML tanani JSON'ga aylantiruvchi yo'l klassi yozing (`Content-Type: application/yaml`).",
]

EXTRA = [
    ("Almashtiriladigan metod?", ["get_route_handler", "handle", "__call__", "dispatch"], "APIRoute."),
    ("Bitta routerga?", ["APIRouter(route_class=...)", "FastAPI(...)", "middleware", "@app.route"], "Guruh."),
    ("Zip bomba himoyasi?", ["Ochilgan hajmga chegara", "HTTPS", "CORS", "Token"], "413."),
    ("Tanani o'zgartirish?", ["Request.body() ni almashtirish", "Response", "Query", "Cookie"], "Avlod."),
    ("Log'da parol?", ["Yashirish", "Yozish", "Base64", "Farqi yo'q"], "Xavfsizlik."),
]
