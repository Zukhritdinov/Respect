"""74-mavzu: WebSocket'larni testlash (FastAPI hujjati: Testing WebSockets).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Testing WebSockets), Starlette TestClient hujjati. Test funksiyalari misolda haqiqatan chaqiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 74,
    "group": "13-qism: Ilg'or qo'llanma — sinov va sozlamalar",
    "title": "WebSocket'larni testlash",
    "emoji": "🧪",
    "description": "TestClient.websocket_connect bilan WebSocket testlari: xabar yuborish va qabul qilish, JSON, rad etilgan ulanishni pytest.raises(WebSocketDisconnect) bilan tekshirish va server tomonidan yopilishni testlash.",
}

_ILOVA = '''from fastapi import FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status

app = FastAPI()


@app.websocket("/echo")
async def echo(websocket: WebSocket, token: str | None = None):
    if token != "maxfiy":
        raise WebSocketException(code=status.WS_1008_POLICY_VIOLATION, reason="Token kerak")
    await websocket.accept()
    await websocket.send_json({"holat": "ulandi"})
    try:
        while True:
            matn = await websocket.receive_text()
            if matn == "/chiqish":
                await websocket.close(code=1000, reason="Xayr")
                return
            await websocket.send_text(matn.upper())
    except WebSocketDisconnect:
        pass
'''

_TESTLAR = '''import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from ilova import app

mijoz = TestClient(app)


def test_salomlashish_va_echo():
    with mijoz.websocket_connect("/echo?token=maxfiy") as ws:
        assert ws.receive_json() == {"holat": "ulandi"}
        ws.send_text("salom")
        assert ws.receive_text() == "SALOM"


def test_tokensiz_rad_etiladi():
    with pytest.raises(WebSocketDisconnect) as xato:
        with mijoz.websocket_connect("/echo") as ws:
            ws.receive_json()
    assert xato.value.code == 1008
    assert xato.value.reason == "Token kerak"


def test_server_yopadi():
    with mijoz.websocket_connect("/echo?token=maxfiy") as ws:
        ws.receive_json()
        ws.send_text("/chiqish")
        with pytest.raises(WebSocketDisconnect) as xato:
            ws.receive_text()
    assert xato.value.code == 1000
'''

LESSONS = [
    # ------------------------------------------------------------------ 74.1
    {
        "id": "74.1",
        "title": "websocket_connect bilan testlar",
        "body": [
            ("p", "71-mavzuda WebSocket'larni `TestClient.websocket_connect` bilan sinab ko'rdik. Endi ularni haqiqiy pytest testlariga aylantiramiz: muvaffaqiyatli almashinuv, "
                  "ruxsatsiz ulanishning rad etilishi va server ulanishni o'zi yopishi. Ilova va testlar alohida fayllarda:"),
            ("code", {
                "files": {"ilova.py": _ILOVA, "test_ilova.py": _TESTLAR},
                "code": '''import test_ilova

for nom in ["test_salomlashish_va_echo", "test_tokensiz_rad_etiladi", "test_server_yopadi"]:
    getattr(test_ilova, nom)()
    print("OK ", nom)''',
                "out": '''OK  test_salomlashish_va_echo
OK  test_tokensiz_rad_etiladi
OK  test_server_yopadi''',
                "lines": [(4, "pytest'dagi kabi har test funksiyasini chaqiramiz; `assert` bajarilmasa, xato chiqadi.")],
            }),
            ("p", "`test_ilova.py` dagi asosiy usullar:"),
            ("list", [
                "`with mijoz.websocket_connect(\"/yol?query\") as ws:` — ulanish; `with` tugaganda mijoz ulanishni yopadi.",
                "`ws.send_text(...)` / `ws.send_json(...)` va `ws.receive_text()` / `ws.receive_json()` — xabar almashinuvi; `receive_*` keyingi xabar kelguncha kutadi.",
                "Rad etilgan yoki server yopgan ulanish mijozda `WebSocketDisconnect` sifatida ko'tariladi — uni `pytest.raises` bilan kutamiz va `code`, `reason` ni tekshiramiz.",
            ]),
            ("tip", "`ilova.py` dagi `except WebSocketDisconnect` muhim. Birinchi testda mijoz `with` blokidan chiqib ulanishni yopadi — serverdagi `receive_text()` shu paytda `WebSocketDisconnect` ko'taradi. "
                    "Uni ushlamasangiz, `TestClient` bu xatoni `with` tugaganda testga qaytaradi va test yiqiladi. Kursni tayyorlashda aynan shunday bo'ldi: test ilovadagi haqiqiy kamchilikni ushladi."),
            ("warn", "Server hech narsa yubormasa, `ws.receive_text()` testni **abadiy** kutishga majbur qiladi. Testda faqat albatta keladigan xabarni kuting; "
                     "server javob bermasligi kerak bo'lgan holatlarni boshqacha (masalan, keyingi xabar orqali) tekshiring."),
            ("summary", [
                "`with TestClient(app).websocket_connect(url) as ws:` — WebSocket testi.",
                "`send_*` / `receive_*` bilan almashinuv va `assert`.",
                "Rad etish va yopilish — `pytest.raises(WebSocketDisconnect)`, keyin `code` va `reason`.",
                "Keyingi mavzu: lifespan hodisalarini testlash.",
            ]),
        ],
        "exercises": [
            ("TestClient'da WebSocket ulanishini ochadigan metod?", ["websocket_connect"]),
            ("Rad etilgan WebSocket ulanishini testda kutish uchun pytest konstruksiyasi? (`with pytest....(WebSocketDisconnect)`)", ["raises", "pytest.raises"]),
        ],
        "quiz": [
            ("Rad etilgan ulanish mijozda?", ["WebSocketDisconnect ko'tariladi", "None qaytadi", "HTTP 403", "Hech narsa"], "pytest.raises."),
            ("`ws.receive_text()` server hech narsa yubormasa?", ["Abadiy kutadi", "None qaytaradi", "Xato beradi darhol", "Bo'sh matn"], "Ehtiyot bo'ling."),
            ("Yopilish kodini qayerdan tekshiramiz?", ["xato.value.code", "ws.status", "response.code", "ws.close_code har doim"], "WebSocketDisconnect."),
            ("`with` blokidan chiqilganda?", ["Mijoz ulanishni yopadi", "Ulanish ochiq qoladi", "Xato", "Server yopadi"], "Kontekst."),
            ("JSON xabarni qabul qilish?", ["ws.receive_json()", "ws.json()", "ws.read()", "ws.get()"], "Metod."),
        ],
    },
]

HOMEWORK = [
    "1) 71.2-darsdagi chat uchun test yozing: ikki mijoz ulanadi, biri yozgan xabar ikkinchisiga ham kelishini tekshiring.",
    "2) Noto'g'ri JSON yuborilganda server ulanishni `1003` kodi bilan yopsin va buni test bilan tekshiring.",
]

EXTRA = [
    ("WebSocket test ulanishi?", ["websocket_connect", "ws_connect", "connect", "open_ws"], "TestClient."),
    ("Rad etish testi?", ["pytest.raises(WebSocketDisconnect)", "assert False", "try/pass", "status==403"], "Kutish."),
    ("Kod qayerda?", ["xato.value.code", "ws.code", "r.status", "e.status_code"], "Disconnect."),
    ("Xabar yuborish?", ["ws.send_text", "ws.post", "ws.write", "ws.put"], "Matn."),
    ("Abadiy kutish xavfi?", ["receive_* da xabar kelmasa", "send_* da", "with da", "Yo'q"], "Ehtiyot."),
]
