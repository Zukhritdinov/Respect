"""52-mavzu: Ilg'or qo'llanmaga kirish (FastAPI hujjati: Advanced User Guide).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced User Guide — kirish), kursning keyingi mavzulari rejasi.
"""

STYLE = 2

TOPIC = {
    "id": 52,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Ilg'or qo'llanmaga kirish",
    "emoji": "🧭",
    "description": "Asosiy qo'llanma tugadi: endi nimani bilasiz, ilg'or qismda nimalar bor va ular qanday tartibda o'rganiladi — javoblar, xavfsizlik, ilova tuzilishi, sinov, sozlamalar va joylashtirish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 52.1
    {
        "id": "52.1",
        "title": "Asosiy qo'llanma tugadi: endi nima?",
        "body": [
            ("p", "3–51-mavzularda FastAPI'ning asosiy qo'llanmasi (Tutorial — User Guide) to'liq o'tildi. Shu bilimning o'zi bilan haqiqiy API qurish mumkin: "
                  "parametrlar va tekshiruv, modellar, xatolar, bog'liqliklar, JWT bilan xavfsizlik, SQL baza, katta ilova tuzilishi, oqimlar va testlar."),
            ("p", "**Ilg'or qo'llanma** (Advanced User Guide) yangi asos emas — u alohida vaziyatlar uchun qo'shimcha vositalar to'plami: javobni qo'lda boshqarish, nozik xavfsizlik sxemalari, "
                  "WebSocket, ilovani proksi ortida ishlatish va boshqalar. Ularni ketma-ket o'qish shart emas — kerak bo'lganda tegishli mavzuga qaytish mumkin. Kursdagi rejasi:"),
            ("table", [
                ["Mavzular", "Bo'lim", "Nimalar"],
                ["53–61", "Javoblar", "oqimli javob, `Response` ni qo'lda qaytarish, HTML/fayl/yo'naltirish, cookie va header, qo'shimcha status kodlar va hujjatdagi javoblar"],
                ["62–66", "Bog'liqliklar va so'rov", "parametrli bog'liqliklar, OAuth2 scope'lari, HTTP Basic, `Request` obyekti, dataclass'lar"],
                ["67–72", "Ilova tuzilishi", "ilg'or middleware, ichki ilovalar (mount), proksi ortida ishlash, Jinja2 shablonlari, WebSocket, lifespan"],
                ["73–77", "Kuzatuv va sinov", "OpenTelemetry, WebSocket/hodisalar/bog'liqliklarni testlash, asinxron testlar"],
                ["78–86", "Sozlamalar va vositalar", "sozlamalar va muhit o'zgaruvchilari, webhook'lar, WSGI, SDK yaratish, FastAPI CLI"],
                ["87–93", "Joylashtirish", "versiyalar, HTTPS, ishchi jarayonlar, Docker"],
                ["94–104", "Retseptlar", "OpenAPI'ni kengaytirish, Swagger UI sozlash, bazani testlash va boshqalar"],
                ["105–109", "Loyihalar", "eslatmalar API'sidan to'liq onlayn do'kongacha"],
            ]),
            ("p", "Bu bo'limlarning ko'pchiligi asosiy qo'llanmadagi g'oyalarga tayanadi. Masalan, 61-mavzudagi `Response` parametri 21-mavzudagi status kodlarni dinamik qiladi, "
                  "63-mavzudagi scope'lar esa 39-mavzudagi JWT ichiga ruxsatlar ro'yxatini qo'shadi. Shuning uchun biror tushuncha notanish bo'lsa, ko'rsatilgan asosiy mavzuga qaytib o'qing."),
            ("tip", "FastAPI tez rivojlanadi. Kurs misollari FastAPI 0.162 va Pydantic 2.14 da tekshirilgan. Eski maqola yoki videoda `@app.on_event`, `regex=`, `ORJSONResponse` kabi yozuvlarni ko'rsangiz — "
                    "ular eskirgan: o'rniga `lifespan` (42), `pattern=` (7) va return turi yoki `response_model` (19, 57) ishlatiladi."),
            ("summary", [
                "Asosiy qo'llanma (3–51) — haqiqiy API qurish uchun yetarli asos.",
                "Ilg'or qo'llanma — alohida vaziyatlar uchun vositalar; kerak bo'lganda o'qiladi.",
                "Keyingi mavzu: `StreamingResponse` bilan katta fayl va ma'lumotni oqim sifatida yuborish.",
            ]),
        ],
        "exercises": [
            ("Eskirgan `@app.on_event(\"startup\")` o'rniga nima ishlatiladi?", ["lifespan"]),
            ("Eskirgan `Query(regex=...)` o'rniga qaysi parametr?", ["pattern", "pattern="]),
        ],
        "quiz": [
            ("Ilg'or qo'llanmani ketma-ket o'qish shartmi?", ["Yo'q, kerak bo'lganda", "Ha, qat'iy", "Faqat oxiridan", "Faqat loyihalardan keyin"], "Vositalar to'plami."),
            ("Haqiqiy API uchun asos qaysi qismda?", ["Asosiy qo'llanma (3–51)", "Faqat ilg'or qismda", "Faqat loyihalarda", "Faqat joylashtirishda"], "Tutorial."),
            ("`ORJSONResponse` hozir?", ["Eskirgan — return turi yoki response_model yetarli", "Majburiy", "Eng tez yagona yo'l", "Yangi qo'shilgan"], "Pydantic to'g'ridan-to'g'ri."),
            ("WebSocket qaysi bo'limda?", ["Ilova tuzilishi (67–72)", "Javoblar", "Joylashtirish", "Retseptlar"], "71-mavzu."),
            ("Docker qaysi bo'limda?", ["Joylashtirish (87–93)", "Javoblar", "Sinov", "Bog'liqliklar"], "93-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) Asosiy qo'llanmadagi mavzular ro'yxatini ko'rib chiqing va o'zingizga eng qiyin bo'lgan uchtasini qayta takrorlang.",
    "2) Ilg'or qo'llanma rejasidan o'z loyihangizga eng kerakli 3 ta mavzuni tanlang va nima uchun kerakligini yozing.",
]

EXTRA = [
    ("Asosiy qo'llanma mavzulari?", ["3–51", "52–109", "1–10", "87–93"], "Tutorial."),
    ("`on_event` o'rniga?", ["lifespan", "startup()", "middleware", "Depends"], "42-mavzu."),
    ("`regex=` o'rniga?", ["pattern=", "re=", "match=", "rule="], "7-mavzu."),
    ("Joylashtirish mavzulari?", ["87–93", "53–61", "62–66", "105–109"], "Deployment."),
    ("Loyihalar?", ["105–109", "3–10", "52–60", "78–86"], "Amaliyot."),
]
