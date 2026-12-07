"""101-mavzu: Hujjat sahifasi fayllari (FastAPI hujjati: Custom Docs UI Static Assets (Self-Hosting)).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Custom Docs UI Static Assets). Barcha misollar TestClient bilan;
tashqi CDN'dan fayl yuklab olinmaydi (misolda o'rinbosar fayllar).
"""

STYLE = 2

TOPIC = {
    "id": 101,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Hujjat sahifasini internetsiz ishlatish",
    "emoji": "📚",
    "description": "/docs fayllarini qayerdan yuklaydi, boshqa CDN yoki o'z static papkangizdan berish, OAuth2 qaytish sahifasi va hamma narsa mahalliy ekanini testda tekshirish.",
}

LESSONS = [
    {
        "id": "101.1",
        "title": "Swagger UI va ReDoc fayllarini o'zingiz berish",
        "body": [
            ("life", "Kitobni har safar boshqa shahar kutubxonasidan olib kelish (CDN) o'rniga, nusxasini o'z javoningizga qo'yish: yo'l yopilsa ham o'qiysiz."),
            ("p", "`/docs` sahifasi — kichik HTML, asosiy kod (JavaScript, CSS) esa **CDN**dan — chet serverdan yuklanadi. Internet yo'q, yopiq tarmoq yoki CDN bloklangan bo'lsa, sahifa oq bo'lib qoladi. Sahifa qayerga murojaat qilishini ko'ramiz:"),
            ("code", {
                "code": '''import re

from fastapi import FastAPI
from fastapi.testclient import TestClient


def tashqi_manzillar(html: str) -> list[str]:
    return sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"', html)))


mijoz = TestClient(FastAPI())
for sahifa in ["/docs", "/redoc"]:
    print(sahifa)
    for m in tashqi_manzillar(mijoz.get(sahifa).text):
        print("   ", m)''',
                "out": '''/docs
    https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js
    https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css
    https://fastapi.tiangolo.com/img/favicon.png
/redoc
    https://cdn.jsdelivr.net/npm/redoc@2/bundles/redoc.standalone.js
    https://fastapi.tiangolo.com/img/favicon.png
    https://fonts.googleapis.com/css?family=Montserrat:300,400,700|Roboto:300,400,700''',
                "lines": [(8, "Sahifadagi barcha tashqi `src` va `href` manzillari."),
                          (14, "Swagger UI va ReDoc kodi, belgi (favicon) va shrift — hammasi tashqaridan.")],
            }),
            ("h3", "O'z papkamizdan berish"),
            ("p", "Uch fayl kerak: `swagger-ui-bundle.js`, `swagger-ui.css` va `redoc.standalone.js`. Ularni yuqoridagi manzillardan **bir marta** yuklab, `static/` papkasiga qo'yasiz (versiyani ham yozib qo'ying). Keyin tayyor sahifalarni o'chirib, o'zimiznikini yozamiz:"),
            ("code", {
                "files": {"static/swagger-ui-bundle.js": "/* bu yerda haqiqiy fayl bo'ladi */\n", "static/swagger-ui.css": "/* css */\n",
                          "static/redoc.standalone.js": "/* redoc */\n", "static/belgi.svg": "<svg xmlns=\"http://www.w3.org/2000/svg\"/>\n"},
                "code": '''import re

from fastapi import FastAPI
from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html, get_swagger_ui_oauth2_redirect_html
from fastapi.staticfiles import StaticFiles
from fastapi.testclient import TestClient

app = FastAPI(title="Respect School API", docs_url=None, redoc_url=None)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/docs", include_in_schema=False)
def swagger():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} — hujjat",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css",
        swagger_favicon_url="/static/belgi.svg",
    )


@app.get(app.swagger_ui_oauth2_redirect_url, include_in_schema=False)
def swagger_qaytish():
    return get_swagger_ui_oauth2_redirect_html()


@app.get("/redoc", include_in_schema=False)
def redoc():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} — ReDoc",
        redoc_js_url="/static/redoc.standalone.js",
        redoc_favicon_url="/static/belgi.svg",
        with_google_fonts=False,
    )


@app.get("/kurslar")
def kurslar():
    return []


mijoz = TestClient(app)
for sahifa in ["/docs", "/redoc"]:
    html = mijoz.get(sahifa).text
    fayllar = re.findall(r'(?:src|href)="([^"]+)"', html)
    print(sahifa, "tashqi:", [f for f in fayllar if f.startswith("http")], "| mahalliy:", {f: mijoz.get(f).status_code for f in fayllar})
print("sxemada:", list(mijoz.get("/openapi.json").json()["paths"]), "| qaytish sahifasi:", mijoz.get("/docs/oauth2-redirect").status_code)''',
                "out": '''/docs tashqi: [] | mahalliy: {'/static/swagger-ui.css': 200, '/static/belgi.svg': 200, '/static/swagger-ui-bundle.js': 200}
/redoc tashqi: [] | mahalliy: {'/static/belgi.svg': 200, '/static/redoc.standalone.js': 200}
sxemada: ['/kurslar'] | qaytish sahifasi: 200''',
                "lines": [(8, "Tayyor sahifalar o'chiriladi — aks holda bir xil manzilda ikki sahifa to'qnashadi. `openapi_url` esa qoladi: sxema kerak."),
                          (17, "OAuth2 provayderi (masalan Google) orqali kirishda Swagger shu sahifaga qaytadi. Uni unutsangiz, Authorize oynasi ishlamay qoladi."),
                          (36, "ReDoc standart holatda Google shriftlarini ham yuklaydi — o'chiramiz."),
                          (50, "Tekshiruv: tashqi manzil qolmadi va barcha mahalliy fayllar 200. Buni testga aylantiring.")],
            }),
            ("p", "CDN'ni boshqasiga almashtirish kerak bo'lsa, xuddi shu funksiyalarga boshqa manzil beriladi, masalan `swagger_js_url=\"https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js\"`."),
            ("warn", "`title` HTML'ga **ekranlanmasdan** qo'yiladi. Unga foydalanuvchi kiritgan matnni bermang — XSS (57.1)."),
            ("tip", "CDN'dagi `@5` — \"5-versiyaning eng yangisi\": fayl vaqt o'tishi bilan o'zgaradi. O'zingizda saqlangan nusxa esa siz yangilamaguningizcha o'zgarmaydi."),
            ("summary", [
                "Standart `/docs` va `/redoc` kodni CDN'dan yuklaydi.",
                "`docs_url=None, redoc_url=None` + `get_swagger_ui_html` / `get_redoc_html` + `StaticFiles`.",
                "OAuth2 qaytish sahifasini ham qo'shing; ReDoc'da `with_google_fonts=False`.",
                "Tashqi manzil qolmaganini testda tekshiring.",
                "Keyingi mavzu: Swagger UI ko'rinishini sozlash.",
            ]),
        ],
        "exercises": [
            ("Swagger UI sahifasini yasaydigan funksiya?", ["get_swagger_ui_html"]),
            ("ReDoc'ning Google shriftlarini o'chiradigan parametr? (`...=False`)", ["with_google_fonts", "with_google_fonts=False"]),
        ],
        "quiz": [
            ("Standart /docs kodi qayerdan?", ["CDN'dan", "FastAPI ichidan", "Bazadan", "Brauzer keshidan"], "Tashqi server."),
            ("Nega `docs_url=None`?", ["Tayyor sahifa bilan to'qnashmaslik", "Xavfsizlik", "Tezlik", "Majburiy emas"], "O'zimizniki."),
            ("OAuth2 qaytish sahifasi unutilsa?", ["Provayder orqali Authorize ishlamaydi", "Hammasi ishlaydi", "404 /docs", "Sxema yo'qoladi"], "redirect."),
            ("Yopiq tarmoqda hujjat?", ["O'z static papkangizdan", "Ishlamaydi", "VPN majburiy", "ReDoc faqat"], "Self-hosting."),
            ("`title` ga foydalanuvchi matni?", ["Berilmaydi — XSS", "Xavfsiz", "Avtomatik ekranlanadi", "Majburiy"], "Ekranlanmaydi."),
        ],
    },
]

HOMEWORK = [
    "1) Haqiqiy fayllarni `static/` ga yuklab, internetni o'chirib `/docs` ni oching.",
    "2) 98-mavzudagi parol himoyasini shu sahifalarga ham qo'shing.",
]

EXTRA = [
    ("Swagger fayllari?", ["bundle.js va .css", "Faqat .html", "Faqat .css", "Python"], "Ikki fayl."),
    ("Sahifa funksiyalari moduli?", ["fastapi.openapi.docs", "fastapi.docs", "fastapi.ui", "starlette.docs"], "Import."),
    ("Static papka?", ["StaticFiles + mount", "FileResponse har biriga", "Jinja2", "Middleware"], "49-mavzu."),
    ("Google shriftlari?", ["with_google_fonts=False", "fonts=None", "no_fonts", "Mumkin emas"], "ReDoc."),
    ("CDN kamchiligi?", ["Internet/ruxsat kerak, fayl o'zgarishi mumkin", "Sekin har doim", "Pullik", "Yo'q"], "Bog'liqlik."),
]
