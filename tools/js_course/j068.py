"""68-mavzu: O'rnatilgan klasslarni kengaytirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 68,
    "group": "Chuqur",
    "title": "O'rnatilgan klasslarni kengaytirish",
    "emoji": "🧪",
    "description": "Array, Map va boshqa o'rnatilgan klasslardan meros olish. filter, map natijani voris klass obyekti sifatida qaytaradi (Symbol.species bilan sozlanadi). O'rnatilgan klasslar bir-birining statik metodlarini meros qilmaydi.",
}

LESSONS = [
    {
        "id": "68.1",
        "title": "O'rnatilgan klasslarni kengaytirish",
        "body": [
            ('h', 'Array dan meros olιsh'),
            ('p', "O'rnatilgan klasslar (`Array`, `Map`, `Set`...) dan ham **`extends`** bilan meros olιsh mumkin. Masalan `PowerArray extends Array` — o'z metodını (`isEmpty`) qo'shadı, lekin massivning barcha imkoniyatlarını saqlaydı."),
            ("code", {
                "code": '''class PowerArray extends Array {
  isEmpty() { return this.length === 0; }
}
let arr = new PowerArray(1, 2, 5, 10, 50);
console.log(arr.isEmpty());   // false
console.log(arr.filter(x => x >= 10).join(","));   // 10,50''',
                "out": '''false
10,50''',
            }),

            ('h', 'Natija — voris klass obyektı'),
            ('p', "**`filter`, `map`, `slice`** va boshqa metodlar natijanı **`this.constructor`** orqalı yaratadı — ya'ni natija ham **`PowerArray`**. Shuning uchun zanjirda `PowerArray` metodlarini davom ettirιsh mumkin."),
            ("code", {
                "code": '''class PowerArray extends Array {
  isEmpty() { return this.length === 0; }
}
let arr = new PowerArray(1, 2, 5, 10, 50);
console.log(arr.constructor === PowerArray);   // true
let doubled = arr.map(x => x * 2);
console.log(doubled instanceof PowerArray);    // true
console.log(doubled.slice(0, 2).isEmpty());    // false (zanjirda ham)''',
                "out": '''true
true
false''',
            }),

            ('h', 'Symbol.species bilan sozlash'),
            ('p', "**`static get [Symbol.species]()`** — `map`/`filter` yangi obyektnı qaysı konstruktor bilan yaratishını belgilaydı. **`return Array`** qilsak, natija oddiy **`Array`** bo'ladı — kengaytirilgan metodlar zanjirga **o'tmaydi**."),
            ("code", {
                "code": '''class PowerArray extends Array {
  isEmpty() { return this.length === 0; }
  static get [Symbol.species]() { return Array; }
}
let arr = new PowerArray(1, 2, 5, 10, 50);
let f = arr.filter(x => x >= 10);
console.log(f.constructor === Array);   // true
try { f.isEmpty(); }
catch (e) { console.log(e.constructor.name); }   // TypeError''',
                "out": '''true
TypeError''',
            }),

            ('h', 'Map/Set ham kengaytiriladi'),
            ('p', "**`Map`, `Set`** ham xuddı shunday kengaytiriladı va ularda ham `Symbol.species` bor. (Eslatma: `Map`/`Set` metodları yangi to'plam qaytarmaydi, shuning uchun `Symbol.species` amalda asosan massivlar va `Promise` uchun muhim.)"),
            ("code", {
                "code": '''class CountMap extends Map {
  inc(key) { this.set(key, (this.get(key) || 0) + 1); return this; }
}
let c = new CountMap();
c.inc("olma").inc("nok").inc("olma");
console.log(c.get("olma"));         // 2
console.log(c instanceof Map);      // true
console.log(Map[Symbol.species] === Map);   // true''',
                "out": '''2
true
true''',
            }),

            ('h', 'O\'rnatilgan klasslarda statik meros yo\'q'),
            ('p', "Odatda meros statik metodnı ham beradı. Lekin **o'rnatilgan klasslar — istisno**: ular bir-birining **statik** metodını meros qilmaydi. `Array` ham, `Date` ham `Object` dan **obyekt darajasıda** meros oladı (`Date.prototype.__proto__ === Object.prototype`), lekin **`Array.keys`/`Date.keys` yo'q** — `Array.__proto__` `Object` emas, `Function.prototype`."),
            ("code", {
                "code": '''console.log(typeof Object.keys);   // function
console.log(typeof Array.keys);    // undefined (statik meros yo'q)
console.log(Object.getPrototypeOf(Date.prototype) === Object.prototype); // true
console.log(Object.getPrototypeOf(Date) === Object);   // false''',
                "out": '''function
undefined
true
false''',
            }),
            ('idea', "**`extends` esა ikkı havolanı yaratadı**: `class MyDate extends Date` da `MyDate.__proto__ === Date` (statik meros bor, `MyDate.now` ishlaydı) va `MyDate.prototype.__proto__ === Date.prototype`."),
            ("code", {
                "code": '''class MyDate extends Date {
  year() { return this.getFullYear(); }
}
console.log(Object.getPrototypeOf(MyDate) === Date);   // true
console.log(typeof MyDate.now);                        // function (meros)
console.log(new MyDate(2026, 0, 15).year());           // 2026''',
                "out": '''true
function
2026''',
            }),

            ('summary', [
                "O'rnatilgan klasslar (`Array`, `Map`, `Set`, `Date`...) nı **`extends`** bilan kengaytirιsh mumkin.",
                "`filter`/`map`/`slice` natijanı **`this.constructor`** bilan yaratadı — natija voris klass obyektı.",
                "**`static get [Symbol.species]()`** o'sha konstruktornı almashtiradı (`return Array` — oddiy massiv).",
                "O'rnatilgan klasslar o'rtasida faqat **prototip** darajasıda meros (`Date.prototype → Object.prototype`), **statik** darajada yo'q.",
                "`class B extends A` esa **ikkı** havolanı yaratadı — statik meros ham ishlaydı.",
            ]),
        ],
        "exercises": [
            ("`PowerArray.filter(...)` natijası qaysı klass?", ['PowerArray']),
            ("Natija konstruktorını belgilovchı statik getter?", ['Symbol.species', '[Symbol.species]']),
            ("`Symbol.species` da `Array` qaytarsak, natija?", ['Array', 'oddiy massiv']),
            ("`typeof Array.keys`?", ['undefined']),
            ("`extends` nechta prototip havolası yaratadı?", ['2', 'ikki', 'ikkita']),
        ],
        "quiz": [
            ("`PowerArray extends Array` da `filter` natijası?", ['PowerArray obyektı', 'Array', 'Xato', 'null'], "this.constructor."),
            ("`map`/`filter` nimani ishlatadı?", ['this.constructor[Symbol.species]', 'Array doim', 'Object', 'null'], "Species."),
            ("`Symbol.species` `return Array`?", ['Natija oddiy Array', 'PowerArray', 'Xato', 'null'], "Almashtiradı."),
            ("Map/Set kengaytiriladi?", ['Ha (Symbol.species bor)', 'Yo\'q', 'Faqat Array', 'Xato'], "To'plamlar."),
            ("`typeof Array.keys`?", ['undefined (statik meros yo\'q)', 'function', 'Xato', 'null'], "Istisno."),
            ("`Date.prototype.__proto__`?", ['Object.prototype', 'Object', 'null', 'Function'], "Obyekt meros."),
            ("`Object.getPrototypeOf(Date)`?", ['Function.prototype', 'Object', 'Date', 'null'], "Object emas."),
            ("`class MyDate extends Date` da `MyDate.now`?", ['function (meros)', 'undefined', 'Xato', 'null'], "extends ikkı havola."),
        ],
    },
]

HOMEWORK = [
    "1) `PowerArray extends Array` yozıb, `filter` natijası PowerArray ekanını tekshiring.",
    "2) `Symbol.species` da `Array` qaytarıb, natija turını o'zgartiring.",
    "3) `typeof Array.keys` va `typeof Object.keys` nı solishtiring.",
]

EXTRA = [
    ("`arr.constructor === PowerArray`?", ['true', 'false', 'Xato', 'undefined'], "Voris."),
    ("Map/Set metodları yangi to'plam qaytaradımı?", ['Yo\'q (species asosan Array uchun)', 'Ha', 'Doim', 'Xato'], "Eslatma."),
    ("O'rnatilgan klasslar statik metodnı meros qiladımı?", ['Yo\'q (istisno)', 'Ha', 'Ba\'zan', 'Faqat Array'], "Bog'lanιsh yo'q."),
    ("`MyArray.isArray(...)` (extends Array)?", ['Ishlaydı (statik meros)', 'Xato', 'undefined', 'null'], "extends."),
    ("`Symbol.species` amalda kimga muhim?", ['Massiv va Promise', 'Hamma', 'Faqat Set', 'Object'], "Yangi obyekt."),
]
