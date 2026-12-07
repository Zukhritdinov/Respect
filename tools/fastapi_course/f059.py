"""59-mavzu: Javobga cookie qo'yish (FastAPI hujjati: Response Cookies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Response Cookies), MDN: Set-Cookie. Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 59,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Javobga cookie qo'yish",
    "emoji": "🍪",
    "description": "Response parametri orqali set_cookie: httponly, secure, samesite, max_age; cookie'ni o'chirish; to'g'ridan-to'g'ri qaytarilgan javobga cookie qo'yish va cookie'da nimani saqlash mumkin emasligi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 59.1
    {
        "id": "59.1",
        "title": "set_cookie va xavfsizlik bayroqlari",
        "body": [
            ("p", "15-mavzuda cookie'ni **o'qidik**. Endi server uni **qo'yadi**: javobdagi `Set-Cookie` header'i brauzerga \"buni saqlab qo'y va keyingi so'rovlarda qaytarib yubor\" deydi. "
                  "FastAPI'da buning uchun endpoint 55-mavzudagi `Response` parametrini oladi va `set_cookie` ni chaqiradi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Cookie, FastAPI, Response

app = FastAPI()


@app.post("/kirish")
def kirish(response: Response):
    response.set_cookie(
        key="sessiya",
        value="s-7f3a9c",
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,
    )
    return {"xabar": "Xush kelibsiz"}


@app.get("/men")
def men(sessiya: Annotated[str | None, Cookie()] = None):
    return {"sessiya": sessiya}''',
                "http": [("POST", "/kirish", {"show_headers": ["set-cookie"]}), ("GET", "/men")],
                "out": '''→ POST /kirish
← 200
  set-cookie: sessiya=s-7f3a9c; HttpOnly; Max-Age=604800; Path=/; SameSite=lax; Secure
{"xabar": "Xush kelibsiz"}

→ GET /men
← 200
{"sessiya": null}''',
                "lines": [(9, "`response: Response` — FastAPI bergan vaqtinchalik javob. Unga qo'yilgan cookie va header'lar haqiqiy javobga ko'chiriladi, qaytarilgan qiymat esa odatdagidek JSON bo'ladi."),
                          (13, "`httponly=True` — JavaScript (`document.cookie`) bu cookie'ni o'qiy olmaydi. XSS orqali sessiyani o'g'irlashdan himoya."),
                          (14, "`secure=True` — cookie faqat HTTPS orqali yuboriladi."),
                          (15, "`samesite=\"lax\"` — boshqa saytdan kelgan POST so'rovlarga cookie qo'shilmaydi (CSRF hujumidan qisman himoya). `\"strict\"` — yanada qattiq, `\"none\"` — hamma joyga (faqat `secure` bilan)."),
                          (16, "`max_age` — necha soniya yashaydi (bu yerda 7 kun). Berilmasa — brauzer yopilguncha.")],
            }),
            ("p", "Ikkinchi so'rovga e'tibor bering: `sessiya` — `null`! `TestClient` cookie'ni brauzer kabi saqladi, lekin **qaytarib yubormadi**: test mijozi `http://testserver` manziliga ishlaydi, "
                  "`secure=True` esa \"faqat HTTPS orqali\" degani. Bu xato emas — bayroq aynan shunday himoya qiladi. Haqiqiy brauzer ham HTTP sahifada bunday cookie'ni yubormaydi. "
                  "Shuning uchun ishlab chiqishda (`http://localhost`) `secure` ni sozlamaga bog'lash qulay: serverda `True`, mahalliy kompyuterda `False`."),
            ("table", [
                ["Bayroq", "Nimadan himoya", "Tavsiya"],
                ["`httponly=True`", "XSS orqali cookie o'g'irlash", "Sessiya/token cookie'lari uchun doim"],
                ["`secure=True`", "Tarmoqda ochiq uzatish", "Ishlab chiqarishda doim"],
                ["`samesite=\"lax\"`", "CSRF (qisman)", "Standart tanlov"],
                ["`max_age` / `expires`", "Abadiy sessiya", "Kerakli muddat"],
            ]),
            ("summary", [
                "`response.set_cookie(key, value, ...)` — `Set-Cookie` header'i.",
                "Sessiya cookie'si: `httponly=True`, `secure=True`, `samesite=\"lax\"`, aniq `max_age`.",
                "Brauzer cookie'ni keyingi so'rovlarda o'zi qaytaradi; o'qish — `Cookie()` (15-mavzu).",
            ]),
        ],
        "exercises": [
            ("Cookie qo'yadigan `Response` metodi?", ["set_cookie"]),
            ("JavaScript cookie'ni o'qiy olmasligi uchun bayroq? (`...=True`)", ["httponly", "httponly=True"]),
            ("Cookie faqat HTTPS orqali yuborilishi uchun bayroq?", ["secure", "secure=True"]),
        ],
        "quiz": [
            ("Cookie qo'yuvchi javob header'i?", ["Set-Cookie", "Cookie", "Authorization", "Location"], "Server → brauzer."),
            ("`httponly` nimadan himoya qiladi?", ["XSS orqali o'g'irlashdan", "CSRF dan to'liq", "DDoS dan", "SQL injection dan"], "JS o'qiy olmaydi."),
            ("`samesite=\"none\"` qachon mumkin?", ["Faqat secure=True bilan", "Har doim", "Hech qachon", "Faqat HTTP da"], "Brauzer talabi."),
            ("`max_age` berilmasa?", ["Brauzer yopilguncha yashaydi", "Abadiy", "1 soat", "Xato"], "Sessiya cookie."),
            ("`response: Response` dan keyin qaytarilgan lug'at?", ["Odatdagidek JSON bo'ladi", "E'tiborsiz", "Cookie'ga yoziladi", "Xato"], "Cookie qo'shiladi."),
        ],
    },
    # ------------------------------------------------------------------ 59.2
    {
        "id": "59.2",
        "title": "Cookie'ni o'chirish, to'g'ridan-to'g'ri javob va mavzu xulosasi",
        "body": [
            ("p", "Cookie'ni o'chirish — uni muddati o'tgan qilib qayta qo'yish: `delete_cookie`. Agar endpoint javobni o'zi qaytarsa (`JSONResponse`, `RedirectResponse` — 56–57), "
                  "cookie o'sha javob obyektiga qo'yiladi — `Response` parametriga qo'yilgani bunday holda **yo'qoladi**:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Response
from fastapi.responses import RedirectResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/chiqish")
def chiqish():
    javob = RedirectResponse("/", status_code=303)
    javob.delete_cookie("sessiya")
    return javob


@app.post("/notogri")
def notogri(response: Response):
    response.set_cookie("til", "uz")
    return RedirectResponse("/", status_code=303)


@app.post("/togri")
def togri():
    javob = RedirectResponse("/", status_code=303)
    javob.set_cookie("til", "uz", samesite="lax")
    return javob


mijoz = TestClient(app, follow_redirects=False)
r = mijoz.post("/chiqish")
cookie = r.headers["set-cookie"]
print(r.status_code, cookie.split(";")[0], "Max-Age=0" in cookie)
print("notogri:", mijoz.post("/notogri").headers.get("set-cookie"))
print("togri:", mijoz.post("/togri").headers.get("set-cookie"))''',
                "out": '''303 sessiya="" True
notogri: None
togri: til=uz; Path=/; SameSite=lax''',
                "lines": [(11, "`delete_cookie` — bo'sh qiymat va `Max-Age=0` bilan qayta qo'yadi: brauzer cookie'ni darhol o'chiradi. Nomi (va `path`, `domain`) qo'yilgandagi bilan bir xil bo'lishi kerak."),
                          (17, "Xato: cookie vaqtinchalik `response` ga qo'yildi, lekin endpoint **boshqa** javob obyektini qaytardi — vaqtinchalik javob tashlab yuborildi."),
                          (24, "To'g'ri: cookie qaytariladigan javobning o'ziga qo'yiladi."),
                          (31, "O'chirish header'ida `Max-Age=0` bor (aniq vaqt ham yoziladi, u har safar boshqacha bo'lgani uchun chop etmadik).")],
            }),
            ("warn", "Cookie'da maxfiy ma'lumot (parol, karta raqami) saqlamang: foydalanuvchi uni brauzerda ko'radi va o'zgartira oladi. Cookie'da faqat tasodifiy sessiya identifikatori yoki imzolangan token (39-mavzu) bo'lsin, "
                     "server esa unga ishonmasdan har safar tekshirsin."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Cookie qo'yish", "`response.set_cookie(\"nom\", \"qiymat\", httponly=True, secure=True, samesite=\"lax\", max_age=...)`"],
                ["Cookie o'chirish", "`response.delete_cookie(\"nom\")`"],
                ["O'zingiz qaytargan javobda", "`javob = JSONResponse(...)`; `javob.set_cookie(...)`; `return javob`"],
                ["Cookie o'qish", "`nom: Annotated[str | None, Cookie()] = None` (15)"],
            ]),
            ("summary", [
                "`delete_cookie` — `Max-Age=0` bilan qayta qo'yish.",
                "O'zingiz qaytargan javobga cookie'ni o'sha javob obyektiga qo'ying.",
                "Cookie'da maxfiy ma'lumot emas, faqat identifikator yoki imzolangan token.",
                "Keyingi mavzu: javobga header qo'shish.",
            ]),
        ],
        "exercises": [
            ("Cookie'ni o'chiradigan `Response` metodi?", ["delete_cookie"]),
            ("O'chirilgan cookie'ning `Max-Age` qiymati?", ["0"]),
        ],
        "quiz": [
            ("`response` ga cookie qo'yib, `RedirectResponse` qaytarilsa?", ["Cookie yo'qoladi", "Cookie saqlanadi", "Xato", "Ikki marta qo'yiladi"], "Boshqa javob obyekti."),
            ("Cookie qanday o'chiriladi?", ["Max-Age=0 bilan qayta qo'yiladi", "DELETE so'rovi bilan", "Server o'zi o'chiradi", "O'chirib bo'lmaydi"], "Brauzer o'chiradi."),
            ("Cookie'da parol saqlash?", ["Mumkin emas", "httponly bilan mumkin", "secure bilan mumkin", "Tavsiya etiladi"], "Foydalanuvchi ko'radi."),
            ("Chiqishdan keyin forma sahifasiga yo'naltirish kodi?", ["303", "200", "404", "201"], "57-mavzu."),
            ("delete_cookie'da path boshqacha bo'lsa?", ["Cookie o'chmaydi", "Baribir o'chadi", "Xato", "Hammasi o'chadi"], "Nom va path mos bo'lsin."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /til/{kod}` foydalanuvchi tanlagan tilni (`uz`, `ru`, `en`) 1 yillik cookie'ga yozsin, `GET /salom` esa shu cookie'ga qarab salomlashsin.",
    "2) 39-mavzudagi JWT'ni `Authorization` header'i o'rniga `httponly` cookie'da saqlang: `/token` cookie qo'ysin, `/chiqish` uni o'chirsin.",
]

EXTRA = [
    ("Cookie qo'yish?", ["set_cookie", "add_cookie", "cookie()", "put_cookie"], "Response metodi."),
    ("JS o'qiy olmasin?", ["httponly", "secure", "samesite", "private"], "XSS."),
    ("Faqat HTTPS?", ["secure", "httponly", "samesite", "https_only"], "Shifrlangan kanal."),
    ("CSRF'dan qisman?", ["samesite", "httponly", "max_age", "path"], "lax/strict."),
    ("Cookie o'chirish?", ["delete_cookie", "remove_cookie", "clear()", "set_cookie(None)"], "Max-Age=0."),
]
