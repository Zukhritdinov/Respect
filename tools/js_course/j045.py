"""45-mavzu: Mocha bilan avtomatik testlash (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 45,
    "group": "Fundamental",
    "title": "Mocha bilan avtomatik testlash",
    "emoji": "🧪",
    "description": "Avtomatik testlar nima uchun kerak, BDD (Behavior Driven Development) usuli: describe / it / assert spetsifikatsiyasi, Mocha + Chai, iterativ ishlab chiqish, ichma-ich describe, before/after hook'lari va assert funksiyalari.",
}

LESSONS = [
    {
        "id": "45.1",
        "title": "Mocha bilan avtomatik testlash",
        "body": [
            ('h', 'Testlar nima uchun kerak?'),
            ('p', "Funksiyani **qo'lda** qayta-qayta tekshirish oson emas: `f(2)` ni tuzatibmiz, lekin `f(1)` ni qayta tekshirishni unutib, uni buzib qo'yي$miz. **Avtomatik testlash** — testlar koddan **alohida** yoziladi va funksiyani turli usulda ishga tushirib, natijani **kutilgan** bilan solishtiradী. Har o'zgarishdan keyin **hammaسini** qayta tekshiradi."),
            ("code", {
                "code": '''function f(x) { return x * 2; }

// Avtomatik tekshiruv - har o'zgarishdan keyin HAMMASINI tekshiradi
function check(actual, expected, title) {
  console.log((actual === expected ? "\\u2713 " : "\\u2717 ") + title);
}
check(f(1), 2, "f(1) = 2");
check(f(2), 4, "f(2) = 4");
check(f(0), 0, "f(0) = 0");''',
                "out": '''✓ f(1) = 2
✓ f(2) = 4
✓ f(0) = 0''',
            }),

            ('h', 'BDD va spetsifikatsiya: describe / it / assert'),
            ('p', "**BDD** (Behavior Driven Development) — uchtasi bittada: ham **testlar**, ham **hujjat**, ham **ishlatish misollari**. Kod yozishdan oldin funksiya nima qilishini **spetsifikatsiya** (specification) bilan tasvirlaymiz:"),
            ("code", {
                "run": False,
                "code": '''describe("pow", function() {

  it("n darajaga ko'taradi", function() {
    assert.equal(pow(2, 3), 8);
  });

});''',
                "out": "// pow bo'sh bo'lsa test yiqiladi: undefined != 8",
            }),
            ("table", [
                ["Blok", "Vazifasi"],
                ["`describe(\"sarlavha\", fn)`", "qaysi funksionallikni tasvirlaymiz; `it` bloklarini guruhlaydी"],
                ["`it(\"tavsif\", fn)`", "aniq bir ishlatish usulini inson tilida tasvirlab, tekshiradী"],
                ["`assert.equal(a, b)`", "`a == b` ni tekshiradি; teng bo'lmasa xato tashlaydী"],
            ]),

            ('h', 'Iterativ ishlab chiqish va kutubxonalar'),
            ('p', "BDD jarayoni **iterativ**: (1) asosiy testlar bilan spetsifikatsiya, (2) boshlang'ich amalga oshirish, (3) Mocha bilan testlarni ishga tushirish, (4) o'tmaguncha tuzatish, (5) yangi testlar qo'shish (yiqilady), (6) 3-qadamga qaytish. Kutubxonalar: **Mocha** (`describe`/`it` + ishga tushirిsh), **Chai** (`assert.*`), **Sinon** (funksiyalarni kuzatish)."),
            ('idea', "**«Aldov» tuzog'i**: `pow` doim `return 8;` qilsa ham `assert.equal(pow(2,3), 8)` o'tadı — lekin funksiya noto'g'rı! Spetsifikatsiya mukammal emas. Yechim: **ko'proq test** (`pow(3,3) == 27`). **Bitta test — bitta narsani** tekshirادi, shunda nima xato ketganini aniq bilamιz."),

            ('h', 'Amalga oshirish va ichma-ich describe'),
            ('p', "To'g'ri `pow` ni yozib, uni ko'p qiymatda sinaymιz. Har `it` ni qo'lda yozmaslik uchun ularni `for` siklida **`makeTest`** bilan yaratamιz. `makeTest` faqat shu yerda kerak bo'lgani uchun uni **ichma-ich `describe`** ichiga guruhlaymιz (natijalarda qo'shimcha chekinish ko'rinadi)."),
            ("code", {
                "run": False,
                "code": '''function pow(x, n) {
  let result = 1;
  for (let i = 0; i < n; i++) result *= x;
  return result;
}

describe("pow", function() {
  describe("x ni 3-darajaga ko'taradi", function() {
    function makeTest(x) {
      let expected = x * x * x;
      it(`${x} ning 3-darajasi ${expected}`, function() {
        assert.equal(pow(x, 3), expected);
      });
    }
    for (let x = 1; x <= 5; x++) makeTest(x);
  });
});''',
                "out": "// 1..5 uchun 5 ta test - hammasi o'tadi",
            }),

            ('h', 'before/after va beforeEach/afterEach'),
            ('p', "Testlardan **oldin/keyin** (`before`/`after`) va **har** `it` dan oldin/keyin (`beforeEach`/`afterEach`) bajariladigan hook'lar berish mumkin — initsializatsiya, hisoblagichni nolga tushirish uchun. Bajarilish tartibi:"),
            ("code", {
                "run": False,
                "code": '''describe("test", function() {
  before(() => console.log("hammadan oldin"));
  after(() => console.log("hammadan keyin"));
  beforeEach(() => console.log("  har testdan oldin"));
  afterEach(() => console.log("  har testdan keyin"));

  it('test 1', () => console.log("  1"));
  it('test 2', () => console.log("  2"));
});''',
                "out": '''hammadan oldin
  har testdan oldin
  1
  har testdan keyin
  har testdan oldin
  2
  har testdan keyin
hammadan keyin''',
            }),

            ('h', "Spetsifikatsiyani kengaytirish va assert funksiyalari"),
            ('p', "Keyin yangi talab qo'shamιz: noto'g'rı `n` (manfiy/kasr) uchun `pow` **`NaN`** qaytarsin. Avval **yiqiladigan** testlarni yozib (`assert.isNaN(pow(2,-1))`), so'ng amalga oshirishga ikki qator qo'shamιz (`if (n<0) return NaN; if (Math.round(n)!=n) return NaN;`). Chai'ning boshqa funksiyalari:"),
            ("table", [
                ["Funksiya", "Tekshiradी"],
                ["`assert.equal(a, b)`", "`a == b`"],
                ["`assert.strictEqual(a, b)`", "`a === b` (qat'iy)"],
                ["`assert.notEqual(a, b)`", "`a != b`"],
                ["`assert.isTrue(v)` / `isFalse(v)`", "`v === true` / `v === false`"],
                ["`assert.isNaN(v)`", "`v` — `NaN`"],
            ]),

            ('summary', [
                "Avtomatik testlar koddan **alohida**; har o'zgarishdan keyin hammaسini tekshiradi.",
                "**BDD**: `describe` (guruh), `it` (holat), `assert.*` (tekshiruv) — test + hujjat + misol.",
                "Jarayon **iterativ**: avval yiqiladigan test, keyin amalga oshirish.",
                "**Bitta test — bitta narsani** tekshirsin.",
                "`before/after`, `beforeEach/afterEach` — tayyorgarlik hook'lari.",
            ]),
        ],
        "exercises": [
            ("Testlar koddan qanday yoziladi? (bitta so'z)", ['alohida', 'alohida yoziladi']),
            ("BDD'da guruhlaydigan blok nomi?", ['describe']),
            ("BDD'da aniq holatni tasvirlovchi blok?", ['it']),
            ("Tenglικni tekshiruvchi funksiya?", ['assert.equal', 'equal']),
            ("Bitta test nechta narsani tekshirsin?", ['1', 'bitta', 'bir']),
        ],
        "quiz": [
            ("BDD nima degani?", ['Behavior Driven Development', 'Big Data Design', 'Basic Debugドev', 'Build Deploy Done'], "Xulq-atvor asosida."),
            ("`describe` nima qiladি?", ['Testlarni guruhlaydী', 'Tenglικ tekshiradী', 'Funksiya bajaradী', 'Xato tashlaydী'], "Guruh."),
            ("`it` nima qiladি?", ['Bir holatni tasvirlab tekshiradী', 'Guruhlaydী', 'Kod yozadী', 'Sahifa ochadী'], "Holat."),
            ("`assert.equal(a, b)` nimani tekshiradী?", ['a == b', 'a === b', 'a != b', 'a > b'], "Tenglik."),
            ("«Aldov» (`return 8`) nimani ko'rsatadি?", ['Spetsifikatsiya mukammal emas', 'Test ortiqcha', 'Mocha buzildी', 'Kod to\'g\'rı'], "Ko'proq test kerak."),
            ("Bitta `it`da ko'p mustaqil tekshiruv?", ['Alohida testlarga bo\'linsin', 'Yaxshi', 'Zarur', 'Majburiy'], "Bitta narsa."),
            ("`beforeEach` qachon ishlaydি?", ['Har `it` dan oldın', 'Faqat bir marta', 'Oxirida', 'Hech qachon'], "Har test."),
            ("`assert.strictEqual` nimani tekshiradী?", ['a === b', 'a == b', 'a != b', 'NaN'], "Qat'iy."),
        ],
    },
]

HOMEWORK = [
    "1) `check(actual, expected, title)` yordamchı funksiyaسini yozib, bir funksiyani 3 holatda tekshiring.",
    "2) Bir funksiya uchun `describe`/`it`/`assert.equal` spetsifikatsiyasini yozing (ishga tushirmasdan).",
    "3) `before/after` va `beforeEach/afterEach` bajarilish tartibini yozib chiqing.",
]

EXTRA = [
    ("Avtomatik test qo'ldagi tekshiruvdan nega yaxshi?", ['Har o\'zgarishdan keyin hammasini tekshirादi', 'Tezroq yoziladi', 'Qisqa', 'Kerak emas'], "Unutmaydী."),
    ("Chai qaysi kutubxona?", ['assert.* (tekshiruvlar)', 'describe/it', 'funksiya kuzatিsh', 'brauzer'], "Tasdiqlar."),
    ("Mocha nima beradী?", ['describe/it + ishga tushirish', 'assert.*', 'spy', 'DOM'], "Freymvork."),
    ("`assert.isNaN(v)` nimani tekshiradী?", ['v - NaN', 'v - true', 'v - null', 'v == 0'], "NaN."),
    ("BDD spetsifikatsiyasini uch usulda ishlatिsh:", ['test, hujjat, misol', 'faqat test', 'faqat hujjat', 'kod, test, deploy'], "Uchtasi bittada."),
]
