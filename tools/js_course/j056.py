"""56-mavzu: Funksiyaga kontekstni bog'lash (bind) (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 56,
    "group": "Chuqur",
    "title": "Funksiyaga kontekstni bog'lash (bind)",
    "emoji": "🎯",
    "description": "Obyekt metodini kolbek sifatida (masalan, setTimeout ga) uzatganda this yo'qoladi. Ikki yechim: o'rama funksiya va o'rnatilgan func.bind metodi. Keyin bind yordamida qisman qo'llash — argumentlarni oldindan bog'lash va partial yordamchisi.",
}

LESSONS = [
    {
        "id": "56.1",
        "title": "Funksiyaga kontekstni bog'lash (bind)",
        "body": [
            ('h', '«this» ning yo\'qolishı'),
            ('p', "Obyekt metodını **obyektdan ajratıb** uzatganda (`let f = user.sayHi; f()` yoki `setTimeout(user.sayHi, 1000)`) — **`this` yo'qoladı**. Qat'iy rejimda `this` → `undefined`, shuning uchun `this.firstName` **xato** beradı (brauzer `setTimeout` da esa `this = window`)."),
            ("code", {
                "code": '''"use strict";
let user = {
  firstName: "Ali",
  sayHi() { return "Salom, " + this.firstName; }
};
let f = user.sayHi;
try { console.log(f()); }
catch (e) { console.log(e.name); }   // TypeError - this undefined''',
                "out": "TypeError",
            }),

            ('h', '1-yechim: o\'rama funksiya'),
            ('p', "Eng oddiy yechim — chaqiruvni **o'rama** (yopilish) ichiga olısh: `setTimeout(() => user.sayHi(), 1000)`. Lekin **zaiflik** bor: o'rama `user` ni **chaqiruv paytida** o'qiydı — agar o'sha vaqtgacha `user` o'zgarsa, boshqa obyekt metodı chaqiriladi."),
            ("code", {
                "code": '''let user = {
  firstName: "Ali",
  sayHi() { return "Salom, " + this.firstName; }
};
let wrap = () => user.sayHi();
console.log(wrap());   // Salom, Ali''',
                "out": "Salom, Ali",
            }),

            ('h', '2-yechim: func.bind'),
            ('p', "Funksiyalarning o'rnatilgan **`bind`** metodı `this` ni **qat'iy belgilaydı**: `let bound = func.bind(context)`. `bound` — alohida «ekzotik obyekt»: chaqirilganda `func` ni `this = context` bilan bajaradı. Argumentlar o'zgarishsiz uzatiladi. O'ramadan farqlı — `user` keyin o'zgarsa ham, bog'langan funksiya **asl** obyektni ishlatadı."),
            ("code", {
                "code": '''let user = {
  firstName: "Ali",
  say(phrase) { return phrase + ", " + this.firstName + "!"; }
};
let say = user.say.bind(user);
console.log(say("Salom"));   // Salom, Ali!
console.log(say("Xayr"));    // Xayr, Ali!

user = { firstName: "Boshqa" };   // o'zgarsa ham
console.log(say("Salom"));   // Salom, Ali! (asl user)''',
                "out": '''Salom, Ali!
Xayr, Ali!
Salom, Ali!''',
            }),
            ('idea', "Ko'p metodni bog'lash uchun **`bindAll`**: `for (let key in user) if (typeof user[key]=='function') user[key]=user[key].bind(user)` (lodash'da `_.bindAll(obj)`)."),

            ('h', 'Qisman qo\'llash (partial application)'),
            ('p', "`bind` to'liq sintaksisı: `func.bind(context, arg1, arg2, ...)` — `this` ni **va boshlang'ich argumentlarni** bog'laydı. Bu **qisman qo'llash**: mavjud parametrlarning bir qismini qat'iy belgilab yangi funksiya yasaymız. `this` kerak bo'lmasa `null` beramız."),
            ("code", {
                "code": '''function mul(a, b) { return a * b; }
let double = mul.bind(null, 2);   // a doim 2
let triple = mul.bind(null, 3);   // a doim 3
console.log(double(3), double(5));   // 6 10
console.log(triple(3), triple(5));   // 9 15

// Amaliy: send(from, to, text) - from doim "Ali"
function send(from, to, text) { return from + " -> " + to + ": " + text; }
let sendFromAli = send.bind(null, "Ali");
console.log(sendFromAli("Vali", "Salom!"));''',
                "out": '''6 10
9 15
Ali -> Vali: Salom!''',
            }),

            ('h', 'Kontekstsiz qisman qo\'llash: partial'),
            ('p', "Agar faqat **argumentlarni** bog'lab, `this` ni o'rama olgan paytdagi holatda qoldirmoqchı bo'lsak (obyekt metodı uchun), o'rnatilgan `bind` yetmaydı. Oson `partial` yordamchisı yozamız — yoyish operatorı bilan:"),
            ("code", {
                "code": '''function partial(func, ...argsBound) {
  return function(...args) {
    return func.call(this, ...argsBound, ...args);
  };
}
let user = {
  firstName: "John",
  say(time, phrase) { return "[" + time + "] " + this.firstName + ": " + phrase; }
};
user.sayNow = partial(user.say, "10:00");
console.log(user.sayNow("Hello"));''',
                "out": "[10:00] John: Hello",
            }),

            ('h', 'Bog\'langan funksiya — alohida obyekt'),
            ('p', "`bind` natijası — asl funksiyadan **boshqa obyekt**: nomı `\"bound mul\"`, `length` i bog'langan argumentlar soniga **kamayadı**, asl funksiya xususiyatları **o'tmaydi**."),
            ("code", {
                "code": '''function mul(a, b) { return a * b; }
let double = mul.bind(null, 2);
console.log(double.name);     // bound mul
console.log(double.length);   // 1 (a bog'langan)
console.log(double === mul);  // false''',
                "out": '''bound mul
1
false''',
            }),

            ('summary', [
                "Metodni **ajratıb** uzatganda `this` **yo'qoladı** (callback, setTimeout).",
                "**`func.bind(ctx)`** — `this` ni **qat'iy** belgilaydı; o'ramadan ishonchliroq.",
                "`bind(ctx, a1, a2)` — argumentlarni ham bog'laydı → **qisman qo'llash**.",
                "Faqat argumentni bog'lash (this ni emas) → **`partial`** yordamchisı.",
                "Bog'langan funksiya — alohida obyekt: `name = \"bound ...\"`, `length` kamayadı.",
            ]),
        ],
        "exercises": [
            ("Metodni ajratıb uzatganda nima yo'qoladı?", ['this', 'kontekst']),
            ("`this` ni qat'iy belgilovchı metod?", ['bind', 'func.bind']),
            ("`this` va argumentlarni bog'lash — ... ?", ['qisman qo`llash', 'partial', 'partial application']),
            ("`mul.bind(null, 2)` — `null` nima?", ['kontekst (ishlatilmaydi)', 'this', 'argument', 'bo`sh']),
            ("Bog'langan funksiya nomı (`bind mul`)?", ['bound mul']),
        ],
        "quiz": [
            ("`let f = user.sayHi; f()` da `this`?", ['undefined (yo\'qoladı)', 'user', 'window doim', 'f'], "Ajratildı."),
            ("`func.bind(ctx)` nima qaytaradı?", ['this=ctx bog\'langan funksiya', 'Natija', 'Obyekt', 'undefined'], "Ekzotik obyekt."),
            ("`bind` o'ramadan nimasi bilan yaxshi?", ['Asl obyektni eslab qoladı', 'Tezroq', 'Qisqa', 'Eski'], "O'zgarsa ham."),
            ("`mul.bind(null, 2)(3)` natijası?", ['6', '5', '23', 'NaN'], "a=2, b=3."),
            ("Qisman qo'llash nima?", ['Argumentlarni oldindan bog\'lash', 'this ni o\'zgartirish', 'Kesh', 'Sikl'], "Partial."),
            ("Faqat argumentni bog'lash (this emas)?", ['partial yordamchisı', 'bind', 'call', 'apply'], "Kontekstsiz."),
            ("`double.length` (`mul.bind(null,2)`)?", ['1', '2', '0', 'undefined'], "Kamaydı."),
            ("Asl funksiya xususiyatları bog'langanga?", ["O'tmaydi", 'O\'tadı', 'Nusxalanadı', 'Ba\'zan'], "Alohida obyekt."),
        ],
    },
]

HOMEWORK = [
    "1) Obyekt metodını `bind` bilan bog'lab, `setTimeout` ga uzating (konseptual).",
    "2) `mul(a,b)` dan `bind` bilan `double` va `triple` yarating.",
    "3) `partial` yordamchisını yozıb, bir argumentni oldindan bog'lang.",
]

EXTRA = [
    ("Brauzer `setTimeout` da ajratilgan metod `this`?", ['window', 'user', 'undefined', 'timer'], "Node'da boshqa."),
    ("O'rama (`() => user.sayHi()`) zaifligı?", ['user keyin o\'zgarsa, boshqasını chaqiradı', 'Sekin', 'Xato', 'Zaiflik yo\'q'], "Chaqiruv paytida."),
    ("`bind` argumentlarni o'zgartiradımı?", ["Yo'q - o'zgarishsiz uzatadı", 'Ha', 'Ba\'zan', 'O\'chiradı'], "Shaffof."),
    ("`send.bind(null, \"Ali\")` nima qiladı?", ['from doim \"Ali\" bo\'lgan funksiya', 'Xato', 'send ni o\'chiradı', 'null qaytaradı'], "Qisman."),
    ("`partial` yoyish operatorı bilan?", ['...argsBound, ...args', 'faqat args', 'faqat this', 'call'], "Birlashtiradı."),
]
