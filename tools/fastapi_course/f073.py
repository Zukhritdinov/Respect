"""73-mavzu: OpenTelemetry — ilovani kuzatish (FastAPI 0.162: FastAPI(telemetry=...)).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI 0.162 manba kodi (fastapi/applications.py — telemetry parametri, fastapi/telemetry/_api.py — TelemetryConfig),
OpenTelemetry Python hujjati (TracerProvider, InMemorySpanExporter). Misollar opentelemetry-sdk bilan haqiqatan ishga tushiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 73,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "OpenTelemetry: ilovani kuzatish",
    "emoji": "🔭",
    "description": "Kuzatuvchanlik: trace, span, metrika va log; FastAPI'ning ichki OpenTelemetry qo'llab-quvvatlashi (telemetry=...), so'rov ichidagi bosqichlar span'lari, o'z span'ingizni qo'shish, sozlamalar va eksport.",
}

LESSONS = [
    # ------------------------------------------------------------------ 73.1
    {
        "id": "73.1",
        "title": "Trace va span: so'rov ichida nima qancha vaqt oldi",
        "body": [
            ("p", "Serverda \"sayt sekin ishlayapti\" degan shikoyat kelganda, sababni topish uchun ilova ichida nima bo'layotganini **ko'rish** kerak: qaysi so'rov, qaysi bosqich, qancha vaqt. "
                  "Buning standart vositasi — **OpenTelemetry** (OTel). Uchta asosiy tushuncha:"),
            ("table", [
                ["Tushuncha", "Ma'nosi", "Misol"],
                ["**Trace**", "Bitta so'rovning to'liq yo'li", "`GET /kitoblar/5` boshidan oxirigacha"],
                ["**Span**", "Trace ichidagi bitta bosqich, boshlanish va tugash vaqti bilan", "bog'liqliklar, endpoint, bazaga so'rov"],
                ["**Metrika**", "Vaqt bo'yicha sonlar", "soniyadagi so'rovlar, javob vaqti"],
            ]),
            ("p", "FastAPI 0.162 da OpenTelemetry **ichiga qurilgan**: `opentelemetry-sdk` sozlangan bo'lsa, har bir so'rov uchun span'lar avtomatik yaratiladi. "
                  "Misolda span'lar tashqi tizimga emas, xotiraga yig'iladi — ularni ko'rish uchun (`pip install opentelemetry-sdk`):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

eksporter = InMemorySpanExporter()
provayder = TracerProvider()
provayder.add_span_processor(SimpleSpanProcessor(eksporter))
tracer = provayder.get_tracer("dokon")

app = FastAPI(telemetry={"tracer_provider": provayder, "metrics": False, "logs": False})


def sessiya():
    return "sessiya"


@app.get("/kitoblar/{kid}")
def kitob(kid: int, s: Annotated[str, Depends(sessiya)]):
    with tracer.start_as_current_span("bazadan_oqish") as span:
        span.set_attribute("kitob.id", kid)
        nom = "Sarob"
    return {"kid": kid, "nom": nom}


TestClient(app).get("/kitoblar/5")
for s in eksporter.get_finished_spans():
    ota = "ildiz" if s.parent is None else "ichki"
    attr = {k: v for k, v in s.attributes.items() if k in ("http.route", "http.response.status_code", "kitob.id")}
    print(f"{s.name:<22} {s.kind.name:<8} {ota:<6} {attr}")''',
                "out": '''fastapi.dependencies   INTERNAL ichki  {}
bazadan_oqish          INTERNAL ichki  {'kitob.id': 5}
fastapi.endpoint       INTERNAL ichki  {}
fastapi.serialization  INTERNAL ichki  {}
GET /kitoblar/{kid}    SERVER   ildiz  {'http.route': '/kitoblar/{kid}', 'http.response.status_code': 200}''',
                "lines": [(10, "Eksporter — span'lar qayerga ketadi. Bu yerda xotira; serverda — Jaeger, Grafana Tempo kabi tizimga OTLP orqali."),
                          (13, "O'z span'larimiz uchun tracer — kod ichidagi muhim joylarni o'lchash."),
                          (15, "`telemetry={...}` — FastAPI'ning ichki OTel sozlamalari. Provayder berilmasa, global provayder ishlatiladi."),
                          (24, "O'z span'imiz: `with` bloki qancha davom etsa, span shuncha vaqtni o'lchaydi. Atributlar — qidirish uchun teglar."),
                          (31, "So'rovdan keyin yig'ilgan span'lar: tugash tartibida chiqadi — ichkilari oldin, ildiz span oxirida.")],
            }),
            ("p", "Bitta so'rov uchun span'lar daraxti hosil bo'ldi: ildiz — `GET /kitoblar/{kid}` (`SERVER` turi, yo'l andozasi va status bilan), uning ichida FastAPI'ning bosqichlari — "
                  "bog'liqliklarni yechish, endpoint, javobni seriyalash — va endpoint ichida bizning `bazadan_oqish` span'imiz. "
                  "Trace ko'ruvchi tizimda bularning har biri vaqt chizig'ida ko'rinadi va sekin bosqich darhol topiladi."),
            ("summary", [
                "Trace — so'rovning to'liq yo'li, span — undagi bosqich, metrika — vaqt bo'yicha sonlar.",
                "FastAPI 0.162: OpenTelemetry ichiga qurilgan; `FastAPI(telemetry={...})` bilan sozlanadi.",
                "Avtomatik span'lar: so'rov, bog'liqliklar, endpoint, seriyalash.",
                "O'z span'ingiz: `tracer.start_as_current_span(\"nom\")`.",
            ]),
        ],
        "exercises": [
            ("Trace ichidagi bitta o'lchangan bosqich nima deyiladi?", ["span"]),
            ("FastAPI'ning ichki OpenTelemetry sozlamalari beriladigan `FastAPI(...)` parametri?", ["telemetry"]),
            ("O'z span'ingizni ochadigan tracer metodi? (`tracer....(\"nom\")`)", ["start_as_current_span"]),
        ],
        "quiz": [
            ("Trace nima?", ["Bitta so'rovning to'liq yo'li", "Bitta funksiya", "Log fayli", "Metrika"], "Span'lar daraxti."),
            ("Ildiz span turi (HTTP so'rov)?", ["SERVER", "CLIENT", "INTERNAL", "PRODUCER"], "Kiruvchi so'rov."),
            ("`http.route` atributida?", ["Yo'l andozasi (/kitoblar/{kid})", "To'liq URL", "IP", "Status"], "Guruhlash uchun."),
            ("Span'lar serverda qayerga yuboriladi?", ["Jaeger/Tempo kabi tizimga (OTLP)", "Brauzerga", "Bazaga", "Hech qayerga"], "Eksporter."),
            ("`opentelemetry-sdk` sozlanmasa?", ["Span'lar yozilmaydi (NoOp)", "Xato", "Ilova ishlamaydi", "Faylga yoziladi"], "Faqat API bo'lsa — hech narsa."),
        ],
    },
    # ------------------------------------------------------------------ 73.2
    {
        "id": "73.2",
        "title": "Sozlamalar, istisnolar va mavzu xulosasi",
        "body": [
            ("p", "`telemetry` lug'ati orqali nimani kuzatishni tanlash mumkin. Masalan, salomatlik tekshiruvi kabi tez-tez chaqiriladigan yo'llarni chiqarib tashlash va ichki bosqich span'larini o'chirish:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

eksporter = InMemorySpanExporter()
provayder = TracerProvider()
provayder.add_span_processor(SimpleSpanProcessor(eksporter))


def kuzatilmasin(scope) -> bool:
    return scope.get("path") == "/salomatlik"


app = FastAPI(telemetry={
    "tracer_provider": provayder,
    "operation_spans": False,
    "exclude": kuzatilmasin,
    "metrics": False,
    "logs": False,
})


@app.get("/salomatlik")
def salomatlik():
    return {"holat": "ok"}


@app.get("/kurslar")
def kurslar():
    return ["Python"]


mijoz = TestClient(app)
for yol in ["/salomatlik", "/kurslar", "/salomatlik"]:
    mijoz.get(yol)
print([s.name for s in eksporter.get_finished_spans()])''',
                "out": '''['GET /kurslar']''',
                "lines": [(18, "`operation_spans=False` — faqat so'rov span'i; bog'liqliklar, endpoint va seriyalash bosqichlari alohida o'lchanmaydi."),
                          (12, "`exclude` — funksiya: ASGI `scope` ini oladi va `True` qaytarsa, shu so'rov kuzatilmaydi. Monitoring har necha soniyada chaqiradigan endpoint'lar trace tizimini shovqin bilan to'ldirmasin."),
                          (38, "Uchta so'rovdan faqat bittasi (`/kurslar`) kuzatildi.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["`telemetry` kaliti", "Standart", "Vazifasi"],
                ["`tracer_provider`, `meter_provider`, `logger_provider`", "global", "O'z provayderingiz"],
                ["`tracing`", "`True`", "So'rov va WebSocket span'lari"],
                ["`operation_spans`", "`True`", "Bog'liqlik, endpoint, seriyalash, fon vazifasi span'lari"],
                ["`metrics`", "`True`", "HTTP metrikalari"],
                ["`logs`", "`True`", "Tekshiruv xatolari va istisnolarni log'ga yozish"],
                ["`exclude`", "`None`", "`scope` → `True` bo'lsa so'rov kuzatilmaydi"],
                ["`auto_configure`", "`FASTAPI_OTEL_AUTO_CONFIGURE` ga qarab", "Muhit o'zgaruvchilaridan OTLP eksporterlarini qo'shish"],
            ]),
            ("warn", "Bu imkoniyat FastAPI'ning yangi versiyalarida paydo bo'lgan va tez o'zgarishi mumkin (Starlette'dagi `OpenTelemetryMiddleware` ham \"tajribaviy\" deb belgilangan). "
                     "Loyihaga qo'shishdan oldin o'zingizdagi FastAPI versiyasi hujjatini tekshiring. Span atributlariga maxfiy ma'lumot (parol, token) yozmang — trace tizimini ko'p odam ko'radi."),
            ("summary", [
                "`telemetry={...}` — nimani kuzatishni tanlash: `operation_spans`, `exclude` (funksiya), `metrics`, `logs`.",
                "Monitoring yo'llarini `exclude` qiling.",
                "Span atributlarida maxfiy ma'lumot bo'lmasin.",
                "Keyingi mavzu: WebSocket'larni testlash.",
            ]),
        ],
        "exercises": [
            ("So'rovni kuzatuvdan chiqaradigan funksiya beriladigan `telemetry` kaliti?", ["exclude"]),
            ("Ichki bosqich span'larini o'chiradigan kalit?", ["operation_spans"]),
        ],
        "quiz": [
            ("`exclude` funksiyasi `True` qaytarsa?", ["So'rov kuzatilmaydi", "So'rov yopiladi", "404", "Faqat metrika"], "Shovqin kamayadi."),
            ("`operation_spans=False`?", ["Faqat so'rov span'i qoladi", "Hech narsa kuzatilmaydi", "Xato", "Faqat log"], "Bosqichlar yo'q."),
            ("Span atributiga token yozish?", ["Mumkin emas — ko'pchilik ko'radi", "Tavsiya etiladi", "Majburiy", "Farqi yo'q"], "Maxfiylik."),
            ("`auto_configure` nima qiladi?", ["Muhit o'zgaruvchilaridan OTLP eksporterlarini qo'shadi", "Ilovani qayta ishga tushiradi", "Kesh", "CORS"], "Muhit."),
            ("Metrika misoli?", ["Soniyadagi so'rovlar soni", "Bitta so'rov yo'li", "Kod qatori", "Parol"], "Vaqt bo'yicha son."),
        ],
    },
]

HOMEWORK = [
    "1) Docker'da Jaeger'ni ishga tushiring (`jaegertracing/all-in-one`), `opentelemetry-exporter-otlp` o'rnating va ilova span'larini Jaeger'da ko'ring.",
    "2) 42-mavzudagi CRUD'ga bazaga so'rov atrofida o'z span'ingizni qo'shing (`kitob.id` atributi bilan) va sekin so'rovni topishni mashq qiling.",
]

EXTRA = [
    ("So'rovning to'liq yo'li?", ["Trace", "Span", "Log", "Metrika"], "Daraxt."),
    ("Bitta bosqich?", ["Span", "Trace", "Event", "Route"], "Vaqt bilan."),
    ("FastAPI sozlamasi?", ["telemetry={...}", "otel=True", "tracing()", "monitor=..."], "0.162."),
    ("Kuzatmaslik?", ["exclude", "skip", "ignore", "hide"], "scope funksiyasi."),
    ("Eksport protokoli?", ["OTLP", "FTP", "SMTP", "SSH"], "OpenTelemetry."),
]
