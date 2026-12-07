"""90-mavzu: HTTPS (FastAPI hujjati: About HTTPS).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — About HTTPS), Python ssl moduli hujjati.
Kod misollari ishga tushiriladi; Caddy/Nginx sozlamalari namuna, bu yerda sinalmagan.
"""

STYLE = 2

TOPIC = {
    "id": 90,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "HTTPS",
    "emoji": "🔐",
    "description": "HTTPS nimani himoya qiladi, sertifikat va Let's Encrypt, SNI, TLS proksi (Caddy, Nginx, Traefik), so'rovning to'liq yo'li, sertifikat muddati va ko'p uchraydigan xato.",
}

LESSONS = [
    {
        "id": "90.1",
        "title": "Sertifikat, SNI va TLS proksi",
        "body": [
            ("life", "HTTP — ochiq otkritka: yo'lda har kim o'qiydi. HTTPS — muhrlangan konvert va ustida pasport: ichini hech kim ko'rmaydi, pasport esa konvert aynan o'sha saytdan ekanini tasdiqlaydi."),
            ("p", "HTTPS ikki narsani beradi: **shifrlash** (yo'lda o'qib bo'lmaydi) va **haqiqiylik** (siz chindan `respect.uz` bilan gaplashyapsiz). Tushunchalar:"),
            ("list", [
                "**Sertifikat** — domen egasini tasdiqlovchi hujjat. Uni o'zingiz emas, ishonchli markaz beradi; muddati bor. **Let's Encrypt** — bepul va avtomatik (muddati qisqa, taxminan 3 oy).",
                "**TLS qo'l siqish** — HTTP boshlanishidan **oldin** shifrlash kelishiladi. Standart port — 443.",
                "**SNI** — mijoz qo'l siqishda domen nomini aytadi. Shuning uchun bitta IP'da bir nechta sayt, har biri o'z sertifikati bilan turishi mumkin.",
                "**TLS proksi** (TLS Termination Proxy) — shifrni ochadigan dastur: Caddy, Traefik, Nginx, HAProxy. Ilova (Uvicorn) u bilan oddiy HTTP'da gaplashadi (69-mavzu).",
            ]),
            ("h3", "So'rovning to'liq yo'li"),
            ("steps", [
                "Brauzer DNS'dan `respect.uz` ning IP manzilini oladi.",
                "443-portga ulanadi va TLS qo'l siqishda \"menga `respect.uz` kerak\" deydi (SNI).",
                "Proksi shu domen sertifikatini ko'rsatadi, brauzer tekshiradi: ishonchli markaz berganmi, muddati o'tmaganmi, domen mosmi.",
                "Brauzer shifrlangan so'rov yuboradi; proksi ochib, oddiy HTTP bilan `127.0.0.1:8000` dagi Uvicorn'ga uzatadi (`X-Forwarded-*` qo'shib).",
                "Javob teskari yo'l bilan: Uvicorn → proksi (shifrlaydi) → brauzer.",
            ]),
            ("p", "Mijoz tomonidagi tekshiruv qat'iy ekanini Python'ning standart sozlamalaridan ko'rish mumkin. Ikkinchi misol — eng ko'p uchraydigan xato: HTTP server portiga `https://` bilan murojaat:"),
            ("code", {
                "code": '''import ssl
import threading
import time

import httpx
import uvicorn
from fastapi import FastAPI

sozlama = ssl.create_default_context()
print("sertifikat majburiy:", sozlama.verify_mode == ssl.CERT_REQUIRED, "| domen tekshiriladi:", sozlama.check_hostname)
print("eng past versiya:", sozlama.minimum_version.name)

app = FastAPI()
server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=0, log_level="critical"))
oqim = threading.Thread(target=server.run)
oqim.start()
while not server.started:
    time.sleep(0.01)
port = server.servers[0].sockets[0].getsockname()[1]

for sxema in ["http", "https"]:
    try:
        print(sxema, "->", httpx.get(f"{sxema}://127.0.0.1:{port}/docs", trust_env=False).status_code)
    except httpx.ConnectError as e:
        print(sxema, "->", "ConnectError", "SSL" in str(e))

server.should_exit = True
oqim.join()''',
                "out": '''sertifikat majburiy: True | domen tekshiriladi: True
eng past versiya: TLSv1_2
http -> 200
https -> ConnectError True''',
                "lines": [(9, "Standart mijoz sozlamasi: sertifikatsiz yoki domeni mos kelmagan serverga ulanmaydi. Bu tekshiruvni `verify=False` bilan o'chirish — HTTPS'ning yarmini yo'q qilish."),
                          (21, "Uvicorn bu yerda TLS'siz ishlaydi: `http` — 200, `https` — SSL xatosi (server shifrlash tilini tushunmaydi). Brauzerda bu `ERR_SSL_PROTOCOL_ERROR` ko'rinishida chiqadi.")],
            }),
            ("h3", "Amalda: Caddy"),
            ("p", "Eng oson yo'l — **Caddy**: sertifikatni o'zi oladi va o'zi yangilaydi. To'liq sozlama (`Caddyfile`) uch qator:"),
            ("shell", """respect.uz {
    reverse_proxy 127.0.0.1:8000
}"""),
            ("tip", "Bu sozlama namuna — kurs tayyorlashda haqiqiy domen bilan sinalmagan. Ishlashi uchun domen DNS'da serveringiz IP'siga qaratilgan, 80 va 443-portlar ochiq bo'lishi kerak."),
            ("p", "Sertifikat muddati tugasa, sayt hamma uchun ochilmay qoladi. Shuning uchun yangilash avtomatik bo'lishi va muddat **kuzatilishi** kerak:"),
            ("code", {
                "code": '''import ssl
from datetime import datetime, timezone


def qolgan_kunlar(not_after: str, hozir: datetime) -> int:
    tugash = datetime.fromtimestamp(ssl.cert_time_to_seconds(not_after), timezone.utc)
    return (tugash - hozir).days


hozir = datetime(2026, 11, 25, tzinfo=timezone.utc)
for domen, muddat in [("respect.uz", "Feb 20 12:00:00 2027 GMT"), ("api.respect.uz", "Dec  1 12:00:00 2026 GMT"), ("eski.respect.uz", "Nov 20 12:00:00 2026 GMT")]:
    kun = qolgan_kunlar(muddat, hozir)
    print(domen, kun, "OK" if kun > 14 else "YANGILANG" if kun >= 0 else "TUGAGAN")''',
                "out": '''respect.uz 87 OK
api.respect.uz 6 YANGILANG
eski.respect.uz -5 TUGAGAN''',
                "lines": [(6, "`cert_time_to_seconds` — sertifikatdagi `notAfter` matnini vaqtga aylantiradi. Haqiqiy sertifikatda bu qiymat ulanishning `getpeercert()` metodidan olinadi."),
                          (13, "14 kundan kam qolsa — ogohlantirish: avtomatik yangilash ishlamayotgan bo'lishi mumkin.")],
            }),
            ("warn", "Proksi HTTPS'ni ochgani uchun ilova so'rovni `http` deb ko'radi: `--forwarded-allow-ips` ni sozlang (69.1), cookie'larga `secure=True` qo'ying (59). Uvicorn'ni esa tashqariga ochmang — `127.0.0.1` da qolsin, aks holda HTTPS'ni chetlab o'tish mumkin."),
            ("summary", [
                "HTTPS = shifrlash + haqiqiylik; sertifikatni ishonchli markaz beradi (Let's Encrypt — bepul).",
                "TLS proksi shifrni ochadi, ilova oddiy HTTP'da qoladi.",
                "SNI — bitta IP'da bir nechta domen.",
                "Yangilash avtomatik (Caddy, Traefik), muddat kuzatiladi.",
                "Keyingi mavzu: joylashtirish tushunchalari.",
            ]),
        ],
        "exercises": [
            ("HTTPS'ning standart porti?", ["443"]),
            ("Mijoz TLS qo'l siqishda domen nomini aytadigan kengaytma?", ["SNI", "sni"]),
            ("Bepul va avtomatik sertifikat beradigan markaz?", ["Let's Encrypt", "Lets Encrypt", "let's encrypt"]),
        ],
        "quiz": [
            ("HTTPS nima beradi?", ["Shifrlash va haqiqiylik", "Faqat tezlik", "Autentifikatsiya (login)", "Keshlash"], "Ikki narsa."),
            ("Shifrni odatda kim ochadi?", ["TLS proksi", "FastAPI", "Baza", "Pydantic"], "Ilovadan oldin."),
            ("HTTP server portiga `https://` bilan kirilsa?", ["SSL xatosi", "200", "404", "Avtomatik HTTP'ga o'tadi"], "Til mos emas."),
            ("Sertifikat muddati tugasa?", ["Brauzer saytni ochmaydi", "Hech narsa", "Sekinlashadi", "Avtomatik HTTP"], "Yangilash shart."),
            ("SNI nima uchun?", ["Bitta IP'da bir nechta domen sertifikati", "Tezlik", "Parol", "DNS o'rniga"], "Server Name Indication."),
            ("Proksi ortida Uvicorn qaysi manzilda tursin?", ["127.0.0.1 (yoki ichki tarmoq)", "0.0.0.0 doim", "Ommaviy IP", "443-port"], "Chetlab o'tilmasin."),
        ],
    },
]

HOMEWORK = [
    "1) Istalgan saytning sertifikatini brauzerda oching (qulf belgisi): kim bergan, qachon tugaydi, qaysi domenlar uchun?",
    "2) Python'da `ssl` va `socket` bilan biror saytga ulanib, `getpeercert()[\"notAfter\"]` ni oling va qolgan kunlarni hisoblang.",
]

EXTRA = [
    ("HTTPS porti?", ["443", "80", "8000", "22"], "Standart."),
    ("Bepul sertifikat?", ["Let's Encrypt", "Docker Hub", "PyPI", "GitHub"], "Avtomatik."),
    ("Sertifikatni o'zi yangilaydigan proksi?", ["Caddy", "Uvicorn", "Alembic", "Redis"], "Traefik ham."),
    ("Bitta IP, ko'p domen?", ["SNI", "DNS", "CORS", "SSH"], "TLS kengaytmasi."),
    ("Ilova proksidan qanday so'rov oladi?", ["Oddiy HTTP", "HTTPS", "FTP", "WebSocket har doim"], "Shifri ochilgan."),
]
