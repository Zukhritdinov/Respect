"""84-mavzu: Eksport va import (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 84,
    "group": "Chuqur",
    "title": "Eksport va import",
    "emoji": "🔀",
    "description": "export va import direktivalarining barcha variantlari: e'londan oldin va alohida eksport, import *, as bilan qayta nomlash, standart eksport (export default), «default» nomi va qayta eksport (export … from).",
}

_SAY = '''function sayHi(user) { return "Hello, " + user + "!"; }
function sayBye(user) { return "Bye, " + user + "!"; }
export { sayHi, sayBye };'''

LESSONS = [
    {
        "id": "84.1",
        "title": "Eksport va import",
        "body": [
            ('h', 'E\'londan oldin eksport'),
            ('p', "Istalgan e'lon — o'zgaruvchı, funksiya yoki klass — oldiga **`export`** qo'yıb, eksport qilinadıgan deb belgilaymız. Klass/funksiya eksportıdan keyin **nuqtalı vergul** qo'yilmaydi (u ifodaga aylanmaydi, baribir e'lon)."),
            ("code", {
                "files": {"data.mjs": '''export let months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"];
export const MODULES_YILI = 2015;
export class User {
  constructor(name) { this.name = name; }
}'''},
                "code": '''import { months, MODULES_YILI, User } from "./data.mjs";

console.log(months.length + " ta oy");
console.log(MODULES_YILI);
console.log(new User("John").name);''',
                "out": '''9 ta oy
2015
John''',
            }),

            ('h', 'E\'londan alohida eksport'),
            ('p', "`export` nı **alohida** — e'londan keyin (yoki oldin) ro'yxat ko'rinishıda yozιsh mumkın: **`export { sayHi, sayBye };`**."),
            ("code", {
                "files": {"say.mjs": _SAY},
                "code": '''import { sayHi, sayBye } from "./say.mjs";

console.log(sayHi("John"));   // Hello, John!
console.log(sayBye("John"));  // Bye, John!''',
                "out": '''Hello, John!
Bye, John!''',
            }),

            ('h', 'import * as — hammasını bitta obyektga'),
            ('p', "Import ro'yxatını figurali qavsda yozamız; hammasını kerak bo'lsa **`import * as <obj>`**. Lekin odatda **aniq ro'yxat** afzal: yig'uvchilar keraksız kodnı o'chiradı (**tree-shaking**), nomlar qisqaroq, kod tushunarliroq."),
            ("code", {
                "files": {"say.mjs": _SAY},
                "code": '''import * as say from "./say.mjs";

console.log(say.sayHi("John"));
console.log(say.sayBye("John"));''',
                "out": '''Hello, John!
Bye, John!''',
            }),

            ('h', '«as» bilan import va eksport'),
            ('p', "**`as`** boshqa nom bilan import qilιsh imkonını beradı: `import { sayHi as hi } ...`. Xuddı shu `export` uchun ham: `export { sayHi as hi }` — endı `hi` tashqı kod uchun **rasmiy** nom."),
            ("code", {
                "files": {"say.mjs": _SAY, "say2.mjs": '''function sayHi(user) { return "Hello, " + user + "!"; }
function sayBye(user) { return "Bye, " + user + "!"; }
export { sayHi as hi, sayBye as bye };'''},
                "code": '''import { sayHi as hi } from "./say.mjs";   // import'da as
console.log(hi("Ali"));                      // Hello, Ali!

import { hi as salom } from "./say2.mjs";   // export'da as (say2.mjs)
console.log(salom("Vali"));                  // Hello, Vali!''',
                "out": '''Hello, Ali!
Hello, Vali!''',
            }),

            ('h', 'Standart eksport (export default)'),
            ('p', "Modul **bitta narsa** e'lon qilsa (masalan `class User`), **`export default`** qulay: import **figurali qavssız** bo'ladı. Faylda **ko'pı bilan bitta** `export default`. Eslang: **qavslar — nomli eksport uchun**, default uchun **kerak emas**."),
            ("code", {
                "files": {"user.mjs": '''export default class User {
  constructor(name) { this.name = name; }
}'''},
                "code": '''import User from "./user.mjs";   // {User} emas, shunchaki User

console.log(new User("John").name);   // John''',
                "out": "John",
            }),

            ('h', 'Nomsiz standart eksport'),
            ('p', "Faylda bitta `export default` bo'lganı uchun, eksport qilinadıgan narsanıng **nomı bo'lιshi shart emas** — nomsız klass, funksiya yoki to'g'ridan-to'g'rı qiymat."),
            ("code", {
                "files": {
                    "cls.mjs": '''export default class {
  constructor() { this.who = "nomsiz klass"; }
}''',
                    "func.mjs": 'export default function (user) { return "Hello, " + user + "!"; }',
                    "arr.mjs": 'export default ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"];',
                },
                "code": '''import Anon from "./cls.mjs";
import greet from "./func.mjs";
import months from "./arr.mjs";

console.log(new Anon().who);   // nomsiz klass
console.log(greet("John"));    // Hello, John!
console.log(months.length);    // 9''',
                "out": '''nomsiz klass
Hello, John!
9''',
            }),
            ('warn', "**`default`siz** nomsız eksport — **xato**: `export class { ... }` → `SyntaxError`. Nomsız eksport faqat `export default` bilan ruxsat."),

            ('h', '«default» nomi va nomli bilan birga'),
            ('p', "Standart eksportnı nom sifatıda **`default`** bilan ham belgilash mumkın: `export { sayHi as default }`. Modul **standart + nomli** eksportlarnı birga bersa, ularnı `import { default as X, named }` bilan olamız; `import *` da **`.default`** — aynan standart eksport."),
            ("code", {
                "files": {"user2.mjs": '''export default class User {
  constructor(name) { this.name = name; }
}
export function sayHi(user) { return "Hello, " + user + "!"; }'''},
                "code": '''import { default as User, sayHi } from "./user2.mjs";

console.log(new User("John").name);   // John
console.log(sayHi("Ali"));            // Hello, Ali!

import * as user from "./user2.mjs";
console.log(user.default === User);   // true''',
                "out": '''John
Hello, Ali!
true''',
            }),

            ('h', 'Standart eksportlarga qarshı dalıl'),
            ('p', "Nomli eksport **nomini o'zı bilan olıb yuradı** — import'da **aynan o'sha nom** kerak. Standart eksportnı esა **istalgan nom** bilan import qilιsh mumkın (jamoa turlı nom qo'yιshi mumkın — unchalık yaxshı emas). Shuning uchun ba'zı jamoalar **faqat nomli** eksportnı afzal ko'radı."),
            ("code", {
                "files": {"user.mjs": '''export default class User {
  constructor(name) { this.name = name; }
}'''},
                "code": '''import User from "./user.mjs";     // ishlaydi
import MyUser from "./user.mjs";   // bu ham ishlaydi — istalgan nom

console.log(User === MyUser);   // true — aynan bitta klass''',
                "out": "true",
            }),

            ('h', 'Qayta eksport (export … from)'),
            ('p', "**`export … from`** biror narsanı import qilıb, darhol **qayta eksport** qiladı — «paket»nıng yagona **kirιsh nuqtasını** (`index`) yasash uchun qulay. Standart eksportnı qayta eksport: `export { default as User } from \"./user.mjs\"`."),
            ("code", {
                "files": {
                    "auth/user.mjs": '''export class User {
  constructor(name) { this.name = name; }
}''',
                    "auth/login.mjs": '''export function login() { return "login qilindi"; }
export function logout() { return "logout qilindi"; }''',
                    "auth/index.mjs": '''export { login, logout } from "./login.mjs";
export { User } from "./user.mjs";''',
                },
                "code": '''import { login, logout, User } from "./auth/index.mjs";

console.log(login());
console.log(logout());
console.log(new User("Ali").name);''',
                "out": '''login qilindi
logout qilindi
Ali''',
            }),
            ('warn', "Nozik jihat: **`export * from`** standart eksportnı **qayta eksport qilmaydi** — faqat nomlilarnı. Default kerak bo'lsa, uni **alohida** (`export { default } from ...`) yozιsh kerak."),
            ("code", {
                "files": {
                    "mod.mjs": '''export default 42;
export const x = 1;
export const y = 2;''',
                    "qayta.mjs": 'export * from "./mod.mjs";   // default QAYTA EKSPORT QILINMAYDI',
                },
                "code": '''import * as m from "./qayta.mjs";

console.log(Object.keys(m).join(","));   // x,y — default yo'q
console.log(m.default);                   // undefined''',
                "out": '''x,y
undefined''',
            }),

            ('summary', [
                "**`export`** e'londan oldin yoki alohida (`export { a, b }`); **`as`** bilan qayta nomlash mumkın.",
                "**`import { a, b }`** — aniq ro'yxat (afzal, tree-shaking); **`import * as obj`** — hammasını obyektga.",
                "**`export default`** — bitta «asosiy» narsa (faylda bitta), import **qavssız**, **istalgan nom** bilan.",
                "Standart + nomli birga bo'lsa: `import { default as X, named }`; `import *` da **`.default`**.",
                "**`export … from`** — qayta eksport (paket index'ı); **`export *`** **default'nı o'tkazιb yuboradı**.",
            ]),
        ],
        "exercises": [
            ("Hammasını bitta obyektga import?", ['import * as', 'import *']),
            ("Boshqa nom bilan import/eksport?", ['as']),
            ("Bitta asosiy narsa eksportı?", ['export default', 'default']),
            ("Faylda necha `export default`?", ['bitta', 'bir', '1']),
            ("Qayta eksport sintaksisı?", ['export ... from', 'export from', 'export … from']),
        ],
        "quiz": [
            ("`export default` import qilinadı:", ['Figurali qavssız', 'Qavs bilan', '* bilan', 'as bilan'], "Nomli — qavs bilan."),
            ("Faylda nechta `export default`?", ['Ko\'pı bilan bitta', 'Istalgancha', 'Kamida ikkı', 'Majburiy'], "Bitta asosiy."),
            ("`import * as obj` nima beradı?", ['Hamma eksportnı obyektda', 'Faqat default', 'Faqat birinchı', 'Xato'], "obj.name."),
            ("Nega aniq import ro'yxatı afzal?", ['Tree-shaking, tushunarlı', 'Majburiy', 'Tezroq yoziladi', 'Xato kam'], "Optimallashtirιsh."),
            ("`export default` nı import qilιsh nomı?", ['Istalgan', 'Faqat asl nom', 'default', 'Xato'], "Moslik qoidasi tavsiya."),
            ("`export { sayHi as default }`?", ['sayHi nı standart eksport qiladı', 'Xato', 'Nomli eksport', 'Import'], "default nomi."),
            ("`export * from` default'nı?", ['Qayta eksport qilmaydi', 'Qayta eksport qiladı', 'Xato beradı', 'Faqat default'], "Alohida kerak."),
            ("Qayta eksport nimaga kerak?", ['Paket kirιsh nuqtası (index)', 'Tezlik', 'Xato', 'Strict'], "Yagona nuqta."),
        ],
    },
]

HOMEWORK = [
    "1) Modulda 2 funksiyanı `export { a, b }` bilan eksport qilıb, `import * as` orqalı chaqiring.",
    "2) Bitta klassnı `export default` qilıb, uni **turlı nomlar** bilan import qilıb ko'ring.",
    "3) `auth/index.mjs` yasab, `export { ... } from` orqalı ikkı modulnı qayta eksport qiling.",
]

EXTRA = [
    ("`export class User {}` oxirıda `;`?", ['Kerak emas', 'Majburiy', 'Xato', 'Doim'], "E'lon, ifoda emas."),
    ("`import {MyUser} from './user.js'` (nomli `User`)?", ['Xato — aynan nom kerak', 'Ishlaydı', 'as qo\'shadı', 'default'], "Nomli — qat'iy."),
    ("`import` fayl oxirıda yozilsa?", ['Baribir ishlaydı (ko\'tariladi)', 'Xato', 'undefined', 'Oxirgı ishlaydı'], "Hoisting."),
    ("`default`siz nomsız eksport?", ['SyntaxError', 'Ishlaydı', 'undefined', 'default bo\'ladı'], "Nom kerak."),
    ("Nomli eksport nega yaxshı?", ['Nomini o\'zı bilan olıb yuradı', 'Tezroq', 'Qavssız', 'Bitta'], "Import'da qat'iy nom."),
]
