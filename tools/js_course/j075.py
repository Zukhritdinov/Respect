"""75-mavzu: Promislar zanjiri (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 75,
    "group": "Chuqur",
    "title": "Promislar zanjiri",
    "emoji": "⛓",
    "description": "Ketma-ket asinxron vazifalar uchun promislar zanjiri: .then yangi promis qaytaradi, ishlovchi qaytargan qiymat keyingi .then ga o'tadi, qaytarilgan promis esa kutiladi. Thenable obyektlar va kodni qayta ishlatiladigan funksiyalarga ajratish.",
}

LESSONS = [
    {
        "id": "75.1",
        "title": "Promislar zanjiri",
        "body": [
            ('h', 'Zanjir: .then().then().then()'),
            ('p', "**`promise.then(...)`** o'zı ham **yangı promis** qaytaradı — shuning uchun unda yana `.then` chaqırıb, **zanjir** quramız. Ishlovchı **qaytargan qiymat** o'sha promisning natijasıga aylanadı va **keyingı** `.then` ga o'tadı. Natijada qiymat zanjir bo'ylab oqadı: `1 → 2 → 4`."),
            ("code", {
                "code": '''let h = (result) => {
  console.log(result);
  return result * 2;     // qaytargan qiymat keyingi .then ga o'tadi
};

new Promise((resolve) => setTimeout(() => resolve(1), 100))
  .then(h)
  .then(h)
  .then(h);''',
                "out": '''1
2
4''',
            }),

            ('h', 'Klassik xato: bu zanjir emas'),
            ('p', "Yangı boshlovchilarning klassik xatosı: bitta promisga **ko'p mustaqıl** `.then` qo'shιsh — bu **zanjir emas**. Ular bir-biriga qiymat **uzatmaydi**, hamması **o'sha** promisning bir xil natijasını oladı."),
            ("code", {
                "code": '''let promise = new Promise((resolve) => setTimeout(() => resolve(1), 100));

promise.then((r) => console.log("A: " + r));
promise.then((r) => console.log("B: " + r));
promise.then((r) => console.log("C: " + r));
// hammasi bir xil natijani (1) oladi — zanjir emas''',
                "out": '''A: 1
B: 1
C: 1''',
            }),

            ('h', 'Ishlovchi promis qaytarsa — kutiladı'),
            ('p', "Agar `.then` ning ishlovchisı **promis qaytarsa**, zanjirning keyingı elementı u **bajarilishını kutadı**, keyin uning **natijasını** oladı. Shundaı qilıb asinxron amallar zanjirını quramız — bu safar oralıqda pauzalar bor."),
            ("code", {
                "code": '''new Promise((resolve) => setTimeout(() => resolve(1), 100))
  .then((result) => {
    console.log(result);               // 1
    return new Promise((res) => setTimeout(() => res(result * 2), 100));
  })
  .then((result) => {
    console.log(result);               // 2
    return new Promise((res) => setTimeout(() => res(result * 2), 100));
  })
  .then((result) => console.log(result)); // 4''',
                "out": '''1
2
4''',
            }),

            ('h', 'Misol: skriptlarnı ketma-ket yuklash'),
            ('p', "Promisli `loadScript` bilan skriptlarnı **birin-ketin** yuklamız: har `.then` ichida keyingı `loadScript` nı **`return`** qilamız — zanjir uni kutadı. Kod **pastga** o'sadı (tekis), «kolbeklar piramidası» yo'q."),
            ("code", {
                "code": '''function loadScript(src) {
  return new Promise((resolve) => setTimeout(() => resolve(src), 100));
}

loadScript("1.js")
  .then((s) => { console.log(s + " yuklandi"); return loadScript("2.js"); })
  .then((s) => { console.log(s + " yuklandi"); return loadScript("3.js"); })
  .then((s) => console.log(s + " yuklandi — hammasi tayyor"));''',
                "out": '''1.js yuklandi
2.js yuklandi
3.js yuklandi — hammasi tayyor''',
            }),
            ('warn', "Texnık jihatdan har `loadScript` ga `.then` nı **ichma-ich** qo'shsa ham bo'ladi, lekin unda kod yana **o'ngga o'sadi** — kolbeklardagi muammo qaytadı. Shuning uchun **zanjir** afzalroq."),

            ('h', 'Thenable obyektlar'),
            ('p', "Ishlovchı aynan promis emas, balkı **`.then` metodı bor** istalgan obyekt (**thenable**) nı qaytarishı mumkin — u promis kabı qayta ishlanadı. JS uning `then(resolve, reject)` metodını chaqiradı. Bu uchinchı tomon kutubxonalarıga o'z «promisga mos» obyektlarını berιsh imkonını beradı."),
            ("code", {
                "code": '''class Thenable {
  constructor(num) { this.num = num; }
  then(resolve, reject) {
    console.log("then metodi chaqirildi");
    setTimeout(() => resolve(this.num * 2), 100);   // promis kabi
  }
}

new Promise((resolve) => resolve(1))
  .then((result) => new Thenable(result))   // thenable qaytardik
  .then((result) => console.log("natija: " + result));''',
                "out": '''then metodi chaqirildi
natija: 2''',
            }),

            ('h', 'Real misol: fetch (tarmoq so\'rovı)'),
            ('p', "Frontend'da promislar ko'pincha **tarmoq so'rovları** uchun. `fetch(url)` promis qaytaradı → `response` obyektı; to'liq ma'lumotnı o'qιsh uchun `response.json()` (u ham promis). Quyida tarmoqnı **soxta fetch** bilan taqlıd qilamız."),
            ("code", {
                "code": '''// tarmoqni taqlid qiluvchi soxta fetch
function fetchUser() {
  return new Promise((resolve) =>
    setTimeout(() => resolve({
      json: () => Promise.resolve({ name: "iliakan", isAdmin: true }),
    }), 100)
  );
}

fetchUser()
  .then((response) => response.json())   // yana promis qaytaradi
  .then((user) => console.log("Foydalanuvchi: " + user.name));''',
                "out": "Foydalanuvchi: iliakan",
            }),

            ('h', 'Har doim promis qaytaring'),
            ('p', "Qoida: **barcha asinxron amallar promis qaytarsın** — shunda ulardan **keyin** boshqa amal rejalashtirιsh mumkin. Quyida `showUser` «ko'rsatιsh tugaganda» resolve qiladıgan promis qaytaradı, zanjirning keyingı `.then` esა uni kutadı."),
            ("code", {
                "code": '''function showUser(user) {
  return new Promise((resolve) => {
    console.log(user.name + " ko'rsatilmoqda...");
    setTimeout(() => resolve(user), 100);   // ko'rsatish tugadi
  });
}

Promise.resolve({ name: "iliakan" })
  .then(showUser)
  .then((user) => console.log(user.name + " ni ko'rsatish tugadi"));''',
                "out": '''iliakan ko'rsatilmoqda...
iliakan ni ko'rsatish tugadi''',
            }),
            ('idea', "Takrorlanadıgan kodnı **alohida funksiyalarga** (`loadJson`, `loadUser`, `showUser`...) ajratıb, zanjirnı toza va qayta ishlatiladıgan qilamız: `loadJson(url).then(loadUser).then(showUser)...`."),

            ('h', '.then yangı promis qaytaradı (to\'liq manzara)'),
            ('p', "`p2 = p1.then(...)` — `p2` **boshqa**, yangı promis. Ishlovchı: **qiymat qaytarsa** → shu qiymat bilan resolve; **promis/thenable qaytarsa** → uni kutib resolve/reject; **xato tashlasa** → shu xato bilan reject (keyingı `.catch` ushlaydı)."),
            ("code", {
                "code": '''let p1 = new Promise((resolve) => setTimeout(() => resolve(1), 100));
let p2 = p1.then((result) => result + 1);   // then YANGI promis qaytaradi

console.log(p2 instanceof Promise);   // true
console.log(p2 === p1);               // false — boshqa promis

p2.then((result) => console.log("p2 natijasi: " + result));   // 2

// ishlovchi xato tashlasa — keyingi promis rad etiladi
p1.then(() => { throw new Error("ishlovchida xato"); })
  .catch((err) => console.log("ushlandi: " + err.message));''',
                "out": '''true
false
p2 natijasi: 2
ushlandi: ishlovchida xato''',
            }),

            ('summary', [
                "**`.then` yangı promis qaytaradı** — shuning uchun zanjir quramız; ishlovchı qaytargan qiymat keyingı `.then` ga o'tadı.",
                "Bitta promisga **ko'p mustaqıl** `.then` — zanjir **emas**; hamması bir xil natija oladı.",
                "Ishlovchı **promis (yoki thenable) qaytarsa**, zanjir uni **kutadı**, keyin natijasını oladı.",
                "Asinxron amallar **promis qaytarsın** — ulardan keyin yana amal rejalashtirιsh uchun; kod **pastga** o'sadı.",
                "Ishlovchı: qiymat→resolve, promis→kutadı, **xato→reject** (keyingı `.catch` ushlaydı).",
            ]),
        ],
        "exercises": [
            (".then nima qaytaradı?", ['yangi promis', 'promis', 'promise']),
            ("Ishlovchı qaytargan qiymat qayerga boradı?", ['keyingi then', 'keyingi .then', 'keyingi']),
            (".then promis qaytarsa, zanjir nima qiladı?", ['kutadi', 'kutib turadi']),
            (".then metodı bor obyekt nomı?", ['thenable']),
            ("Ishlovchı xato tashlasa, keyingı promis?", ['rad etiladi', 'reject', 'rejected']),
        ],
        "quiz": [
            ("`.then().then().then()` nima?", ['Promislar zanjirı', 'Mustaqıl ishlovchilar', 'Xato', 'Kolbek'], "Qiymat oqadı."),
            ("Bitta promisga 3 ta `.then`?", ['Hammasi bir xil natija', 'Zanjir', '1→2→4', 'Xato'], "Mustaqıl."),
            ("Ishlovchı `return 5` qilsa?", ['5 keyingı .then ga o\'tadı', 'Zanjir to\'xtaydı', 'Xato', 'undefined'], "Natija."),
            ("Ishlovchı promis qaytarsa?", ['Zanjir uni kutadı', 'E\'tiborsız', 'Xato', 'Darhol'], "Natijasını oladı."),
            ("Thenable nima?", ['.then metodı bor obyekt', 'Promis', 'Funksiya', 'Massiv'], "Promis kabı."),
            ("`p2 = p1.then(f)` da `p2 === p1`?", ['false', 'true', 'Xato', 'undefined'], "Yangı promis."),
            ("Ishlovchıdagi `throw`?", ['Keyingı promisnı rad etadı', 'Zanjirnı buzadı', 'E\'tiborsız', 'resolve'], ".catch ushlaydı."),
            ("Nega asinxron amal promis qaytarsın?", ['Keyin amal rejalashtirιsh uchun', 'Tezlik', 'Majburiy', 'Xato kam'], "Kengaytiriladı."),
        ],
    },
]

HOMEWORK = [
    "1) `setTimeout` bilan 3 bosqichlı zanjir yozıb, qiymatnı `1 → 2 → 4` qiling.",
    "2) Ishlovchıda `return new Promise(...)` qaytarıb, oralıqda pauza hosil qiling.",
    "3) Zanjirda bir ishlovchıda `throw` qilıb, oxirda `.catch` bilan ushlang.",
]

EXTRA = [
    ("`promise.then(f).then(g)` da `g` qachon ishlaydı?", ['f tugab natija kelganda', 'Darhol', 'f bilan birga', 'Hech qachon'], "Zanjir."),
    ("Mustaqıl `.then` lar o'zaro?", ['Qiymat uzatmaydi', 'Zanjir', 'Kutadı', 'Xato'], "Bir xil natija."),
    ("`response.json()` nima qaytaradı?", ['Promis', 'Obyekt', 'Satr', 'undefined'], "Yana then kerak."),
    ("Thenable qanday ishlanadı?", ['Promis kabı (.then chaqiladı)', 'E\'tiborsız', 'Xato', 'Massiv kabı'], "resolve/reject."),
    ("Zanjir kodı qaysı tomonga o'sadı?", ['Pastga (tekis)', 'O\'ngga', 'Chapga', 'Yuqorıga'], "Piramidasız."),
]
