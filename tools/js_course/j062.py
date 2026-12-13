"""62-mavzu: O'rnatilgan prototiplar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 62,
    "group": "Chuqur",
    "title": "O'rnatilgan prototiplar",
    "emoji": "🧬",
    "description": "Barcha o'rnatilgan konstruktorlar «prototype» dan foydalanadi. {} ning toString i, massiv/funksiya/primitiv metodlari qaysi prototipda saqlanishi, o'rnatilgan prototiplarni o'zgartirish nega xavfli va polifillar qachon mustasno.",
}

LESSONS = [
    {
        "id": "62.1",
        "title": "O'rnatilgan prototiplar",
        "body": [
            ('h', 'Object.prototype — zanjir tepası'),
            ('p', "`{}` — `new Object()` ning qisqa yozuvı. **`Object`** — o'rnatilgan konstruktor, uning `Object.prototype` ı `toString`, `hasOwnProperty` kabı metodlarga ega. Shuning uchun bo'sh obyektda ham `toString` ishlaydı — u **`Object.prototype` dan** olinadı. Zanjirning **tepasıda** `Object.prototype.__proto__ === null`."),
            ("code", {
                "code": '''let obj = {};
console.log(String(obj));   // [object Object] (Object.prototype.toString)
console.log(obj.__proto__ === Object.prototype);              // true
console.log(obj.toString === Object.prototype.toString);      // true
console.log(Object.prototype.__proto__);                      // null''',
                "out": '''[object Object]
true
true
null''',
            }),

            ('h', 'Array, Function, Number — har biri o\'z prototipı'),
            ('p', "`Array`, `Function`, `Date`, `Number`... har birı metodlarini **o'z prototipıda** saqlaydı; ularning hamması oxirida **`Object.prototype`** ga boradı («hamma narsa obyektdan meros oladı»). Obyektning o'zıda faqat **ma'lumot** (massiv elementları, xususiyatlar)."),
            ("code", {
                "code": '''let arr = [1, 2, 3];
console.log(arr.__proto__ === Array.prototype);                 // true
console.log(arr.__proto__.__proto__ === Object.prototype);      // true
console.log(arr.__proto__.__proto__.__proto__);                 // null

function f() {}
console.log(f.__proto__ === Function.prototype);                // true''',
                "out": '''true
true
null
true''',
            }),

            ('h', 'Metodlar kesishishı'),
            ('p', "Prototiplardagı metodlar **kesishishı** mumkin: `Array.prototype` ning o'z `toString` ı bor (elementlarni vergul bilan qo'shadı). U zanjirda **yaqinroq**, shuning uchun massivda aynan u olinadı, `Object.prototype.toString` emas."),
            ("code", {
                "code": '''let arr = [1, 2, 3];
console.log(String(arr));   // 1,2,3 (Array.prototype.toString)
console.log(Array.prototype.hasOwnProperty("toString"));   // true
console.log(Object.prototype.toString.call(arr));          // [object Array]''',
                "out": '''1,2,3
true
[object Array]''',
            }),

            ('h', 'Primitivlar va o\'rama-obyektlar'),
            ('p', "Primitiv (`string`/`number`/`boolean`) xususiyatıga murojaat qilganda **vaqtinchalik o'rama-obyekt** yaratiladı — metodı `String.prototype`/`Number.prototype`/`Boolean.prototype` dan. **`null` va `undefined`** da o'rama yo'q — ularda metod ham yo'q."),
            ("code", {
                "code": '''console.log("abc".__proto__ === String.prototype);   // true
console.log((5).__proto__ === Number.prototype);      // true
console.log("abc".toUpperCase === String.prototype.toUpperCase);   // true

try { null.toString(); }
catch (e) { console.log(e.constructor.name); }        // TypeError''',
                "out": '''true
true
true
TypeError''',
            }),

            ('h', 'O\'rnatilgan prototiplarnı o\'zgartirιsh — polifillar'),
            ('p', "O'rnatilgan prototipga metod qo'shιsh **mumkin**, lekin **xavfli**: prototiplar global, ikki kutubxona bir nomnı qo'shsa — **konflikt**. **Yagona** ma'qul holat — **polifill**: standartda bor, lekin dvigatel hali qo'llab-quvvatlamaydıgan metodnı emulyatsiya qilιsh."),
            ("code", {
                "code": '''if (!String.prototype.repeatX) {           // polifill namunasi
  String.prototype.repeatX = function(n) {
    return new Array(n + 1).join(this);
  };
}
console.log("La".repeatX(3));   // LaLaLa''',
                "out": "LaLaLa",
            }),

            ('h', 'Prototipdan qarzga olιsh'),
            ('p', "O'rnatilgan metodnı **psevdomassiv** (indeksları va `length` i bor obyekt) ustida ishlatısh mumkin — `call` yoki nusxalash orqalı. Ko'p metod obyekt haqiqatan massiv ekanını tekshirmaydi, faqat indeks va `length` ni ishlatadı."),
            ("code", {
                "code": '''let obj = { 0: "Hello", 1: "world!", length: 2 };
obj.join = Array.prototype.join;
console.log(obj.join(","));   // Hello,world!

let obj2 = { 0: "a", 1: "b", 2: "c", length: 3 };
console.log(Array.prototype.map.call(obj2, s => s.toUpperCase()).join(","));
// A,B,C''',
                "out": '''Hello,world!
A,B,C''',
            }),

            ('summary', [
                "Barcha o'rnatilgan obyektlar metodlarini **prototipda** saqlaydı (`Array.prototype`, `Object.prototype`...); obyektda faqat ma'lumot.",
                "Zanjir tepasıda **`Object.prototype`**, undan yuqorida — `null` («hamma obyektdan meros oladı»).",
                "Primitivlar metodlarini o'rama prototiplarıda saqlaydı (`String/Number/Boolean.prototype`); `null`/`undefined` da yo'q.",
                "Yaqinroq prototipdagı metod **ustunlık** qiladı (`Array.prototype.toString`).",
                "O'rnatilgan prototipnı o'zgartırιsh **xavfli** (global konflikt) — yagona ma'qul holat **polifill**; metodnı **qarzga olιsh** psevdomassivda ishlaydı.",
            ]),
        ],
        "exercises": [
            ("`{}` toString ı qaysı prototipdan?", ['Object.prototype', 'Objectdan']),
            ("Zanjir eng tepasıda nima turadı?", ['null']),
            ("Massiv metodları qaysı prototipda?", ['Array.prototype']),
            ("O'rnatilgan prototipga metod qo'shishning ma'qul holatı?", ['polifill', 'polifil']),
            ("Boshqa obyektda metodnı ishlatιsh usulı?", ['qarzga olish', 'call', 'nusxalash']),
        ],
        "quiz": [
            ("`{}` qisqa yozuvı nima?", ['new Object()', 'new Array()', 'Object.create', 'null'], "Object."),
            ("`Object.prototype.__proto__`?", ['null', 'Object', 'undefined', 'Xato'], "Tepa."),
            ("Massiv metodları qayerda?", ['Array.prototype', 'Obyektning o\'zıda', 'Object.prototype faqat', 'Global'], "Prototip."),
            ("`String(arr)` qaysı toString?", ['Array.prototype (yaqinroq)', 'Object.prototype', 'Number', 'Xato'], "Ustunlik."),
            ("Primitiv metodı qayerdan?", ['O\'rama prototipdan', 'Obyektdan', 'Global', 'Yo\'q'], "Vaqtinchalik o'rama."),
            ("`null.toString()`?", ['TypeError', '[object Null]', 'null', 'Ishlaydı'], "O'rama yo'q."),
            ("O'rnatilgan prototipnı o'zgartırιsh?", ['Xavfli (konflikt)', 'Doim yaxshi', 'Tezroq', 'Majburiy'], "Global."),
            ("Polifill nima?", ['Yo\'q metodni emulyatsiya', 'Tezlashtirγιch', 'Kutubxona', 'Xato'], "Standartdagı."),
        ],
    },
]

HOMEWORK = [
    "1) `arr.__proto__` zanjirını `Array.prototype` → `Object.prototype` → `null` gacha tekshiring.",
    "2) `String(arr)` va `Object.prototype.toString.call(arr)` natijalarini solishtiring.",
    "3) Psevdomassivda `Array.prototype.map.call(...)` nı ishlatıb ko'ring.",
]

EXTRA = [
    ("«Hamma narsa obyektdan meros oladı» nega?", ['Zanjir tepası Object.prototype', 'null', 'Array', 'Function'], "Ierarxiya."),
    ("`f.__proto__` (funksiya)?", ['Function.prototype', 'Object.prototype', 'null', 'Array'], "Funksiya ham obyekt."),
    ("`null`/`undefined` da o'rama?", ["Yo'q", 'Bor', 'Ba\'zan', 'Object'], "Metod yo'q."),
    ("Ikki kutubxona bir prototip metodını qo'shsa?", ['Biri ikkinchisını qayta yozadı', 'Birlashadı', 'Xato', 'Hech narsa'], "Konflikt."),
    ("Qarzga olιsh nega ishlaydı?", ['Metod faqat indeks+length ni ishlatadı', 'Hamma massiv', 'Sehr', 'Xato'], "Psevdomassiv."),
]
