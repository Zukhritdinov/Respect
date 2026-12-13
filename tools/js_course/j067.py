"""67-mavzu: Xususiy va himoyalangan metodlar va xususiyatlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 67,
    "group": "Chuqur",
    "title": "Xususiy va himoyalangan metodlar va xususiyatlar",
    "emoji": "☕",
    "description": "Inkapsulyatsiya — ichki va tashqi interfeysni ajratish. Maydonlar: ochiq (public), xususiy (private, #) va amalda keng qo'llaniladigan himoyalangan (protected, _). Kofemashina misolida.",
}

LESSONS = [
    {
        "id": "67.1",
        "title": "Xususiy va himoyalangan metodlar va xususiyatlar",
        "body": [
            ('h', 'Inkapsulyatsiya: ichki va tashqı interfeys'),
            ('p', "OOP da a'zolar ikki guruhga: **tashqı interfeys** (tashqaridan ochıq) va **ichki interfeys** (faqat klass ichida). Kofemashina kabı — foydalanuvchı faqat tugmanı ko'radı, ichki detallar yashirin. JavaScriptda: **ochιq** (public) — hamma joydan; **xususiy** (private, `#`) — faqat klass ichida; **himoyalangan** (protected, `_`) — kelishuv, voris ham kiradı."),
            ("code", {
                "code": '''class CoffeeMachine {
  makeCoffee() { this.#heatWater(); return "qahva tayyor"; }
  #heatWater() { /* ichki detal - tashqaridan ko'rinmaydi */ }
}
let m = new CoffeeMachine();
console.log(m.makeCoffee());   // tashqi interfeys''',
                "out": "qahva tayyor",
            }),

            ('h', 'Himoyalangan «_» — kelishuv + aksessor'),
            ('p', "**`_`** prefiksı — bu **kelishuv** (til sintaksisı emas): bunday a'zoga tashqaridan tegilmaydi. Masalan `_waterAmount` nı **setter** orqalı nazorat qilish (manfiy suvnı rad etιsh), `power` nı esa faqat **getter** bilan **o'qish uchun** qilιsh."),
            ("code", {
                "code": '''class CoffeeMachine {
  _waterAmount = 0;
  constructor(power) { this._power = power; }
  set waterAmount(v) { if (v < 0) throw new Error("manfiy"); this._waterAmount = v; }
  get waterAmount() { return this._waterAmount; }
  get power() { return this._power; }   // setter yo'q -> faqat o'qish
}
let c = new CoffeeMachine(100);
c.waterAmount = 50;
console.log(c.waterAmount, c.power);   // 50 100
try { c.waterAmount = -10; }
catch (e) { console.log(e.message); }  // manfiy''',
                "out": '''50 100
manfiy''',
            }),
            ('p', "**Himoyalangan maydonlar meros bo'ladi** — voris klass metoddan `this._waterAmount` ga erkin murojaat qila oladı."),

            ('h', 'Xususiy «#» — til darajasıda'),
            ('p', "**`#`** bilan boshlangan a'zo (ES2022) — **haqiqatan xususiy**, faqat **shu klass** ichida. Tashqaridan yoki **vorisdan** murojaat — **`SyntaxError`**. `#` va oddiy nom **to'qnashmaydi** (`#waterAmount` va `waterAmount` birga bo'la oladı)."),
            ("code", {
                "code": '''class CoffeeMachine {
  #waterLimit = 200;
  #check(v) { if (v > this.#waterLimit) throw new Error("juda ko'p"); }
  fill(v) { this.#check(v); return v + " ml quyildi"; }
}
console.log(new CoffeeMachine().fill(150));   // ichkaridan - mumkin

try {
  new Function('class M { #x = 1; } new M().#x;');   // tashqaridan
} catch (e) { console.log(e.constructor.name); }   // SyntaxError''',
                "out": '''150 ml quyildi
SyntaxError''',
            }),

            ('h', '#private alohida: this[nom] ishlamaydi'),
            ('p', "Ochıq maydonga **`this[name]`** (dinamik nom) bilan murojaat mumkin, xususiyga esा **yo'q**: `this[\"#secret\"]` — bu **boshqa** («#secret» nomlı oddiy) xususiyat, `undefined`. Xususiyga faqat **`this.#secret`** sintaksisı bilan kiriladı. `#` kalitlar `Object.keys` da ham ko'rinmaydi."),
            ("code", {
                "code": '''class User {
  name = "Ali";
  #secret = "maxfiy";
  show() {
    let f = "name";
    return [this[f], String(this["#secret"]), this.#secret];
  }
}
let u = new User();
console.log(u.show().join(" | "));   // Ali | undefined | maxfiy
console.log(Object.keys(u).join(",")); // name (#secret yashirin)''',
                "out": '''Ali | undefined | maxfiy
name''',
            }),

            ('summary', [
                "**Inkapsulyatsiya** — ichki interfeysnı tashqisıdan ajratιsh (kofemashina kojuxı kabı).",
                "**Ochιq** (public) — tashqı interfeys; **xususiy** (`#`) va **himoyalangan** (`_`) — ichki.",
                "**`_`** — kelishuv (sintaksis emas), **meros bo'ladi**; getter/setter bilan nazorat va faqat-o'qιsh.",
                "**`#`** — til darajasıda xususiy, faqat shu klass; tashqaridan/vorisdan — `SyntaxError`.",
                "`#` maydon alohida: `this[name]` ishlamaydi, `Object.keys` da ko'rinmaydi.",
            ]),
        ],
        "exercises": [
            ("Ichki interfeysnı tashqisidan ajratιsh — bu ... ?", ['inkapsulyatsiya']),
            ("Himoyalangan maydon prefiksı?", ['_', 'pastki chiziq']),
            ("Xususiy maydon prefiksı?", ['#']),
            ("Faqat o'qιsh uchun qanday qilinadı?", ['Faqat getter', 'getter', 'setter siz']),
            ("`#` maydonga tashqaridan murojaat?", ['SyntaxError', 'xato', "mumkin emas"]),
        ],
        "quiz": [
            ("`_` prefiksı nima?", ['Kelishuv (protected)', 'Til sintaksisı', 'Xususiy', 'Global'], "Konvensiya."),
            ("`#` prefiksı nima?", ['Til darajasıda xususiy', 'Kelishuv', 'Himoyalangan', 'Ochιq'], "Private."),
            ("Faqat getter bo'lsa, yozısh?", ['Xato (setter yo\'q)', 'Ishlaydı', 'undefined', 'null'], "Read-only."),
            ("`_` maydon meros bo'ladımı?", ['Ha', 'Yo\'q', 'Ba\'zan', 'Xato'], "Protected meros."),
            ("`#` maydon vorisdan?", ['Kirιb bo\'lmaydi', 'Kiradı', 'Ba\'zan', 'Doim'], "Faqat shu klass."),
            ("`this[\"#secret\"]`?", ['undefined (boshqa xususiyat)', 'maxfiy', 'Xato', 'null'], "Dinamik yo'q."),
            ("`#` maydon `Object.keys` da?", ['Ko\'rinmaydi', 'Ko\'rinadi', 'Xato', 'null'], "Yashirin."),
            ("`#` va oddiy nom (waterAmount)?", ['To\'qnashmaydi', 'To\'qnashadı', 'Xato', 'Birlashadı'], "Alohida."),
        ],
    },
]

HOMEWORK = [
    "1) `_waterAmount` ni setter bilan manfiy qiymatdan himoyalang.",
    "2) `power` nı faqat getter bilan o'qιsh-uchun qiling.",
    "3) `#` xususiy maydon qo'shιb, unga tashqaridan kirιb bo'lmaslignı ko'ring.",
]

EXTRA = [
    ("Tashqι interfeys nima?", ['Tashqaridan ochıq a\'zolar', 'Xususiy', 'Yashirin', '#'], "Public."),
    ("Nega `_` (protected) `#` dan ko'proq ishlatiladi?", ['Voris kira oladı', 'Tezroq', 'Qisqa', 'Xato kam'], "Meros."),
    ("`get`/`set` o'rniga funksiya?", ['getWaterAmount/setWaterAmount moslashuvchan', 'Imkonsiz', 'Xato', 'Tezroq'], "Argumentlar."),
    ("`#waterAmount` va `waterAmount` aksessor?", ['Birga bo\'la oladı', 'To\'qnashadı', 'Xato', 'Imkonsiz'], "Alohida."),
    ("`#` ning funksionalligını kim ta'minlaydı?", ['Tilning o\'zı', 'Kelishuv', 'Dasturchı', 'Brauzer'], "Til darajası."),
]
