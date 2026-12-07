"""69-mavzu: Proksi-server ortida ishlash (FastAPI hujjati: Behind a Proxy).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Behind a Proxy), Uvicorn hujjati (--proxy-headers, --forwarded-allow-ips, --root-path).
Misollar TestClient bilan; Uvicorn'ning ProxyHeadersMiddleware'i ilovaga to'g'ridan-to'g'ri ulanib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 69,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "Proksi-server ortida ishlash",
    "emoji": "🚦",
    "description": "Nginx/Traefik ortida ilova: X-Forwarded-For va X-Forwarded-Proto header'lari, Uvicorn'ning --proxy-headers va --forwarded-allow-ips sozlamalari, soxta header xavfi, yo'l prefiksi va root_path.",
}

LESSONS = [
    # ------------------------------------------------------------------ 69.1
    {
        "id": "69.1",
        "title": "Forwarded header'lar: haqiqiy IP va https",
        "body": [
            ("p", "Ishlab chiqarishda ilova odatda to'g'ridan-to'g'ri internetga chiqmaydi: oldida **proksi-server** (Nginx, Traefik, bulut balanslagichi) turadi. U HTTPS'ni ochadi va so'rovni ilovaga oddiy HTTP bilan uzatadi. "
                  "Natijada ilova uchun har bir so'rov proksidan keladi: `request.client.host` — proksining IP'si, sxema esa `http`. Haqiqiy ma'lumotni proksi header'larda yuboradi:"),
            ("table", [
                ["Header", "Ma'nosi", "Misol"],
                ["`X-Forwarded-For`", "Mijozning haqiqiy IP'si", "`203.0.113.7`"],
                ["`X-Forwarded-Proto`", "Mijoz qaysi protokolda kelgan", "`https`"],
                ["`X-Forwarded-Host`", "Mijoz so'ragan domen", "`api.respect.uz`"],
            ]),
            ("p", "Bu header'larni Uvicorn o'qiydi va `request` ni to'g'rilaydi — lekin faqat **ishonchli** manzildan kelgan so'rovlar uchun. Quyida Uvicorn ichidagi o'sha middleware ilovaga qo'lda ulangan "
                  "(odatda Uvicorn uni o'zi qo'shadi):"),
            ("code", {
                "code": '''from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware


def ilova_yarat():
    app = FastAPI()

    @app.get("/kim")
    def kim(request: Request):
        return {"ip": request.client.host, "sxema": request.url.scheme}

    return app


proksi_sarlavhalari = {"X-Forwarded-For": "203.0.113.7", "X-Forwarded-Proto": "https"}

oddiy = ilova_yarat()
print("middleware'siz:", TestClient(oddiy).get("/kim", headers=proksi_sarlavhalari).json())

ishonchli = ilova_yarat()
ishonchli.add_middleware(ProxyHeadersMiddleware, trusted_hosts=["testclient"])
print("ishonchli proksidan:", TestClient(ishonchli).get("/kim", headers=proksi_sarlavhalari).json())

begona = ilova_yarat()
begona.add_middleware(ProxyHeadersMiddleware, trusted_hosts=["10.0.0.5"])
print("begona manzildan:", TestClient(begona).get("/kim", headers=proksi_sarlavhalari).json())''',
                "out": '''middleware'siz: {'ip': 'testclient', 'sxema': 'http'}
ishonchli proksidan: {'ip': '203.0.113.7', 'sxema': 'https'}
begona manzildan: {'ip': 'testclient', 'sxema': 'http'}''',
                "lines": [(16, "Proksi qo'shadigan header'lar: mijozning haqiqiy IP'si va asl protokoli."),
                          (19, "Header'larni o'qiydigan qatlam yo'q — ilova ularni e'tiborsiz qoldiradi."),
                          (22, "`trusted_hosts` — kimdan kelgan header'larga ishonish. `TestClient` ning \"IP\"si `testclient`, shuning uchun bu yerda u proksi rolini o'ynaydi."),
                          (26, "So'rov ishonchli proksidan emas — header'lar e'tiborsiz qoldiriladi. Aks holda istalgan mijoz o'zini boshqa IP deb ko'rsata olardi.")],
            }),
            ("p", "Serverda bu sozlamalar Uvicorn buyrug'ida beriladi. `--proxy-headers` standart holatda yoqilgan, ishonchli manzillar esa standart holatda faqat `127.0.0.1` (proksi shu kompyuterda bo'lsa):"),
            ("shell", """# proksi boshqa konteynerda/serverda (masalan 10.0.0.5) bo'lsa:
