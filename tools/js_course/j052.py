"""52-mavzu: Funksiya obyekti, NFE (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 52,
    "group": "Chuqur",
    "title": "Funksiya obyekti, NFE",
    "emoji": "🔧",
    "description": "JavaScript'da funksiyalar — obyektlar: name va length xususiyatlari, «kontekstli nom», o'z xususiyatlarimiz (yopilish o'rniga), hamda o'ziga ishonchli murojaat qilish uchun Named Function Expression (NFE).",
}

LESSONS = [
    {
        "id": "52.1",
        "title": "Funksiya obyekti, NFE",
        "body": [
            ('h', 'Funksiya — obyekt. «name» va «length»'),
            ('p', "JavaScript'da funksiyalar — **obyektlar** («harakat qila oladıgan obyekt»). Ularga xususiyat qo'shısh, havola orqalı uzatısh mumkin. **`name`** — funksiya nomı: nomsiz yaratıb darhol tayinlansa ham JS uni **kontekstdan** aniqlaydı («kontekstli nom»). **`length`** — e'londagi parametrlar sonı (**qoldıq parametrlar `...` hisoblanmaydi**)."),
            ("code", {
                "code": '''function sayHi() {}
console.log(sayHi.name);        // sayHi
let f = function() {};
console.log(f.name);            // f (kontekstdan)
let obj = { greet() {} };
console.log(obj.greet.name);    // greet

function f1(a) {}
function many(a, b, ...more) {}
console.log(f1.length, many.length);   // 1 2 (...more hisoblanmaydi)''',
                "out": '''sayHi
f
greet
1 2''',
            }),

            ('h', 'Foydalanuvchı xususiyatları'),
            ('p', "Funksiyaga **o'z xususiyatlarimizni** qo'shısh mumkin — masalan chaqiruvlar sonını sanaydıgan `counter`. **Muhim**: funksiya xususiyatı (`sayHi.counter`) va funksiya ichidagi lokal o'zgaruvchı (`let counter`) — **ikki mustaqıl narsa**, parallel dunyolar. Xususiyat funksiya bajarilishiga ta'sir qilmaydi."),
            ("code", {
                "code": '''function sayHi() {
  sayHi.counter++;   // o'z xususiyatini oshiradi
}
sayHi.counter = 0;
sayHi();
sayHi();
console.log(sayHi.counter + " marta chaqirildi");   // 2''',
                "out": "2 marta chaqirildi",
            }),

            ('h', 'Yopilish o\'rniga xususiyat'),
            ('p', "Ba'zan funksiya xususiyatları **yopilish o'rniga** ishlatiladi. Hisoblagichni `count` lug'aviy muhitda emas, to'g'ridan-to'g'rı funksiyada saqlash mumkin. **Farqı**: yopilishda `count` ga faqat ichki funksiyalar kira oladı; xususiyat bo'lsa, uni **tashqaridan ham** o'qısh/o'zgartirısh mumkin (`counter.count = 10`). Tanlov maqsadga bog'lıq."),
            ("code", {
                "code": '''function makeCounter() {
  function counter() { return counter.count++; }
  counter.count = 0;
  return counter;
}
let counter = makeCounter();
console.log(counter());   // 0
console.log(counter());   // 1
counter.count = 10;       // tashqaridan o'zgartirish mumkin!
console.log(counter());   // 10''',
                "out": '''0
1
10''',
            }),

            ('h', 'Named Function Expression (NFE)'),
            ('p', "**NFE** — **nomı bor** Function Expression: `let sayHi = function func(who) {...}`. Qo'shimcha `func` nomı: (1) funksiyaga **o'ziga murojaat** qilish imkonını beradı, (2) funksiyadan **tashqarida mavjud emas**. Bu funksiya hamon Function Expression (nom uni Declaration qilmaydi)."),
            ("code", {
                "code": '''let sayHi = function func(who) {
  if (who) return "Hello, " + who;
  else return func("Guest");   // func - o'ziga murojaat
};
console.log(sayHi());        // Hello, Guest
console.log(sayHi("Ali"));   // Hello, Ali
try { func(); }
catch (e) { console.log(e.name); }  // ReferenceError - tashqarida yo'q''',
                "out": '''Hello, Guest
Hello, Ali
ReferenceError''',
            }),

            ('h', 'Nega `func`, `sayHi` emas?'),
            ('p', "Ichkı chaqiruvda `sayHi` ishlatsa, muammo bo'ladi: `sayHi` **tashqı** lug'aviy muhitdan olinadi va uning qiymatı **o'zgarsa** (`sayHi = null`), kod **xato** beradı. NFE'dagi ichki `func` nomı esa spetsifikatsiya bo'yicha **doim joriy funksiyaga** havola qiladı — shuning uchun ishonchli."),
            ("code", {
                "code": '''let sayHi = function func(who) {
  return who ? "Hello, " + who : func("Guest");
};
let welcome = sayHi;
sayHi = null;               // asl o'zgaruvchi o'zgardi
console.log(welcome());     // Hello, Guest - ichki func ishlaydi''',
                "out": "Hello, Guest",
            }),
            ('warn', "«Ichki nom» hiylası faqat **Function Expression** uchun ishlaydı, **Function Declaration** uchun emas. Ishonchli ichki nom kerak bo'lsa, Declaration'ni NFE'ga qayta yozing."),

            ('h', "Kutubxonalar uslubı: funksiya + xususiyatlar"),
            ('p', "Ko'p kutubxonalar «asosiy» funksiya yaratıb, unga «yordamchı» funksiyalarni xususiyat sifatida qo'shadı (jQuery `$`, lodash `_` → `_.clone`, `_.keyBy`). Shunda bitta kutubxonadan faqat **bitta global nom** bo'ladı — nomlar to'qnashuvı ehtimolı kamayadı."),
            ("code", {
                "code": '''function $(text) { return "<" + text + ">"; }
$.version = "1.0";
$.upper = (text) => text.toUpperCase();
$.repeat = (text, n) => text.repeat(n);

console.log($("salom"));        // <salom>
console.log($.upper("salom"));  // SALOM
console.log($.repeat("ha", 3)); // hahaha''',
                "out": '''<salom>
SALOM
hahaha''',
            }),

            ('summary', [
                "Funksiyalar — **obyektlar**; xususiyat qo'shısh/uzatısh mumkin.",
                "**`name`** — funksiya nomı (kontekstdan ham aniqlanadı); **`length`** — parametrlar sonı (`...` emas).",
                "Funksiyaga **o'z xususiyatları** qo'shiladi — lokal o'zgaruvchilardan mustaqıl.",
                "**NFE** — nomı bor Function Expression; ichki nom **o'ziga ishonchli** murojaat (tashqarida yo'q).",
                "Kutubxonalar: bitta funksiya + xususiyatlar → kamroq global nom.",
            ]),
        ],
        "exercises": [
            ("Funksiyaning nomını qaysı xususiyat saqlaydı?", ['name']),
            ("E'londagi parametrlar sonını qaysı xususiyat?", ['length']),
            ("`function f(a, ...rest)` da `f.length`?", ['1']),
            ("Nomı bor Function Expression qisqartmasi?", ['NFE']),
            ("NFE ichki nomı funksiyadan tashqarida mavjudmı? (ha/yo'q)", ["yo'q", 'yoq']),
        ],
        "quiz": [
            ("JavaScript'da funksiya qanday tur?", ['Obyekt', 'Primitiv', 'String', 'Son'], "Harakat qiluvchı obyekt."),
            ("`let f = function() {}` da `f.name`?", ['f (kontekstdan)', 'bo\'sh', 'function', 'undefined'], "Kontekstli nom."),
            ("`function g(a, b, ...c) {}` da `g.length`?", ['2', '3', '1', '0'], "`...c` hisoblanmaydi."),
            ("Funksiya xususiyatı va lokal o'zgaruvchı?", ['Ikki mustaqıl narsa', 'Bir xil', 'O\'zaro ta\'sir qiladı', 'Bitta'], "Parallel dunyolar."),
            ("NFE ichki nomı nimaga havola qiladı?", ['Doim joriy funksiyaga', 'Tashqı o\'zgaruvchiga', 'null', 'Global'], "Ishonchli."),
            ("NFE ichki nomı qayerda mavjud?", ['Faqat funksiya ichida', 'Tashqarida ham', 'Global', 'Hamma joyda'], "Lokal."),
            ("«Ichki nom» qaysı uchun ishlaydı?", ['Function Expression', 'Function Declaration', 'Ikkalası', 'Hech qaysı'], "Faqat FE."),
            ("Kutubxonalar bitta funksiyaga xususiyat qo'shıb nimaga erishadı?", ['Kamroq global nom', 'Tezlik', 'Qisqalik', 'Xato kam'], "To'qnashuv kam."),
        ],
    },
]

HOMEWORK = [
    "1) Funksiya yaratıb, `name` va `length` xususiyatlarini chiqaring.",
    "2) Funksiyaga `counter` xususiyatı qo'shıb, chaqiruvlarını sanang.",
    "3) NFE yozıb, uni o'ziga rekursiv chaqirtıring (masalan factorial).",
]

EXTRA = [
    ("`obj = { greet() {} }` da `obj.greet.name`?", ['greet', 'bo\'sh', 'obj', 'undefined'], "Metod nomı."),
    ("Massiv ichidagi nomsiz funksiya `name`?", ["Bo'sh satr", 'array', 'func', 'undefined'], "Aniqlab bo'lmaydi."),
    ("Funksiya xususiyatı bajarilishiga ta'sir qiladımı?", ["Yo'q", 'Ha', 'Ba\'zan', 'Doim'], "Mustaqıl."),
    ("NFE ichki nomı `sayHi = null` dan keyin?", ['Hamon ishlaydı', 'Xato', 'null', 'undefined'], "Joriy funksiyaga."),
    ("jQuery `$` qanday uslub?", ['Funksiya + xususiyatlar', 'Klass', 'Massiv', 'Global var'], "Bitta nom."),
]
