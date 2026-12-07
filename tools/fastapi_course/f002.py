"""2-mavzu: async va await (FastAPI hujjati: Concurrency and async / await).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Concurrency and async/await), Python hujjati (asyncio, concurrent.futures), AnyIO hujjati (threads).
Vaqt misollari haqiqatan o'lchanadi; natija barqaror bo'lishi uchun aniq soniya emas, solishtirish chiqariladi. Muhit: Python 3.14 (GIL bilan), FastAPI 0.162.
"""

STYLE = 2

TOPIC = {
    "id": 2,
    "group": "1-qism: Asoslar",
    "title": "async va await",
    "emoji": "⚡",
    "description": "Kutish va hisoblash farqi, async def va def qachon, await va korutina, FastAPI funksiyani qayerda bajaradi, bloklovchi kod tuzog'i va 10 vaziyat.",
}

LESSONS = [
    {
        "id": "2.1",
        "title": "Shoshilayotganlar uchun qisqa qoida",
        "body": [
            ("p", "FastAPI'da endpoint ikki xil yoziladi: `def` yoki `async def`. Avval **qoidani** bilib oling, keyingi darslarda sababini tushunamiz:"),
            ("table", [
                ["Vaziyat", "Nima yozasiz"],
                ["Kutubxona `await` bilan chaqiriladi (`httpx.AsyncClient`, `asyncpg`)", "`async def` + `await`"],
                ["Kutubxona `await` siz ishlaydi (`requests`, oddiy SQLAlchemy, `open`)", "`def`"],
                ["Hech narsani kutmaydi (lug'at qaytaradi)", "`async def` (yoki `def`)"],
                ["Bilmayman", "`def` — xavfsiz tanlov"],
            ]),
            ("p", "Uchala yozuv ham bitta ilovada birga yashay oladi:"),
            ("code", {
                "code": '''import asyncio
import time

from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/kutuvchi")
async def kutuvchi():
    await asyncio.sleep(0.01)
    return "async def + await"


@app.get("/oddiy")
def oddiy():
    time.sleep(0.01)
    return "def"


@app.get("/ping")
async def ping():
    return "hech narsa kutmaydi"


mijoz = TestClient(app)
for yol in ["/kutuvchi", "/oddiy", "/ping"]:
    print(yol, "->", mijoz.get(yol).json())''',
                "out": '''/kutuvchi -> async def + await
/oddiy -> def
/ping -> hech narsa kutmaydi''',
                "lines": [(11, "`await` bor — demak `async def`. `asyncio.sleep` baza yoki tarmoqni kutishning o'rinbosari."),
                          (17, "`time.sleep` — `await` siz kutish. Bunday kod `def` da bo'lishi kerak: FastAPI uni alohida oqimda bajaradi."),
                          (28, "Mijoz uchun farqi yo'q — javob bir xil keladi. Farq **bir vaqtda ko'p** so'rov kelganda bilinadi (2.7).")],
            }),
            ("warn", "Eng xavfli aralashma: `async def` **ichida** `await` siz kutadigan kod (`time.sleep`, `requests.get`). U butun serverni to'xtatadi. 2.7-dars shu haqda."),
            ("h3", "await faqat async def ichida"),
            ("code", {
                "syntax": "SyntaxError: 'await' outside async function",
                "code": '''import asyncio


def oddiy_funksiya():
    await asyncio.sleep(1)''',
                "out": "  File \"main.py\", line 5\n    await asyncio.sleep(1)\nSyntaxError: 'await' outside async function",
                "lines": [(5, "Oddiy `def` ichida `await` — sintaksis xatosi, dastur ishga ham tushmaydi.")],
            }),
            ("summary", [
                "`await` bor — `async def`; `await` siz kutadi — `def`.",
                "Bilmasangiz — `def`.",
                "`async def` ichida bloklovchi kod yozmang.",
                "Keyingi dars: asinxronlik nima uchun kerak.",
            ]),
        ],
        "exercises": [
            ("`await` qaysi funksiya ichida ishlaydi?", ["async def", "async"]),
            ("`requests.get()` ishlatadigan endpoint `def` mi yoki `async def`?", ["def"]),
        ],
        "quiz": [
            ("Qaysi birini tanlashni bilmasangiz?", ["def", "async def", "lambda", "class"], "Xavfsiz tanlov."),
            ("Kutubxona hujjatida `await client.get()` deyilgan?", ["async def", "def", "Farqi yo'q", "Ishlatib bo'lmaydi"], "await bor."),
            ("Oddiy `def` ichida `await`?", ["SyntaxError", "Ishlaydi", "Sekin ishlaydi", "None"], "Mumkin emas."),
            ("Bir ilovada `def` va `async def` aralashsa?", ["Bo'ladi", "Xato", "Sekinlashadi", "Taqiqlangan"], "FastAPI ikkalasini tushunadi."),
            ("Eng xavfli aralashma?", ["async def ichida time.sleep", "def ichida time.sleep", "async def ichida await", "def ichida return"], "Serverni to'xtatadi."),
        ],
    },
    {
        "id": "2.2",
        "title": "Asinxron kod nima? Kutish vaqtidan foydalanish",
        "body": [
            ("life", "Choynakni qo'ydingiz. Bir odam choynak oldida qaynaguncha **qarab turadi**. Boshqasi shu paytda dasturxon yozadi, non kesadi; choynak ovoz berganda qaytadi. Ikkalasi ham bitta odam — farqi kutish vaqtida."),
            ("p", "Veb server vaqtining ko'p qismini **kutishga** sarflaydi: bazadan javob, boshqa API, fayl, mijozning sekin interneti. Bunday ishlar **I/O** (kirish-chiqish) ishlari deyiladi. Besh \"choynak\"ni ikki usulda qaynatib, vaqtni o'lchaymiz:"),
            ("code", {
                "code": '''import asyncio
import time

KUTISH = 0.2


def sinxron() -> None:
    for _ in range(5):
        time.sleep(KUTISH)


async def choynak() -> None:
    await asyncio.sleep(KUTISH)


async def asinxron() -> None:
    await asyncio.gather(*(choynak() for _ in range(5)))


boshi = time.perf_counter()
sinxron()
t1 = time.perf_counter() - boshi

boshi = time.perf_counter()
asyncio.run(asinxron())
t2 = time.perf_counter() - boshi

print("sinxron kamida 1 soniya:", t1 >= 0.99)
print("asinxron yarim soniyadan kam:", t2 < 0.5)
print("asinxron kamida 2 baravar tez:", t1 > 2 * t2)''',
                "out": '''sinxron kamida 1 soniya: True
asinxron yarim soniyadan kam: True
asinxron kamida 2 baravar tez: True''',
                "lines": [(9, "Navbat bilan: har kutishda dastur **to'xtab** turadi. 5 × 0.2 = 1 soniya."),
                          (13, "`await` — \"kutyapman, shu orada boshqa ishni bajar\"."),
                          (17, "`gather` beshtasini birga boshlaydi. Hammasi bir vaqtda qaynaydi: ~0.2 soniya."),
                          (25, "`asyncio.run` asinxron dunyoni ishga tushiradi. FastAPI'da buni server o'zi qiladi.")],
            }),
            ("p", "E'tibor bering: hech narsa tezroq **qaynamadi**. Biz faqat kutish vaqtini behuda o'tkazmadik. Shuning uchun bitta server bitta oqimda minglab kutayotgan mijozga xizmat qila oladi."),
            ("table", [
                ["So'z", "Ma'nosi"],
                ["Sinxron", "Ish tugamaguncha keyingisiga o'tmaydi"],
                ["Asinxron", "Kutish paytida boshqa ishga o'tadi"],
                ["I/O ishi", "Vaqtning ko'pi kutish: tarmoq, baza, disk"],
                ["CPU ishi", "Vaqtning ko'pi hisoblash: rasm, video, matritsa"],
                ["Event loop", "\"Kim tayyor bo'ldi?\" deb navbatni boshqaradigan sikl"],
            ]),
            ("summary", [
                "Asinxronlik — kutish vaqtida boshqa ish qilish.",
                "Ishning o'zi tezlashmaydi, bekor kutish yo'qoladi.",
                "Veb server ko'p kutadi, shuning uchun unga juda mos.",
                "Keyingi dars: konkurentlik va parallellik.",
            ]),
        ],
        "exercises": [
            ("Bir nechta asinxron ishni birga boshlovchi `asyncio` funksiyasi?", ["gather", "asyncio.gather"]),
            ("10 ta ish, har biri 1 soniya kutadi, hammasi birga boshlandi. Taxminan necha soniya?", ["1"]),
        ],
        "quiz": [
            ("I/O ishiga misol?", ["Baza javobini kutish", "Rasmni siqish", "Matritsa ko'paytirish", "Parolni xeshlash"], "Kutish."),
            ("Asinxronlik nimani kamaytiradi?", ["Bekor kutishni", "Hisoblash vaqtini", "Xotirani", "Kod hajmini"], "Ish o'zi tezlashmaydi."),
            ("Event loop vazifasi?", ["Kim tayyor bo'lsa, shuni davom ettirish", "Kodni tarjima qilish", "Faylni saqlash", "Xatoni yashirish"], "Navbat."),
            ("`time.sleep(1)` 5 marta ketma-ket?", ["~5 soniya", "~1 soniya", "0", "25 soniya"], "Sinxron."),
            ("Asinxron uchun nechta oqim (thread) shart?", ["Bitta yetadi", "Har mijozga bitta", "8 ta", "100 ta"], "Bitta event loop."),
        ],
    },
    {
        "id": "2.3",
        "title": "Konkurentlik va parallellik: choyxona hikoyasi",
        "body": [
            ("life", "**1-choyxona.** Bitta epchil ofitsiant. Buyurtma olib, oshxonaga beradi va kutmasdan keyingi stolga o'tadi. Osh tayyor bo'lsa, qaytib olib boradi. **2-choyxona.** Sakkizta ofitsiant, lekin har biri bitta stol oldida oshi tayyor bo'lguncha turadi."),
            ("p", "Birinchisi — **konkurentlik** (concurrency): bitta ishchi ko'p ish orasida almashib turadi. Ikkinchisi — **parallellik** (parallelism): ko'p ishchi haqiqatan bir vaqtda ishlaydi. Choyxonada oshni **kutish** ko'p bo'lgani uchun bitta epchil ofitsiant yetadi."),
            ("p", "Almashish qanday sodir bo'lishini ko'ramiz. Ikki stol, har birida uch qadam:"),
            ("code", {
                "code": '''import asyncio


async def stol(nom: str, osh_vaqti: float) -> None:
    print(nom, "- buyurtma olindi")
    await asyncio.sleep(osh_vaqti)
    print(nom, "- osh keltirildi")


async def main() -> None:
    print("--- navbat bilan ---")
    await stol("1-stol", 0.05)
    await stol("2-stol", 0.02)
    print("--- konkurent ---")
    await asyncio.gather(stol("1-stol", 0.05), stol("2-stol", 0.02))


asyncio.run(main())''',
                "out": '''--- navbat bilan ---
1-stol - buyurtma olindi
1-stol - osh keltirildi
2-stol - buyurtma olindi
2-stol - osh keltirildi
--- konkurent ---
1-stol - buyurtma olindi
2-stol - buyurtma olindi
2-stol - osh keltirildi
1-stol - osh keltirildi''',
                "lines": [(6, "Osh pishyapti. Aynan shu yerda ofitsiant boshqa stolga o'ta oladi."),
                          (12, "`await stol(...)` ketma-ket yozilsa, ikkinchisi birinchisi tugagach boshlanadi. `await` ning o'zi parallellik **bermaydi**!"),
                          (15, "`gather` bilan ikkalasi boshlandi. 2-stolning oshi tezroq pishdi va birinchi keltirildi.")],
            }),
            ("warn", "Ko'p xato shu yerda: `a = await f1()` va `b = await f2()` deb ketma-ket yozib, \"async qildim, nega tezlashmadi?\" deyishadi. Bir-biriga bog'liq bo'lmagan kutishlarni `gather` (yoki `asyncio.TaskGroup`) bilan birga boshlang."),
            ("h3", "Uy tozalash: kutish yo'q joyda"),
            ("p", "Katta uyni tozalashda kutish yo'q, faqat **ish** bor. Bitta odam xonadan xonaga yugursa ham vaqt o'zgarmaydi. Sakkizta odam esa haqiqatan tezroq tugatadi. Bu — hisoblash (CPU) ishlari: rasm, video, neyron tarmoq. Ular uchun parallellik kerak (2.4)."),
            ("table", [
                ["", "Konkurentlik", "Parallellik"],
                ["Ishchi", "Bitta, almashib turadi", "Ko'p, bir vaqtda"],
                ["Foydali", "Kutish ko'p bo'lsa (veb)", "Hisoblash ko'p bo'lsa"],
                ["Python'da", "`asyncio`", "Ko'p jarayon (`multiprocessing`, workers)"],
            ]),
            ("summary", [
                "Konkurentlik — almashish; parallellik — bir vaqtda bajarish.",
                "Ketma-ket `await` lar birga bajarilmaydi; `gather` kerak.",
                "Veb — kutish ko'p → konkurentlik mos.",
                "Keyingi dars: I/O va CPU ishlarini o'lchash.",
            ]),
        ],
        "exercises": [
            ("Bitta ishchi ko'p ish orasida almashib turishi nima deyiladi?", ["konkurentlik", "concurrency"]),
            ("`await a()` va `await b()` ketma-ket; har biri 1 soniya. Jami?", ["2", "2 soniya"]),
        ],
        "quiz": [
            ("Ketma-ket ikki `await`?", ["Navbat bilan bajariladi", "Birga bajariladi", "Xato", "Tasodifiy"], "gather kerak."),
            ("Osh kutadigan choyxonaga nima mos?", ["Konkurentlik", "Faqat parallellik", "Hech biri", "Ko'proq xona"], "Kutish ko'p."),
            ("Uy tozalashni nima tezlashtiradi?", ["Ko'proq odam (parallellik)", "Almashib yugurish", "await", "sleep"], "Kutish yo'q."),
            ("`gather(a(), b())` da qaysi biri oldin tugaydi?", ["Tezroq tugagani", "Har doim a", "Har doim b", "Bilib bo'lmaydi"], "Kutish vaqtiga qarab."),
            ("Python'da haqiqiy parallel hisoblash?", ["Ko'p jarayon", "asyncio", "await", "print"], "2.4."),
        ],
    },
    {
        "id": "2.4",
        "title": "I/O va CPU ishlari: oqim, jarayon, async",
        "body": [
            ("p", "Python'da uch xil \"bir vaqtda\" bor: **async**, **oqim** (thread) va **jarayon** (process). Qaysi biri qachon foyda berishini o'lchaymiz. Odatdagi Python'da **GIL** qulfi bor: bir vaqtda faqat **bitta oqim** Python kodini bajaradi. Kutayotgan oqim esa qulfni bo'shatadi:"),
            ("code", {
                "files": {"ishlar.py": '''import time


def kutish(_=None) -> None:
    time.sleep(0.4)


def hisoblash(_=None) -> int:
    n = 0
    for i in range(12_000_000):
        n += i % 7
    return n
''', "olchov.py": '''import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from ishlar import hisoblash, kutish


def vaqt(pool, ish) -> float:
    if pool is None:
        boshi = time.perf_counter()
        for _ in range(2):
            ish()
        return time.perf_counter() - boshi
    with pool(2) as p:
        list(p.map(abs, [1, 2]))
        boshi = time.perf_counter()
        list(p.map(ish, range(2)))
        return time.perf_counter() - boshi


if __name__ == "__main__":
    for ish in [kutish, hisoblash]:
        ketma_ket = vaqt(None, ish)
        for nom, pool in [("oqim", ThreadPoolExecutor), ("jarayon", ProcessPoolExecutor)]:
            if ish is kutish and nom == "jarayon":
                continue
            print(ish.__name__, "|", nom, "| tezlashdimi:", vaqt(pool, ish) < 0.8 * ketma_ket)
'''},
                "code": '''import subprocess
import sys

p = subprocess.run([sys.executable, "olchov.py"], capture_output=True, text=True, encoding="utf8")
print(p.stdout.strip() or p.stderr)''',
                "out": '''kutish | oqim | tezlashdimi: True
hisoblash | oqim | tezlashdimi: False
hisoblash | jarayon | tezlashdimi: True''',
                "lines": [(4, "O'lchov alohida dasturda: jarayonlar hovuzi `if __name__ == \"__main__\"` ni talab qiladi (Windows'da har jarayon faylni qayta o'qiydi)."),
                          (5, "Kutishda ikki oqim yordam berdi. **Hisoblashda oqim foyda bermadi** — GIL; ikki jarayon esa haqiqatan tezlashtirdi.")],
            }),
            ("table", [
                ["Ish", "async", "Oqim", "Jarayon"],
                ["Kutish (tarmoq, baza)", "✅ eng yengil", "✅ ishlaydi", "ortiqcha og'ir"],
                ["Hisoblash (Python kodi)", "❌", "❌ (GIL)", "✅"],
                ["Og'ir C kutubxonasi (Argon2, Pillow, NumPy)", "❌", "✅ ko'pi GIL'ni bo'shatadi", "✅"],
            ]),
            ("p", "Veb ilovada bu nimani anglatadi?"),
            ("list", [
                "Oddiy API (baza, boshqa xizmatlar) — **async** yoki `def` (oqim) yetadi.",
                "Og'ir hisob (video, model o'qitish) — alohida jarayon yoki navbat (Celery, ARQ), server ichida emas.",
                "Protsessor yadrolaridan foydalanish — bir nechta **worker** (92-mavzu).",
            ]),
            ("tip", "Python 3.13 dan boshlab GIL'siz (free-threaded) alohida yig'ma ham bor. Biz va ko'pchilik serverlar odatdagisini ishlatamiz — bu darsdagi natija o'shaniki."),
            ("summary", [
                "Kutish — async yoki oqim; hisoblash — jarayon.",
                "GIL: bir vaqtda bitta oqim Python kodini bajaradi.",
                "Og'ir hisobni veb serverdan tashqariga chiqaring.",
                "Keyingi dars: await va korutina.",
            ]),
        ],
        "exercises": [
            ("Bir vaqtda faqat bitta oqim Python kodini bajarishini ta'minlovchi qulf?", ["GIL"]),
            ("Sof Python hisobini tezlashtirish uchun oqimmi yoki jarayon?", ["jarayon", "process"]),
        ],
        "quiz": [
            ("Videoni kodlash qaysi tur?", ["CPU ishi", "I/O ishi", "Kutish", "Hech biri"], "Hisoblash."),
            ("Tashqi API javobini kutish?", ["I/O ishi", "CPU ishi", "GIL", "Jarayon"], "Kutish."),
            ("Ikki oqim sof Python hisobini tezlashtiradimi (GIL bilan)?", ["Yo'q", "2 baravar", "4 baravar", "Har doim"], "Navbatlashadi."),
            ("Nega kutishda oqim yordam beradi?", ["Kutayotgan oqim GIL'ni bo'shatadi", "Tezroq kutadi", "Yordam bermaydi", "Jarayonga aylanadi"], "Boshqasi ishlaydi."),
            ("Og'ir hisob veb ilovada?", ["Alohida jarayon/navbat", "async def ichida", "Endpoint ichida", "Middleware'da"], "Serverni to'xtatmasin."),
            ("Ko'p yadrodan foydalanish?", ["Bir nechta worker", "await", "time.sleep", "gather"], "92-mavzu."),
        ],
    },
    {
        "id": "2.5",
        "title": "async, await va korutina",
        "body": [
            ("life", "Oshxonadan **chek** oldingiz. Chek — osh emas; osh tayyor bo'lganda uni chek bilan olasiz. `async def` funksiyani chaqirish — chek olish, `await` — oshni olish."),
            ("p", "`async def` funksiya chaqirilganda ichidagi kod **hali bajarilmaydi**: u **korutina** (coroutine) obyektini — \"chek\"ni qaytaradi:"),
            ("code", {
                "code": '''import asyncio


async def osh(porsiya: int) -> str:
    print("pishirilyapti...")
    await asyncio.sleep(0.01)
    return f"{porsiya} porsiya osh"


chek = osh(2)
print(type(chek).__name__)
print(asyncio.run(chek))''',
                "out": '''coroutine
pishirilyapti...
2 porsiya osh''',
                "lines": [(10, "Chaqirdik, lekin \"pishirilyapti\" chiqmadi — kod boshlanmadi."),
                          (11, "Qo'limizda korutina obyekti bor, matn emas."),
                          (12, "`asyncio.run` (yoki boshqa korutina ichida `await`) uni haqiqatan bajaradi.")],
            }),
            ("h3", "await ni unutsangiz"),
            ("p", "Yangi boshlovchilarning birinchi xatosi. FastAPI'da u qanday ko'rinadi:"),
            ("code", {
                "code": '''import warnings

from fastapi import FastAPI
from fastapi.testclient import TestClient

warnings.simplefilter("ignore")
app = FastAPI()


async def bazadan() -> dict:
    return {"kitob": "Sarob"}


@app.get("/xato")
async def xato():
    return bazadan()


@app.get("/togri")
async def togri():
    return await bazadan()


mijoz = TestClient(app, raise_server_exceptions=False)
print("/xato", mijoz.get("/xato").status_code)
print("/togri", mijoz.get("/togri").json())
try:
    TestClient(app).get("/xato")
except ValueError as e:
    print("serverda:", str(e)[:50])''',
                "out": '''/xato 500
/togri {'kitob': 'Sarob'}
serverda: [TypeError("'coroutine' object is not iterable"), ''',
                "lines": [(6, "Odatda Python `coroutine ... was never awaited` ogohlantirishini chiqaradi — uni ko'rsangiz, `await` qidiring. Bu yerda natija toza chiqsin deb o'chirdik."),
                          (16, "`await` yo'q: natija o'rniga \"chek\" qaytdi. FastAPI uni JSON'ga aylantira olmadi — 500."),
                          (30, "Server xatosi aynan shuni aytadi: `coroutine` obyekti.")],
            }),
            ("h3", "Bir nechta ishni birga kutish"),
            ("code", {
                "code": '''import asyncio
import time


async def sorov(nom: str) -> str:
    await asyncio.sleep(0.15)
    return nom.upper()


async def main() -> None:
    boshi = time.perf_counter()
    a = await sorov("ob-havo")
    b = await sorov("valyuta")
    ketma_ket = time.perf_counter() - boshi

    boshi = time.perf_counter()
    c, d = await asyncio.gather(sorov("ob-havo"), sorov("valyuta"))
    gather = time.perf_counter() - boshi

    boshi = time.perf_counter()
    async with asyncio.TaskGroup() as guruh:
        v1 = guruh.create_task(sorov("ob-havo"))
        v2 = guruh.create_task(sorov("valyuta"))
    print(a, b, "|", c, d, "|", v1.result(), v2.result())
    print("gather tezroq:", gather < 0.8 * ketma_ket, "| TaskGroup tezroq:", time.perf_counter() - boshi < 0.8 * ketma_ket)


asyncio.run(main())''',
                "out": '''OB-HAVO VALYUTA | OB-HAVO VALYUTA | OB-HAVO VALYUTA
gather tezroq: True | TaskGroup tezroq: True''',
                "lines": [(12, "Ikkinchisi birinchisi tugagach boshlanadi: 0.15 + 0.15 soniya."),
                          (17, "Birga: ~0.15. Natijalar yozilgan tartibda qaytadi."),
                          (21, "`TaskGroup` (Python 3.11+) — zamonaviyroq: bitta vazifa xato bersa, qolganlari **bekor qilinadi**. Yangi kodda shuni tanlang.")],
            }),
            ("tip", "Kim birinchi `async` funksiyani chaqiradi? FastAPI'da bu haqda o'ylamaysiz: endpoint'ingizni server o'zi `await` qiladi."),
            ("summary", [
                "`async def` chaqirilsa — korutina (chek), natija emas.",
                "`await` natijani oladi; unutilsa — 500 va ogohlantirish.",
                "Birga kutish: `gather` yoki `TaskGroup`.",
                "Keyingi dars: FastAPI funksiyangizni qayerda bajaradi.",
            ]),
        ],
        "exercises": [
            ("`async def` funksiya chaqirilganda qaytadigan obyekt nomi?", ["korutina", "coroutine"]),
            ("Korutinani eng tashqarida ishga tushiruvchi funksiya? (`asyncio....`)", ["run", "asyncio.run"]),
        ],
        "quiz": [
            ("`x = osh(2)` (async def osh) dan keyin `x`?", ["Korutina obyekti", "Natija", "None", "Xato"], "await kerak."),
            ("Endpoint'da `await` unutilsa (`return bazadan()`)?", ["500", "200 to'g'ri javob", "404", "422"], "JSON'ga aylanmaydi."),
            ("`was never awaited` ogohlantirishi?", ["await unutilgan", "Baza o'chiq", "Parol xato", "Sekin kod"], "Korutina bajarilmagan."),
            ("`TaskGroup` da bitta vazifa xato bersa?", ["Qolganlari bekor qilinadi", "Davom etadi", "Qayta urinadi", "Jim qoladi"], "Xavfsizroq."),
            ("`gather` natijalari tartibi?", ["Yozilgan tartibda", "Tugash tartibida", "Tasodifiy", "Alifbo"], "Argumentlar tartibi."),
        ],
    },
    {
        "id": "2.6",
        "title": "FastAPI funksiyangizni qayerda bajaradi?",
        "body": [
            ("p", "`async def` — **event loop**da (asosiy oqimda). Oddiy `def` esa **oqimlar hovuzi**da (threadpool). Bog'liqliklar (30-mavzu) uchun ham qoida shu. Oqim nomini chiqarib, o'z ko'zimiz bilan ko'ramiz:"),
            ("code", {
                "code": '''import asyncio
import threading

import httpx
from fastapi import Depends, FastAPI

app = FastAPI()


def oqim() -> str:
    return threading.current_thread().name


def def_dep() -> str:
    return oqim()


async def async_dep() -> str:
    return oqim()


@app.get("/async")
async def async_endpoint(d=Depends(def_dep), a=Depends(async_dep)):
    return {"endpoint": oqim(), "def bog'liqlik": d, "async bog'liqlik": a}


@app.get("/def")
def def_endpoint():
    return {"endpoint": oqim()}


async def main() -> None:
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as mijoz:
        print((await mijoz.get("/async")).json())
        print((await mijoz.get("/def")).json())


asyncio.run(main())''',
                "out": '''{'endpoint': 'MainThread', "def bog'liqlik": 'AnyIO worker thread', "async bog'liqlik": 'MainThread'}
{'endpoint': 'AnyIO worker thread'}''',
                "lines": [(14, "Oddiy `def` bog'liqlik — FastAPI uni oqimga yuboradi."),
                          (24, "`async` endpoint asosiy oqimda (`MainThread`), ya'ni event loop'da. Uning ichida **o'zimiz** chaqirgan `oqim()` ham o'sha yerda — FastAPI yordamchi funksiyalarga aralashmaydi."),
                          (29, "`def` endpoint — `AnyIO worker thread`: alohida oqim."),
                          (33, "Haqiqiy server o'rniga ilovani to'g'ridan-to'g'ri chaqiramiz (77-mavzu).")],
            }),
            ("h3", "Hovuzda nechta oqim bor?"),
            ("p", "Standart holatda **40 ta**. 100 ta `def` so'rov bir vaqtda kelsa, qirqtasi ishlaydi, qolgani navbat kutadi:"),
            ("code", {
                "code": '''import asyncio
import threading
import time

import httpx
from fastapi import FastAPI

app = FastAPI()
qulf = threading.Lock()
hozir = eng_kop = 0


@app.get("/")
def sekin():
    global hozir, eng_kop
    with qulf:
        hozir += 1
        eng_kop = max(eng_kop, hozir)
    time.sleep(0.1)
    with qulf:
        hozir -= 1


async def main() -> None:
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as mijoz:
        await asyncio.gather(*(mijoz.get("/") for _ in range(100)))
    print("bir vaqtda eng ko'pi:", eng_kop)


asyncio.run(main())''',
                "out": '''bir vaqtda eng ko'pi: 40''',
                "lines": [(9, "Oqimlar bir o'zgaruvchiga birga yozmasin uchun qulf."),
                          (19, "Har so'rov 0.1 soniya oqimni band qiladi."),
                          (27, "100 ta so'rovdan ko'pi bilan 40 tasi birga ishladi. Sekin `def` endpoint'lar hovuzni to'ldirib qo'yishi mumkin — shu sabab ham sekin ishni async kutubxona bilan qilgan yaxshi.")],
            }),
            ("table", [
                ["Nima", "Qayerda bajariladi"],
                ["`async def` endpoint yoki bog'liqlik", "Event loop"],
                ["`def` endpoint yoki bog'liqlik", "Oqimlar hovuzi (40)"],
                ["Siz chaqirgan oddiy funksiya", "Chaqirgan joyingizda"],
                ["Siz chaqirgan `async` funksiya", "`await` qilgan joyingizda"],
            ]),
            ("summary", [
                "`async def` — event loop, `def` — oqimlar hovuzi.",
                "Bog'liqliklar uchun ham shu qoida.",
                "Hovuz standart holatda 40 oqim.",
                "Keyingi dars: eng ko'p uchraydigan tuzoq.",
            ]),
        ],
        "exercises": [
            ("FastAPI oqimlar hovuzida standart nechta oqim bor?", ["40"]),
            ("`def` endpoint qayerda bajariladi?", ["oqimlar hovuzida", "threadpool", "threadpool'da", "oqimda", "alohida oqimda"]),
        ],
        "quiz": [
            ("`async def` endpoint qayerda?", ["Event loop'da", "Oqimda", "Jarayonda", "Bazada"], "MainThread."),
            ("`async def` ichida chaqirilgan oddiy funksiya?", ["O'sha joyda (event loop)", "Oqimda", "Jarayonda", "Bajarilmaydi"], "FastAPI aralashmaydi."),
            ("`def` bog'liqlik, `async def` endpoint?", ["Bog'liqlik oqimda", "Ikkalasi event loop'da", "Xato", "Ikkalasi oqimda"], "Har biri o'z qoidasi."),
            ("100 ta sekin `def` so'rov bir vaqtda?", ["40 tasi ishlaydi, qolgani navbatda", "Hammasi birga", "Xato", "1 tasi"], "Hovuz chegarasi."),
            ("Hovuz to'lib qolsa nima yordam beradi?", ["Async kutubxona", "Ko'proq print", "time.sleep", "Katta RAM"], "Oqim band bo'lmaydi."),
        ],
    },
    {
        "id": "2.7",
        "title": "Bloklovchi kod tuzog'i",
        "body": [
            ("life", "Bankda bitta kassir. Mijoz hujjatini ko'chirgani ketganda, yaxshi kassir keyingisini chaqiradi (`await`). Yomoni esa ko'zini yumib **uxlab** qoladi (`time.sleep`) — butun navbat turadi. Event loop — o'sha yagona kassir."),
            ("p", "Uch xil yozuvga bir vaqtda 5 tadan so'rov yuborib, o'lchaymiz:"),
            ("code", {
                "code": '''import asyncio
import time

import httpx
from fastapi import FastAPI

app = FastAPI()
KUTISH = 0.2


@app.get("/yomon")
async def yomon():
    time.sleep(KUTISH)


@app.get("/yaxshi-async")
async def yaxshi_async():
    await asyncio.sleep(KUTISH)


@app.get("/yaxshi-def")
def yaxshi_def():
    time.sleep(KUTISH)


async def main() -> None:
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as mijoz:
        for yol in ["/yomon", "/yaxshi-async", "/yaxshi-def"]:
            boshi = time.perf_counter()
            await asyncio.gather(*(mijoz.get(yol) for _ in range(5)))
            sekund = time.perf_counter() - boshi
            print(yol, "->", "birga (tez)" if sekund < 3 * KUTISH else "navbat bilan (sekin)")


asyncio.run(main())''',
                "out": '''/yomon -> navbat bilan (sekin)
/yaxshi-async -> birga (tez)
/yaxshi-def -> birga (tez)''',
                "lines": [(13, "Event loop shu yerda **uxlaydi**: 5 ta so'rov 5 × 0.2 = 1 soniya. Boshqa endpoint'lar ham, WebSocket ham, hamma kutadi."),
                          (18, "Kutish paytida loop bo'sh — hammasi ~0.2 soniyada."),
                          (23, "Xuddi o'sha `time.sleep`, lekin `def` da: har biri o'z oqimida. Muammo yo'q.")],
            }),
            ("h3", "Baribir chaqirish kerak bo'lsa"),
            ("p", "`async def` ichida bloklovchi funksiya kerak bo'lib qolsa, uni oqimga yuboring — `run_in_threadpool` yoki `asyncio.to_thread`:"),
            ("code", {
                "code": '''import asyncio
import threading
import time

from fastapi.concurrency import run_in_threadpool


def eski_kutubxona(nom: str) -> str:
    time.sleep(0.15)
    return f"{nom}: {'asosiy' if threading.current_thread() is threading.main_thread() else 'alohida'} oqim"


async def main() -> None:
    print(eski_kutubxona("to'g'ridan"))
    boshi = time.perf_counter()
    print(await asyncio.gather(
        asyncio.to_thread(eski_kutubxona, "to_thread"),
        run_in_threadpool(eski_kutubxona, "run_in_threadpool"),
    ))
    print("ikkalasi birga:", time.perf_counter() - boshi < 0.28)


asyncio.run(main())''',
                "out": '''to'g'ridan: asosiy oqim
['to_thread: alohida oqim', 'run_in_threadpool: alohida oqim']
ikkalasi birga: True''',
                "lines": [(14, "To'g'ridan chaqiruv — asosiy oqimda, loop bloklandi."),
                          (17, "Funksiyaning **o'zi** va argumentlari beriladi (qavssiz!): `to_thread(f, x)`."),
                          (20, "Ikkalasi birga ishladi, loop esa bo'sh qoldi.")],
            }),
            ("table", [
                ["Bloklovchi (`async def` da ❌)", "O'rniga"],
                ["`time.sleep(1)`", "`await asyncio.sleep(1)`"],
                ["`requests.get(...)`", "`await httpx.AsyncClient().get(...)`"],
                ["Oddiy SQLAlchemy/SQLModel sessiyasi", "`def` endpoint yoki `AsyncSession` (109.1)"],
                ["`open(...).read()` (katta fayl)", "`def` endpoint yoki `anyio.open_file`"],
                ["Parol xeshlash, rasm, hisob", "`run_in_threadpool` yoki alohida jarayon"],
            ]),
            ("h3", "Uni qanday topish mumkin?"),
            ("code", {
                "code": '''import asyncio
import logging
import time

xabarlar = []
tutqich = logging.Handler()
tutqich.emit = lambda r: xabarlar.append(r.getMessage())
logging.getLogger("asyncio").addHandler(tutqich)


async def gunohkor():
    time.sleep(0.15)


asyncio.run(gunohkor(), debug=True)
topildi = [x for x in xabarlar if "gunohkor" in x]
print(len(topildi), "gunohkor()" in topildi[0], "seconds" in topildi[0])''',
                "out": '''1 True True''',
                "lines": [(15, "asyncio'ning **debug** rejimi 0.1 soniyadan uzoq bloklagan korutinani logga yozadi: kim va necha soniya. Serverda: `PYTHONASYNCIODEBUG=1` muhit o'zgaruvchisi (faqat sinovda)."),
                          (16, "Logda aynan bizning funksiya nomi chiqdi.")],
            }),
            ("warn", "Bu xato **sinovda ko'rinmaydi**: bitta odam ishlatganda hammasi tez. Foydalanuvchilar ko'paygach, sayt sababsiz \"qotadi\". Shubha bo'lsa — `def` yozing."),
            ("summary", [
                "`async def` da bloklovchi kod butun serverni to'xtatadi.",
                "`def` da esa o'sha kod xavfsiz — alohida oqim.",
                "Majbur bo'lsangiz: `run_in_threadpool` / `asyncio.to_thread`.",
                "asyncio debug rejimi aybdorni topadi.",
                "Keyingi dars: 10 vaziyat.",
            ]),
        ],
        "exercises": [
            ("`time.sleep` ning async muqobili?", ["asyncio.sleep", "await asyncio.sleep", "await asyncio.sleep()"]),
            ("Bloklovchi funksiyani oqimga yuboruvchi `asyncio` funksiyasi?", ["to_thread", "asyncio.to_thread"]),
        ],
        "quiz": [
            ("`async def` ichida `time.sleep(5)`?", ["Butun server 5 soniya to'xtaydi", "Faqat shu so'rov", "Xato", "Hech narsa"], "Event loop bitta."),
            ("`def` ichida `time.sleep(5)`?", ["Faqat shu so'rov kutadi", "Butun server to'xtaydi", "Xato", "Bajarilmaydi"], "Alohida oqim."),
            ("`asyncio.to_thread(f, x)` da nega qavssiz `f`?", ["Funksiyani o'zi beriladi, oqim chaqiradi", "Xato bo'lgani uchun", "Tezlik", "Farqi yo'q"], "f(x) desak, shu yerda bajarilardi."),
            ("Bu xato nega sinovda ko'rinmaydi?", ["Bitta foydalanuvchida tez", "Yashirin", "Log yo'q", "Testda o'chiriladi"], "Ko'p so'rovda chiqadi."),
            ("Aybdorni topish usuli?", ["asyncio debug rejimi", "print yo'q", "CORS", "Docker"], "0.1 s dan uzoq bloklar."),
        ],
    },
    {
        "id": "2.8",
        "title": "Qaysi birini yozaman? 10 vaziyat va xulosa",
        "body": [
            ("life", "Yo'l belgilarini yodlash yetmaydi — chorrahada **qaror** qabul qilish kerak. Har vaziyatda o'zingizga ikki savol bering: \"Nimadir kutiladimi?\" va \"`await` bilanmi?\""),
            ("table", [
                ["Vaziyat", "Javob", "Sabab"],
                ["`httpx.AsyncClient` bilan tashqi API", "`async def`", "`await` bor"],
                ["`requests.get()`", "`def`", "`await` siz kutadi"],
                ["SQLModel oddiy `Session`", "`def`", "Sinxron drayver"],
                ["`AsyncSession`, `asyncpg`", "`async def`", "Async drayver"],
                ["`open()` bilan katta fayl", "`def`", "Disk kutadi, `await` siz"],
                ["`{\"ok\": True}` qaytarish", "`async def`", "Hech narsa kutmaydi"],
                ["Rasmni Pillow bilan kichraytirish", "`def`", "Hisob; og'ir bo'lsa navbat"],
                ["`redis.asyncio`", "`async def`", "`await` bor"],
                ["`UploadFile` ni `await fayl.read()`", "`async def`", "`await` bor (24-mavzu)"],
                ["Notanish kutubxona", "`def`", "Xavfsiz tanlov"],
            ]),
            ("p", "Aralash holat ko'p uchraydi: bir endpoint'da ham async API, ham sinxron kutubxona. `async def` yozib, sinxron qismini oqimga yuboramiz:"),
            ("code", {
                "code": '''import asyncio
import time

from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool
from fastapi.testclient import TestClient

app = FastAPI()


async def valyuta_api() -> float:
    await asyncio.sleep(0.15)
    return 12_650.5


def pdf_yasa(mijoz: str) -> str:
    time.sleep(0.15)
    return f"{mijoz}.pdf"


@app.get("/hisobot/{mijoz}")
async def hisobot(mijoz: str):
    boshi = time.perf_counter()
    kurs, fayl = await asyncio.gather(valyuta_api(), run_in_threadpool(pdf_yasa, mijoz))
    return {"kurs": kurs, "fayl": fayl, "birga": time.perf_counter() - boshi < 0.28}


print(TestClient(app).get("/hisobot/ali").json())''',
                "out": '''{'kurs': 12650.5, 'fayl': 'ali.pdf', 'birga': True}''',
                "lines": [(11, "Async qism — `await` bilan."),
                          (16, "Sinxron, sekin qism: PDF yasovchi oddiy kutubxona."),
                          (24, "Ikkalasini **birga** kutamiz: bittasi loop'da, bittasi oqimda.")],
            }),
            ("h3", "Mavzu xulosasi"),
            ("table", [
                ["Savol", "Javob"],
                ["Asinxronlik nima?", "Kutish vaqtida boshqa ishni bajarish"],
                ["Nimani tezlashtirmaydi?", "Hisoblashni"],
                ["`async def` qayerda bajariladi?", "Event loop'da"],
                ["`def` qayerda?", "Oqimlar hovuzida (40)"],
                ["Eng katta xato?", "`async def` ichida bloklovchi kod"],
                ["Birga kutish?", "`gather`, `TaskGroup`"],
                ["Bilmasam?", "`def`"],
            ]),
            ("summary", [
                "Ikki savol: kutadimi? `await` bilanmi?",
                "Aralash holat: `async def` + `run_in_threadpool` + `gather`.",
                "Shubha bo'lsa — `def`.",
                "Keyingi mavzu: birinchi FastAPI ilovasi.",
            ]),
        ],
        "exercises": [
            ("Oddiy SQLModel `Session` ishlatadigan endpoint: `def` yoki `async def`?", ["def"]),
            ("`await fayl.read()` ishlatadigan endpoint: `def` yoki `async def`?", ["async def"]),
        ],
        "quiz": [
            ("`redis.asyncio` bilan?", ["async def", "def", "Farqi yo'q", "Jarayon"], "await."),
            ("Pillow bilan rasm kichraytirish?", ["def", "async def", "await bilan", "gather bilan"], "Hisob, await yo'q."),
            ("Faqat lug'at qaytaradigan endpoint?", ["async def (yoki def)", "Faqat def", "Jarayon", "Navbat"], "Kutmaydi."),
            ("Aralash endpoint'da sinxron qism?", ["run_in_threadpool", "To'g'ridan chaqirish", "time.sleep", "Alohida endpoint shart"], "Loop bloklanmasin."),
            ("Notanish kutubxona?", ["def", "async def", "Ishlatmaslik", "await"], "Xavfsiz."),
        ],
    },
]