uvicorn app.main:app --host 0.0.0.0 --port 8000 --forwarded-allow-ips="10.0.0.5"

# yoki muhit o'zgaruvchisi orqali:
FORWARDED_ALLOW_IPS="10.0.0.5" uvicorn app.main:app"""),
            ("warn", "`--forwarded-allow-ips=\"*\"` — **hamma**ga ishonish. Ilova faqat proksi orqali ochiq bo'lsa (tashqaridan to'g'ridan-to'g'ri ulanib bo'lmasa) bu normal. Aks holda hujumchi "
                     "`X-Forwarded-For` ni soxtalashtirib, IP bo'yicha cheklovlarni (so'rovlar chegarasi, bloklash) aylanib o'tadi."),
            ("summary", [
                "Proksi ortida `request.client.host` — proksi IP'si; haqiqiysi `X-Forwarded-For` da.",
                "Uvicorn header'larni faqat `--forwarded-allow-ips` dagi manzillardan qabul qiladi.",
                "`\"*\"` faqat ilova tashqaridan to'g'ridan-to'g'ri ochiq bo'lmaganda.",
            ]),
        ],
        "exercises": [
            ("Mijozning haqiqiy IP'sini uzatadigan proksi header'i?", ["X-Forwarded-For", "x-forwarded-for"]),
            ("Uvicorn'da ishonchli proksi manzillarini beradigan parametr?", ["--forwarded-allow-ips", "forwarded-allow-ips", "forwarded_allow_ips"]),
        ],
        "quiz": [
            ("Proksi ortida `request.client.host` (sozlamasiz)?", ["Proksining IP'si", "Mijozning IP'si", "None", "localhost har doim"], "Proksidan keladi."),
            ("Begona manzildan kelgan X-Forwarded-For?", ["E'tiborsiz qoldiriladi", "Qabul qilinadi", "400", "Xato"], "Faqat ishonchli."),
            ("`--forwarded-allow-ips` standart qiymati?", ["127.0.0.1 (va ::1)", "*", "Bo'sh", "0.0.0.0"], "Mahalliy proksi."),
            ("`*` xavfi?", ["Soxta IP bilan cheklovlarni aylanib o'tish", "Sekinlik", "Xavf yo'q", "HTTPS ishlamaydi"], "Spoofing."),
            ("X-Forwarded-Proto nima uchun?", ["Mijoz https'da kelganini bilish", "IP uchun", "Domen uchun", "Port uchun"], "Sxema."),
        ],
    },
    # ------------------------------------------------------------------ 69.2
    {
        "id": "69.2",
        "title": "Yo'l prefiksi va root_path, mavzu xulosasi",
        "body": [
            ("p", "Proksi ko'pincha ilovani yo'l ostida beradi: tashqaridan `https://respect.uz/api/kurslar`, proksi esa `/api` ni olib tashlab, ilovaga `/kurslar` ni uzatadi. Ilova o'zi buni bilmaydi va "
                  "ikki muammo chiqadi: o'zi yasagan havolalar (`url_for`) va `/docs` sahifasi `/api` siz manzilga so'rov yuboradi. Yechim — ilovaga prefiksni aytish: `root_path`:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI(root_path="/api")


@app.get("/kurslar/{kid}")
def kurs(kid: int, request: Request):
    return {
        "ilova_kordi": request.url.path,
        "tashqi_havola": str(request.url_for("kurs", kid=kid)),
    }


mijoz = TestClient(app)
print(mijoz.get("/kurslar/7").json())
print(mijoz.get("/openapi.json").json()["servers"])''',
                "out": '''{'ilova_kordi': '/kurslar/7', 'tashqi_havola': 'http://testserver/api/kurslar/7'}
[{'url': '/api'}]''',
                "lines": [(4, "`root_path=\"/api\"` — \"tashqaridan meni `/api` ostida ko'rishadi\". Serverda buni Uvicorn'ga ham berish mumkin: `--root-path /api`."),
                          (11, "`url_for` havolani prefiks bilan yasaydi — mijoz uni to'g'ridan-to'g'ri ocha oladi."),
                          (17, "Hujjatdagi `servers` — `/docs` sahifasi so'rovlarni `/api/...` ga yuboradi.")],
            }),
            ("p", "Ilova ichida yo'llar o'zgarmaydi (`/kurslar/7`), faqat tashqi ko'rinish prefiks bilan. Nginx'da bunday sozlama taxminan shunday ko'rinadi:"),
            ("shell", """location /api/ {
    proxy_pass http://127.0.0.1:8000/;          # oxiridagi / — /api prefiksini olib tashlaydi
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header Host $host;
}"""),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Muammo", "Yechim"],
                ["Haqiqiy IP va https", "Proksi: `X-Forwarded-*`; Uvicorn: `--forwarded-allow-ips=\"proksi IP\"`"],
                ["Soxta header'lar", "Faqat ishonchli manzillardan qabul qilish"],
                ["Proksi yo'l prefiksini olib tashlaydi", "`FastAPI(root_path=\"/api\")` yoki `--root-path /api`"],
                ["https → http yo'naltirish halqasi", "`HTTPSRedirectMiddleware` ni o'chirish, `X-Forwarded-Proto` ga ishonish (67)"],
            ]),
            ("summary", [
                "Proksi prefiksni olib tashlasa — `root_path`; `url_for` va `/docs` to'g'ri manzil yasaydi.",
                "Ilova ichidagi yo'llar o'zgarmaydi.",
                "Keyingi mavzu: Jinja2 shablonlari bilan HTML sahifalar.",
            ]),
        ],
        "exercises": [
            ("Proksi ostidagi yo'l prefiksini ilovaga aytadigan `FastAPI(...)` parametri?", ["root_path"]),
            ("Endpoint nomi bo'yicha to'liq havola yasaydigan `Request` metodi?", ["url_for"]),
        ],
        "quiz": [
            ("`root_path` ilova ichidagi yo'llarni o'zgartiradimi?", ["Yo'q, faqat tashqi havolalar va hujjat", "Ha", "Faqat GET", "Faqat docs"], "Ichki yo'l o'sha."),
            ("`root_path` bilan openapi `servers`?", ["Prefiks qo'shiladi", "Bo'sh", "O'chadi", "Xato"], "/docs uchun."),
            ("Nginx'dagi `proxy_pass http://...:8000/;` oxiridagi `/`?", ["Prefiksni olib tashlaydi", "Ahamiyatsiz", "Xato", "HTTPS yoqadi"], "Strip."),
            ("Uvicorn'da root_path berish?", ["--root-path /api", "--prefix /api", "--path /api", "Mumkin emas"], "CLI."),
            ("`url_for(\"kurs\", kid=7)` natijasi (root_path=\"/api\")?", ["http://.../api/kurslar/7", "/kurslar/7", "kurs", "Xato"], "Prefiks bilan."),
        ],
    },
]

HOMEWORK = [
    "1) Docker Compose'da Nginx + FastAPI yig'ing: Nginx `/api/` ni prefikssiz uzatsin, ilova `--root-path /api --forwarded-allow-ips` bilan ishlasin; `/api/docs` ishlashini tekshiring.",
    "2) IP bo'yicha so'rovlar chegarasini yozing va soxta `X-Forwarded-For` bilan uni aylanib o'tib bo'lmasligini tekshiring.",
]

EXTRA = [
    ("Haqiqiy IP header'i?", ["X-Forwarded-For", "X-Real-Host", "Client-IP", "Origin"], "Proksi qo'shadi."),
    ("Asl protokol header'i?", ["X-Forwarded-Proto", "X-Scheme-Type", "Protocol", "Upgrade"], "https."),
    ("Ishonchli proksi?", ["--forwarded-allow-ips", "--trusted", "--proxy", "--allow"], "Uvicorn."),
    ("Prefiks?", ["root_path", "prefix", "base_url", "mount_path"], "FastAPI(root_path=...)."),
    ("`*` qachon mumkin?", ["Ilova faqat proksi orqali ochiq bo'lsa", "Har doim", "Hech qachon", "Faqat dev'da"], "Spoofing."),
]
