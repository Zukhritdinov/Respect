/* Darslar 169–200: ko'p o'lchovli tuzilmalar va o'rnatilgan funksiyalar */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const M = add("Ko'p o'lchovli tuzilmalar", "https://code.mu/ru/javascript/book/prime/multi/");
  const I = add("O'rnatilgan funksiyalar", "https://code.mu/ru/javascript/book/prime/inbuilt/");
  const fix = (q, bad, good) => ({ q, given: { js: bad }, givenTitle: "Xatoli kod", js: good });

  M(169, "arrays", "Ko'p o'lchovli massivlar", {
    theory: `
<p>Massiv elementlari boshqa massivlar bo'lishi mumkin. Bunday massiv <b>ikki o'lchovli</b> (ko'p o'lchovli) deyiladi — jadvalga o'xshaydi: tashqi indeks — qator, ichki indeks — ustun.</p>
<p>Elementga murojaat: <code>arr[qator][ustun]</code>.</p>`,
    examples: [{
      title: "Ikki o'lchovli massiv",
      js: `let arr = [
  ['a', 'b', 'c'],   // 0-qator
  ['d', 'e', 'f'],   // 1-qator
];
console.log(arr[0]);      // ['a', 'b', 'c']
console.log(arr[0][1]);   // 'b'
console.log(arr[1][2]);   // 'f'`
    }],
    tasks: [
      { q: "<code>[[1, 2], [3, 4], [5, 6]]</code> massividan 4 va 5 ni chiqaring.", js: `let arr = [[1, 2], [3, 4], [5, 6]];
console.log(arr[1][1]);   // 4
console.log(arr[2][0]);   // 5` },
      { q: "Shu massiv elementlari yig'indisini (siklsiz) toping.", js: `let arr = [[1, 2], [3, 4], [5, 6]];
let sum = arr[0][0] + arr[0][1] + arr[1][0] + arr[1][1] + arr[2][0] + arr[2][1];
console.log(sum);  // 21` }
    ]
  });

  M(170, "arrays-three-dimensional", "Uch o'lchovli massiv", {
    theory: `<p>Massiv ichida massiv, uning ichida yana massiv — <b>uch o'lchovli</b> massiv. Murojaat uchta indeks bilan: <code>arr[i][j][k]</code>.</p>`,
    examples: [{
      title: "Uch indeks",
      js: `let arr = [
  [[1, 2], [3, 4]],
  [[5, 6], [7, 8]],
];
console.log(arr[0][1][0]);  // 3
console.log(arr[1][1][1]);  // 8`
    }],
    tasks: [{
      q: "Yuqoridagi massivdan 6 sonini chiqaring.",
      js: `let arr = [
  [[1, 2], [3, 4]],
  [[5, 6], [7, 8]],
];
console.log(arr[1][0][1]);  // 6`
    }]
  });

  M(171, "arrays-arbitrary", "Ixtiyoriy massivlar", {
    theory: `<p>Ichki massivlarning uzunligi har xil bo'lishi, elementlar esa aralash (oddiy qiymat va massiv) bo'lishi mumkin.</p>`,
    examples: [{
      title: "Notekis massiv",
      js: `let arr = [1, [2, 3], [4, [5, 6]]];
console.log(arr[0]);        // 1
console.log(arr[1][1]);     // 3
console.log(arr[2][1][0]);  // 5`
    }],
    tasks: [{
      q: "<code>[[1, 2, 3], [4], [5, 6]]</code> massividagi har bir ichki massiv uzunligini chiqaring.",
      js: `let arr = [[1, 2, 3], [4], [5, 6]];
console.log(arr[0].length);  // 3
console.log(arr[1].length);  // 1
console.log(arr[2].length);  // 2`
    }]
  });

  M(172, "arrays-iteration", "Ko'p o'lchovli massivlarni aylanish", {
    theory: `<p>Ikki o'lchovli massiv <b>ikkita ichma-ich sikl</b> bilan aylaniladi: tashqisi qatorlarni, ichkisi qator elementlarini.</p>`,
    examples: [{
      title: "for-of bilan",
      js: `let arr = [[1, 2, 3], [4, 5, 6]];
for (let row of arr) {       // har bir qator
  for (let elem of row) {    // qator elementlari
    console.log(elem);
  }
}`
    }],
    tasks: [
      { q: "<code>[[1, 2, 3], [4, 5], [6]]</code> elementlari yig'indisini toping.", js: `let arr = [[1, 2, 3], [4, 5], [6]];
let sum = 0;
for (let row of arr) {
  for (let elem of row) {
    sum += elem;
  }
}
console.log(sum);  // 21` },
      { q: "Uch o'lchovli massiv elementlari yig'indisini toping.", js: `let arr = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]];
let sum = 0;
for (let a of arr) {
  for (let b of a) {
    for (let c of b) {
      sum += c;
    }
  }
}
console.log(sum);  // 36` }
    ]
  });

  M(173, "arrays-iteration-for", "Oddiy for bilan aylanish", {
    theory: `<p>Indekslar kerak bo'lsa, ichma-ich <code>for</code> ishlatiladi: <code>arr[i][j]</code>.</p>`,
    examples: [{
      title: "Indekslar bilan",
      js: `let arr = [['a', 'b'], ['c', 'd']];
for (let i = 0; i < arr.length; i++) {
  for (let j = 0; j < arr[i].length; j++) {   // har qatorning o'z uzunligi
    console.log(i, j, arr[i][j]);
  }
}`
    }],
    tasks: [{
      q: "Ikki o'lchovli massivning diagonal elementlarini (<code>arr[i][i]</code>) chiqaring.",
      js: `let arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
for (let i = 0; i < arr.length; i++) {
  console.log(arr[i][i]);   // 1, 5, 9
}`
    }]
  });

  M(174, "arrays-filling", "Ko'p o'lchovli massivlarni to'ldirish", {
    theory: `<p>Tashqi siklda yangi bo'sh massiv yaratib, ichki siklda uni to'ldiramiz, so'ng natija massiviga qo'shamiz.</p>`,
    examples: [{
      title: "3x3 massiv",
      js: `let arr = [];
for (let i = 0; i < 3; i++) {
  let row = [];                // yangi qator
  for (let j = 0; j < 3; j++) {
    row.push(j + 1);
  }
  arr.push(row);
}
console.log(arr);  // [[1,2,3],[1,2,3],[1,2,3]]`
    }],
    tasks: [{
      q: "<code>[['x','x','x','x'], ['x','x','x','x'], ['x','x','x','x']]</code> massivini sikl bilan yasang.",
      js: `let arr = [];
for (let i = 0; i < 3; i++) {
  let row = [];
  for (let j = 0; j < 4; j++) {
    row.push('x');
  }
  arr.push(row);
}
console.log(arr);`
    }]
  });

  M(175, "arrays-filling-ploblems", "To'ldirishdagi muammolar", {
    theory: `<p>Ko'p uchraydigan xato — ichki massivni sikldan <b>tashqarida</b> yaratish. Shunda barcha qatorlar <b>bitta</b> massivga ishora qiladi va elementlar hammasiga qo'shilib ketadi.</p>`,
    examples: [{
      title: "Xato va to'g'ri",
      js: `let row = [];             // XATO: bitta massiv
let bad = [];
for (let i = 0; i < 2; i++) {
  row.push(i);
  bad.push(row);
}
console.log(bad);         // [[0,1],[0,1]] — ikkalasi bir xil!`
    }],
    tasks: [fix("Natija <code>[[1,2,3],[1,2,3]]</code> bo'lishi kerak edi. Tuzating.", `let arr = [];
let row = [];
for (let i = 0; i < 2; i++) {
  for (let j = 1; j <= 3; j++) {
    row.push(j);
  }
  arr.push(row);
}
console.log(arr);`, `let arr = [];
for (let i = 0; i < 2; i++) {
  let row = [];               // har iteratsiyada yangi massiv
  for (let j = 1; j <= 3; j++) {
    row.push(j);
  }
  arr.push(row);
}
console.log(arr);`)]
  });

  M(176, "arrays-filling-order", "Tartib bilan to'ldirish", {
    theory: `<p>Massivni ketma-ket sonlar bilan to'ldirish uchun sikllardan tashqarida alohida <b>hisoblagich</b> ishlatiladi.</p>`,
    examples: [{
      title: "[[1,2,3],[4,5,6],[7,8,9]]",
      js: `let arr = [];
let k = 1;                     // umumiy hisoblagich
for (let i = 0; i < 3; i++) {
  let row = [];
  for (let j = 0; j < 3; j++) {
    row.push(k++);
  }
  arr.push(row);
}
console.log(arr);`
    }],
    tasks: [{
      q: "<code>[[2,4],[6,8],[10,12]]</code> massivini sikl bilan yasang.",
      js: `let arr = [];
let k = 2;
for (let i = 0; i < 3; i++) {
  let row = [];
  for (let j = 0; j < 2; j++) {
    row.push(k);
    k += 2;
  }
  arr.push(row);
}
console.log(arr);`
    }]
  });

  M(177, "objects", "Ko'p o'lchovli obyektlar", {
    theory: `<p>Obyekt qiymati ham obyekt bo'lishi mumkin. Murojaat: <code>obj.a.b</code> yoki <code>obj['a']['b']</code>.</p>`,
    examples: [{
      title: "Ichma-ich obyekt",
      js: `let user = {
  name: 'Ali',
  address: {
    city: 'Toshkent',
    street: 'Navoiy',
  },
};
console.log(user.address.city);        // 'Toshkent'
console.log(user['address']['street']); // 'Navoiy'`
    }],
    tasks: [{
      q: "<code>{a: {x: 1, y: 2}, b: {x: 3, y: 4}}</code> obyektidan 3 ni ikki xil usulda chiqaring.",
      js: `let obj = {a: {x: 1, y: 2}, b: {x: 3, y: 4}};
console.log(obj.b.x);        // nuqta orqali
console.log(obj['b']['x']);  // kvadrat qavs orqali`
    }]
  });

  M(178, "objects-iteration", "Ko'p o'lchovli obyektlarni aylanish", {
    theory: `<p>Ichma-ich <code>for-in</code> sikllari bilan: tashqi kalit, keyin ichki kalit.</p>`,
    examples: [{
      title: "Ikki daraja",
      js: `let obj = {a: {x: 1, y: 2}, b: {x: 3, y: 4}};
for (let k1 in obj) {
  for (let k2 in obj[k1]) {
    console.log(k1, k2, obj[k1][k2]);
  }
}`
    }],
    tasks: [
      { q: "Ikki darajali obyekt elementlari yig'indisini toping.", js: `let obj = {
  1: {1: 11, 2: 12, 3: 13},
  2: {1: 21, 2: 22, 3: 23},
  3: {1: 24, 2: 25, 3: 26},
};
let sum = 0;
for (let i in obj) {
  for (let j in obj[i]) {
    sum += obj[i][j];
  }
}
console.log(sum);  // 177` },
      { q: "Uch darajali obyekt elementlari yig'indisini toping.", js: `let obj = {
  1: {1: {1: 111, 2: 112, 3: 113}, 2: {1: 121, 2: 122, 3: 123}},
  2: {1: {1: 211, 2: 212, 3: 213}, 2: {1: 221, 2: 222, 3: 223}},
  3: {1: {1: 311, 2: 312, 3: 313}, 2: {1: 321, 2: 322, 3: 323}},
};
let sum = 0;
for (let i in obj) {
  for (let j in obj[i]) {
    for (let k in obj[i][j]) {
      sum += obj[i][j][k];
    }
  }
}
console.log(sum);  // 3906` }
    ]
  });

  M(179, "structures", "Ko'p o'lchovli tuzilmalar", {
    theory: `<p>Massiv va obyektlarni aralashtirib murakkab ma'lumotlar tuzilmasini yasash mumkin: obyekt ichida massiv, massiv ichida obyekt va hokazo.</p>`,
    examples: [{
      title: "Obyekt ichida massiv",
      js: `let data = {
  fruits: ['olma', 'nok'],
  vegs: ['sabzi', 'piyoz', 'kartoshka'],
};
console.log(data.fruits[1]);  // 'nok'
console.log(data['vegs'][2]); // 'kartoshka'`
    }],
    tasks: [{
      q: "Kurs va talabalar tuzilmasidan ikkinchi guruhning birinchi talabasini chiqaring.",
      js: `let course = {
  name: 'JS',
  groups: [
    ['Ali', 'Vali'],
    ['Gani', 'Sami'],
  ],
};
console.log(course.groups[1][0]);  // 'Gani'`
    }]
  });

  M(180, "structures-iteration", "Ko'p o'lchovli tuzilmalarni aylanish", {
    theory: `<p>Har bir daraja o'z turiga mos sikl bilan aylaniladi: obyekt — <code>for-in</code>, massiv — <code>for-of</code>.</p>`,
    examples: [{
      title: "Obyekt + massiv",
      js: `let data = {
  fruits: ['olma', 'nok'],
  vegs: ['sabzi', 'piyoz'],
};
for (let key in data) {           // obyekt
  for (let item of data[key]) {   // massiv
    console.log(key + ': ' + item);
  }
}`
    }],
    tasks: [{
      q: "<code>{a: [1, 2], b: [3, 4, 5]}</code> tuzilmasidagi barcha sonlar yig'indisini toping.",
      js: `let obj = {a: [1, 2], b: [3, 4, 5]};
let sum = 0;
for (let key in obj) {
  for (let num of obj[key]) {
    sum += num;
  }
}
console.log(sum);  // 15`
    }]
  });

  const employees = `let employees = [
  {name: 'name1', salary: 300},
  {name: 'name2', salary: 400},
  {name: 'name3', salary: 500},
];`;

  M(181, "array-of-objects", "Obyektlar massivi", {
    theory: `<p>Eng ko'p ishlatiladigan tuzilma — <b>obyektlar massivi</b>: masalan, foydalanuvchilar ro'yxati, mahsulotlar ro'yxati. Massiv <code>for-of</code> bilan aylaniladi, har bir obyekt xususiyatlari nuqta orqali olinadi.</p>`,
    examples: [{
      title: "Foydalanuvchilar",
      js: `let users = [
  {name: 'Ali', age: 20},
  {name: 'Vali', age: 25},
];
for (let user of users) {
  console.log(user.name + ' — ' + user.age);
}`
    }],
    tasks: [
      { q: "Har bir xodim ma'lumotini <code>ism - maosh</code> ko'rinishida chiqaring.", js: employees + `
for (let emp of employees) {
  console.log(emp.name + ' - ' + emp.salary);
}` },
      { q: "Barcha xodimlar maoshlari yig'indisini chiqaring.", js: employees + `
let sum = 0;
for (let emp of employees) {
  sum += emp.salary;
}
console.log(sum);  // 1200` },
      { q: "Yoshi 30 va undan katta xodimlar maoshlari yig'indisini chiqaring.", js: `let employees = [
  {name: 'name1', salary: 300, age: 28},
  {name: 'name2', salary: 400, age: 29},
  {name: 'name3', salary: 500, age: 30},
  {name: 'name4', salary: 600, age: 31},
  {name: 'name5', salary: 700, age: 32},
];
let sum = 0;
for (let emp of employees) {
  if (emp.age >= 30) {
    sum += emp.salary;
  }
}
console.log(sum);  // 1800` }
    ]
  });

  M(182, "vars-keys", "O'zgaruvchidan olingan kalitlar", {
    theory: `<p>Ko'p o'lchovli tuzilmada kalitlar o'zgaruvchilarda saqlanishi mumkin: <code>obj[key1][key2]</code>. Bunda nuqta ishlatib bo'lmaydi.</p>`,
    examples: [{
      title: "Kalit o'zgaruvchida",
      js: `let obj = {a: {x: 1, y: 2}, b: {x: 3, y: 4}};
let k1 = 'b';
let k2 = 'y';
console.log(obj[k1][k2]);   // 4`
    }],
    tasks: [{
      q: "<code>arr</code> massivida qator va ustun raqamlari <code>i</code>, <code>j</code> o'zgaruvchilarida. Shu elementni chiqaring.",
      js: `let arr = [[1, 2, 3], [4, 5, 6]];
let i = 1;
let j = 2;
console.log(arr[i][j]);   // 6`
    }]
  });

  M(183, "arrays-elements-adding", "Massivlarga element qo'shish", {
    theory: `<p>Ichki massivga element qo'shish: <code>arr[i].push(qiymat)</code>. Yangi qator qo'shish: <code>arr.push([...])</code>.</p>`,
    examples: [{
      title: "Ichki massivga push",
      js: `let arr = [[1, 2], [3, 4]];
arr[0].push(9);        // birinchi qatorga
arr.push([5, 6]);      // yangi qator
console.log(arr);      // [[1,2,9],[3,4],[5,6]]`
    }],
    tasks: [{
      q: "<code>{a: [1, 2], b: [3]}</code> obyektida <code>b</code> massiviga 4 ni, va yangi <code>c: [5]</code> massivini qo'shing.",
      js: `let obj = {a: [1, 2], b: [3]};
obj.b.push(4);
obj.c = [5];
console.log(obj);`
    }]
  });

  M(184, "objects-elements-adding", "Obyektlarga element qo'shish", {
    theory: `<p>Ichki obyektga yangi xususiyat: <code>obj.a.yangi = qiymat</code>. Massivdagi obyektga: <code>arr[0].kalit = qiymat</code>.</p>`,
    examples: [{
      title: "Ichki obyektga",
      js: `let user = {name: 'Ali', address: {city: 'Toshkent'}};
user.address.zip = '100000';      // ichki obyektga
console.log(user);`
    }],
    tasks: [{
      q: "Har bir xodim obyektiga <code>bonus</code> xususiyatini qo'shing — maoshning 10%.",
      js: employees + `
for (let emp of employees) {
  emp.bonus = emp.salary * 0.1;
}
console.log(employees);`
    }]
  });

  /* ---------- O'rnatilgan funksiyalar ---------- */

  I(185, "math/powering", "Darajalar: Math.pow, Math.sqrt", {
    theory: `
<p><code>Math</code> — matematik funksiyalar to'plami. <code>Math.pow(a, n)</code> — <code>a</code> ning <code>n</code>-darajasi (<code>a ** n</code> bilan bir xil). <code>Math.sqrt(x)</code> — kvadrat ildiz.</p>`,
    examples: [{
      title: "Daraja va ildiz",
      js: `console.log(Math.pow(2, 10));  // 1024
console.log(Math.sqrt(25));    // 5
console.log(Math.sqrt(2));     // 1.414...
console.log(27 ** (1/3));      // 3 — kub ildiz`
    }],
    tasks: [
      { q: "2 ning 10-darajasini va 245 ning kvadrat ildizini toping.", js: `console.log(Math.pow(2, 10));
console.log(Math.sqrt(245));` },
      { q: "<code>[4, 2, 5, 19, 13, 0, 10]</code> elementlari kvadratlari yig'indisining kvadrat ildizini toping.", js: `let arr = [4, 2, 5, 19, 13, 0, 10];
let sum = 0;
for (let elem of arr) {
  sum += Math.pow(elem, 2);
}
console.log(Math.sqrt(sum));` }
    ]
  });

  I(186, "math/rounding", "Yaxlitlash funksiyalari", {
    theory: `
<ul><li><code>Math.round(x)</code> — eng yaqin butun songa;</li>
<li><code>Math.ceil(x)</code> — yuqoriga;</li>
<li><code>Math.floor(x)</code> — pastga;</li>
<li><code>x.toFixed(n)</code> — <code>n</code> ta kasr raqamigacha (satr qaytaradi).</li></ul>`,
    examples: [{
      title: "Yaxlitlash",
      js: `let num = 6.578;
console.log(Math.round(num));  // 7
console.log(Math.ceil(num));   // 7
console.log(Math.floor(num));  // 6
console.log(num.toFixed(2));   // '6.58'`
    }],
    tasks: [{
      q: "379 ning kvadrat ildizini toping va uni butun songacha, keyin 1 va 2 kasr raqamigacha yaxlitlang.",
      js: `let res = Math.sqrt(379);
console.log(Math.round(res));     // 19
console.log(res.toFixed(1));      // '19.5'
console.log(res.toFixed(2));      // '19.47'`
    }]
  });

  I(187, "math/extremum", "Ekstremumlar: Math.max, Math.min", {
    theory: `<p><code>Math.max(a, b, ...)</code> — eng kattasi, <code>Math.min(...)</code> — eng kichigi. Massiv uchun spread: <code>Math.max(...arr)</code>.</p>`,
    examples: [{
      title: "Max va min",
      js: `console.log(Math.max(4, -2, 5, 19, 3));  // 19
console.log(Math.min(4, -2, 5, 19, 3));  // -2
let arr = [10, 3, 7];
console.log(Math.max(...arr));           // 10`
    }],
    tasks: [{
      q: "<code>4, -2, 5, 19, -130, 0, 10</code> sonlarining eng katta va eng kichigini toping.",
      js: `console.log(Math.max(4, -2, 5, 19, -130, 0, 10));  // 19
console.log(Math.min(4, -2, 5, 19, -130, 0, 10));  // -130`
    }]
  });

  I(188, "math/random", "Tasodifiy sonlar: Math.random", {
    theory: `<p><code>Math.random()</code> 0 (kiradi) dan 1 (kirmaydi) gacha tasodifiy kasr son qaytaradi. <code>min</code> dan <code>max</code> gacha butun son: <code>Math.floor(Math.random() * (max - min + 1)) + min</code>.</p>`,
    examples: [{
      title: "1 dan 100 gacha",
      js: `console.log(Math.random());                       // 0.123...
let num = Math.floor(Math.random() * 100) + 1;    // 1..100
console.log(num);`
    }],
    tasks: [
      { q: "1 dan 100 gacha tasodifiy butun son chiqaring.", js: `let num = Math.floor(Math.random() * 100) + 1;
console.log(num);` },
      { q: "Massivni 10 ta tasodifiy son (1–10) bilan to'ldiring.", js: `let arr = [];
for (let i = 0; i < 10; i++) {
  arr.push(Math.floor(Math.random() * 10) + 1);
}
console.log(arr);` }
    ]
  });

  I(189, "math/abs", "Modul: Math.abs", {
    theory: `<p><code>Math.abs(x)</code> sonning <b>moduli</b> (ishorasiz qiymati): <code>Math.abs(-5)</code> — 5.</p>`,
    examples: [{
      title: "Sonlar orasidagi masofa",
      js: `let a = 3;
let b = 10;
console.log(Math.abs(a - b));   // 7 — tartibdan qat'i nazar
console.log(Math.abs(-12));     // 12`
    }],
    tasks: [{
      q: "<code>a</code> va <code>b</code> sonlari ayirmasining modulini toping (masalan 3 va 5 → 2, 6 va 1 → 5).",
      js: `let a = 6;
let b = 1;
console.log(Math.abs(a - b));  // 5`
    }]
  });

  I(190, "string/case", "Harf registri", {
    theory: `<p><code>str.toUpperCase()</code> — katta harflarga, <code>str.toLowerCase()</code> — kichik harflarga o'tkazadi. Asl satr o'zgarmaydi — yangi satr qaytadi.</p>`,
    examples: [{
      title: "Registrni o'zgartirish",
      js: `let str = 'Salom Dunyo';
console.log(str.toUpperCase());  // 'SALOM DUNYO'
console.log(str.toLowerCase());  // 'salom dunyo'
console.log(str);                // asl satr o'zgarmadi`
    }],
    tasks: [{
      q: "<code>'js'</code> satrining birinchi harfini katta qiling: <code>'Js'</code>.",
      js: `let str = 'js';
let res = str[0].toUpperCase() + str.slice(1);
console.log(res);   // 'Js'`
    }]
  });

  I(191, "string/cutting", "Satrlarni kesish: slice, substring", {
    theory: `<p><code>str.slice(start, end)</code> — <code>start</code> dan <code>end</code> gacha (end kirmaydi). Manfiy indeks oxiridan sanaladi. <code>substring</code> ham shunga o'xshash, lekin manfiylarni 0 deb oladi.</p>`,
    examples: [{
      title: "slice",
      js: `let str = 'abcdefg';
console.log(str.slice(1, 4));   // 'bcd'
console.log(str.slice(3));      // 'defg' — oxirigacha
console.log(str.slice(-2));     // 'fg' — oxirgi 2 ta`
    }],
    tasks: [{
      q: "<code>'html css php'</code> satridan har bir so'zni <code>slice</code> bilan kesib oling.",
      js: `let str = 'html css php';
console.log(str.slice(0, 4));   // 'html'
console.log(str.slice(5, 8));   // 'css'
console.log(str.slice(9));      // 'php'`
    }]
  });

  I(192, "string/searching", "Satrlarda qidirish: indexOf, includes", {
    theory: `<p><code>str.indexOf(sub)</code> — birinchi uchragan o'rni (topilmasa <code>-1</code>). <code>str.includes(sub)</code> — bor-yo'qligi (<code>true</code>/<code>false</code>). <code>startsWith</code>, <code>endsWith</code> — boshi/oxiri.</p>`,
    examples: [{
      title: "Qidirish",
      js: `let str = 'abcde';
console.log(str.indexOf('c'));      // 2
console.log(str.indexOf('x'));      // -1
console.log(str.includes('bcd'));   // true
console.log(str.startsWith('ab'));  // true`
    }],
    tasks: [{
      q: "<code>'http://site.uz'</code> satri <code>'http://'</code> bilan boshlanishini tekshiring.",
      js: `let str = 'http://site.uz';
if (str.startsWith('http://')) {
  console.log('ha');
} else {
  console.log("yo'q");
}`
    }]
  });

  I(193, "string/replacing", "Satrlarda almashtirish: replace", {
    theory: `<p><code>str.replace(a, b)</code> — <b>birinchi</b> uchragan <code>a</code> ni <code>b</code> ga almashtiradi. Hammasini almashtirish — <code>str.replaceAll(a, b)</code>.</p>`,
    examples: [{
      title: "replace va replaceAll",
      js: `let str = '12-34-56';
console.log(str.replace('-', '!'));     // '12!34-56'
console.log(str.replaceAll('-', '!'));  // '12!34!56'`
    }],
    tasks: [{
      q: "<code>'31/12/2025'</code> sanasini <code>'31.12.2025'</code> ko'rinishiga keltiring.",
      js: `let date = '31/12/2025';
console.log(date.replaceAll('/', '.'));`
    }]
  });

  I(194, "string/splitting", "Satrni bo'lish: split, join", {
    theory: `<p><code>str.split(ajratgich)</code> satrni massivga bo'ladi. Teskarisi — <code>arr.join(ajratgich)</code> massivni satrga yig'adi.</p>`,
    examples: [{
      title: "split va join",
      js: `let str = 'a-b-c';
let arr = str.split('-');     // ['a', 'b', 'c']
console.log(arr);
console.log(arr.join('+'));   // 'a+b+c'
console.log('abc'.split('')); // ['a', 'b', 'c'] — har bir belgi`
    }],
    tasks: [
      { q: "<code>'2025-12-31'</code> sanasini <code>'31.12.2025'</code> ko'rinishiga keltiring.", js: `let date = '2025-12-31';
let parts = date.split('-');              // ['2025', '12', '31']
console.log(parts[2] + '.' + parts[1] + '.' + parts[0]);` },
      { q: "Satrni teskari aylantiring: <code>'12345'</code> → <code>'54321'</code>.", js: `let str = '12345';
console.log(str.split('').reverse().join(''));` }
    ]
  });

  I(195, "array/boundary-elements", "Chekka elementlar: push, pop, shift, unshift", {
    theory: `
<ul><li><code>push(x)</code> — oxiriga qo'shadi;</li>
<li><code>pop()</code> — oxirgisini olib tashlaydi va qaytaradi;</li>
<li><code>unshift(x)</code> — boshiga qo'shadi;</li>
<li><code>shift()</code> — birinchisini olib tashlaydi va qaytaradi.</li></ul>`,
    examples: [{
      title: "To'rt metod",
      js: `let arr = [1, 2, 3];
arr.push(4);           // [1, 2, 3, 4]
arr.unshift(0);        // [0, 1, 2, 3, 4]
let last = arr.pop();  // 4, arr: [0, 1, 2, 3]
let first = arr.shift(); // 0, arr: [1, 2, 3]
console.log(arr, last, first);`
    }],
    tasks: [{
      q: "<code>[1, 2, 3]</code> massivini <code>[0, 1, 2, 3, 4, 5]</code> ga aylantiring.",
      js: `let arr = [1, 2, 3];
arr.unshift(0);
arr.push(4, 5);       // push bir nechta qiymat oladi
console.log(arr);`
    }]
  });

  I(196, "array/parts", "Massiv qismlari: slice, concat, reverse", {
    theory: `<p><code>arr.slice(start, end)</code> — massivning bir qismini (nusxasini) qaytaradi. <code>arr.concat(arr2)</code> — birlashtiradi. <code>arr.reverse()</code> — tartibni teskari qiladi (asl massivni o'zgartiradi).</p>`,
    examples: [{
      title: "slice va concat",
      js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.slice(1, 3));     // [2, 3]
console.log(arr.slice(-2));       // [4, 5]
console.log([1, 2].concat([3, 4])); // [1, 2, 3, 4]`
    }],
    tasks: [{
      q: "<code>[1, 2, 3, 4, 5]</code> dan <code>[2, 3, 4]</code> qismini oling.",
      js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.slice(1, 4));`
    }]
  });

  I(197, "array/cutting", "Massivni kesish: splice", {
    theory: `<p><code>arr.splice(start, count, ...yangi)</code> — <code>start</code> dan <code>count</code> ta elementni o'chiradi va o'rniga yangilarini qo'yadi. <b>Asl massivni o'zgartiradi</b>, o'chirilganlarni qaytaradi.</p>`,
    examples: [{
      title: "O'chirish va qo'shish",
      js: `let arr = [1, 2, 3, 4, 5];
arr.splice(1, 2);              // 2 va 3 o'chdi
console.log(arr);              // [1, 4, 5]
arr.splice(1, 0, 'a', 'b');    // hech narsa o'chirmay qo'shamiz
console.log(arr);              // [1, 'a', 'b', 4, 5]`
    }],
    tasks: [{
      q: "<code>[1, 2, 3, 4, 5]</code> massivini <code>splice</code> bilan <code>[1, 'a', 'b', 2, 3, 4, 'c', 5, 'e']</code> ga aylantiring.",
      js: `let arr = [1, 2, 3, 4, 5];
arr.splice(1, 0, 'a', 'b');   // [1, a, b, 2, 3, 4, 5]
arr.splice(6, 0, 'c');        // [1, a, b, 2, 3, 4, c, 5]
arr.push('e');
console.log(arr);`
    }]
  });

  I(198, "array/searching", "Massivlarda qidirish: indexOf, includes", {
    theory: `<p><code>arr.indexOf(x)</code> — elementning birinchi indeksi (yo'q bo'lsa <code>-1</code>). <code>arr.includes(x)</code> — bor-yo'qligi.</p>`,
    examples: [{
      title: "Qidirish",
      js: `let arr = ['a', 'b', 'c', 'b'];
console.log(arr.indexOf('b'));    // 1
console.log(arr.indexOf('x'));    // -1
console.log(arr.includes('c'));   // true`
    }],
    tasks: [{
      q: "Massivda 3 soni bor-yo'qligini <code>includes</code> bilan, uning o'rnini <code>indexOf</code> bilan aniqlang.",
      js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.includes(3));  // true
console.log(arr.indexOf(3));   // 2`
    }]
  });

  I(199, "object/Object.keys", "Obyekt kalitlari: Object.keys", {
    theory: `<p><code>Object.keys(obj)</code> — kalitlar massivi, <code>Object.values(obj)</code> — qiymatlar massivi. Obyektdagi elementlar sonini bilish: <code>Object.keys(obj).length</code>.</p>`,
    examples: [{
      title: "Kalitlar va qiymatlar",
      js: `let obj = {a: 1, b: 2, c: 3};
console.log(Object.keys(obj));          // ['a', 'b', 'c']
console.log(Object.values(obj));        // [1, 2, 3]
console.log(Object.keys(obj).length);   // 3`
    }],
    tasks: [{
      q: "<code>{a: 1, b: 2, c: 3}</code> obyektining kalitlarini massiv sifatida oling va ularni <code>'-'</code> bilan birlashtiring.",
      js: `let obj = {a: 1, b: 2, c: 3};
console.log(Object.keys(obj).join('-'));  // 'a-b-c'`
    }]
  });

  I(200, "mistakes", "Amaliyot: xatolarni topish", {
    theory: `<p>O'rnatilgan funksiyalarda tipik xatolar: metod nomini noto'g'ri yozish, qavslarni unutish, natijani saqlamaslik (satr metodlari asl satrni o'zgartirmaydi), <code>slice</code> va <code>splice</code> ni adashtirish.</p>`,
    examples: [{
      title: "Natijani saqlash",
      js: `let str = 'abc';
str.toUpperCase();          // natija yo'qoldi
console.log(str);           // 'abc'
str = str.toUpperCase();    // to'g'ri
console.log(str);           // 'ABC'`
    }],
    tasks: [
      fix("Kod katta harfli satr chiqarishi kerak.", `let str = 'abc';
str.toUpperCase();
console.log(str);`, `let str = 'abc';
str = str.toUpperCase();      // natijani qayta yozamiz
console.log(str);`),
      fix("Kod sonni yaxlitlashi kerak.", `let num = 3.7;
console.log(Math.Round(num));`, `let num = 3.7;
console.log(Math.round(num));  // kichik harf bilan: round`),
      fix("Kod massivning oxirgi elementini chiqarishi kerak.", `let arr = [1, 2, 3];
console.log(arr.pop);`, `let arr = [1, 2, 3];
console.log(arr.pop());       // metod qavslar bilan chaqiriladi`),
      fix("Kod satrni so'zlarga bo'lishi kerak.", `let str = 'a b c';
let arr = str.split();
console.log(arr);`, `let str = 'a b c';
let arr = str.split(' ');     // ajratgich ko'rsatilishi kerak
console.log(arr);`)
    ]
  });
})();
