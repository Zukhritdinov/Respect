"""28-mavzu: Muloqot: alert, prompt, confirm (eski interaktiv mavzudan ko'chirilgan). STYLE = 2.

prompt/confirm foydalanuvchi bilan muloqot qiladi — ularni avtomatik bajarib bo'lmaydi,
shuning uchun run:False bilan natija ko'rsatilgan (sahifa simulyatori kabi: prompt standart
qiymatni, confirm true ni qaytaradi).
"""

STYLE = 2

TOPIC = {
    "id": 28,
    "group": "Fundamental",
    "title": "Muloqot: alert, prompt, confirm",
    "emoji": "💬",
    "description": "Brauzerning foydalanuvchi bilan muloqot qiluvchi uchta funksiyasi: xabar ko'rsatuvchi alert, matn so'rovchi prompt (satr yoki null), OK/Bekor so'rovchi confirm (true/false) va modal oynalar.",
}

LESSONS = [
    {
        "id": "28.1",
        "title": "Muloqot: alert, prompt, confirm",
        "body": [
            ('h', 'alert'),
            ('p', "Brauzer — namoyish muhiti; uning uchta muloqot funksiyasi bilan tanishamiz: `alert`, `prompt`, `confirm`. **`alert`** xabar ko'rsatadi va foydalanuvchi **«OK»** tugmasini bosishini kutadi. Qiymat qaytarmaydi (`undefined`)."),
            ("code", {
                "files": {'index.html': '<p>alert.</p>'},
                "code": '''alert("Hello");
alert("Bu oyna yopilmaguncha sahifa bilan ishlay olmaysiz");''',
                "out": '''[alert] Hello
[alert] Bu oyna yopilmaguncha sahifa bilan ishlay olmaysiz''',
            }),

            ('h', 'Modal oyna'),
            ('p', "Bu kichik oyna **modal** deyiladi: u ochiq paytda sahifaning qolgan interfeysi «muzlaydi» — tugmalar bosilmaydi, matn belgilanmaydi, avval oynani yopish kerak. Modal oyna **skriptni ham to'xtatib turadi**: keyingi qator faqat OK bosilgandan so'ng bajariladi."),
            ("code", {
                "run": False,
                "code": '''console.log("1. alert dan oldin");
alert("Skript shu yerda to'xtab turibdi - OK ni bosing");
console.log("2. OK bosilgandan keyingina bu qator bajariladi");''',
                "out": '''1. alert dan oldin
[alert oynasi ochiladi va skriptni to'xtatadi]
2. OK bosilgandan keyingina bu qator bajariladi''',
            }),

            ('h', 'prompt'),
            ('p', "Sintaksis: `result = prompt(title, [default])`. **`prompt`** matn, kiritish maydoni va **OK/Bekor qilish** tugmali oyna ko'rsatadi. `title` — ko'rsatiladigan matn; `default` — maydonning boshlang'ich qiymati (ixtiyoriy — shuning uchun sintaksisda `[...]` qavsda). OK bosilsa, kiritilgan matn **satr** sifatida qaytadi — hatto son kiritilsa ham!"),
            ("code", {
                "run": False,
                "code": '''let age = prompt("Necha yoshdasiz?", 100);
alert(`Siz ${age} yoshdasiz!`);
console.log(typeof age);   // string - prompt doim satr qaytaradi''',
                "out": '''[prompt] Necha yoshdasiz?  (default: 100)  -> foydalanuvchi "100" ni kiritdi
[alert] Siz 100 yoshdasiz!
string''',
            }),
            ('warn', "Foydalanuvchi **«Bekor qilish»** yoki **Esc** bossa, `prompt` **`null`** qaytaradi (kiritilgan matn emas). Ya'ni `prompt` — kiritilgan satrni YOKI `null` ni qaytaradi. (`typeof null` esa `\"object\"` — oldingi mavzu.)"),
            ("code", {
                "run": False,
                "code": '''let city = prompt("Qaysi shaharda yashaysiz?", "Toshkent");
// Bekor qilish yoki Esc bosilsa -> city === null
console.log("Natija:", city);''',
                "out": '''Natija: Toshkent     (OK bosilganda)
Natija: null         (Bekor qilish / Esc bosilganda)''',
            }),
            ('tip', "`default` ixtiyoriy, lekin uni ko'rsatmasangiz, eski **Internet Explorer** maydonga `\"undefined\"` so'zini yozib qo'yardi. Shuning uchun ikkinchi parametrni doim bering — hech bo'lmasa bo'sh satr `''`."),

            ('h', 'confirm'),
            ('p', "Sintaksis: `result = confirm(question)`. **`confirm`** savol matni va ikki tugma — **OK** va **Bekor qilish** bilan oyna ko'rsatadi. OK bosilsa **`true`**, boshqa holda (Bekor/Esc) **`false`** qaytaradi."),
            ("code", {
                "run": False,
                "code": '''let isBoss = confirm("Bu yerda boshliq sizmisiz?");
alert(isBoss);
console.log(typeof isBoss);   // boolean''',
                "out": '''[confirm] Bu yerda boshliq sizmisiz?  -> OK bosildi
[alert] true
boolean''',
            }),

            ('summary', [
                "`alert(xabar)` — xabar ko'rsatadi, `undefined` qaytaradi.",
                "`prompt(title, [default])` — matn so'raydi; kiritilgan **satr**ni yoki Bekor/Esc'da **`null`** ni qaytaradi.",
                "`confirm(savol)` — OK'da **`true`**, aks holda **`false`**.",
                "Uchalasi ham **modal**: skriptni to'xtatadi va sahifani bloklaydi.",
                "Oyna joylashuvi va ko'rinishini brauzer belgilaydi — o'zgartirib bo'lmaydi.",
            ]),
        ],
        "exercises": [
            ("Xabar ko'rsatib OK kutadigan funksiya?", ['alert']),
            ("Foydalanuvchidan matn so'raydigan funksiya?", ['prompt']),
            ("OK/Bekor so'rab true/false qaytaradigan funksiya?", ['confirm']),
            ("`prompt` da Bekor qilish bosilsa nima qaytadi?", ['null']),
            ("`confirm` da OK bosilsa nima qaytadi?", ['true']),
        ],
        "quiz": [
            ("`alert` nima qiladi?", ["Xabar ko'rsatadi va OK bosilishini kutadi", "Matn so'raydi", "Ha/yo'q so'raydi", 'Sahifani yopadi'], "Xabar + OK."),
            ("«Modal oyna» degani?", ["Oyna yopilmaguncha sahifaning qolgani bilan ishlab bo'lmaydi", "O'zgaruvchan o'lchamli", 'Yangi tabda ochiladi', 'Yopilmaydi'], "Sahifani bloklaydi."),
            ("Modal oyna ochiq paytda skript?", ["To'xtab turadi", 'Davom etadi', 'Qaytadan boshlanadi', 'Xato beradi'], "To'xtaydi."),
            ("`prompt` nechta argument oladi?", ['2 — title va ixtiyoriy default', '1', '3', '0'], "Title + default."),
            ("`[default]` kvadrat qavslar nimani bildiradi?", ['Parametr ixtiyoriy', 'Massiv kerak', 'Majburiy', 'Qavsda yoziladi'], "Ixtiyoriy."),
            ("`prompt` da OK bosilsa nima qaytadi?", ['Kiritilgan matn (satr)', 'true', 'Son', 'undefined'], "Satr."),
            ("`prompt` da Bekor/Esc bosilsa?", ['null', '""', 'false', 'undefined'], "null."),
            ("`confirm` da OK bosilsa?", ['true', 'false', 'null', 'OK'], "true."),
        ],
    },
]

HOMEWORK = [
    "1) `prompt` bilan ismni so'rab, `alert` bilan `Salom, <ism>!` deb chiqaring.",
    "2) `confirm` bilan savol berib, natijani (`true`/`false`) konsolga chiqaring.",
    "3) `prompt` natijasini `typeof` bilan tekshiring — nega doim `string`?",
]

EXTRA = [
    ("`alert` qanday qiymat qaytaradi?", ['undefined', 'true', 'null', 'satr'], "Hech narsa."),
    ("`prompt` ikkinchi argumenti nima?", ['default — maydon boshlang\'ich qiymati', 'tugma matni', 'oyna rangi', 'vaqt'], "Default qiymat."),
    ("`confirm` Bekor qilishda nima qaytadi?", ['false', 'true', 'null', '""'], "False."),
    ("Uchala funksiya qanday turdagi?", ['Modal — skriptni to\'xtatadi', 'Asinxron', 'Fonda ishlaydi', 'Avtomatik'], "Modal."),
    ("`prompt(\"Test\")` (default'siz) eski IE'da?", ['Maydonga "undefined" yozardi', 'Xato berardi', 'null qaytarardi', 'Ishlamasdi'], "Shuning uchun default bering."),
]
