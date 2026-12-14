"""93-mavzu: Intl: JavaScript da internatsionalizatsiya (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 93,
    "group": "Chuqur",
    "title": "Intl: JavaScript da internatsionalizatsiya",
    "emoji": "🌍",
    "description": "Satrlar, sanalar va sonlar foydalanuvchining tili va mamlakatini bilmaydi. ECMA 402: lokal, Intl.Collator (to'g'ri saralash), Intl.DateTimeFormat, Intl.NumberFormat va localeCompare/toLocaleString qisqa metodlari.",
}

LESSONS = [
    {
        "id": "93.1",
        "title": "Intl: JavaScript da internatsionalizatsiya",
        "body": [
            ('idea', "Lokal ma'lumotları **muhitga bog'lıq**. Node.js to'liq ICU bilan keladı; brauzer so'ralgan lokalnı bilmasa, xato bermaydi — standartnı ishlatadı."),
            ('h', '''Muammo'''),
            ('p', '''Satrlar, sanalar va sonlar foydalanuvchining tili/mamlakatidan **bexabar**. Satrlar **belgı kodları** bo'yicha taqqoslanadı (noto'g'rı), sanalar har xil yoziladi, sonlarda guruhlash har xil. **ECMA 402** (`Intl`) buni hal qiladı.'''),
            ("code", {
                "code": '''console.log("a" > "Z");          // kichik harf kodi kattaroq
console.log("o\u02BBrik" > "zebra");  // false, lekin alifboda oʻ z dan keyin!
let date = new Date(2014, 11, 31);
console.log(date.toLocaleDateString("en-US"));  // AQSh yozuvi
console.log(date.toLocaleDateString("uz"));     // Oʻzbekiston yozuvi
console.log((1234567.89).toLocaleString("uz"));     // guruhlash: bo'sh joy
console.log((1234567.89).toLocaleString("en-US"));  // guruhlash: vergul''',
                "out": '''true
false
12/31/2014
31/12/2014
1 234 567,89
1,234,567.89''',
            }),
            ('h', '''Lokal va Intl.NumberFormat'''),
            ('p', '''**Lokal** — barcha metodlarning asosiy argumentı: `til-Yozuv-Mamlakat` (masalan `uz`, `uz-Latn-UZ`, `en-US`, `zh-Hans-CN`). Kengaytma `-u-*` (masalan `th-TH-u-nu-thai` — tay raqamları). Lokal **massiv** ham bo'lıshi mumkın.'''),
            ("code", {
                "code": '''for (let loc of ["uz", "uz-Cyrl", "en-US", "th-TH-u-nu-thai"]) {
  console.log(loc + " -> " + new Intl.NumberFormat(loc).format(1234567.5));
}''',
                "out": '''uz -> 1 234 567,5
uz-Cyrl -> 1 234 567,5
en-US -> 1,234,567.5
th-TH-u-nu-thai -> ๑,๒๓๔,๕๖๗.๕''',
            }),
            ('h', '''Satrlar: Intl.Collator'''),
            ('p', '''**`new Intl.Collator([locales], [options])`** satrlarnı **to'g'rı** taqqoslaydı. **`compare(a, b)`** → 1/0/-1. Oddiy `sort()` kodlar bo'yicha (noto'g'rı), Collator alifbo bo'yicha.'''),
            ("code", {
                "code": '''let words = ["shaftoli", "sabzi", "olma", "o\u02BBrik", "g\u02BBoz", "zebra", "chumoli", "ari"];
console.log([...words].sort().join(","));                                // kodlar bo'yicha
console.log([...words].sort(new Intl.Collator("uz").compare).join(","));  // alifbo bo'yicha''',
                "out": '''ari,chumoli,gʻoz,olma,oʻrik,sabzi,shaftoli,zebra
ari,olma,sabzi,zebra,oʻrik,gʻoz,shaftoli,chumoli''',
            }),
            ('h', '''Sezgirlık va numeric'''),
            ('p', '''**`sensitivity`**: `base` (faqat harflar), `accent` (+ diakritik), `case` (+ registr), `variant` (hamması, standart). **`numeric: true`** — sonlarnı son sifatıda (`dars2 < dars10`).'''),
            ("code", {
                "code": '''console.log(new Intl.Collator().compare("OLMA", "olma"));                 // registrni farqlaydi
console.log(new Intl.Collator(undefined, { sensitivity: "base" }).compare("OLMA", "olma")); // farqlamaydi

let files = ["dars10.js", "dars2.js", "dars1.js"];
console.log([...files].sort().join(","));                                  // matn sifatida
console.log([...files].sort(new Intl.Collator(undefined, { numeric: true }).compare).join(",")); // son sifatida''',
                "out": '''1
0
dars1.js,dars10.js,dars2.js
dars1.js,dars2.js,dars10.js''',
            }),
            ('h', '''Sanalar: Intl.DateTimeFormat'''),
            ('p', '''**`new Intl.DateTimeFormat([locales], [options])`** sananı lokalga mos formatlaydı. `format(date)` — satr qaytaradı.'''),
            ("code", {
                "code": '''let d = new Date(2014, 11, 31, 12, 30, 0);
console.log(new Intl.DateTimeFormat("en-US").format(d));  // AQSh
console.log(new Intl.DateTimeFormat("uz").format(d));     // Oʻzbekiston
console.log(new Intl.DateTimeFormat("de").format(d));     // Germaniya''',
                "out": '''12/31/2014
31/12/2014
31.12.2014''',
            }),
            ('h', '''Uzun sana'''),
            ('p', '''`options` da qaysı qismlarnı (`weekday`, `year`, `month`, `day`...) va qanday (`long`/`short`/`numeric`) ko'rsatιshnı tanlaymız.'''),
            ("code", {
                "code": '''let d = new Date(2014, 11, 31, 12, 30, 0);
let opts = { weekday: "long", year: "numeric", month: "long", day: "numeric" };
console.log(new Intl.DateTimeFormat("uz", opts).format(d));
console.log(new Intl.DateTimeFormat("en-US", opts).format(d));''',
                "out": '''chorshanba, 31-dekabr, 2014
Wednesday, December 31, 2014''',
            }),
            ('h', '''Faqat vaqt'''),
            ('p', '''`hour`, `minute`, `second` + `hour12` (12/24 soat), `timeZone` (masalan `UTC`, `Asia/Tashkent`).'''),
            ("code", {
                "code": '''let d = new Date(Date.UTC(2014, 11, 31, 12, 30));
console.log(new Intl.DateTimeFormat("en-US", { hour: "numeric", minute: "numeric", hour12: true, timeZone: "UTC" }).format(d));
console.log(new Intl.DateTimeFormat("uz", { hour: "numeric", minute: "numeric", second: "numeric", timeZone: "UTC" }).format(d));''',
                "out": '''12:30 PM
12:30:00''',
            }),
            ('h', '''Sonlar: Intl.NumberFormat'''),
            ('p', '''Guruhlash va kasr ajratgichını lokalga moslaydı. `maximumSignificantDigits` — muhim raqamlar sonı.'''),
            ("code", {
                "code": '''console.log(new Intl.NumberFormat("uz").format(1234567890.123));
console.log(new Intl.NumberFormat("uz", { maximumSignificantDigits: 3 }).format(1234567890.123));''',
                "out": '''1 234 567 890,123
1 230 000 000''',
            }),
            ('h', '''Valyuta va foiz'''),
            ('p', '''**`style: "currency"`** + `currency` (`GBP`, `UZS`, `USD`), **`style: "percent"`** — foiz. `minimumFractionDigits`/`maximumFractionDigits` kasr xonalar.'''),
            ("code", {
                "code": '''console.log(new Intl.NumberFormat("uz", { style: "currency", currency: "GBP" }).format(1234.5));
console.log(new Intl.NumberFormat("uz", { style: "currency", currency: "UZS", maximumFractionDigits: 0 }).format(1250000));
console.log(new Intl.NumberFormat("uz", { style: "percent" }).format(0.256));''',
                "out": '''1 234,50 £
1 250 000 soʻm
26%''',
            }),
            ('h', '''Date/String/Number metodları'''),
            ('p', '''Qisqa yo'llar: **`str.localeCompare`**, **`date.toLocaleString/toLocaleDateString/toLocaleTimeString`**, **`num.toLocaleString`** — ichkı `Intl` ni ishlatadı, options ham qabul qiladı.'''),
            ("code", {
                "code": '''console.log("olma".localeCompare("zebra", "uz"));
console.log((1234.5).toLocaleString("uz", { style: "currency", currency: "USD" }));
console.log((0.256).toLocaleString("uz", { style: "percent" }));''',
                "out": '''-1
1 234,50 US$
26%''',
            }),
            ('summary', [
                "**`Intl`** (ECMA 402) — satr/sana/sonnı **lokalga** mos taqqoslash va formatlash.",
                "**`Intl.Collator`** — to'g'rı saralash (`compare`, `sensitivity`, `numeric`).",
                "**`Intl.DateTimeFormat`** — sana/vaqt (`weekday`, `year`, `hour`, `timeZone`...).",
                "**`Intl.NumberFormat`** — sonlar (`style: currency/percent`, guruhlash, kasr xonalar).",
                "Qisqa yo'llar: **`localeCompare`**, **`toLocaleString`**, **`toLocaleDateString`** — ichkı `Intl`.",
            ]),
        ],
        "exercises": [
            ("Satrlarnı to'g'rı taqqoslaydıgan Intl obyektı?", ['Intl.Collator', 'Collator']),
            ("Sananı formatlaydıgan Intl obyektı?", ['Intl.DateTimeFormat', 'DateTimeFormat']),
            ("Sonnı formatlaydıgan Intl obyektı?", ['Intl.NumberFormat', 'NumberFormat']),
            ("Collator.compare natijaları?", ['1, 0, -1', '-1,0,1', '1 0 -1']),
            ("Valyuta uchun style qiymatı?", ['currency', '"currency"']),
        ],
        "quiz": [
            ("Nega oddiy `sort()` noto'g'rı?", ['Belgı kodları bo\'yicha', 'Sekin', 'Xato beradı', 'Tasodifiy'], "Alifbonı bilmaydi."),
            ("Lokal formatı?", ['til-Yozuv-Mamlakat', 'Mamlakat-til', 'Faqat til', 'Son'], "uz-Latn-UZ."),
            ("`Intl.Collator().compare` nima qaytaradı?", ['1/0/-1', 'true/false', 'Satr', 'Massiv'], "Taqqoslash."),
            ("`numeric: true` nima beradı?", ['dars2 < dars10', 'Tezlik', 'Xato', 'dars10 < dars2'], "Son sifatıda."),
            ("`sensitivity: \"base\"`?", ['Faqat harflar (registr/urg\'u yo\'q)', 'Hamması', 'Registr', 'Urg\'u'], "a==A."),
            ("Lokal topilmasa brauzer?", ['Standartnı ishlatadı', 'Xato beradı', 'undefined', 'Yiqiladı'], "Jimgına."),
            ("`style: \"percent\"` 0.256?", ['26%', '0.256%', '256%', '25.6'], "Foizga."),
            ("`toLocaleString` ichida nima?", ['Intl', 'JSON', 'Math', 'Date'], "Qisqa yo'l."),
        ],
    },
]

HOMEWORK = [
    "1) So'zlar ro'yxatını `sort()` va `Intl.Collator(\"uz\")` bilan saralab, farqını ko'ring.",
    "2) Bitta sananı `uz`, `en-US`, `de` lokallarıda formatlang.",
    "3) Sonnı `currency` (UZS) va `percent` uslublarıda formatlang.",
]

EXTRA = [
    ("`Intl` qaysı standart?", ['ECMA 402', 'ES6', 'RFC 2616', 'UTF-8'], "Internatsionalizatsiya."),
    ("Lokal massiv bo'lsa?", ['Afzallık tartibıda tanlaydı', 'Xato', 'Birinchı', 'Oxirgı'], "Topilganı."),
    ("`sensitivity: \"accent\"`?", ['Harf + diakritik (registr yo\'q)', 'Hamması', 'Faqat harf', 'Registr'], "a!=á, a==A."),
    ("`timeZone` nima uchun?", ['Vaqt zonasını belgilaydı', 'Tezlik', 'Til', 'Son'], "Asia/Tashkent."),
    ("`maximumSignificantDigits: 3`?", ['3 muhim raqam', '3 kasr', '3 butun', 'Xato'], "1 230 000 000."),
]
