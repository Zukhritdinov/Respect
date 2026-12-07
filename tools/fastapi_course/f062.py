"""62-mavzu: Ilg'or bog'liqliklar (FastAPI hujjati: Advanced Dependencies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Advanced Dependencies). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 62,
    "group": "11-qism: Ilg'or qo'llanma — bog'liqliklar va xavfsizlik",
    "title": "Ilg'or bog'liqliklar",
    "emoji": "🧩",
    "description": "Parametrli bog'liqliklar: __call__ li obyekt va fabrika funksiya (yopilish), ularning kesh kaliti qanday ishlashi, bitta bog'liqlikni bir necha marta turli sozlama bilan ishlatish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 62.1
    {
        "id": "62.1",
        "title": "Parametrli bog'liqlik: obyekt va fabrika, kesh kaliti",
        "body": [
            ("p", "31.2-darsda `__call__` li obyekt bilan sozlanadigan bog'liqlik yasadik: `LimitTekshir(10)`. Xuddi shu vazifani oddiy **fabrika funksiya** ham bajaradi — "
                  "u sozlamani olib, ichki funksiyani qaytaradi (yopilish, closure). Ikkala usulda ham bitta muhim nozik joy bor — **kesh** (32.2):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()
chaqiruvlar = []


class SozTaqiq:
    def __init__(self, soz: str):
        self.soz = soz

    def __call__(self, q: str = "") -> str:
        chaqiruvlar.append(f"taqiq:{self.soz}")
        if self.soz in q.lower():
            raise HTTPException(status_code=400, detail=f"'{self.soz}' so'zi taqiqlangan")
        return q


def rol_kerak(rol: str):
    def tekshir(x_rol: Annotated[str, Header()] = "mehmon") -> str:
        chaqiruvlar.append(f"rol:{rol}")
        if x_rol != rol:
            raise HTTPException(status_code=403, detail=f"{rol} roli kerak")
        return x_rol
    return tekshir


reklama = SozTaqiq("reklama")


@app.get("/qidiruv")
def qidiruv(
    q1: Annotated[str, Depends(reklama)],
    q2: Annotated[str, Depends(reklama)],
    q3: Annotated[str, Depends(SozTaqiq("reklama"))],
    _: Annotated[str, Depends(rol_kerak("admin"))],
):
    return {"q": q1, "chaqiruvlar": chaqiruvlar}''',
                "http": [("GET", "/qidiruv?q=python", {"headers": {"X-Rol": "admin"}}),
                         ("GET", "/qidiruv?q=Reklama+bor", {"headers": {"X-Rol": "admin"}}),
                         ("GET", "/qidiruv?q=python")],
                "out": '''→ GET /qidiruv?q=python
  X-Rol: admin
← 200
{"q": "python", "chaqiruvlar": ["taqiq:reklama", "taqiq:reklama", "rol:admin"]}

→ GET /qidiruv?q=Reklama+bor
  X-Rol: admin
← 400
{"detail": "'reklama' so'zi taqiqlangan"}

→ GET /qidiruv?q=python
← 403
{"detail": "admin roli kerak"}''',
                "lines": [(9, "Obyekt usuli: sozlama `__init__` da, har so'rovdagi ish `__call__` da (31.2)."),
                          (20, "Fabrika usuli: tashqi funksiya sozlamani oladi va **ichki** funksiyani qaytaradi. Ichki funksiya `rol` ni eslab qoladi."),
                          (29, "Bitta obyekt — bir marta yaratilgan. Uni ishlatgan barcha joylar **bitta** kesh kalitini bo'lishadi."),
                          (34, "`q1` va `q2` bitta `reklama` obyektiga tayanadi — so'rov ichida u faqat **bir marta** chaqiriladi."),
                          (36, "`SozTaqiq(\"reklama\")` — sozlamasi bir xil, lekin **yangi** obyekt. FastAPI uchun bu boshqa bog'liqlik — u alohida chaqiriladi."),
                          (37, "Fabrika har chaqirilganda yangi ichki funksiya yasaydi; bu ham alohida bog'liqlik.")],
            }),
            ("p", "Birinchi javobdagi `chaqiruvlar` ga qarang: `taqiq:reklama` ikki marta (bir marta `reklama` obyekti uchun, bir marta yangi obyekt uchun), `rol:admin` bir marta. "
                  "Kesh kaliti — bog'liqlik **obyektining o'zi**, uning sozlamasi emas. Ikkinchi so'rovda taqiqlangan so'z topildi (400), uchinchisida esa `X-Rol` yo'q — rol tekshiruvi 403 berdi."),
            ("tip", "Ko'p ishlatiladigan sozlamali bog'liqliklarni **bir marta** yaratib, nom bilan saqlang (`reklama = SozTaqiq(\"reklama\")`, `AdminKerak = Depends(rol_kerak(\"admin\"))`). "
                    "Shunda kesh to'g'ri ishlaydi va kod ham o'qilishi oson bo'ladi."),
            ("table", [
                ["Usul", "Yozilishi", "Afzalligi"],
                ["`__call__` li obyekt", "`class X: __init__(sozlama); __call__(so'rov parametrlari)`", "Holat va bir nechta metod saqlash mumkin"],
                ["Fabrika funksiya", "`def f(sozlama): def ichki(...): ...; return ichki`", "Qisqa, oddiy holatlar uchun"],
            ]),
            ("summary", [
                "Parametrli bog'liqlik: `__call__` li obyekt yoki fabrika funksiya.",
                "Kesh kaliti — bog'liqlik obyekti; sozlamasi bir xil bo'lsa ham yangi obyekt alohida chaqiriladi.",
                "Sozlangan bog'liqlikni bir marta yaratib, qayta ishlating.",
                "Keyingi mavzu: OAuth2 scope'lari — tokendagi ruxsatlar.",
            ]),
        ],
        "exercises": [
            ("Sozlamani olib, ichki funksiyani qaytaradigan funksiya qanday ataladi? (fabrika / dekorator)", ["fabrika"]),
            ("Bitta so'rovda bir xil obyektga tayangan ikki parametr — bog'liqlik necha marta chaqiriladi?", ["1", "bir"]),
        ],
        "quiz": [
            ("`Depends(SozTaqiq(\"x\"))` ikki joyda yozilsa?", ["Ikki marta chaqiriladi — ikki xil obyekt", "Bir marta", "Xato", "Hech qachon"], "Kesh kaliti — obyekt."),
            ("Fabrika funksiyaning ichki funksiyasi sozlamani qanday biladi?", ["Yopilish (closure) orqali", "Global o'zgaruvchidan", "Header'dan", "Bilmaydi"], "Closure."),
            ("Kesh to'g'ri ishlashi uchun?", ["Sozlangan bog'liqlikni bir marta yaratib, qayta ishlatish", "use_cache=False", "Har safar yangi", "Global bog'liqlik"], "Bitta obyekt."),
            ("`__call__` li obyektning fabrikadan afzalligi?", ["Holat va bir nechta metod", "Tezroq", "Qisqaroq", "Kesh yo'q"], "Klass."),
            ("So'rovdan o'qiladigan parametrlar qayerda?", ["`__call__` / ichki funksiya parametrlarida", "`__init__` da", "Fabrika parametrlarida", "Hech qayerda"], "So'rov vaqtida."),
        ],
    },
]

HOMEWORK = [
    "1) `sahifa_cheklovi(eng_kop: int)` fabrikasini yozing va ikki endpoint'da turli chegaralar bilan ishlating.",
    "2) `RuxsatKerak(\"kitob:yozish\")` obyektini yozing (`X-Ruxsatlar` header'idagi vergulli ro'yxatni tekshirsin) — keyingi mavzudagi scope'lar g'oyasiga tayyorgarlik.",
]

EXTRA = [
    ("Parametrli bog'liqlik usullari?", ["__call__ li obyekt va fabrika", "Faqat klass", "Faqat global", "Mumkin emas"], "Ikki usul."),
    ("Kesh kaliti?", ["Bog'liqlik obyekti", "Sozlama qiymati", "Funksiya nomi", "URL"], "Obyekt."),
    ("Yangi obyekt, bir xil sozlama?", ["Alohida chaqiriladi", "Keshlanadi", "Xato", "E'tiborsiz"], "Boshqa kalit."),
    ("Fabrika qaytaradi?", ["Ichki funksiya", "Qiymat", "Klass", "None"], "Closure."),
    ("Tavsiya?", ["Bir marta yaratib qayta ishlatish", "Har safar yangi", "Global o'zgaruvchi", "use_cache=False"], "Kesh."),
]
