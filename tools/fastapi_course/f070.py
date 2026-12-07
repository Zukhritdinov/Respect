"""70-mavzu: Jinja2 shablonlari (FastAPI hujjati: Templates).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Templates), Jinja2 hujjati. Shablon fayllari misolda yaratilib, TestClient bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 70,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "Jinja2 shablonlari",
    "emoji": "🖼️",
    "description": "Server tomonida HTML sahifalar: Jinja2Templates, TemplateResponse, kontekst, {{ }} va {% %}, sikl va shartlar, avtomatik ekranlash (XSS himoyasi), url_for bilan havolalar va shablon merosi.",
}

_ASOS = """<!doctype html>
<html><head><title>{% block sarlavha %}Respect School{% endblock %}</title>
<link rel="stylesheet" href="{{ url_for('static', path='asosiy.css') }}"></head>
<body>{% block mazmun %}{% endblock %}</body></html>
"""

_KURSLAR = """{% extends "asos.html" %}
{% block sarlavha %}Kurslar — {{ super() }}{% endblock %}
{% block mazmun %}
<h1>Salom, {{ ism }}!</h1>
<ul>
{% for k in kurslar %}  <li><a href="{{ url_for('kurs', kid=k.id) }}">{{ k.nom }}</a>{% if k.yangi %} (yangi){% endif %}</li>
{% endfor %}</ul>
{% endblock %}
"""

LESSONS = [
    # ------------------------------------------------------------------ 70.1
    {
        "id": "70.1",
        "title": "Jinja2Templates: server tomonida HTML",
        "body": [
            ("p", "48-mavzuda HTML'ni React kabi frontend chizdi. Kichik saytlar, admin panel yoki xat shablonlari uchun esa HTML'ni **server**ning o'zida yasash oddiyroq. "
                  "57-mavzuda HTML'ni f-string bilan yasash xavfli ekanini aytdik (XSS). To'g'ri vosita — **shablon dvigateli** Jinja2 (`pip install jinja2`):"),
            ("code", {
                "files": {"templates/asos.html": _ASOS, "templates/kurslar.html": _KURSLAR, "static/asosiy.css": "body { font-family: sans-serif; }\n"},
                "code": '''from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
shablonlar = Jinja2Templates(directory="templates")

KURSLAR = [{"id": 1, "nom": "Python", "yangi": False}, {"id": 2, "nom": "FastAPI", "yangi": True}]


@app.get("/", response_class=HTMLResponse)
def bosh(request: Request, ism: str = "mehmon"):
    return shablonlar.TemplateResponse(request, "kurslar.html", {"ism": ism, "kurslar": KURSLAR})


@app.get("/kurs/{kid}")
def kurs(kid: int):
    return {"kid": kid}''',
                "http": [("GET", "/?ism=Aziz", {"show_headers": ["content-type"]}),
                         ("GET", "/?ism=<script>alert(1)</script>")],
                "out": '''→ GET /?ism=Aziz
← 200
  content-type: text/html; charset=utf-8
<!doctype html>
<html><head><title>Kurslar — Respect School</title>
<link rel="stylesheet" href="http://testserver/static/asosiy.css"></head>
<body>
<h1>Salom, Aziz!</h1>
<ul>
  <li><a href="http://testserver/kurs/1">Python</a></li>
  <li><a href="http://testserver/kurs/2">FastAPI</a> (yangi)</li>
</ul>
</body></html>

→ GET /?ism=<script>alert(1)</script>
← 200
<!doctype html>
<html><head><title>Kurslar — Respect School</title>
<link rel="stylesheet" href="http://testserver/static/asosiy.css"></head>
<body>
<h1>Salom, &lt;script&gt;alert(1)&lt;/script&gt;!</h1>
<ul>
  <li><a href="http://testserver/kurs/1">Python</a></li>
  <li><a href="http://testserver/kurs/2">FastAPI</a> (yangi)</li>
</ul>
</body></html>''',
                "lines": [(8, "`Jinja2Templates(directory=...)` — shablon fayllari papkasi."),
                          (13, "`response_class=HTMLResponse` — hujjatda javob turi to'g'ri ko'rinsin (57-mavzu)."),
                          (15, "`TemplateResponse(request, shablon_nomi, kontekst)` — shablonni kontekst lug'ati bilan to'ldirib HTML qaytaradi. `request` birinchi argument: shablondagi `url_for` unga tayanadi.")],
            }),
            ("p", "Shablon fayllaridagi asosiy sintaksis:"),
            ("table", [
                ["Yozuv", "Ma'nosi", "Misoldagi joy"],
                ["`{{ ifoda }}`", "Qiymatni chiqarish (avtomatik ekranlanadi)", "`{{ ism }}`, `{{ k.nom }}`"],
                ["`{% for ... %}...{% endfor %}`", "Sikl", "kurslar ro'yxati"],
                ["`{% if ... %}...{% endif %}`", "Shart", "`(yangi)` belgisi"],
                ["`{% extends \"asos.html\" %}` + `{% block %}`", "Shablon merosi: umumiy qolipdan bloklarni almashtirish", "`kurslar.html` → `asos.html`"],
                ["`{{ url_for('nom', ...) }}`", "Endpoint yoki statik fayl manzili", "CSS va kurs havolalari"],
            ]),
            ("p", "Ikkinchi so'rovga qarang: `ism` ga `<script>` yuborildi, lekin HTML'da u `&lt;script&gt;` bo'lib chiqdi — brauzer uni oddiy matn sifatida ko'rsatadi, bajarmaydi. "
                  "FastAPI'ning `Jinja2Templates` i `.html` fayllarda **avtomatik ekranlash**ni yoqadi. Ekranlashni `|safe` filtri bilan o'chirish mumkin — faqat o'zingiz yaratgan, ishonchli HTML uchun."),
            ("summary", [
                "`Jinja2Templates(directory=\"templates\")` + `TemplateResponse(request, \"fayl.html\", {...})`.",
                "`{{ }}` — chiqarish, `{% %}` — sikl, shart, meros.",
                "`.html` shablonlarda avtomatik ekranlash — XSS himoyasi; `|safe` faqat ishonchli HTML uchun.",
                "`url_for` — endpoint va statik fayllar manzili (`root_path` ni ham hisobga oladi).",
                "Keyingi mavzu: WebSocket — ikki tomonlama jonli aloqa.",
            ]),
        ],
        "exercises": [
            ("Shablonni to'ldirib HTML javob qaytaradigan metod? (`shablonlar....(request, ...)`)", ["TemplateResponse"]),
            ("Jinja2'da qiymatni chiqarish sintaksisi? (ikki belgi bilan ochiladi)", ["{{ }}", "{{"]),
            ("`<` belgisi ekranlangandan keyin qanday ko'rinadi?", ["&lt;"]),
        ],
        "quiz": [
            ("`{% for %}` nima?", ["Sikl", "Chiqarish", "Izoh", "Import"], "Teg."),
            ("Foydalanuvchi `<script>` yuborsa (Jinja2Templates, .html)?", ["Ekranlanadi, bajarilmaydi", "Bajariladi", "500", "O'chiriladi"], "Avtomatik ekranlash."),
            ("`|safe` qachon?", ["Faqat ishonchli HTML uchun", "Har doim", "Foydalanuvchi matni uchun", "Hech qachon"], "Ekranlashni o'chiradi."),
            ("`TemplateResponse` ning birinchi argumenti?", ["request", "shablon nomi", "kontekst", "status"], "url_for uchun."),
            ("Shablon merosi?", ["{% extends %} va {% block %}", "{% include %} faqat", "import", "Mumkin emas"], "Umumiy qolip."),
        ],
    },
]

HOMEWORK = [
    "1) `templates/kurs.html` yozing: `/kurs/{kid}` HTML sahifa qaytarsin, kurs topilmasa 404 sahifasi (`TemplateResponse(..., status_code=404)`).",
    "2) Izoh qoldirish formasi: `POST /izoh` (Form) saqlab, 303 bilan bosh sahifaga qaytarsin (57-mavzu); izohlar ro'yxati shablonda ekranlangan holda chiqsin.",
]

EXTRA = [
    ("Shablon klassi?", ["Jinja2Templates", "Templates", "HTMLTemplate", "Jinja"], "fastapi.templating."),
    ("Chiqarish?", ["{{ x }}", "{% x %}", "<% x %>", "${x}"], "Ifoda."),
    ("Sikl?", ["{% for %}", "{{ for }}", "<for>", "@for"], "Teg."),
    ("XSS himoyasi?", ["Avtomatik ekranlash", "|safe", "Hech narsa", "CORS"], ".html shablonlarda."),
    ("Meros?", ["{% extends %}", "{% import %}", "{{ base }}", "inherit()"], "Bloklar."),
]
