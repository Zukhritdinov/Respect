"""77-mavzu: Asinxron testlar (FastAPI hujjati: Async Tests).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Async Tests), HTTPX hujjati (ASGITransport), AnyIO hujjati (pytest plagini).
Misollar anyio.run bilan haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 77,
    "group": "13-qism: Ilg'or qo'llanma — sinov va sozlamalar",
    "title": "Asinxron testlar",
    "emoji": "⚡",
    "description": "Test o'zi async bo'lishi kerak bo'lganda: pytest.mark.anyio, httpx.AsyncClient + ASGITransport, ASGITransport lifespan'ni ishga tushirmasligi va uni qo'lda ishga tushirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 77.1
    {
        "id": "77.1",
        "title": "httpx.AsyncClient va ASGITransport",
        "body": [
            ("p", "`TestClient` oddiy (`def`) testlar uchun. Ba'zan test funksiyasining **o'zi** asinxron bo'lishi kerak: test ichida asinxron baza drayveri bilan tekshirish, "
                  "`await` qilinadigan yordamchi funksiyalarni chaqirish. Bunda `TestClient` ishlatib bo'lmaydi (u o'z ichida hodisalar siklini ochadi). "
                  "O'rniga `httpx.AsyncClient` ilovaga **ASGITransport** orqali to'g'ridan-to'g'ri so'rov yuboradi:"),
            ("code", {
                "code": '''import anyio
import httpx
from fastapi import FastAPI

app = FastAPI()


@app.get("/kurslar/{kid}")
async def kurs(kid: int):
    return {"kid": kid, "nom": "FastAPI"}


async def test_kurs():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as mijoz:
        javob = await mijoz.get("/kurslar/7")
    assert javob.status_code == 200
    assert javob.json() == {"kid": 7, "nom": "FastAPI"}
    print("OK  test_kurs")


anyio.run(test_kurs)''',
                "out": '''OK  test_kurs''',
                "lines": [(13, "Test — `async def`. pytest'da unga `@pytest.mark.anyio` belgisi qo'yiladi (pastda)."),
                          (14, "`ASGITransport` — tarmoqsiz, ilovani to'g'ridan-to'g'ri chaqiradi (`TestClient` kabi)."),
                          (15, "`base_url` majburiy — nisbiy yo'llar (`/kurslar/7`) unga qo'shiladi."),
                          (16, "Har so'rov `await` bilan."),
                          (22, "Misolda testni `anyio.run` bilan o'zimiz ishga tushiramiz; pytest buni plagin orqali qiladi.")],
            }),
            ("p", "pytest'da asinxron test uchun AnyIO plagini ishlatiladi (FastAPI bilan birga o'rnatiladi):"),
            ("shell", """import pytest

