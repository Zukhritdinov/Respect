"""70-mavzu: Aralashmalar (mixins) (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 70,
    "group": "Chuqur",
    "title": "Aralashmalar (mixins)",
    "emoji": "🧩",
    "description": "JavaScript'da faqat bitta klassdan meros olinadi. Aralashmalar (mixins) — metodlarni nusxalash orqali funksionallik qo'shadigan obyektlar. Object.assign, aralashmalar merosi va super ([[HomeObject]]), hamda hodisalar uchun eventMixin.",
}

LESSONS = [
    {
        "id": "70.1",
        "title": "Aralashmalar (mixins)",
        "body": [
            ('h', 'Aralashma nima?'),
            ('p', "JavaScriptda obyektning **yagona `[[Prototype]]`** i bor — klass faqat **bitta** klassnı kengaytiradı. **Aralashma (mixin)** — metodlarini boshqa klasslarga **meros orqalı emas, nusxalash** orqalı beradıgan obyekt. Eng oddiy usul: foydalı metodlı obyekt yasab, **`Object.assign(Class.prototype, mixin)`** bilan prototipga nusxalash."),
            ("code", {
                "code": '''let sayHiMixin = {
  sayHi() { return "Salom, " + this.name; },
  sayBye() { return "Xayr, " + this.name; }
};
class User {
  constructor(name) { this.name = name; }
}
Object.assign(User.prototype, sayHiMixin);
console.log(new User("Ali").sayHi());   // Salom, Ali''',
                "out": "Salom, Ali",
            }),

            ('h', 'Meros + aralashma'),
            ('p', "Bu meros emas, **nusxalash** — shuning uchun klass boshqa klassdan **meros olιb** ham, aralashma bilan ham imkoniyat qo'shιsh mumkin."),
            ("code", {
                "code": '''let sayHiMixin = { sayHi() { return "Salom, " + this.name; } };
class Person {
  constructor(name) { this.name = name; }
  walk() { return this.name + " yurmoqda"; }
}
class User extends Person {}
Object.assign(User.prototype, sayHiMixin);

let u = new User("Vali");
console.log(u.walk());    // merosdan
console.log(u.sayHi());   // aralashmadan''',
                "out": '''Vali yurmoqda
Salom, Vali''',
            }),

            ('h', 'Aralashmalar merosı va [[HomeObject]]'),
            ('p', "Aralashmalar **bir-biridan** meros olishı mumkin (`__proto__`). Aralashma ichida **`super.say()`** chaqirilsa, u metodning **`[[HomeObject]]`** i (ya'ni aralashma) prototipıdan qidiriladi — **klass** prototipıdan emas. Shuning uchun User da ham `say` bo'lsa, `super.say` baribir **aralashma** zanjiridaginı oladı."),
            ("code", {
                "code": '''let sayMixin = { say(p) { return "mixin: " + p; } };
let sayHiMixin = {
  __proto__: sayMixin,
  sayHi() { return super.say("Salom, " + this.name); }
};
class User {
  constructor(name) { this.name = name; }
  say(p) { return "User: " + p; }
}
Object.assign(User.prototype, sayHiMixin);
console.log(new User("Ali").sayHi());   // mixin: ... (User.say emas!)''',
                "out": "mixin: Salom, Ali",
            }),

            ('h', 'eventMixin — hodisalar'),
            ('p', "Keng tarqalgan aralashma — **hodisalar**. `on(name, handler)` obuna qiladı, `off(...)` olıb tashlaydı, `trigger(name, ...args)` hodisa hosil qilıb barcha ishlov beruvchilarnı chaqiradı. Istalgan obyekt/klassga `Object.assign` bilan qo'shiladi — meros zanjiriga **aralashmasdan**."),
            ("code", {
                "code": '''let eventMixin = {
  on(e, h) { (this._h ||= {})[e] ||= []; this._h[e].push(h); },
  trigger(e, ...a) { (this._h?.[e] || []).forEach(h => h.apply(this, a)); }
};
class Menu {
  choose(v) { this.trigger("select", v); }
}
Object.assign(Menu.prototype, eventMixin);

let menu = new Menu();
let log = [];
menu.on("select", v => log.push("tanlandi: " + v));
menu.choose("123");
console.log(log[0]);   // tanlandi: 123''',
                "out": "tanlandi: 123",
            }),

            ('h', 'Konflikt xavfı'),
            ('p', "Aralashma klassning **mavjud metodını qayta yozsa** — konflikt. `Object.assign` **o'z** metodnı ustiga nusxalaydi. Shuning uchun aralashma metodlariga **noyob nom** berιsh kerak."),
            ("code", {
                "code": '''class User {
  constructor(name) { this.name = name; }
  toString() { return "User(" + this.name + ")"; }
}
let debugMixin = { toString() { return "[debug]"; } };
Object.assign(User.prototype, debugMixin);
console.log(String(new User("Ali")));   // [debug] (klass metodi yo'qoldi!)''',
                "out": "[debug]",
            }),

            ('summary', [
                "**Aralashma (mixin)** — metodlarini boshqa klasslarga **nusxalash** orqalı beradıgan obyekt (ko'p meros o'rniga).",
                "**`Object.assign(Class.prototype, mixin)`** — metodlarnı prototipga nusxalaydı (faqat o'z xususiyatlar).",
                "Meros bilan birga ishlatiladı: klass bir klassnı kengaytırıb, bir nechta aralashma qo'shadı.",
                "Aralashma ichidagi **`super`** uning **`[[HomeObject]]`** i orqalı ishlaydı (klass emas).",
                "**Konflikt** xavfı bor — aralashma metodlariga noyob nom bering (`eventMixin` kabı namuna).",
            ]),
        ],
        "exercises": [
            ("JavaScriptda nechta klassdan meros olinadı?", ['bitta', '1', 'bir']),
            ("Metodlarnı prototipga nusxalovchı metod?", ['Object.assign', 'assign']),
            ("Aralashma metodlarnı qanday beradı?", ['nusxalash', 'nusxalash orqali', 'Object.assign']),
            ("Hodisa hosil qiladıgan eventMixin metodı?", ['trigger', 'trigger()']),
            ("Aralashma metodlarıda super qaysı xususiyat orqalı?", ['[[HomeObject]]', 'HomeObject']),
        ],
        "quiz": [
            ("Aralashma nima?", ['Metodलarni nusxalovchı obyekt', 'Meros', 'Klass', 'Massiv'], "Mixin."),
            ("`Object.assign` nimani nusxalaydı?", ['O\'z xususiyatlarnı', 'Meros ham', 'Faqat getter', 'Hech narsa'], "Own."),
            ("Aralashma — meros?", ['Yo\'q (nusxalash)', 'Ha', 'Ba\'zan', 'Doim'], "Copy."),
            ("Aralashma + extends?", ['Birga ishlaydı', 'Imkonsız', 'Xato', 'Konflikt doim'], "Nusxalash."),
            ("Aralashma ichida `super.say`?", ['[[HomeObject]] prototipıdan', 'Klass prototipıdan', 'Global', 'Xato'], "Aralashma."),
            ("User da ham `say` bo'lsa, `super.say`?", ['Aralashmaniki', 'User.say', 'Xato', 'undefined'], "HomeObject."),
            ("eventMixin `on` nima qiladı?", ['Obuna qiladı', 'Hodisa hosil qiladı', 'O\'chiradı', 'Xato'], "Handler."),
            ("Aralashma mavjud metodnı qayta yozsa?", ['Konflikt (qayta yoziladı)', 'Xato', 'Birlashadı', 'Hech narsa'], "Noyob nom."),
        ],
    },
]

HOMEWORK = [
    "1) `sayHiMixin` ni `Object.assign` bilan `User.prototype` ga qo'shing.",
    "2) `extends` + aralashmani bir klassda birga ishlating.",
    "3) `eventMixin` (`on`/`trigger`) bilan oddiy hodisa tizimını yozing.",
]

EXTRA = [
    ("Ko'p meros JavaScriptda bormı?", ["Yo'q (aralashma bilan taqlid)", 'Ha', 'Ba\'zan', 'Doim'], "Bitta."),
    ("Aralashma metodları `enumerable`?", ['true (nusxalangan)', 'false', 'Xato', 'null'], "Object.assign."),
    ("`super` aralashma prototipıdan qidiradı chunkı?", ['[[HomeObject]] = aralashma', 'this', 'Klass', 'Global'], "Yaratilgan joy."),
    ("eventMixin `trigger` nima qiladı?", ['Ishlov beruvchilarnı chaqiradı', 'Obuna', 'O\'chiradı', 'Xato'], "Hosil qiladı."),
    ("Konfliktdan qanday qochιsh?", ['Noyob nom', 'Object.assign', 'super', 'Xato'], "Nom tanlash."),
]
