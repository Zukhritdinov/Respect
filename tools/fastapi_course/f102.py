"""102-mavzu: Swagger UI'ni sozlash (FastAPI hujjati: Configure Swagger UI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Configure Swagger UI), Swagger UI sozlamalari hujjati.
Sahifaga qanday sozlama yozilgani tekshiriladi; brauzerdagi ko'rinish Swagger UI hujjatiga asoslangan.
"""

STYLE = 2

TOPIC = {
    "id": 102,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Swagger UI'ni sozlash",
    "emoji": "🎛️",
    "description": "swagger_ui_parameters: bo'limlarni yig'iq ochish, tokenni eslab qolish, qidiruv; standart qiymatlar va OAuth2 formasini oldindan to'ldirish.",
}

LESSONS = [
    {
        "id": "102.1",
        "title": "swagger_ui_parameters",
        "body": [
            ("p", "Swagger UI'ning o'nlab sozlamasi bor. FastAPI ularni `swagger_ui_parameters` lug'ati orqali sahifaga JSON qilib yozadi. O'zingiz bergan qiymat standartining ustidan yoziladi. Sahifaga nima tushganini o'qib ko'ramiz:"),
            ("code", {
                "code": '''import json
import re

from fastapi import FastAPI
from fastapi.openapi.docs import swagger_ui_default_parameters
from fastapi.testclient import TestClient


def sahifadagi(app: FastAPI) -> dict:
    html = TestClient(app).get("/docs").text
    juftlar = re.findall(r'^"(\\w+)": (.+),$', html, flags=re.M)
    return {k: json.loads(v) for k, v in juftlar}


print("standart:", swagger_ui_default_parameters)

app = FastAPI(swagger_ui_parameters={
    "docExpansion": "none",
    "persistAuthorization": True,
    "filter": True,
    "displayRequestDuration": True,
    "deepLinking": False,
    "syntaxHighlight": {"theme": "obsidian"},
})
bor = sahifadagi(app)
print("o'zgargan:", {k: v for k, v in bor.items() if swagger_ui_default_parameters.get(k) != v})''',
                "out": '''standart: {'dom_id': '#swagger-ui', 'layout': 'BaseLayout', 'deepLinking': True, 'showExtensions': True, 'showCommonExtensions': True}
o'zgargan: {'deepLinking': False, 'docExpansion': 'none', 'persistAuthorization': True, 'filter': True, 'displayRequestDuration': True, 'syntaxHighlight': {'theme': 'obsidian'}}''',
                "lines": [(15, "FastAPI'ning o'z standartlari."),
                          (18, "`docExpansion: none` — barcha bo'limlar yig'iq; ko'p endpoint'li API'da qulay."),
                          (19, "`persistAuthorization` — sahifani yangilasangiz ham token saqlanadi. Sinashda eng foydalisi."),
                          (22, "Standart qiymatni almashtirish: `deepLinking` `True` edi."),
                          (26, "Qiymatlar JSON'ga o'giriladi: Python `True` → `true`.")],
            }),
            ("table", [
                ["Sozlama", "Vazifasi"],
                ["`docExpansion`: `\"none\"`, `\"list\"`, `\"full\"`", "Bo'limlar yig'iq / ro'yxat / hammasi ochiq"],
                ["`persistAuthorization`", "Tokenni sahifa yangilanganda saqlash"],
                ["`filter`", "Teg bo'yicha qidiruv maydoni"],
                ["`displayRequestDuration`", "So'rov qancha vaqt olganini ko'rsatish"],
                ["`tryItOutEnabled`", "\"Try it out\" darhol yoqilgan"],
                ["`defaultModelsExpandDepth`: `-1`", "Pastdagi modellar bo'limini yashirish"],
                ["`syntaxHighlight`: `False` yoki `{\"theme\": ...}`", "Rang berish (o'chirilsa, katta javoblar tezroq)"],
            ]),
            ("warn", "`persistAuthorization` tokenni brauzer xotirasida (localStorage) saqlaydi. Umumiy kompyuterda va ishlab chiqarish hujjatida yoqmang."),
            ("h3", "OAuth2 formasi va JavaScript sozlamalari"),
            ("p", "Authorize oynasidagi `client_id` va scope'larni oldindan to'ldirish uchun alohida parametr bor — `swagger_ui_init_oauth`. Ba'zi Swagger sozlamalari esa JavaScript **funksiyasi** (masalan, `requestInterceptor`) — ularni Python lug'ati orqali berib bo'lmaydi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI(swagger_ui_init_oauth={"clientId": "respect-docs", "scopes": "kitob:oqish", "usePkceWithAuthorizationCodeGrant": True})
html = TestClient(app).get("/docs").text
print([q.strip() for q in html.splitlines() if "initOAuth" in q])

app2 = FastAPI(swagger_ui_parameters={"requestInterceptor": lambda sorov: sorov})
html = TestClient(app2).get("/docs").text
print([q for q in html.splitlines() if "requestInterceptor" in q])''',
                "out": '''['ui.initOAuth({"clientId": "respect-docs", "scopes": "kitob:oqish", "usePkceWithAuthorizationCodeGrant": true})']
['"requestInterceptor": {},']''',
                "lines": [(4, "Sahifaga `ui.initOAuth(...)` chaqiruvi sifatida yoziladi. Bu yerga **client_secret yozmang** — sahifa kodida hamma ko'radi."),
                          (10, "Xato chiqmadi, lekin funksiya o'rniga **bo'sh `{}`** yozildi — sozlama jimgina yo'qoldi. Bunday sozlama uchun sahifani 101-mavzudagidek o'zingiz yasab, JavaScript'ni qo'lda yozasiz.")],
            }),
            ("summary", [
                "`FastAPI(swagger_ui_parameters={...})` — standartlar ustidan yoziladi.",
                "Foydalilari: `docExpansion`, `persistAuthorization`, `filter`, `displayRequestDuration`.",
                "`swagger_ui_init_oauth` — Authorize formasini to'ldirish (sirsiz!).",
                "JavaScript funksiyalari uchun sahifani o'zingiz yasang (101).",
                "Keyingi mavzu: bazani testlash.",
            ]),
        ],
        "exercises": [
            ("Swagger UI sozlamalari beriladigan `FastAPI(...)` parametri?", ["swagger_ui_parameters"]),
            ("Tokenni sahifa yangilanganda saqlaydigan sozlama?", ["persistAuthorization"]),
        ],
        "quiz": [
            ("O'zingiz bergan sozlama?", ["Standart ustidan yoziladi", "E'tiborsiz", "Xato", "Faqat ReDoc"], "Birlashadi."),
            ("Barcha bo'limlar yig'iq?", ["docExpansion: none", "filter: true", "deepLinking", "theme"], "Yig'iq."),
            ("JavaScript funksiyasini lug'atda berish?", ["Jimgina {} bo'lib qoladi", "Ishlaydi", "Matn bo'ladi", "Ilova ishga tushmaydi"], "Funksiya JSON emas."),
            ("`swagger_ui_init_oauth` ga client_secret?", ["Yozilmaydi — hamma ko'radi", "Majburiy", "Shifrlanadi", "Xavfsiz"], "Sahifa kodi."),
            ("`persistAuthorization` xavfi?", ["Token brauzerda saqlanadi", "Sekin", "Yo'q", "CORS"], "localStorage."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihangiz hujjatini sozlang: yig'iq bo'limlar, qidiruv, so'rov vaqti; `persistAuthorization` faqat `MUHIT=dev` da.",
    "2) `defaultModelsExpandDepth` qiymatlarini (-1, 0, 1) sinab, farqini yozing.",
]

EXTRA = [
    ("Sozlamalar?", ["swagger_ui_parameters", "docs_config", "ui_settings", "swagger={}"], "Lug'at."),
    ("Qidiruv?", ["filter", "search", "find", "query"], "Teg bo'yicha."),
    ("Token saqlash?", ["persistAuthorization", "saveToken", "remember", "keepAuth"], "localStorage."),
    ("Formani to'ldirish?", ["swagger_ui_init_oauth", "oauth_form", "login", "auth"], "clientId."),
    ("JS funksiya kerak bo'lsa?", ["Sahifani o'zingiz yasash", "lambda", "Matn", "Mumkin emas"], "101."),
]
