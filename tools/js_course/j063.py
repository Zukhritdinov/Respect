"""63-mavzu: Prototip metodlari, __proto__ siz obyektlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 63,
    "group": "Chuqur",
    "title": "Prototip metodlari, __proto__ siz obyektlar",
    "emoji": "📚",
    "description": "Prototip bilan ishlashning zamonaviy usullari: Object.create, Object.getPrototypeOf, Object.setPrototypeOf. Foydalanuvchi kiritgan «__proto__» kaliti nega xavf tug'diradi va Object.create(null) bu muammoni qanday hal qiladi.",
}

LESSONS = [
    {
        "id": "63.1",
        "title": "Prototip metodlari, __proto__ siz obyektlar",
        "body": [
            ('h', 'Zamonaviy metodlar'),
            ('p', "`__proto__` eskirgan. Zamonaviy usullar: **`Object.create(proto[, descriptors])`** — `[[Prototype]]` i `proto` bo'lgan bo'sh obyekt; **`Object.getPrototypeOf(obj)`** — prototipnı qaytarادı; **`Object.setPrototypeOf(obj, proto)`** — prototipnı o'rnatadı."),
            ("code", {
                "code": '''let animal = { eats: true };
let rabbit = Object.create(animal);
console.log(rabbit.eats);                               // true
console.log(Object.getPrototypeOf(rabbit) === animal);  // true

Object.setPrototypeOf(rabbit, {});   // prototipnı almashtir
console.log(rabbit.eats);            // undefined''',
                "out": '''true
true
undefined''',
            }),

            ('h', 'Deskriptorlar va «ilg\'or» klonlash'),
            ('p', "`Object.create` ning ikkinchı argumentı — **deskriptorlar** (ko'rsatilmagan bayroqlar `false`). `Object.create(Object.getPrototypeOf(obj), Object.getOwnPropertyDescriptors(obj))` — obyektning **aniq nusxasını** yaratadı: barcha xususiyat (sanaladıgan/sanalmaydıgan, getter/setter) **to'g'rı prototip** bilan — `for..in` nusxalashdan kuchliroq."),
            ("code", {
                "code": '''let proto = { greet() { return "Salom, " + this.name; } };
let obj = Object.create(proto);
obj.name = "Ali";
Object.defineProperty(obj, "id", { value: 7, enumerable: false });

let clone = Object.create(
  Object.getPrototypeOf(obj),
  Object.getOwnPropertyDescriptors(obj)
);
console.log(clone.greet());   // Salom, Ali (prototip saqlandi)
console.log(clone.id);        // 7 (sanalmaydigan ham)''',
                "out": '''Salom, Ali
7''',
            }),
            ('tip', "**`[[Prototype]]` ni «uchishda» o'zgartırmang.** Dvigatel prototip **bir marta** (yaratishda) o'rnatilishiga optimallashgandı — keyingi `setPrototypeOf` sekinlashtiradı. Prototipnı faqat yaratishda bering."),

            ('h', '«__proto__» kaliti — muammo'),
            ('p', "Obyektnı **lug'at** sifatida ishlatganda, foydalanuvchı `\"__proto__\"` nı kalit qilsa — oddiy obyektda bu **maxsus**: satr saqlanmaydi, obyekt qiymat esa **haqiqatan prototipnı almashtirادı**. Bu topιsh qiyin **zaiflik** bo'lishı mumkin."),
            ("code", {
                "code": '''let obj = {};
obj["__proto__"] = "some value";             // satr - prototip bo'la olmaydi
console.log(typeof obj["__proto__"]);        // object (satr saqlanmadi!)
console.log(obj["__proto__"] === Object.prototype);   // true

let settings = {};
settings["__proto__"] = { isAdmin: true };
console.log(settings.isAdmin);               // true (kutilmagan «meros»!)
console.log(Object.keys(settings).length);   // 0''',
                "out": '''object
true
true
0''',
            }),
            ('p', "Sababı: **`__proto__`** — `Object.prototype` dagı **aksessor** (getter/setter), oddiy xususiyat emas. Shuning uchun unga yozιsh `[[Prototype]]` nı o'zgartiradı."),

            ('h', 'Object.create(null) — «eng oddiy» obyekt'),
            ('p', "**`Object.create(null)`** prototipsız (`[[Prototype]] = null`) bo'sh obyekt yaratadı. Endı `__proto__` meros aksessorı **yo'q** — u oddiy kalit kabı saqlanadı. Kamchilık: `toString` kabı o'rnatilgan metodlar yo'q, lekin **`Object.keys`/`values`** (prototipda emas) ishlab turadı."),
            ("code", {
                "code": '''let dict = Object.create(null);
dict["__proto__"] = "some value";
console.log(dict["__proto__"]);          // some value (oddiy kalit!)
console.log(Object.getPrototypeOf(dict)); // null
console.log(Object.keys(dict));          // [ '__proto__' ]

try { String(dict); }
catch (e) { console.log(e.constructor.name); }   // TypeError (toString yo'q)''',
                "out": '''some value
null
[ '__proto__' ]
TypeError''',
            }),

            ('h', 'Kalit oluvchı metodlar'),
            ('p', "**`Object.keys`/`values`/`entries`** — o'z sanaladıgan satrlı kalitlar; **`getOwnPropertyNames`** — o'z satrlı (sanalmaydıgan ham); **`getOwnPropertySymbols`** — simvollı; **`Reflect.ownKeys`** — hamma o'z kalitlar. Barchası **faqat o'z** xususiyatni beradi — meros uchun **`for..in`**."),
            ("code", {
                "code": '''let proto = { inherited: 1 };
let obj = Object.create(proto, { hidden: { value: 2, enumerable: false } });
obj.visible = 3;

console.log(Object.keys(obj));                // [ 'visible' ]
console.log(Object.getOwnPropertyNames(obj)); // [ 'hidden', 'visible' ]
let all = [];
for (let k in obj) all.push(k);
console.log(all.join(","));                   // visible,inherited''',
                "out": '''[ 'visible' ]
[ 'hidden', 'visible' ]
visible,inherited''',
            }),

            ('summary', [
                "Zamonaviy: **`Object.create(proto, desc)`**, **`getPrototypeOf`**, **`setPrototypeOf`** (`__proto__` o'rniga).",
                "`Object.create` + `getOwnPropertyDescriptors` — barcha bayroq va prototip bilan **aniq klon**.",
                "Lug'at uchun `\"__proto__\"` kalitı oddiy obyektda **xavfli** (prototipnı buzadı).",
                "**`Object.create(null)`** — prototipsız «toza lug'at»; `Map` ham mos.",
                "`Object.keys`/`getOwnPropertyNames`/`Reflect.ownKeys` — **o'z** kalitlar; meros uchun `for..in`.",
            ]),
        ],
        "exercises": [
            ("Prototipli bo'sh obyekt yaratadιgan metod?", ['Object.create']),
            ("Prototipnı oladıgan metod?", ['Object.getPrototypeOf', 'getPrototypeOf']),
            ("Prototipnı o'rnatadıgan metod?", ['Object.setPrototypeOf', 'setPrototypeOf']),
            ("Prototipsız obyekt qanday yaratiladi?", ['Object.create(null)', 'Object.create null']),
            ("Hamma o'z kalitnı (simvol ham) beradıgan metod?", ['Reflect.ownKeys', 'ownKeys']),
        ],
        "quiz": [
            ("`Object.create(animal)` nima qaytarادı?", ['[[Prototype]]=animal bo\'sh obyekt', 'animal nusxası', 'null', 'Massiv'], "Yangi."),
            ("`Object.create` 2-argumentı?", ['Deskriptorlar', 'Qiymat', 'Nom', 'Prototip'], "Xususiyat."),
            ("Aniq klon qanday?", ['create + getOwnPropertyDescriptors', 'for..in', 'spread', 'assign'], "To'liq."),
            ("`obj[\"__proto__\"]=\"x\"` oddiy obyektda?", ['Satr saqlanmaydi', 'Saqlanadı', 'Xato', 'null'], "Aksessor."),
            ("`__proto__` aslida?", ['Object.prototype dagı aksessor', 'Oddiy xususiyat', '[[Prototype]]', 'Metod'], "getter/setter."),
            ("`Object.create(null)`?", ['Prototipsız obyekt', 'Massiv', 'null', 'Xato'], "Toza lug'at."),
            ("`Object.create(null)` da toString?", ['Yo\'q (TypeError)', 'Bor', 'null', 'Ishlaydı'], "Prototip yo'q."),
            ("`Object.keys` meros kalitnı?", ['Bermaydi', 'Beradı', 'Xato', 'null'], "Faqat o'z."),
        ],
    },
]

HOMEWORK = [
    "1) `Object.create(animal)` bilan meros oluvchı obyekt yarating.",
    "2) Oddiy obyektga `\"__proto__\"` kalitını yozıb, muammoni ko'ring.",
    "3) `Object.create(null)` bilan toza lug'at yasab, o'sha kalitnı xavfsız saqlang.",
]

EXTRA = [
    ("`setPrototypeOf` tezligi?", ['Sekin (optimallashnı buzadı)', 'Tezroq', 'Bir xil', 'Xato'], "Uchishda."),
    ("Lug'at uchun xavfsız tanlov?", ['Object.create(null) yoki Map', 'Oddiy {}', 'Massiv', 'null'], "Toza."),
    ("`getOwnPropertyNames` sanalmaydıgan kalit?", ['Beradı', 'Bermaydi', 'Xato', 'null'], "O'z satrlı."),
    ("Meros kalit uchun?", ['for..in', 'Object.keys', 'values', 'entries'], "Sikl."),
    ("`Object.create(null)` da `Object.keys`?", ['Ishlaydı (prototipda emas)', 'Xato', 'null', 'Bo\'sh doim'], "Object.* ."),
]
