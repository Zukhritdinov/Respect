"""44-mavzu: Ninja-kod (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 44,
    "group": "Fundamental",
    "title": "Ninja-kod",
    "emoji": "🥷",
    "description": "Ironiya bilan: qadimgi «ustozlar» maslahatlari — kodni chalkashtirish san'ati. Har bir «maslahat»ni o'qing va aksini qiling: tushunarli nomlar, aniq funksiyalar, kutilmagan qo'shimcha ta'sirlarsiz kod.",
}

LESSONS = [
    {
        "id": "44.1",
        "title": "Ninja-kod",
        "body": [
            ('warn', "**Ehtiyot bo'ling, ironiya!** Bu darsdagi «maslahatlar» — qanday qilib **yozmaslik** kerakligi haqida. Har birini o'qib, **aksini** qiling."),
            ('p', "O'tmishdagi «ninja»-dasturchilar bu hiylalarni kodni chalkashtirish va o'zlaridan keyin uni qo'llab-quvvatlaydiganlarni qiynash uchun ishlatishgan. Ishga olishda tekshiruvchilar nomzodlar kodida ularni sinchiklab qidirishadi."),

            ('h', 'Qisqalik — iste\'dod singlisi (!)'),
            ('p', "«Ninja»: «tushunarli» emas, **«qisqaroq»** yozing — qancha ichma-ich `?` bo'lsa, shuncha «aqlli». **Aslida**: ichma-ich `? :` o'rniga oddiy `if..else` — kod o'qiladi."),
            ("code", {
                "code": '''let len = 10, i = -3;

// 🥷 Ninja: buni tushunish uchun qancha vaqt ketadi?
i = i ? i < 0 ? Math.max(0, len + i) : i : 0;
console.log(i);   // 7

// 🧑‍💻 Toza: xuddi shu, tushunarli shaklda
let index = -3;
if (!index) index = 0;
else if (index < 0) index = Math.max(0, len + index);
console.log(index);   // 7''',
                "out": '''7
7''',
            }),

            ('h', "Bir harfli nomlar, qisqartmalar, abstrakt nomlar"),
            ('p', "«Ninja»: o'zgaruvchilarni `a`, `b`, `data`, `value`, `data1` deb nomlang; `list`→`lst`, `userAgent`→`ua`; `data` va `date` kabi **o'xshash** nomlar qo'yib diqqatni sinang. **Aslida**: nom o'zi nimani saqlashni aytsin — `price`, `userName`, `registeredAt`."),
            ("code", {
                "code": '''// 🥷 Ninja: abstrakt + o'xshash nomlar
let data = "Ali", data1 = 25, date = "2026-10-04";

// 🧑‍💻 Toza: nom o'zi tushuntiradi
let userName = "Ali";
let userAge = 25;
let registeredAt = "2026-10-04";

console.log(data, userName);   // Ali Ali''',
                "out": "Ali Ali",
            }),

            ('h', 'Ayyor sinonimlar va nomlarni qayta ishlatish'),
            ('p', "«Ninja»: bir xil amal uchun turli so'z (`display..`, `show..`, `render..`), turli amal uchun bir xil so'z (`printPage`, `printText`); o'zgaruvchiga funksiya o'rtasida **sezdirmay** yangi qiymat yozib qo'ying. **Aslida**: bir amal — bir prefiks; yangi qiymat — **yangi nom**."),
            ("code", {
                "code": '''function clone(x) { return x + " (nusxa)"; }

// 🥷 Ninja: elem sezdirmay almashtirildi
function ninjaFn(elem) {
  console.log("1-qism:", elem);
  elem = clone(elem);            // tuzoq!
  console.log("2-qism:", elem);  // endi bu nusxa
}
ninjaFn("tugma");

// 🧑‍💻 Toza: yangi qiymat - yangi nom
function cleanFn(elem) {
  let elemCopy = clone(elem);
  console.log(elem, "|", elemCopy);
}
cleanFn("tugma");''',
                "out": '''1-qism: tugma
2-qism: tugma (nusxa)
tugma | tugma (nusxa)''',
            }),

            ('h', 'Diqqat… Sur-pri-iz! (qo\'shimcha ta\'sirlar)'),
            ('p', "«Ninja»: nomi «hech narsa o'zgartirmayman» degan funksiya (`is..`, `check..`, `find..`) ichida yashirin **qo'shimcha ta'sir** qilsin va `true/false` o'rniga **obyekt** qaytarسin. **Aslida**: `is..`/`check..` faqat tekshirsin va **boolean** qaytarsin. (Quyida obyekt doim truthy bo'lgani uchun `if` noto'g'ri ishladi.)"),
            ("code", {
                "code": '''let log = "";
// 🥷 Ninja: yashirin ta'sir + obyekt qaytaradi
function checkPermission(age) {
  log += "tekshirildi;";            // kutilmagan ta'sir
  return { ok: age >= 18 };         // true/false emas!
}
if (checkPermission(10)) console.log("Ruxsat?!"); // obyekt truthy - xato
console.log(log);

// 🧑‍💻 Toza: faqat tekshiradi, boolean qaytaradi
function isAdult(age) { return age >= 18; }
console.log(isAdult(10));   // false''',
                "out": '''Ruxsat?!
tekshirildi;
false''',
            }),

            ('idea', "**Kuchli funksiyalar?** «Ninja» `validateEmail` ni tekshirish bilan birga xabar chiqarib, qayta so'rasin der. **Aslida**: **bitta funksiya — bitta amal**. `isValidEmail` faqat tekshirsin — shunda uni boshqa joyda ham qayta ishlatish oson."),
            ("code", {
                "code": '''// 🧑‍💻 Toza: faqat tekshiradi - qayta ishlatish oson
function isValidEmail(email) {
  return email.includes("@");
}
console.log(isValidEmail("ali@mail.uz"), isValidEmail("ali"));''',
                "out": "true false",
            }),

            ('summary', [
                "Har «ninja maslahati»ning **aksini** qiling.",
                "Nomlar **tushunarli** bo'lsin: `price`, `userName` — `a`, `data1` emas.",
                "Bir amal — bir nom; yangi qiymat — **yangi nom** (sezdirmay almashtirmang).",
                "`is..`/`check..` faqat tekshirsin, **boolean** qaytarsin, ta'sirsiz.",
                "**Bitta funksiya — bitta amal**; kutilmagan qo'shimcha ish yo'q.",
            ]),
        ],
        "exercises": [
            ("Ichma-ich `? :` o'rniga nima ishlatgan o'qiladi?", ['if..else', 'if else', 'if']),
            ("Yaxshi nom qanday bo'lishi kerak? (qisqa)", ["tushunarli", "ma'noli", 'aniq']),
            ("`is..` funksiya nima qaytarishi kerak?", ['boolean', 'true/false', 'true yoki false']),
            ("Bitta funksiya nechta asosiy amal qilsin?", ['1', 'bitta', 'bir']),
            ("Yangi qiymat uchun nima qilamiz?", ['yangi nom', 'yangi o`zgaruvchi', 'yangi nom olamiz']),
        ],
        "quiz": [
            ("Ninja «qisqalik» maslahatiga nima qilamiz?", ['Aksini - tushunarli yozamiz', 'Amal qilamiz', 'Qisqartiramiz', 'E\'tiborsiz'], "Ironiya."),
            ("`data`, `data1`, `value` nomlari qanday?", ['Yomon - abstrakt', 'Yaxshi', 'Ideal', 'Tavsiya etiladी'], "Ma'nosiz."),
            ("`date` va `data` nomlari nima uchun yomon?", ['O\'xshash - chalkash', 'Qisqa', 'Uzun', 'Yaxshi'], "Harf xatosi."),
            ("O'zgaruvchini sezdirmay almashtirish?", ['Yomon - tuzoq', 'Yaxshi', 'Tavsiya etiladी', 'Zarur'], "Yangi nom oling."),
            ("`check..` ichida yashirin ta'sir — qanday?", ['Yomon', 'Yaxshi', 'Zarur', 'Ajoyib'], "Ta'sirsiz bo'lsin."),
            ("`if (checkPermission(10))` nega noto'g'ri ishladi?", ['Obyekt doim truthy', 'age kichik', 'Xato yo\'q', 'Funksiya yo\'q'], "Obyekt → true."),
            ("Bir amal uchun turli so'zlar (`show`/`render`)?", ['Yomon - chalkashtiradi', 'Yaxshi', 'Zarur', 'Tavsiya'], "Bir prefiks."),
            ("Bitta funksiyaga ko'p amal yuklash?", ['Yomon - qayta ishlatib bo\'lmaydi', 'Yaxshi', 'Kuchli', 'Zarur'], "Bir amal."),
        ],
    },
]

HOMEWORK = [
    "1) Ichma-ich `? :` li ifodani oddiy `if..else` ga aylanting.",
    "2) `a`, `b`, `data1` nomli o'zgaruvchilarni ma'noli nomlar bilan qayta nomlang.",
    "3) Ko'p amal qiladigan funksiyani ikki kichik funksiyaga bo'ling.",
]

EXTRA = [
    ("Ninja-kod darsi nima haqida?", ['Qanday yozMAslik kerak (ironiya)', 'Eng yaxshi uslub', 'Tezkor kod', 'Qisqa kod'], "Anti-namuna."),
    ("Sikl hisoblagichi uchun qaysi nom yaxshi?", ['i, j, k', 'x, y', 'data', 'a'], "Standart."),
    ("`validateEmail` xabar ham chiqarsa?", ['Yomon - qayta ishlatib bo\'lmaydi', 'Yaxshi', 'Kuchli', 'Zarur'], "Bitta amal."),
    ("Tashqi o'zgaruvchini lokal yopish?", ['Chalkashtirادi - tuzoq', 'Yaxshi', 'Zarur', 'Tavsiya'], "Nozik joy."),
    ("`is..`/`check..` qaytarishi kerak?", ['boolean', 'obyekt', 'massiv', 'string'], "true/false."),
]
