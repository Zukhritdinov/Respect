"""22-mavzu: Dasturchi konsoli (eski interaktiv mavzudan ko'chirilgan).

STYLE = 2. Manba: kursning o'z eski mavzusi (js-runtime.js). Misollar Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 22,
    "group": "Fundamental",
    "title": "Dasturchi konsoli",
    "emoji": "📘",
    "description": "Brauzerning dasturchi vositalari (DevTools): ularni ochish (F12, Cmd+Opt+J), konsolda xatolarni o'qish, buyruqlarni bajarish va console metodlari.",
}

LESSONS = [
    {
        "id": "22.1",
        "title": "Dasturchi konsoli",
        "body": [
            ('h', 'Xatolar va dasturchi vositalari'),
            ('p', "Kod xatolarga moyil — siz ham, albatta, xato qilasiz (siz robot emas, insonsiz). Lekin standart holatda brauzerda xatolar **ko'rinmaydi**: biror narsa buzilsa, nima noto'g'ri bo'lganini ko'rmaymiz va tuzata olmaymiz."),
            ('p', "Shuning uchun brauzerga **«Dasturchi vositalari»** (Developer tools, qisqacha **devtools**) o'rnatilgan. Chrome va Firefox dasturchilar sevgisini ko'p jihatdan aynan ajoyib devtools tufayli qozongan."),
            ("code", {
                "run": False,
                "code": '''let total = 10;
console.log("Hisob boshlandi");

let result = totl + 5;   // xato: "totl" e'lon qilinmagan (total bo'lishi kerak edi)
console.log("Natija:", result);  // bu qatorga yetib kelinmaydi''',
                "out": '''Hisob boshlandi
❌ Uncaught ReferenceError: totl is not defined''',
            }),
            ('p', "Oddiy foydalanuvchi sahifada hech narsa sezmaydi — xato faqat **dasturchi konsolida** ko'rinadi."),

            ('h', 'DevTools ni ochish'),
            ('p', "DevTools'ni ochib, standart holatda **Console** (konsol) tabi ochiladi. U yerda qizil rangdagi xato xabarlari, xato yuz bergan fayl va qator raqami (`bug.html:12` kabi havola), hamda ko'k `>` belgili **buyruq satri** bo'ladi."),
            ('table', [
                ['Klavish', 'Qayerda'],
                ['`F12`', 'Windows / Linux — Chrome, Firefox, Edge'],
                ['`Cmd+Opt+J`', 'Mac — Chrome (darhol Console tabi)'],
                ['`Cmd+Opt+C`', "Mac — Safari (avval «Develop» menyusini yoqing)"],
            ]),
            ("code", {
                "run": False,
                "code": '''console.log("Skript ishga tushdi");

lalala;   // noma'lum buyruq''',
                "out": '''Skript ishga tushdi
❌ Uncaught ReferenceError: lalala is not defined   (bug.html:12)''',
            }),
            ('p', "Qizil xato — skriptda noma'lum `lalala` buyrug'i borligini bildiradi; yonidagi `bug.html:12` — xato yuz bergan fayl va qator raqamiga havola."),

            ('h', "Buyruq satri va ko'p qatorli kiritish"),
            ('p', "Ko'k `>` belgisi — **buyruq satri**: unda JavaScript yozib, **Enter** bilan ishga tushirasiz. Uzunroq kod uchun **Shift+Enter** bilan yangi qatorga o'tiladi (Enter esa butun kodni bajaradi)."),
            ("code", {
                "code": '''function greet(name) {
  return "Salom, " + name + "!";
}

console.log(greet("Ali"));
console.log(greet("Vali"));''',
                "out": '''Salom, Ali!
Salom, Vali!''',
            }),
            ('tip', "Konsol ifodaning **qiymatini** ham ko'rsatadi: `2 + 2` yozib Enter bossangiz, `4` qaytaradi. Bu tez tekshirish uchun qulay."),

            ('h', 'Konsol metodlari'),
            ('p', "Konsolga chiqarishning bir necha usuli bor — har birining o'z ko'rinishi:"),
            ('list', [
                "`console.log` — oddiy xabar;",
                "`console.info` — ma'lumot uchun xabar;",
                "`console.warn` — ogohlantirish (sariq);",
                "`console.error` — xato (qizil);",
                "`console.table` — massiv yoki obyektni **jadval** ko'rinishida.",
            ]),
            ("code", {
                "code": '''let users = [
  { name: "Ali", age: 20 },
  { name: "Vali", age: 25 }
];

console.log("Jami foydalanuvchi:", users.length);
for (let u of users) {
  console.log(u.name + " - " + u.age + " yosh");
}''',
                "out": '''Jami foydalanuvchi: 2
Ali - 20 yosh
Vali - 25 yosh''',
            }),
            ('tip', "Haqiqiy brauzerda `console.table(users)` bu massivni chiroyli **jadval** qilib ko'rsatadi — foydalanuvchilar ro'yxatini tekshirishda juda qulay."),

            ('h', "Muharrir konsoli va haqiqiy konsol"),
            ('p', "Bu kursdagi kod muharriri natijalarni o'zining «Natija» panelida ko'rsatadi. Lekin `window.console` — brauzerning **haqiqiy** konsoli. Kodni ishga tushirib, **F12** bilan xabarni haqiqiy DevTools'da ham ko'rishingiz mumkin."),
            ("code", {
                "code": '''let user = { name: "John", age: 30, skills: ["html", "css"] };

console.log(user);          // obyektni butunligicha ko'rish
console.log(user.skills);   // massiv qiymatini tekshirish
console.log(typeof user.age);''',
                "out": '''{ name: 'John', age: 30, skills: [ 'html', 'css' ] }
[ 'html', 'css' ]
number''',
            }),

            ('summary', [
                "Standart holatda xatolar foydalanuvchiga ko'rinmaydi — ularni **DevTools** konsolida ko'ramiz.",
                "Ochish: **F12** (Windows/Linux), **Cmd+Opt+J** (Mac Chrome), **Cmd+Opt+C** (Mac Safari).",
                "Konsolda: qizil xato + fayl:qator havolasi + ko'k `>` buyruq satri.",
                "Konsolda **Enter** bajaradi, **Shift+Enter** yangi qator qo'shadi.",
                "`console.log/info/warn/error/table` — turli ko'rinishda chiqarish.",
            ]),
        ],
        "exercises": [
            ("Brauzer dasturchi vositalarining qisqa nomi?", ['devtools', 'DevTools']),
            ("Windows'da DevTools'ni ochadigan klavish?", ['F12']),
            ("Konsolda kodni bajaradigan klavish?", ['Enter']),
            ("Konsolda bajarmay yangi qatorga o'tish (ikki so'z)?", ['Shift+Enter', 'shift enter']),
            ("Massivni jadval ko'rinishida chiqaradigan console metodi?", ['console.table', 'table']),
        ],
        "quiz": [
            ('Standart holatda brauzer JS xatolarini foydalanuvchiga ko\'rsatadimi?', ["Yo'q — xatolar ko'rinmaydi", 'Ha, qizil oynada', 'Ha, sahifa tepasida', "Faqat Firefox'da"], "Faqat DevTools'da."),
            ('«Devtools» nima?', ["Brauzerga o'rnatilgan dasturchi vositalari", "Alohida o'rnatiladigan dastur", 'JavaScript kutubxonasi', 'Antivirus'], "Brauzer ichida."),
            ("Windows'da DevTools'ni ochish klavishi?", ['F12', 'F1', 'F5', 'Esc'], "F12."),
            ("Mac'dagi Chrome'da konsol qanday ochiladi?", ['Cmd+Opt+J', 'Cmd+Opt+C', 'Cmd+Shift+N', 'Ctrl+F12'], "Cmd+Opt+J."),
            ('DevTools ochilganda Chrome standart qaysi tabni ochadi?', ['Console', 'Elements', 'Network', 'Sources'], "Konsol."),
            ('Konsoldagi xato xabari qaysi rangda?', ['Qizil', 'Yashil', "Ko'k", 'Sariq'], "Qizil."),
            ('Konsolda kodni bajarish klavishi?', ['Enter', 'Shift+Enter', 'Tab', 'Space'], "Enter bajaradi."),
            ("Konsolda bajarmasdan yangi qatorga o'tish?", ['Shift+Enter', 'Enter', 'Ctrl+Z', 'Alt+Enter'], "Shift+Enter."),
        ],
    },
]

HOMEWORK = [
    "1) Istalgan sahifani oching, F12 bosing va Console tabini toping.",
    "2) Konsol buyruq satriga `2 + 2` yozib Enter bosing — natija chiqishini ko'ring.",
    "3) `console.log`, `console.warn`, `console.error` ni konsolda sinab, ranglar farqini kuzating.",
]

EXTRA = [
    ("Mac'dagi Safari'da konsol qaysi klavish bilan ochiladi?", ['Cmd+Opt+C', 'Cmd+Opt+J', 'F12', 'Cmd+S'], "Avval Develop menyusi."),
    ('Ogohlantirish (sariq) chiqaradigan metod?', ['console.warn', 'console.log', 'console.info', 'console.table'], "warn — sariq."),
    ("`bug.html:12` nimani bildiradi?", ['Xato yuz bergan fayl va qator', 'Xatolar soni', 'Vaqt', 'Versiya'], "Fayl:qator."),
    ("Haqiqiy brauzer konsoli obyekti nomi?", ['window.console', 'document.console', 'browser.log', 'devtools'], "window.console."),
    ('Obyektni jadval qilib ko\'rsatadigan metod?', ['console.table', 'console.dir', 'console.group', 'console.count'], "table."),
]
