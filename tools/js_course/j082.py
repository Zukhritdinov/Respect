"""82-mavzu: Asinxron iteratorlar va generatorlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 82,
    "group": "Chuqur",
    "title": "Asinxron iteratorlar va generatorlar",
    "emoji": "📄",
    "description": "Asinxron iteratorlar asinxron keladigan ma'lumotlarni — masalan, tarmoqdan qismlarga bo'lib yuklanadiganlarni — aylanib chiqish imkonini beradi. Symbol.asyncIterator, for await..of, async function* va sahifali API dan o'qishning real misoli.",
}

LESSONS = [
    {
        "id": "82.1",
        "title": "Asinxron iteratorlar va generatorlar",
        "body": [
            ('h', 'Oddiy iterator — eslatma'),
            ('p', "Asinxron iteratorlar **asinxron kelgan** ma'lumotlarnı (tarmoqdan qismlarga bo'lıb yuklanganını) aylanıb chiqιsh imkonını beradı. Avval oddiy, **sinxron** iteratornı eslaylik — `Symbol.iterator` va `next()` bilan `range`."),
            ("code", {
                "code": '''let range = {
  from: 1,
  to: 5,
  [Symbol.iterator]() {
    return {
      current: this.from,
      last: this.to,
      next() {
        if (this.current <= this.last) return { done: false, value: this.current++ };
        return { done: true };
      },
    };
  },
};

for (let value of range) console.log(value);   // 1,2,3,4,5''',
                "out": '''1
2
3
4
5''',
            }),

            ('h', 'Asinxron iteratorlar'),
            ('p', "Obyektnı **asinxron** iteratsiya qilinadıgan qilιsh uchun: `Symbol.iterator` **o'rniga `Symbol.asyncIterator`**, `next()` **promis** qaytarsın (yoki `async`), va aylanıb chiqιsh uchun **`for await (let x of ...)`**. Endı `range` qiymatnı **soniyasıga bittadan** (bu yerda pauza bilan) qaytaradı."),
            ("code", {
                "code": '''let range = {
  from: 1,
  to: 5,
  [Symbol.asyncIterator]() {              // (1) async iterator
    return {
      current: this.from,
      last: this.to,
      async next() {                      // (2) promis qaytaradi
        await new Promise((resolve) => setTimeout(resolve, 50));  // (3) pauza
        if (this.current <= this.last) return { done: false, value: this.current++ };
        return { done: true };
      },
    };
  },
};

(async () => {
  for await (let value of range) console.log(value);   // (4) 1..5
})();''',
                "out": '''1
2
3
4
5''',
            }),
            ('idea', "Shpargalka: **iterator** — `Symbol.iterator`, `next()` istalgan qiymat, **`for..of`**. **Asinxron** — `Symbol.asyncIterator`, `next()` **promis**, **`for await..of`**."),

            ('h', 'Yoyιsh operatorı asinxron ishlamaydi'),
            ('p', "Sinxron iteratornı kutadıgan narsalar asinxron bilan ishlamaydi. Masalan, **yoyιsh `...`** `await`sız `Symbol.iterator` nı kutadı — unga `Symbol.asyncIterator` mos kelmaydi."),
            ("code", {
                "code": '''let range = {
  from: 1,
  to: 5,
  [Symbol.asyncIterator]() {
    return { async next() { return { done: true }; } };
  },
};

try {
  console.log([...range]);   // Symbol.iterator yo'q!
} catch (e) {
  console.log(e.name + ": range iteratsiya qilinmaydi");
}''',
                "out": "TypeError: range iteratsiya qilinmaydi",
            }),

            ('h', 'Oddiy generator — eslatma'),
            ('p', "Oddiy generatorda **`await` ishlatıb bo'lmaydi** — barcha qiymat **sinxron** kelishı kerak (`for..of` sinxron konstruksiya)."),
            ("code", {
                "code": '''function* generateSequence(start, end) {
  for (let i = start; i <= end; i++) yield i;
}

for (let value of generateSequence(1, 5)) console.log(value);   // 1..5''',
                "out": '''1
2
3
4
5''',
            }),

            ('h', 'async function*'),
            ('p', "Generator tanasıda `await` kerak bo'lsa — boshıga **`async`** qo'shamız. Endı **`async function*`** ichida `await`, promislar va boshqa asinxron funksiyalar ishlatısh mumkın; aylanıb chiqιsh — **`for await..of`**."),
            ("code", {
                "code": '''async function* generateSequence(start, end) {
  for (let i = start; i <= end; i++) {
    await new Promise((resolve) => setTimeout(resolve, 50));   // yashasin, await!
    yield i;
  }
}

(async () => {
  for await (let value of generateSequence(1, 5)) console.log(value);   // 1..5
})();''',
                "out": '''1
2
3
4
5''',
            }),

            ('h', 'Asinxron generatorning next()'),
            ('p', "Asinxron generatorning **`next()`** ham endı **promis** qaytaradı — qiymatnı olιsh uchun **`await`** qo'shamız: `result = await generator.next()`."),
            ("code", {
                "code": '''async function* generateSequence(start, end) {
  for (let i = start; i <= end; i++) {
    await new Promise((resolve) => setTimeout(resolve, 50));
    yield i;
  }
}

(async () => {
  let generator = generateSequence(1, 2);

  let p = generator.next();
  console.log(p instanceof Promise);                     // true
  console.log(JSON.stringify(await p));                  // {value:1, done:false}
  console.log(JSON.stringify(await generator.next()));   // {value:2, done:false}
  console.log(JSON.stringify(await generator.next()));   // {done:true}
})();''',
                "out": '''true
{"value":1,"done":false}
{"value":2,"done":false}
{"done":true}''',
            }),

            ('h', 'Asinxron iteratsiya qilinadıgan obyektlar'),
            ('p', "`Symbol.iterator` uchun odatıy amaliyot — **generator** qaytarιsh. Asinxron amallar kerak bo'lsa, uni **`async *[Symbol.asyncIterator]()`** ga almashtiramız — qiymatlar orasıda kechikιsh bilan keladı."),
            ("code", {
                "code": '''let range = {
  from: 1,
  to: 5,

  async *[Symbol.asyncIterator]() {   // async function*() bilan bir xil
    for (let value = this.from; value <= this.to; value++) {
      await new Promise((resolve) => setTimeout(resolve, 50));   // pauza
      yield value;
    }
  },
};

(async () => {
  for await (let value of range) console.log(value);   // 1..5
})();''',
                "out": '''1
2
3
4
5''',
            }),

            ('h', 'Real amaliy misol: sahifali API'),
            ('p', "Ko'p xizmatlar ma'lumotnı **sahifalab** beradı: har so'rov bir sahifa elementnı va **keyingı sahifa** manzilını qaytaradı (masalan, GitHub kommitları). Asinxron generator sahifalash mexanikasını **ichıga yashiradı** — biz uchun bu shunchaki `for await..of`. Quyida tarmoqnı **soxta API** bilan taqlıd qilamız."),
            ("code", {
                "code": '''// soxta sahifali API: har sahifada 3 element + keyingi sahifa
function api(page) {
  let pages = {
    1: { items: ["#1", "#2", "#3"], next: 2 },
    2: { items: ["#4", "#5", "#6"], next: 3 },
    3: { items: ["#7", "#8", "#9"], next: null },
  };
  return new Promise((resolve) => setTimeout(() => resolve(pages[page]), 50));
}

async function* fetchItems() {
  let page = 1;
  while (page) {
    let data = await api(page);              // tarmoq so'rovi
    for (let item of data.items) yield item;
    page = data.next;                        // oxirida null
  }
}

(async () => {
  let count = 0;
  for await (let item of fetchItems()) {
    console.log(item);
    if (++count === 5) break;                // 3-sahifa so'ralmaydi
  }
})();''',
                "out": '''#1
#2
#3
#4
#5''',
            }),

            ('summary', [
                "Asinxron ma'lumotlar uchun **`Symbol.asyncIterator`** + **`for await..of`** ishlatiladı.",
                "Asinxron iterator **`next()`** si **promis** qaytaradı; sinxron bilan farqı — shu va `Symbol.(async)Iterator`.",
                "**`async function*`** — tanasıda `await` ishlatsa bo'ladıgan generator; `next()` si ham promis.",
                "**Yoyιsh `...`** va boshqa sinxron vositalar asinxron iteratorda ishlamaydi.",
                "Asinxron generator **sahifalash/oqım** mexanikasını yashiradı — tashqaridan shunchaki `for await..of`.",
            ]),
        ],
        "exercises": [
            ("Asinxron iterator metodı nomı?", ['Symbol.asyncIterator']),
            ("Asinxron iteratsiya tsiklı?", ['for await..of', 'for await', 'for await of']),
            ("Asinxron generator e'lonı?", ['async function*', 'async function *']),
            ("Asinxron `next()` nima qaytaradı?", ['promis', 'promise']),
            ("Asinxron iteratorda yoyιsh `...`?", ['ishlamaydi', 'ishlamaydı']),
        ],
        "quiz": [
            ("Asinxron ma'lumot uchun qaysı metod?", ['Symbol.asyncIterator', 'Symbol.iterator', 'next', 'async'], "for await..of bilan."),
            ("Asinxron iterator `next()` nima qaytaradı?", ['Promis ({value,done} bilan)', '{value,done}', 'Qiymat', 'undefined'], "await kerak."),
            ("Asinxron iteratsiya tsiklı?", ['for await..of', 'for..of', 'while', 'forEach'], "await qo'shilgan."),
            ("Oddiy generatorda `await`?", ['Ishlatıb bo\'lmaydi', 'Ishlaydı', 'Avtomatık', 'Faqat for..of'], "async* kerak."),
            ("`async function*` e'lonı nima beradı?", ['Asinxron generator', 'Oddiy generator', 'Promis', 'Funksiya'], "await ishlatsa bo'ladı."),
            ("Asinxron generator `next()`?", ['Promis qaytaradı', '{value,done}', 'undefined', 'Xato'], "await generator.next()."),
            ("`[...asyncRange]`?", ['TypeError (Symbol.iterator yo\'q)', 'Massiv', 'Promis', 'Ishlaydı'], "Sinxron kutadı."),
            ("Sahifali API uchun eng qulay?", ['Asinxron generator', 'Oddiy sikl', 'Promise.all', 'Kolbek'], "for await..of yashiradı."),
        ],
    },
]

HOMEWORK = [
    "1) `range` obyektını `Symbol.asyncIterator` va `async next()` (setTimeout bilan) qilıb yozing.",
    "2) `async function*` generatorı yozıb, `for await..of` bilan aylanıb chiqing.",
    "3) Soxta sahifali API yozıb, asinxron generator orqalı `for await..of` bilan N element oling.",
]

EXTRA = [
    ("`Symbol.iterator` o'rniga asinxronda?", ['Symbol.asyncIterator', 'Symbol.async', 'asyncIterator', 'next'], "Shpargalka."),
    ("`for await..of` qayerda ishlaydı?", ['async funksiya ichida', 'Hamma joyda', 'Faqat generatorda', 'Hech qayerda'], "await kerak."),
    ("Asinxron generatorda `yield`?", ['await bilan birga ishlaydı', 'Ishlamaydi', 'Sinxron', 'Xato'], "async function*."),
    ("Sinxron vositalar asinxronda?", ['Ishlamaydi (yoyιsh, for..of)', 'Ishlaydı', 'Avtomatık', 'Faqat next'], "await kerak."),
    ("Streams (oqımlar) API qayerda?", ['Ba\'zı muhitlar (brauzer)', 'Hamma joyda', 'Node faqat', 'Hech qayerda'], "Oqım bilan ishlash."),
]
