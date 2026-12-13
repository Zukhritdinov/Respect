"""53-mavzu: "new Function" sintaksisi (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 53,
    "group": "Chuqur",
    "title": "«new Function» sintaksisi",
    "emoji": "🏭",
    "description": "Funksiya yaratishning yana bir — kam ishlatiladigan, lekin ba'zan yagona — usuli: new Function([arg1, …, argN], functionBody). Funksiya ish vaqtida satrdan yaratiladi va uning [[Environment]] i doim global muhitga ishora qiladi.",
}

LESSONS = [
    {
        "id": "53.1",
        "title": "«new Function» sintaksisi",
        "body": [
            ('h', 'Sintaksis'),
            ('p', "Funksiya yaratishning yana bir varianti — **`new Function`** (kam ishlatiladi, lekin ba'zan yagona yechim): `let func = new Function([arg1, ..., argN], functionBody)`. Funksiya berilgan argumentlar va **satr** ko'rinishidagi tana bilan yaratiladi. Argumentsiz bo'lsa faqat tana yetadi."),
            ("code", {
                "code": '''let sum = new Function('a', 'b', 'return a + b');
console.log(sum(1, 2));   // 3

let sayHi = new Function('return "Hello"');
console.log(sayHi());     // Hello
console.log(sum.name);    // anonymous''',
                "out": '''3
Hello
anonymous''',
            }),

            ('h', 'Satrdan — ish vaqtida'),
            ('p', "Asosiy farqı: funksiya **ish vaqtida** berilgan satrdan to'liq «uchib turib» yaratiladi. Oldingı usullar funksiya e'lonini skriptda yozishni talab qiladi; `new Function` esa **istalgan satrni** funksiyaga aylantiradi — masalan serverdan olingan kodni. (Satrdagi sintaksis xatosı `new Function` chaqirilganda aniqlanadi.)"),
            ("code", {
                "code": '''let str = "let result = 1;" +
          "for (let i = 1; i <= n; i++) result *= i;" +
          "return result;";
let factorial = new Function('n', str);   // satrdan funksiya!
console.log(factorial(5));   // 120''',
                "out": "120",
            }),

            ('h', 'Yopilish: [[Environment]] global'),
            ('p', "Odatda funksiya o'zi yaratilgan lug'aviy muhitni `[[Environment]]` da eslab qoladı. Lekin **`new Function`** bilan yaratilganda `[[Environment]]` **doim global muhitga** ishora qiladı — shuning uchun u tashqı **lokal** o'zgaruvchilardan foydalana **olmaydi**, faqat global'larga kira oladı."),
            ("code", {
                "code": '''function getFunc() {
  let value = "test";
  let func = new Function('return typeof value');  // global muhit!
  return func;
}
console.log(getFunc()());   // undefined - lokal value ko'rinmaydi

function getFunc2() {
  let value = "test";
  return function() { return value; };  // oddiy - lug'aviy muhit
}
console.log(getFunc2()());  // test''',
                "out": '''undefined
test''',
            }),

            ('h', 'Nega bu foydali? Minifikatorlar'),
            ('p', "Agar `new Function` tashqı o'zgaruvchilarga kira olganda, **minifikatorlar** bilan muammo bo'lardı: minifikator lokal o'zgaruvchilarnı qisqartiradı (`userName` → `a`), lekin **satr ichidagi** nomni o'zgartirmaydi — kod buzilardı. `new Function` global'ga bog'langani uchun bu xavfsiz. Kerakli narsani **argument** orqalı uzating."),
            ("code", {
                "code": '''function greet(userName) {
  let f = new Function('name', 'return "Salom, " + name');
  return f(userName);   // argument orqali uzatamiz
}
console.log(greet("Ali"));   // Salom, Ali''',
                "out": "Salom, Ali",
            }),
            ('idea', "Tarixiy sabablarga ko'ra argumentlarni bitta satrda ham berish mumkin: `new Function('a,b', '...')` yoki `new Function('a , b', '...')` — uchalası ham `new Function('a','b','...')` ga teng."),

            ('summary', [
                "`new Function([args], body)` — funksiyani **ish vaqtida satrdan** yaratadı.",
                "Argumentlar alohida yoki bitta satrda vergul bilan beriladi; tana — satr.",
                "`new Function` funksiyasining `[[Environment]]` i **doim global** muhitga ishora qiladı.",
                "Shuning uchun u lokal tashqı o'zgaruvchilardan foydalana **olmaydi** — **minifikatorlar** bilan xavfsiz.",
                "Kerakli ma'lumotni funksiyaga **argument** orqalı uzating.",
            ]),
        ],
        "exercises": [
            ("Satrdan funksiya yaratadigan sintaksis?", ['new Function', 'new Function()']),
            ("`new Function` funksiyasining `[[Environment]]` i qayerga ishora qiladı?", ['global', 'global muhit', 'global muhitga']),
            ("`new Function` lokal tashqı o'zgaruvchiga kira oladımı? (ha/yo'q)", ["yo'q", 'yoq']),
            ("`new Function` da tana qanday beriladı?", ['satr', 'satr ko`rinishida', 'satr orqali']),
            ("`new Function` yaratgan funksiya `name` i?", ['anonymous']),
        ],
        "quiz": [
            ("`new Function('a','b','return a+b')(2,3)` natijası?", ['5', '23', 'NaN', 'Xato'], "Yig'indi."),
            ("`new Function` funksiyani qachon yaratadı?", ['Ish vaqtida (satrdan)', 'Kompilyatsiyada', 'Hech qachon', 'Yuklashda'], "Dinamik."),
            ("`new Function` `[[Environment]]` i?", ['Global muhit', 'Ota muhit', 'Lokal', 'Yo\'q'], "Global."),
            ("`new Function` lokal tashqı o'zgaruvchiga?", ['Kira olmaydi', 'Kira oladı', 'Ba\'zan', 'Doim'], "Faqat global."),
            ("Nega `[[Environment]]` global — bu foydalımı?", ['Ha - minifikatorlar bilan xavfsiz', 'Yo\'q', 'Farqsız', 'Xato'], "Himoya."),
            ("Minifikator satr ichidagi nomni?", ['O\'zgartirmaydi', 'O\'zgartiradı', 'O\'chiradı', 'Qisqartiradı'], "Faqat lokal."),
            ("`new Function` ga ma'lumotni qanday beramiz?", ['Argument orqalı', 'Global o\'zgaruvchı', 'Yopilish', 'Imkonsiz'], "Parametr."),
            ("Satrdagi sintaksis xatosı qachon aniqlanadı?", ['new Function chaqirilganda', 'Skript yuklanganda', 'Hech qachon', 'Kompilyatsiyada'], "Ish vaqtida."),
        ],
    },
]

HOMEWORK = [
    "1) `new Function` bilan ikki sonni ko'paytiruvchı funksiya yarating.",
    "2) `new Function` bilan yaratilgan funksiya lokal o'zgaruvchiga kira olmasligını ko'rsating.",
    "3) Satrdagi tana bilan `kvadrat(n)` (n*n) funksiyasını yarating.",
]

EXTRA = [
    ("`new Function` ning `length` i (`'a','b'`)?", ['2', '1', '0', '3'], "Parametrlar."),
    ("`new Function` qanday holatda yagona yechim?", ['Serverdan kelgan kod satrı', 'Oddiy funksiya', 'Sikl', 'Hech qachon'], "Dinamik kod."),
    ("`new Function` tana satrı — ... ?", ['Kod matnı (satr)', 'Obyekt', 'Massiv', 'Son'], "String."),
    ("Minifikator nima qiladı?", ['Kodni siqadı, nomlarni qisqartiradı', 'Kodni bajaradı', 'Xato topadı', 'Serverga yuboradı'], "Optimallashtirish."),
    ("3 xil argument yozuvı (`'a','b'` / `'a,b'`)?", ['Teng kuchlı', 'Har xil', 'Xato', 'Faqat birı ishlaydı'], "Bir xil."),
]
