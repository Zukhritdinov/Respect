"""20-mavzu: JavaScript'ga kirish (eski interaktiv mavzudan yangi formatga ko'chirilgan).

STYLE = 2. Manba: kursning o'z eski mavzusi (js-runtime.js). Misollar haqiqiy brauzerda (Edge)
yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 20,
    "group": "Fundamental",
    "title": "JavaScript'ga kirish",
    "emoji": "📘",
    "description": "JavaScript nima, qayerda ishlaydi, dvigatellar (V8, SpiderMonkey), skript qanday bajariladi, brauzerda nimani qila oladi va qila olmaydi, hamda JavaScript'ga transpilyatsiya qilinadigan tillar.",
}

LESSONS = [
    {
        "id": "20.1",
        "title": "JavaScript'ga kirish",
        "body": [
            ('h', 'JavaScript nima?'),
            ('p', "Dastlab JavaScript «veb-sahifalarni jonli qilish» uchun yaratilgan. Bu tilda yozilgan dasturlar **skriptlar** (scripts) deyiladi. Ular HTML ichiga joylashtirilib, sahifa yuklanganda avtomatik bajariladi."),
            ('p', "Skriptlar oddiy matn sifatida tarqatiladi va bajariladi — ishga tushirish uchun maxsus tayyorgarlik yoki **kompilyatsiya** kerak emas. Aynan shu narsa JavaScript'ni nomi o'xshash boshqa til — **Java**'dan ajratib turadi."),
            ("code", {
                "code": '''// Bu — skript. Oddiy matn, kompilyatsiyasiz ishga tushadi.
console.log("Salom! Men JavaScript skriptiman.");
console.log("2 + 2 =", 2 + 2);''',
                "out": '''Salom! Men JavaScript skriptiman.
2 + 2 = 4''',
            }),
            ('life', "Oshxona retsepti: uni o'qib, qadamma-qadam bajarasiz — oldindan «tayyorlash» shart emas. Skript ham shunday: dvigatel matnni o'qib, darhol bajaradi."),

            ('h', 'Nega «JavaScript»?'),
            ('p', "JavaScript yaratilganda uning nomi **«LiveScript»** edi. Lekin o'sha paytda **Java** tili juda mashhur bo'lgani uchun, yangi tilni Java'ning «kichik ukasi» sifatida taqdim etish foydali deb qaror qilingan — shundan «JavaScript» nomi qoldi."),
            ('p', "Vaqt o'tib JavaScript **ECMAScript** deb ataladigan o'z spetsifikatsiyasiga ega mustaqil tilga aylandi va endi Java bilan hech qanday aloqasi yo'q."),
            ("code", {
                "code": '''const name = "JavaScript";
let greet = (who) => `Salom, ${who}!`;   // shablon satr va strelka funksiya
console.log(greet(name));

console.log([1, 2, 3].includes(2));      // massivda bormi?
console.log("Java" === "JavaScript");    // false — ular turli tillar''',
                "out": '''Salom, JavaScript!
true
false''',
            }),

            ('h', 'JavaScript dvigatellari'),
            ('p', "Bugun JavaScript nafaqat brauzerda, balki serverda yoki **JavaScript dvigateli** bor istalgan qurilmada ishlay oladi. Brauzerning o'z dvigateli bor — uni ba'zan «JavaScript virtual mashinasi» ham deyishadi."),
            ('table', [
                ['Dvigatel', 'Qayerda'],
                ['`V8`', 'Chrome, Edge, Opera'],
                ['`SpiderMonkey`', 'Firefox'],
                ['`JavaScriptCore`', 'Safari'],
            ]),
            ('p', "Bu nomlarni bilish foydali: maqolalarda ko'p uchraydi. Masalan «X imkoniyatini V8 qo'llab-quvvatlaydi» deyilsa, bu katta ehtimol bilan Chrome, Edge va Opera'da ishlaydi degani."),
            ("code", {
                "code": '''const engines = { Chrome: "V8", Edge: "V8", Opera: "V8", Firefox: "SpiderMonkey", Safari: "JavaScriptCore" };

for (const [brauzer, dvigatel] of Object.entries(engines)) {
  console.log(brauzer, "→", dvigatel);
}''',
                "out": '''Chrome → V8
Edge → V8
Opera → V8
Firefox → SpiderMonkey
Safari → JavaScriptCore''',
            }),

            ('h', 'Dvigatellar qanday ishlaydi?'),
            ('p', "Dvigatellar murakkab, lekin asosini tushunish oson. Dvigatel skript bilan uch bosqichda ishlaydi:"),
            ('steps', [
                "**Parse** — skript matnini o'qiydi va tahlil qiladi;",
                "**Kompilyatsiya** — uni mashina tiliga aylantiradi;",
                "**Bajarish** — mashina kodi ishga tushadi (ancha tez) va ishlash paytida yana optimallashtiriladi.",
            ]),
            ('p', "Muhim nuqta: dvigatel avval **butun** skriptni o'qiydi. Agar biror joyda sintaksis xatosi bo'lsa — skript umuman ishlamaydi, hatto xatodan **oldingi** qatorlar ham bajarilmaydi."),
            ("code", {
                "run": False,
                "code": '''console.log("1-qator");  // bu ham chiqmaydi!
let x = ;                // sintaksis xatosi: butun skript o'qilmaydi''',
                "out": "SyntaxError: Unexpected token ';'",
            }),
            ('warn', "Sintaksis xatosi — bu **parse** bosqichidagi xato. U butun skriptni to'xtatadi, shuning uchun «birinchi qator chiqib, keyin xato bo'lsin» degani ishlamaydi."),

            ('h', 'Brauzerda JavaScript nimalarni qila oladi?'),
            ('p', "Zamonaviy JavaScript — «xavfsiz» til: u xotira yoki protsessorga past darajada murojaat qilmaydi, chunki dastlab brauzerlar uchun yaratilgan. Imkoniyatlari ishlayotgan **muhit**ga bog'liq. Brauzerda JavaScript sahifani boshqaradi: yangi HTML qo'shadi, mavjud mazmun va stillarni o'zgartiradi, foydalanuvchi harakatlariga javob beradi, serverga so'rov yuboradi, ma'lumotni mijozda saqlaydi."),
            ("code", {
                "files": {'index.html': '''<h1 id="sarlavha">Mening birinchi sahifam</h1>
<p id="matn">Oddiy matn.</p>'''},
                "code": '''// Brauzerda JS sahifani o'qiydi va o'zgartiradi:
const h = document.querySelector("#sarlavha");
console.log("Avvalgi:", h.textContent);

h.textContent = "JavaScript o'zgartirdi!";
console.log("Yangi:", h.textContent);

document.querySelector("#matn").style.color = "red";
console.log("Rang:", document.querySelector("#matn").style.color);''',
                "out": '''Avvalgi: Mening birinchi sahifam
Yangi: JavaScript o'zgartirdi!
Rang: red''',
            }),

            ('h', 'Brauzerda JavaScript nimalarni qila OLMAYDI?'),
            ('p', "Brauzerdagi imkoniyatlar foydalanuvchi xavfsizligi uchun **cheklangan** — insofsiz sahifa shaxsiy ma'lumotga zarar yetkazmasin. Veb-sahifadagi JavaScript qattiq diskdagi ixtiyoriy fayllarni o'qiy/yoza olmaydi, dasturlarni ishga tushira olmaydi, OT funksiyalariga to'g'ridan murojaat qilolmaydi."),
            ('list', [
                "Fayl va kamera/mikrofon — faqat foydalanuvchi **aniq ruxsat** berganda va cheklangan tarzda;",
                "Turli tab/oynalar bir-birini ko'ra olmaydi, agar ular **turli saytlardan** bo'lsa (boshqa domen, protokol yoki port) — bu **Same Origin Policy** (bir xil manba siyosati);",
                "Boshqa domendan ma'lumot olish — faqat o'sha tomon HTTP-sarlavhalarda rozilik bersa.",
            ]),
            ("code", {
                "files": {'index.html': '''<p>Sahifa</p>'''},
                "code": '''// Brauzerda "xavfli" imkoniyatlar yo'q:
console.log("require:", typeof require);   // fayl modullari yo'q
console.log("process:", typeof process);   // OT jarayoni yo'q
// Node.js (serverda) esa bular mavjud bo'lardi.''',
                "out": '''require: undefined
process: undefined''',
            }),

            ('h', "JavaScript'ni nima alohida qiladi?"),
            ('p', "JavaScript'ning kamida uch kuchli tomoni bor, va ularni **bitta** brauzer texnologiyasida birlashtirgani uni noyob qiladi:"),
            ('list', [
                "HTML/CSS bilan **to'liq integratsiya**;",
                "oddiy narsalar **oddiy** bajariladi;",
                "barcha asosiy brauzerlar qo'llab-quvvatlaydi va **standart holatda yoqilgan**.",
            ]),
            ('p', "Shuning uchun JavaScript — brauzerda interfeys yaratishning eng keng tarqalgan vositasi. Bundan tashqari u serverda, mobil va desktop ilovalarda ham ishlaydi."),

            ('h', "JavaScript «ustidagi» tillar"),
            ('p', "JavaScript sintaksisi hammaning ehtiyojiga mos kelmaydi. Shuning uchun brauzerda ishga tushishdan oldin JavaScript'ga **transpilyatsiya** (aylantirish) qilinadigan tillar paydo bo'ldi — dasturchi boshqa tilda yozadi, kod esa «parda ortida» JavaScript'ga aylanadi."),
            ('table', [
                ['Til', 'Nimasi bilan'],
                ['`TypeScript`', "Qat'iy tiplashtirish (Microsoft)"],
                ['`CoffeeScript`', "Qisqa, ixcham sintaksis"],
                ['`Flow`', "Tiplashtirish (Facebook)"],
                ['`Dart`, `Brython`', "Alohida til / Python → JS"],
            ]),
            ("code", {
                "code": '''// TypeScript'da turlar bilan yoziladi, lekin brauzer uchun oddiy JS'ga aylanadi:
function add(a, b) {
  return a + b;
}
console.log(add(2, 3));     // 5 — sonlar
console.log(add("2", 3));   // "23" — JS turlarni tekshirmaydi''',
                "out": '''5
23''',
            }),
            ('p', "Shu tillardan birini ishlatsak ham, nima qilayotganimizni tushunish uchun avval **JavaScript**'ni bilishimiz kerak."),

            ('summary', [
                "JavaScript dastlab brauzer uchun yaratilgan, hozir serverda ham ishlaydi.",
                "Skriptlar kompilyatsiyasiz, oddiy matn sifatida bajariladi; Java — boshqa til.",
                "Spetsifikatsiyasi — **ECMAScript**; dvigatellar: V8, SpiderMonkey, JavaScriptCore.",
                "Brauzerda sahifani boshqaradi, lekin xavfsizlik uchun fayl/OT imkoniyatlari cheklangan.",
                "TypeScript kabi tillar JavaScript'ga transpilyatsiya qilinadi.",
            ]),
        ],
        "exercises": [
            ("JavaScript'da yozilgan dasturlar nima deyiladi?", ['skript', 'skriptlar']),
            ("JavaScript spetsifikatsiyasining nomi?", ['ECMAScript']),
            ("Chrome, Edge va Opera ishlatadigan dvigatel nomi?", ['V8']),
            ("Firefox'ning dvigateli nomi?", ['SpiderMonkey']),
            ("Microsoft yaratgan, qat'iy tiplashtirishli JS «ustidagi» til?", ['TypeScript']),
        ],
        "quiz": [
            ('JavaScript dastlab nima uchun yaratilgan?', ['Veb-sahifalarni «jonli» qilish uchun', 'Operatsion tizimlar yozish uchun', "Ma'lumotlar bazalari uchun", "Mobil o'yinlar uchun"], "Veb-sahifalarni jonli qilish."),
            ("JavaScript'da yozilgan dasturlar qanday ataladi?", ['Skriptlar', 'Appletlar', 'Modullar', 'Binarlar'], "Skript — oddiy matn."),
            ('Skriptni ishga tushirish uchun kompilyatsiya kerakmi?', ["Yo'q — oddiy matn sifatida bajariladi", 'Ha, har doim', 'Faqat serverda', 'Faqat Java bilan'], "Kompilyatsiyasiz."),
            ("JavaScript'ning dastlabki nomi?", ['LiveScript', 'JScript', 'ECMAScript', 'Mocha++'], "LiveScript edi."),
            ("JavaScript'ning spetsifikatsiyasi nomi?", ['ECMAScript', 'JavaSpec', 'W3Script', 'JSON'], "ECMAScript."),
            ('V8 dvigateli qaysi brauzerlarda?', ['Chrome, Edge, Opera', 'Firefox', 'Safari', 'Internet Explorer'], "V8 — Chrome/Edge/Opera."),
            ('Sintaksis xatosi bo\'lsa nima bo\'ladi?', ['Butun skript ishlamaydi — xatodan oldingi qatorlar ham', 'Faqat xatoli qator tashlanadi', 'Xato e\'tiborsiz qoladi', 'Skript sekinlashadi'], "Parse bosqichida to'xtaydi."),
            ('Brauzerdagi JavaScript nima qila OLMAYDI?', ["Diskdagi ixtiyoriy faylni ruxsatsiz o'qish", 'Sahifa HTML\'ini o\'zgartirish', 'Serverga so\'rov yuborish', 'Foydalanuvchiga xabar ko\'rsatish'], "Xavfsizlik cheklovi."),
        ],
    },
]

HOMEWORK = [
    "1) Oddiy skript yozing: ismingizni o'zgaruvchiga saqlab, `console.log` bilan «Salom, <ism>!» chiqaring.",
    "2) `Object.entries` yordamida brauzer→dvigatel jadvalini aylanib chiqib, har birini chop eting.",
    "3) Same Origin Policy nima ekanini 2-3 gap bilan o'z so'zingiz bilan yozing.",
]

EXTRA = [
    ('JavaScript bugun qayerda ishlay oladi?', ['Brauzer, server va dvigateli bor istalgan qurilmada', 'Faqat brauzerda', 'Faqat Java mashinasida', "Faqat Windows'da"], "Hamma joyda."),
    ('Brauzer dvigatelining boshqa nomi?', ['JavaScript virtual mashinasi', 'Java kompilyatori', 'Brauzer serveri', 'DOM'], "Virtual mashina."),
    ('Dvigatel bosqichlari tartibi?', ['Parse → kompilyatsiya → bajarish', 'Bajarish → parse → kompilyatsiya', 'Kompilyatsiya → parse → bajarish', 'Parse → bajarish'], "Avval o'qiydi."),
    ("JavaScript'ga transpilyatsiya qilinadigan til?", ['TypeScript', 'HTML', 'SQL', 'CSS'], "TS → JS."),
    ('Same Origin Policy nimani taqiqlaydi?', ['Boshqa saytdagi tab ma\'lumotiga ruxsatsiz kirishni', 'Sahifani o\'zgartirishni', 'console.log ni', 'Funksiya yozishni'], "Manba himoyasi."),
]