@pytest.mark.anyio
async def test_kurs():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as mijoz:
        javob = await mijoz.get("/kurslar/7")
    assert javob.status_code == 200"""),
            ("h3", "Muhim farq: lifespan"),
            ("p", "`TestClient` dan farqli, `ASGITransport` ilovaning **lifespan**'ini ishga tushirmaydi. Resurslar lifespan'da tayyorlansa, uni o'zingiz ishga tushirishingiz kerak — "
                  "masalan, ilovaning `router.lifespan_context` i bilan:"),
            ("code", {
                "code": '''from contextlib import asynccontextmanager

import anyio
import httpx
from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield {"kesh": {"python": 79}}


app = FastAPI(lifespan=lifespan)


@app.get("/soni/{kurs}")
async def soni(kurs: str, request: Request):
    return {"soni": request.state.kesh.get(kurs, 0)}


async def main():
    transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as mijoz:
        print("lifespan'siz:", (await mijoz.get("/soni/python")).status_code)
        async with app.router.lifespan_context(app) as holat:
            javob = await mijoz.get("/soni/python")
            print("lifespan bilan:", javob.status_code, "| holat:", holat)


anyio.run(main)''',
                "out": '''lifespan'siz: 500
lifespan bilan: 500 | holat: {'kesh': {'python': 79}}''',
                "lines": [(22, "`raise_app_exceptions=False` — ilova xatosi istisno emas, 500 javob sifatida qaytsin."),
                          (24, "Lifespan ishga tushmagan — `request.state.kesh` yo'q, 500."),
                          (25, "`app.router.lifespan_context(app)` — lifespan'ning o'zi; `async with` bilan uni qo'lda ishga tushiramiz va u bergan holatni ko'ramiz.")],
            }),
            ("p", "Natija diqqatga sazovor: lifespan ishga tushirilgan bo'lsa ham ikkinchi so'rov **yana** 500 qaytardi. Sababi — lifespan bergan holat (`yield` lug'ati) so'rovlarga `ASGITransport` "
                  "emas, ASGI server (yoki `TestClient`) orqali uzatiladi. Shuning uchun lifespan holatiga tayangan ilovalarni asinxron testlashning amaliy yo'li — tayyor yechim: "
                  "`asgi-lifespan` paketidagi `LifespanManager` yoki shunchaki oddiy `def` test va `with TestClient(app)` (75-mavzu)."),
            ("summary", [
                "Async test: `@pytest.mark.anyio` + `httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url=...)`.",
                "`ASGITransport` lifespan'ni ishga tushirmaydi va lifespan holatini so'rovlarga uzatmaydi.",
                "Lifespan holatiga tayangan ilova uchun — `asgi-lifespan` (`LifespanManager`) yoki `with TestClient(app)`.",
                "Keyingi mavzu: sozlamalar va muhit o'zgaruvchilari (`pydantic-settings`).",
            ]),
        ],
        "exercises": [
            ("Async testni belgilaydigan pytest belgisi? (`@pytest.mark....`)", ["anyio"]),
            ("httpx'da ilovaga tarmoqsiz so'rov yuboradigan transport klassi?", ["ASGITransport"]),
        ],
        "quiz": [
            ("Async test funksiyasida TestClient?", ["Ishlatilmaydi — AsyncClient kerak", "Ishlatiladi", "Faqat with bilan", "Majburiy"], "Hodisalar sikli."),
            ("`base_url` nima uchun?", ["Nisbiy yo'llar qo'shiladigan asos", "Server manzili majburiy", "CORS", "Kesh"], "http://test."),
            ("ASGITransport lifespan'ni?", ["Ishga tushirmaydi", "Ishga tushiradi", "Ikki marta", "Xato beradi"], "TestClient'dan farqi."),
            ("Lifespan holati kerak bo'lgan async test uchun?", ["LifespanManager (asgi-lifespan) yoki with TestClient", "Hech narsa", "base_url", "raise_app_exceptions"], "Tayyor yechim."),
            ("`raise_app_exceptions=False`?", ["Ilova xatosi 500 javob bo'ladi", "Xatolar yashiriladi", "Tezlik", "Lifespan yoqiladi"], "Istisno emas."),
        ],
    },
]

HOMEWORK = [
    "1) 76-mavzudagi buyurtma testini `@pytest.mark.anyio` va `AsyncClient` bilan qayta yozing (bog'liqlik almashtirishlari o'zgarmaydi).",
    "2) `pip install asgi-lifespan` qiling va `LifespanManager` bilan 77.1-darsdagi ikkinchi misolni lifespan holati bilan ishlaydigan qiling.",
]

EXTRA = [
    ("Async test belgisi?", ["@pytest.mark.anyio", "@pytest.async", "@anyio.test", "@async_test"], "Plagin."),
    ("Async mijoz?", ["httpx.AsyncClient", "TestClient", "requests", "aiohttp har doim"], "httpx."),
    ("Tarmoqsiz transport?", ["ASGITransport", "HTTPTransport", "WSGITransport", "MockTransport"], "ASGI."),
    ("ASGITransport + lifespan?", ["Ishga tushmaydi", "Ishga tushadi", "Xato", "Faqat startup"], "Qo'lda/LifespanManager."),
    ("Oddiy holatda qaysi biri soddaroq?", ["def test + TestClient", "Har doim async", "Faqat AsyncClient", "Farqi yo'q"], "75-mavzu."),
]
