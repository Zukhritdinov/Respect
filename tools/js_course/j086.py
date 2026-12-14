"""86-mavzu: Proxy va Reflect (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 86,
    "group": "Chuqur",
    "title": "Proxy va Reflect",
    "emoji": "🪤",
    "description": "Proxy obyekti boshqa obyekt atrofiga «o'raladi» va u bilan bajariladigan amallarni (o'qish/yozish, in, delete, chaqiruv) ushlab, o'zicha qayta ishlaydi. Reflect esa amallarni asl obyektga xavfsiz yo'naltirish uchun yordamchi.",
}

LESSONS = [
    {
        "id": "86.1",
        "title": "Proxy va Reflect",
        "body": [
            ('h', 'Proxy — obyekt atrofidagı o\'rovchı'),
            ('p', "**`new Proxy(target, handler)`** — `target` obyektı atrofiga o'raladı; `handler` — **«tuzoqlar»** (traps) ro'yxatı: amallarnı ushlaydıgan metodlar. Tuzoq bo'lsa ishga tushadı, aks holda amal **asl `target`** ga yo'naltiriladi. Bo'sh handler — **shaffof o'rovchı**."),
            ("code", {
                "code": '''let target = {};
let proxy = new Proxy(target, {});   // bo'sh handler

proxy.test = 5;            // proksiga yozamiz
console.log(target.test);  // 5 — target da paydo bo'ldi
console.log(proxy.test);   // 5 — proksidan ham o'qiladi

for (let key in proxy) console.log(key);   // test''',
                "out": '''5
5
test''',
            }),
            ('tip', "Asosiy tuzoqlar: **`get`** ([[Get]], o'qish), **`set`** ([[Set]], yozish), **`has`** (`in`), **`deleteProperty`** (`delete`), **`apply`** (chaqiruv), **`construct`** (`new`), **`ownKeys`** (kalitlar), **`getOwnPropertyDescriptor`** va h.k. Tuzoqlar **invariantlar**ga rioya qilishı shart (masalan `set` muvaffaqiyatda `true` qaytarsın)."),

            ('h', '«get» tuzog\'ı: standart qiymat'),
            ('p', "O'qishnı **`get(target, prop, receiver)`** ushlaydı. Masalan, massivdan mavjud bo'lmagan element o'qilganda `undefined` o'rniga **0** qaytarsın."),
            ("code", {
                "code": '''let numbers = [0, 1, 2];

numbers = new Proxy(numbers, {
  get(target, prop) {
    return prop in target ? target[prop] : 0;   // standart qiymat
  },
});

console.log(numbers[1]);     // 1
console.log(numbers[123]);   // 0 — bunday element yo'q''',
                "out": '''1
0''',
            }),

            ('h', 'Lug\'at misolı'),
            ('p', "Tarjima bo'lmasa, `undefined` o'rniga **asl iborani** qaytaramız. Muhim: proksi asl obyektnı **hamma joyda almashtirsın** (`dictionary = new Proxy(dictionary, ...)`)."),
            ("code", {
                "code": '''let dictionary = { Hello: "Hola", Bye: "Adios" };

dictionary = new Proxy(dictionary, {
  get(target, phrase) {
    return phrase in target ? target[phrase] : phrase;   // tarjima yo'q -> asl ibora
  },
});

console.log(dictionary["Hello"]);             // Hola
console.log(dictionary["Welcome to Proxy"]);  // Welcome to Proxy''',
                "out": '''Hola
Welcome to Proxy''',
            }),

            ('h', '«set» tuzog\'ı: validatsiya'),
            ('p', "Yozishnı **`set(target, prop, value, receiver)`** ushlaydı; muvaffaqiyatda **`true`**, aks holda `false` (bunda **TypeError**). Massivnıng `push`/`length` kabı ichkı funksionallıgı **buzilmaydi** — ular ham `[[Set]]` dan foydalanadı."),
            ("code", {
                "code": '''let numbers = [];

numbers = new Proxy(numbers, {
  set(target, prop, val) {
    if (typeof val === "number") { target[prop] = val; return true; }
    return false;   // -> TypeError
  },
});

numbers.push(1);
numbers.push(2);
console.log("Uzunlik: " + numbers.length);   // 2

try {
  numbers.push("test");   // son emas -> set false -> TypeError
} catch (e) {
  console.log(e.name);    // TypeError
}''',
                "out": '''Uzunlik: 2
TypeError''',
            }),

            ('h', '«ownKeys» bilan kalitlarnı yashirιsh'),
            ('p', "**`ownKeys`** `Object.keys`, `for..in`, `Object.values` kabilar ishlatadıgan kalitlar ro'yxatını ushlaydı. Masalan, **`_`** bilan boshlanadıgan xususiyatlarnı yashiramız."),
            ("code", {
                "code": '''let user = { name: "Ali", age: 30, _password: "***" };

user = new Proxy(user, {
  ownKeys(target) {
    return Object.keys(target).filter((key) => !key.startsWith("_"));
  },
});

console.log(Object.keys(user).join(","));     // name,age
console.log(Object.values(user).join(","));   // Ali,30''',
                "out": '''name,age
Ali,30''',
            }),
            ('p', "Agar `ownKeys` **target'da yo'q** kalitnı qaytarsa, `Object.keys` uni bermaydı (chunkı `enumerable` yo'q). **`getOwnPropertyDescriptor`** tuzog'ı bilan buni to'g'rilaymız:"),
            ("code", {
                "code": '''let user = {};

user = new Proxy(user, {
  ownKeys(target) { return ["a", "b", "c"]; },
  getOwnPropertyDescriptor(target, prop) {
    return { enumerable: true, configurable: true };
  },
});

console.log(Object.keys(user).join(","));   // a,b,c''',
                "out": "a,b,c",
            }),

            ('h', 'Himoyalangan xususiyatlar (bir nechta tuzoq)'),
            ('p', "`_` bilan boshlanadıgan xususiyatlarnı **to'liq himoyalaymız**: `get`/`set`/`deleteProperty` xato tashlaydı, `ownKeys` ularnı yashiradı. Obyekt metodlarıga **`bind(target)`** beramız — shunda ular ichkı `_` ni o'qiy oladı."),
            ("code", {
                "code": '''let user = {
  name: "Ali",
  _password: "***",
  checkPassword(value) { return value === this._password; },
};

user = new Proxy(user, {
  get(target, prop) {
    if (prop.startsWith("_")) throw new Error("Ruxsat yo'q");
    let value = target[prop];
    return typeof value === "function" ? value.bind(target) : value;
  },
  set(target, prop, val) {
    if (prop.startsWith("_")) throw new Error("Ruxsat yo'q");
    target[prop] = val; return true;
  },
  deleteProperty(target, prop) {
    if (prop.startsWith("_")) throw new Error("Ruxsat yo'q");
    delete target[prop]; return true;
  },
  ownKeys(target) {
    return Object.keys(target).filter((key) => !key.startsWith("_"));
  },
});

try { console.log(user._password); } catch (e) { console.log(e.message); }  // Ruxsat yo'q
for (let key in user) console.log(key);        // name, checkPassword
console.log(user.checkPassword("***"));        // true (bind tufayli)''',
                "out": '''Ruxsat yo'q
name
checkPassword
true''',
            }),

            ('h', '«has» tuzog\'ı: «diapazonda»'),
            ('p', "**`has`** `in` operatorını ushlaydı — obyektnı **diapazon** sifatıda tutιsh mumkın."),
            ("code", {
                "code": '''let range = { start: 1, end: 10 };

range = new Proxy(range, {
  has(target, prop) {
    return prop >= target.start && prop <= target.end;
  },
});

console.log(5 in range);    // true
console.log(50 in range);   // false''',
                "out": '''true
false''',
            }),

            ('h', '«apply» tuzog\'ı: funksiyanı o\'rash'),
            ('p', "**`apply(target, thisArg, args)`** funksiya chaqiruvını ushlaydı. `Proxy` bilan o'rovchı funksiya asl funksiyanıng `length` va boshqa xususiyatlarını **saqlaydı** (oddiy o'rovchıdan farqlı)."),
            ("code", {
                "code": '''function delay(f, ms) {
  return new Proxy(f, {
    apply(target, thisArg, args) {
      return setTimeout(() => target.apply(thisArg, args), ms);
    },
  });
}

function sayHi(user) { console.log("Salom, " + user + "!"); }
sayHi = delay(sayHi, 30);

console.log(sayHi.length);   // 1 — proksi length'ni asl funksiyaga yo'naltiradi
sayHi("Ali");                // 30 ms keyin: Salom, Ali!''',
                "out": '''1
Salom, Ali!''',
            }),

            ('h', 'Reflect'),
            ('p', "**`Reflect`** — ichkı obyekt amallarını **funksiya** sifatıda beradıgan yordamchı (`Reflect.get`, `Reflect.set`, `Reflect.has`, `Reflect.deleteProperty`, `Reflect.ownKeys`...). Uning metodları aynan proksi tuzoqlarıga **mos nomlı** — shuning uchun tuzoq ichida amalnı asl obyektga yo'naltirιsh uchun ideal."),
            ("code", {
                "code": '''let user = {};

Reflect.set(user, "name", "Ali");
console.log(user.name);                        // Ali
console.log(Reflect.has(user, "name"));        // true
console.log(Reflect.deleteProperty(user, "name"));  // true
console.log(Reflect.ownKeys({ a: 1, b: 2 }).join(","));  // a,b''',
                "out": '''Ali
true
true
a,b''',
            }),

            ('h', 'Reflect bilan yo\'naltirιsh (jurnal)'),
            ("code", {
                "code": '''let user = { name: "Ali" };

user = new Proxy(user, {
  get(target, prop, receiver) {
    console.log("GET " + prop);
    return Reflect.get(target, prop, receiver);
  },
  set(target, prop, val, receiver) {
    console.log("SET " + prop + "=" + val);
    return Reflect.set(target, prop, val, receiver);
  },
});

let name = user.name;   // GET name
user.name = "Vali";     // SET name=Vali''',
                "out": '''GET name
SET name=Vali''',
            }),

            ('h', 'receiver va Reflect.get'),
            ('p', "Getter bo'lgan xususiyatda **`receiver`** muhim: u getter ichida `this` bo'ladı. `target[prop]` o'rniga **`Reflect.get(target, prop, receiver)`** ishlatsak, meros olgan obyektda getter **to'g'rı `this`** bilan ishlaydı."),
            ("code", {
                "code": '''let user = {
  _name: "Mehmon",
  get name() { return this._name; },
};

let userProxy = new Proxy(user, {
  get(target, prop, receiver) {
    return Reflect.get(target, prop, receiver);   // receiver = admin
  },
});

let admin = { __proto__: userProxy, _name: "Admin" };

console.log(admin.name);   // Admin — receiver tufayli to'g'ri this''',
                "out": "Admin",
            }),

            ('h', 'Cheklov: ichkı slotlı obyektlar (Map)'),
            ('p', "`Map`, `Set`, `Date`, va'dalar kabilar **ichkı slotlar** bilan ishlaydı — oddiy proksi ularnı buzadı (`this` proksi bo'lıb qoladı). Yechım — **metodlarnı `bind(target)`** qilιsh (`get` tuzog'ıda)."),
            ("code", {
                "code": '''let map = new Map();
let proxy = new Proxy(map, {});

try {
  proxy.set("test", 1);   // ichki slotga kira olmaydi
} catch (e) {
  console.log(e.name);    // TypeError
}

// Yechim: metodlarni asl obyektga bog'lash
let proxy2 = new Proxy(map, {
  get(target, prop, receiver) {
    let value = Reflect.get(target, prop, receiver);
    return typeof value === "function" ? value.bind(target) : value;
  },
});

proxy2.set("test", 1);
console.log(proxy2.get("test"));   // 1 — ishlaydi!''',
                "out": '''TypeError
1''',
            }),

            ('h', 'O\'chiriladıgan proksilar (revocable)'),
            ('p', "**`Proxy.revocable(target, handler)`** `{proxy, revoke}` qaytaradı. **`revoke()`** chaqilgach, proksi **butunlay ishlamay** qoladı (har qanday amal TypeError)."),
            ("code", {
                "code": '''let object = { data: "Muhim ma'lumotlar" };

let { proxy, revoke } = Proxy.revocable(object, {});

console.log(proxy.data);   // Muhim ma'lumotlar

revoke();   // proksini o'chiramiz

try {
  console.log(proxy.data);
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": '''Muhim ma'lumotlar
TypeError''',
            }),
            ('warn', "Yana cheklovlar: **xususiy maydonlar** (`#field`) ham `bind` talab qiladı; **proksi !== asl obyekt** (`Set`/`Map`da identifikatsiya buziladi, masalan `allUsers.has(proxy)` → `false`)."),

            ('summary', [
                "**`new Proxy(target, handler)`** — obyekt atrofiga o'rovchı; **tuzoqlar** amallarnı ushlaydı.",
                "Keng tuzoqlar: **`get`/`set`** (standart qiymat, validatsiya), **`has`** (`in`), **`ownKeys`** (yashirιsh), **`apply`** (funksiya).",
                "Tuzoqlar **invariantlar**ga rioya qilsın (masalan `set` → `true`).",
                "**`Reflect`** amallarnı funksiya sifatıda beradı; tuzoqlarga mos, yo'naltirιsh va **`receiver`** uchun ideal.",
                "Cheklovlar: ichkı slotlı obyektlar/`#` maydonlar **`bind`** talab qiladı, proksi **≠** asl obyekt; **`Proxy.revocable`** o'chiradı.",
            ]),
        ],
        "exercises": [
            ("Obyekt atrofidagı o'rovchı?", ['Proxy', 'proxy']),
            ("O'qishnı ushlaydıgan tuzoq?", ['get']),
            ("Yozishnı ushlaydıgan tuzoq?", ['set']),
            ("Amallarnı asl obyektga yo'naltiruvchı yordamchı?", ['Reflect']),
            ("Proksinı o'chiradıgan metod?", ['Proxy.revocable', 'revocable', 'revoke']),
        ],
        "quiz": [
            ("Bo'sh handlerlı proksi?", ['Shaffof o\'rovchı', 'Xato', 'Hech narsa', 'target nusxası'], "Hammasını yo'naltiradı."),
            ("`get` tuzog'ı qachon?", ['Xususiyat o\'qilganda', 'Yozilganda', 'O\'chirilganda', 'in da'], "[[Get]]."),
            ("`set` tuzog'ı nima qaytarsın?", ['true (muvaffaqiyatda)', 'false doim', 'Qiymat', 'undefined'], "Aks holda TypeError."),
            ("`in` operatorını ushlaydı?", ['has', 'get', 'ownKeys', 'set'], "[[HasProperty]]."),
            ("`Object.keys` qaysı tuzoqlarnı?", ['ownKeys + getOwnPropertyDescriptor', 'get', 'has', 'set'], "Ikkalası."),
            ("`Reflect` nima uchun?", ['Amallarnı funksiya sifatıda', 'Obyekt yaratιsh', 'Xato', 'Massiv'], "Tuzoqlarga mos."),
            ("`receiver` nega kerak?", ['Getter\'da to\'g\'rı this uchun', 'Tezlik', 'Xato', 'length'], "Reflect.get."),
            ("Oddiy proksi `Map` bilan?", ['Buziladı (bind kerak)', 'Ishlaydı', 'Tezroq', 'Xato yo\'q'], "Ichkı slotlar."),
        ],
    },
]

HOMEWORK = [
    "1) `get` tuzog'ı bilan mavjud bo'lmagan kalitga standart qiymat (0 yoki '') qaytaradıgan proksi yozing.",
    "2) `set` tuzog'ı bilan faqat musbat sonlarnı qabul qiladıgan massiv proksisını yozing.",
    "3) `Proxy.revocable` bilan proksi yasab, `revoke()` dan keyin xato berishını tekshiring.",
]

EXTRA = [
    ("Proksinıng o'z xususiyatları bormı?", ['Yo\'q (ekzotık obyekt)', 'Ha', 'Faqat get', 'Doim'], "Hammasını yo'naltiradı."),
    ("Invariant nima?", ['Tuzoqlarga qo\'yilgan shart', 'Xato', 'Metod', 'Tuzoq'], "Izchillık kafolatı."),
    ("`apply` tuzog'ı nimani ushlaydı?", ['Funksiya chaqiruvını', 'Yozishnı', 'new\'nı', 'in\'nı'], "[[Call]]."),
    ("`construct` tuzog'ı?", ['new operatorını', 'Chaqiruvnı', 'O\'qishnı', 'delete\'nı'], "[[Construct]]."),
    ("Proksi `===` asl obyektga?", ['false (boshqa obyekt)', 'true', 'Xato', 'undefined'], "Identifikatsiya farqlı."),
]