HOMEWORK = [
    "1) Uchta soxta API (`asyncio.sleep` bilan 1, 2 va 3 soniya) yozing. Ketma-ket va `gather` bilan vaqtini o'lchang. Nega 6 va 3 soniya chiqdi?",
    "2) 2.7 dagi uch endpoint'ni o'z serveringizda ishga tushirib, brauzerning ikki oynasida bir vaqtda oching. Farqini yozing.",
    "3) O'zingiz ishlatadigan 5 ta kutubxonani ro'yxatga oling: har biri `await` bilanmi? Har biriga `def` yoki `async def` tanlang.",
]

EXTRA = [
    ("`await` siz kutadigan kutubxona?", ["def", "async def", "lambda", "class"], "Oqimda."),
    ("Korutina nima?", ["async def chaqirilganda qaytadigan obyekt", "Oqim", "Jarayon", "Xato turi"], "Chek."),
    ("Ikki mustaqil kutishni birga bajarish?", ["gather", "Ketma-ket await", "time.sleep", "for"], "Yoki TaskGroup."),
    ("Sof Python hisobini nima tezlashtiradi?", ["Jarayonlar", "Oqimlar", "async", "await"], "GIL."),
    ("`async def` ichida `requests.get()`?", ["Serverni to'xtatib turadi", "Yaxshi", "Tez", "Xato beradi"], "Bloklovchi."),
]
