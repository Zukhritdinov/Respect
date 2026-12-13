"""39-mavzu: Strelkali funksiyalar, asoslar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 39,
    "group": "Fundamental",
    "title": "Strelkali funksiyalar, asoslar",
    "emoji": "🏹",
    "description": "Funksiya yaratishning eng qisqa sintaksisi — strelkali funksiyalar: (a, b) => a + b, bitta parametrda qavssiz yozuv, parametrsiz () =>, ko'p qatorli tana va return.",
}

LESSONS = [
    {
        "id": "39.1",
        "title": "Strelkali funksiyalar, asoslar",
        "body": [
            ('h', 'Strelkali funksiyalar'),
            ('p', "Funksiya yaratishning eng ixcham sintaksisi — **strelkali funksiya** (arrow function): `let func = (arg1, arg2, ...) => expression;`. Bu argumentlarni olib, o'ng tomondagi **ifodani hisoblab natijani qaytaradिgan** funksiya yaratadि. Ya'ni bu quyidagining qisqa shakli:"),
            ("code", {
                "code": '''let sum = (a, b) => a + b;

// xuddi shunga teng:
// let sum = function(a, b) { return a + b; };

console.log(sum(1, 2));   // 3''',
                "out": "3",
            }),

            ('h', 'Bitta argument va argumentsिz'),
            ('p', "Argument **bitta** bo'lsa, qavslarni tushirib qoldirish mumkin: `n => n * 2`. Argumentlar **yo'q** bo'lsa, qavslar bo'sh, lekin **majburiy**: `() => ...`."),
            ("code", {
                "code": '''let double = n => n * 2;        // bitta argument - qavssiz
console.log(double(3));          // 6

let sayHi = () => "Salom!";      // argumentsiz - bo'sh qavs majburiy
console.log(sayHi());            // Salom!''',
                "out": '''6
Salom!''',
            }),

            ('h', "Ko'p qatorli tana va return"),
            ('p', "Murakkabroq funksiya uchun tananı **figurali qavslarga** oling. Muhim farq: `{}` ichida qiymat qaytarish uchun **`return`** ni **aniq** yozish kerak. Tez-tez uchraydigan **tuzoq**: `{}` qo'yib, `return` ni unutish — unda funksiya `undefined` qaytaradি."),
            ("code", {
                "code": '''let sum = (a, b) => {       // ko'p qatorli tana
  let result = a + b;
  return result;            // {} bilan - return majburiy
};
console.log(sum(1, 2));     // 3

let broken = (a, b) => { a + b };   // return yo'q!
console.log(broken(1, 2));  // undefined''',
                "out": '''3
undefined''',
            }),

            ('h', "Callback'lar uchun qulay"),
            ('p', "Strelkali funksiyalar **callback**lar va oddiy bir qatorli amallar uchun juda qulay — kam yozib, aniq ifodalaydी:"),
            ("code", {
                "code": '''function calc(a, b, op) {
  return op(a, b);
}

console.log(calc(6, 3, (x, y) => x * y));   // 18
console.log(calc(6, 3, (x, y) => x - y));   // 3

let describe = (name, age) => {
  return name + ", " + age + " yosh";
};
console.log(describe("Ali", 20));           // Ali, 20 yosh''',
                "out": '''18
3
Ali, 20 yosh''',
            }),
            ('idea', "Strelkali funksiyalarning yana bir muhim xususiyati bor — ularda **o'z `this`** yo'q (keyingi, ilg'orroq mavzularda). Hozircha ulardan oddiy amallar va callback'lar uchun foydalanamiz."),

            ('summary', [
                "`(...args) => expression` — ifodani hisoblab **qaytaradi** (`return`siz).",
                "Bitta argument — qavssiz (`n => n*2`); argumentsiz — bo'sh qavs `() =>`.",
                "Figurali qavs `{}` bilan — bir nechta instruksiya, lekin `return` **majburiy**.",
                "`{}` qo'yib `return` unutsa — natija `undefined`.",
                "Callback va bir qatorli amallar uchun ideal.",
            ]),
        ],
        "exercises": [
            ("Strelkali funksiya belgisi?", ['=>']),
            ("`n => n * 2` necha argument oladी?", ['1', 'bitta']),
            ("Argumentsiz strelkali funksiya qanday yoziladi?", ['() =>', '()=>']),
            ("`{}` bilan qiymat qaytarish uchun nima kerak?", ['return']),
            ("`(a, b) => { a + b }` natijasi?", ['undefined']),
        ],
        "quiz": [
            ("`(a, b) => a + b` nima qiladي?", ['Ifodani hisoblab qaytaradी', 'Hech narsa', 'undefined qaytaradी', 'Xato'], "Qisqa funksiya."),
            ("Bitta argument bo'lsa qavs?", ['Tushirib qoldirsa bo\'ladि', 'Majburiy', 'Ikki marta', 'Kvadrat qavs'], "n => ..."),
            ("Argumentsiz strelkali funksiya?", ['() => ...', '=> ...', 'func => ...', 'Mumkin emas'], "Bo'sh qavs majburiy."),
            ("`{}` bilan qiymat qaytarish?", ['return majburiy', 'Avtomatik qaytadი', 'Mumkin emas', 'undefined doim'], "return."),
            ("`(a,b) => { a+b }` natijasi?", ['undefined', 'a+b', 'Xato', 'null'], "return yo'q."),
            ("`let f = x => x * x; f(5)` natijasi?", ['25', '10', '5', 'undefined'], "Kvadrat."),
            ("Strelkali funksiya nimaga qulay?", ['Callback va bir qatorli amallar', 'Faqat klasslar', 'Faqat global', 'Hech narsa'], "Qisqa."),
            ("Strelkali funksiyada `this`?", ["O'z this'i yo'q", 'Doim window', 'Doim undefined', 'Majburiy'], "Keyingi mavzular."),
        ],
    },
]

HOMEWORK = [
    "1) `(a, b) => a + b` ni to'liq Function Expression shaklida ham yozing.",
    "2) Bitta argumentli `double = n => n * 2` yozib, uch qiymat bilan sinang.",
    "3) `{}` va `return` bilan ko'p qatorli strelkali funksiya yozib, `return` siz versiyasini ham sinab, `undefined` ni ko'ring.",
]

EXTRA = [
    ("`() => 5` natijasi chaqirilganda?", ['5', 'undefined', '()', 'Xato'], "Ifoda qaytadि."),
    ("`n => n + 1` da qavs?", ['Shart emas (bitta arg)', 'Majburiy', 'Kvadrat', 'Ikki'], "Bitta arg."),
    ("Ko'p qatorli strelkada `return` unutsa?", ['undefined', 'Xato', 'Avtomatik qaytadი', 'null'], "undefined."),
    ("Strelkali funksiya — qaysი ning qisqa shakli?", ['Function Expression', 'Function Declaration', 'Klass', 'Obyekt'], "Expression."),
    ("`(x, y) => x > y` nima qaytaradी?", ['Boolean', 'Son', 'Satr', 'undefined'], "Taqqoslash."),
]
