/* Darslar 103–141: shartlar (if-else, switch, ternar operator) */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const C = add("Shartlar", "https://code.mu/ru/javascript/book/prime/conditions/");

  C(103, "if-else", "if-else konstruksiyasi", {
    theory: `
<p><code>if-else</code> — <b>shartga qarab</b> u yoki bu kodni bajarish imkonini beradi.</p>
<p><code>if (shart) { ... } else { ... }</code>: shart <b>to'g'ri</b> (true) bo'lsa birinchi blok, aks holda <code>else</code> bloki ishlaydi.</p>`,
    examples: [{
      title: "Sonni tekshirish",
      js: `let num = 5;

if (num > 0) {               // shart: num noldan kattami?
  console.log('musbat');     // ha — shu qator ishlaydi
} else {
  console.log('musbat emas'); // yo'q — shu qator ishlaydi
}`
    }],
    tasks: [{
      q: "<code>test</code> o'zgaruvchisi <code>0</code> ga teng bo'lmasa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.",
      js: `let test = 3;

if (test != 0) {        // != — "teng emas"
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(104, "less-more-operators", "Katta va kichik operatorlari", {
    theory: `
<p>Taqqoslash operatorlari: <code>&gt;</code> katta, <code>&lt;</code> kichik, <code>&gt;=</code> katta yoki teng, <code>&lt;=</code> kichik yoki teng. Natija har doim <code>true</code> yoki <code>false</code>.</p>`,
    examples: [{
      title: "Taqqoslash natijasi",
      js: `console.log(5 > 3);   // true
console.log(5 < 3);   // false
console.log(5 >= 5);  // true — teng bo'lsa ham to'g'ri
console.log(4 <= 3);  // false`
    }],
    tasks: [
      { q: "<code>test</code> 10 dan katta bo'lsa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.", js: `let test = 11;
if (test > 10) {
  console.log('+++');
} else {
  console.log('---');
}` },
      { q: "<code>test</code> 10 dan kichik yoki teng bo'lsa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.", js: `let test = 10;
if (test <= 10) {      // 10 ning o'zi ham to'g'ri keladi
  console.log('+++');
} else {
  console.log('---');
}` }
    ]
  });

  C(105, "equality-checking", "Tenglikka tekshirish", {
    theory: `
<p>Tenglik <code>==</code> bilan tekshiriladi. Diqqat: bitta <code>=</code> — bu <b>qiymat berish</b>, taqqoslash emas!</p>`,
    examples: [{
      title: "== operatori",
      js: `let test = 0;

if (test == 0) {          // ikki marta = : taqqoslash
  console.log('nolga teng');
} else {
  console.log('nolga teng emas');
}`
    }],
    tasks: [{
      q: "<code>test</code> o'zgaruvchisi <code>10</code> ga teng bo'lsa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.",
      js: `let test = 10;
if (test == 10) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(106, "inequality-checking", "Tengsizlikka tekshirish", {
    theory: `<p>"Teng emas" operatori — <code>!=</code>. Qiymatlar har xil bo'lsa <code>true</code> qaytaradi.</p>`,
    examples: [{
      title: "!= operatori",
      js: `let test = 5;
if (test != 0) {
  console.log('noldan farqli');  // 5 != 0 — true
} else {
  console.log('nol');
}`
    }],
    tasks: [{
      q: "<code>test</code> <code>'abc'</code> satriga teng bo'lmasa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.",
      js: `let test = 'xyz';
if (test != 'abc') {
  console.log('+++');   // 'xyz' — 'abc' emas
} else {
  console.log('---');
}`
    }]
  });

  C(107, "variables-comparison", "O'zgaruvchilarni taqqoslash", {
    theory: `<p>Shartda faqat son bilan emas, <b>ikki o'zgaruvchini</b> o'zaro ham taqqoslash mumkin.</p>`,
    examples: [{
      title: "Ikki o'zgaruvchi",
      js: `let test1 = 1;
let test2 = 2;

if (test1 > test2) {
  console.log('birinchisi katta');
} else {
  console.log('ikkinchisi katta yoki teng');
}`
    }],
    tasks: [{
      q: "<code>a</code> va <code>b</code> o'zgaruvchilari berilgan. Qaysi biri kattaligini konsolga chiqaring.",
      js: `let a = 7;
let b = 3;
if (a > b) {
  console.log('a katta');
} else {
  console.log('b katta yoki teng');
}`
    }]
  });

  C(108, "strings-equality", "Satrlar tengligi", {
    theory: `<p>Satrlar ham <code>==</code> bilan taqqoslanadi. Taqqoslash <b>harf registriga</b> sezgir: <code>'abc'</code> va <code>'ABC'</code> har xil.</p>`,
    examples: [{
      title: "Satrlarni taqqoslash",
      js: `let test = 'abc';
if (test == 'abc') {
  console.log('+++');
} else {
  console.log('---');
}
console.log('abc' == 'ABC');  // false — registr farq qiladi`
    }],
    tasks: [{
      q: "<code>lang</code> o'zgaruvchisida til nomi bor. U <code>'uz'</code> bo'lsa <code>'Salom'</code>, aks holda <code>'Hello'</code> chiqaring.",
      js: `let lang = 'uz';
if (lang == 'uz') {
  console.log('Salom');
} else {
  console.log('Hello');
}`
    }]
  });

  C(109, "strings-numbers-equality", "Satr va son tengligi", {
    theory: `<p><code>==</code> taqqoslashda JavaScript tiplarni avtomatik moslashtiradi: <code>'3' == 3</code> — <code>true</code>, chunki satr songa aylantiriladi.</p>`,
    examples: [{
      title: "Satr va son",
      js: `console.log('3' == 3);   // true — '3' songa aylandi
console.log('3' == 4);   // false
console.log('' == 0);    // true — bo'sh satr 0 ga aylanadi`
    }],
    tasks: [{
      q: "Kod nima chiqarishini oldindan aytib, keyin tekshiring.",
      js: `let test1 = '3';
let test2 = 3;
if (test1 == test2) {
  console.log('+++');   // shu chiqadi: == tipni moslashtiradi
} else {
  console.log('---');
}`
    }]
  });

  const predict = (code, why) => ({ q: "Kodni ishga tushirmasdan nima chiqishini aniqlang.", js: code, note: why });

  C(110, "values-types-equality", "Qiymat va tip bo'yicha tenglik", {
    theory: `
<p><code>===</code> — <b>qat'iy tenglik</b>: qiymat ham, <b>tip</b> ham bir xil bo'lishi kerak. U tiplarni moslashtirmaydi.</p>
<p class="tip">Amalda deyarli har doim <code>===</code> ishlatish tavsiya etiladi — kutilmagan moslashtirishlar bo'lmaydi.</p>`,
    examples: [{
      title: "== va === farqi",
      js: `console.log(3 == '3');   // true  — tip moslashtirildi
console.log(3 === '3');  // false — biri son, biri satr
console.log(3 === 3);    // true`
    }],
    tasks: [
      predict(`let test1 = '3';
let test2 = '3';
if (test1 == test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Ikkalasi bir xil satr — <code>'+++'</code>."),
      predict(`let test1 = '3';
let test2 = '3';
if (test1 === test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Qiymat va tip bir xil — <code>'+++'</code>."),
      predict(`let test1 = 3;
let test2 = '3';
if (test1 == test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "<code>==</code> tipni moslashtiradi — <code>'+++'</code>."),
      predict(`let test1 = 3;
let test2 = '3';
if (test1 === test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Tiplar har xil — <code>'---'</code>."),
      predict(`let test1 = 3;
let test2 = 3;
if (test1 === test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Ikkalasi son 3 — <code>'+++'</code>.")
    ]
  });

  C(111, "values-types-inequality", "Qiymat va tip bo'yicha tengsizlik", {
    theory: `<p><code>!==</code> — <code>===</code> ning teskarisi. Qiymat <b>yoki</b> tip farq qilsa <code>true</code> beradi. <code>!=</code> esa tipni moslashtirib taqqoslaydi.</p>`,
    examples: [{
      title: "!= va !==",
      js: `console.log(3 != '3');   // false — moslashtirilganda teng
console.log(3 !== '3');  // true  — tiplar har xil`
    }],
    tasks: [
      predict(`let test1 = '3';
let test2 = '3';
if (test1 != test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Teng — <code>'---'</code>."),
      predict(`let test1 = '3';
let test2 = '3';
if (test1 !== test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Qiymat ham tip ham bir xil — <code>'---'</code>."),
      predict(`let test1 = 3;
let test2 = '3';
if (test1 != test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Moslashtirilganda teng — <code>'---'</code>."),
      predict(`let test1 = 3;
let test2 = '3';
if (test1 !== test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Tiplar farqli — <code>'+++'</code>."),
      predict(`let test1 = 3;
let test2 = 2;
if (test1 !== test2) {
  console.log('+++');
} else {
  console.log('---');
}`, "Qiymatlar farqli — <code>'+++'</code>.")
    ]
  });

  C(112, "logical-and", "Mantiqiy VA (&&)", {
    theory: `<p><code>&amp;&amp;</code> — bir nechta shartning <b>hammasi</b> to'g'ri bo'lishini talab qiladi. Bitta noto'g'ri bo'lsa — butun shart <code>false</code>.</p>`,
    examples: [{
      title: "Oraliqqa tushish",
      js: `let num = 3;
if (num > 0 && num < 5) {   // 0 dan katta VA 5 dan kichik
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [
      { q: "<code>num</code> 10 dan katta va 20 dan kichik bo'lsa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.", js: `let num = 15;
if (num > 10 && num < 20) {
  console.log('+++');
} else {
  console.log('---');
}` },
      { q: "<code>a</code> 2 ga, <code>b</code> 3 ga teng bo'lsa <code>'+++'</code> chiqaring.", js: `let a = 2;
let b = 3;
if (a == 2 && b == 3) {
  console.log('+++');
} else {
  console.log('---');
}` }
    ]
  });

  C(113, "logical-or", "Mantiqiy YOKI (||)", {
    theory: `<p><code>||</code> — shartlardan <b>kamida bittasi</b> to'g'ri bo'lsa yetarli.</p>`,
    examples: [{
      title: "Oraliqdan tashqarida",
      js: `let num = 7;
if (num < 0 || num > 5) {   // 0 dan kichik YOKI 5 dan katta
  console.log('oraliqdan tashqarida');
} else {
  console.log('oraliq ichida');
}`
    }],
    tasks: [{
      q: "<code>num</code> 0 dan kichik yoki 10 dan katta bo'lsa <code>'+++'</code>, aks holda <code>'---'</code> chiqaring.",
      js: `let num = 12;
if (num < 0 || num > 10) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(114, "logical-operators-priority", "Mantiqiy operatorlar ustuvorligi", {
    theory: `<p><code>&amp;&amp;</code> ning ustuvorligi <code>||</code> nikidan <b>yuqori</b>, xuddi ko'paytirish qo'shishdan oldin bajarilgani kabi.</p>`,
    examples: [{
      title: "&& avval bajariladi",
      js: `let a = 1, b = 2, c = 3;
// a == 9 || (b == 2 && c == 3) kabi o'qiladi
if (a == 9 || b == 2 && c == 3) {
  console.log('+++');   // ikkinchi qism true
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "Kod nima chiqarishini aniqlang: <code>num = 5</code>, shart <code>num &gt; 0 &amp;&amp; num &lt; 3 || num == 5</code>.",
      js: `let num = 5;
if (num > 0 && num < 3 || num == 5) {
  console.log('+++');  // (false) || (true) => true
} else {
  console.log('---');
}`
    }]
  });

  C(115, "conditions-grouping", "Shartlarni guruhlash", {
    theory: `<p>Ustuvorlikni o'zgartirish yoki kodni tushunarli qilish uchun shartlar <b>qavslar</b> bilan guruhlanadi.</p>`,
    examples: [{
      title: "Qavslar bilan",
      js: `let num = 3;
let flag = true;
if ((num > 0 && num < 5) || flag == false) {
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "<code>num</code> 0 dan 5 gacha yoki 10 dan 20 gacha oraliqda bo'lsa <code>'+++'</code> chiqaring.",
      js: `let num = 12;
if ((num > 0 && num < 5) || (num > 10 && num < 20)) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(116, "logical-statements-inverting", "Mantiqiy ifodani inkor qilish", {
    theory: `<p><code>!</code> operatori ifodani <b>teskarisiga</b> aylantiradi: <code>!true</code> — <code>false</code>. Butun shartni inkor qilish uchun uni qavsga olib, oldiga <code>!</code> qo'yiladi.</p>`,
    examples: [{
      title: "Shartni inkor qilish",
      js: `let num = 7;
if (!(num > 0 && num < 5)) {   // oraliqda EMAS bo'lsa
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "<code>!</code> yordamida: <code>num</code> 10 ga teng <b>bo'lmasa</b> <code>'+++'</code> chiqaring.",
      js: `let num = 3;
if (!(num == 10)) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(117, "boolean-values-conditions", "Mantiqiy qiymatli shartlar", {
    theory: `<p>O'zgaruvchida <code>true</code>/<code>false</code> saqlanayotgan bo'lsa, uni shartda to'g'ridan-to'g'ri taqqoslash mumkin: <code>if (test === true)</code>.</p>`,
    examples: [{
      title: "true bilan taqqoslash",
      js: `let test = true;
if (test === true) {
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "<code>isAdmin</code> o'zgaruvchisi <code>false</code> bo'lsa <code>'Kirish taqiqlangan'</code> deb chiqaring.",
      js: `let isAdmin = false;
if (isAdmin === false) {
  console.log('Kirish taqiqlangan');
} else {
  console.log('Xush kelibsiz');
}`
    }]
  });

  C(118, "comparison-with-boolean", "Qiymatlarni boolean bilan taqqoslash", {
    theory: `
<p><code>==</code> bilan <code>true</code>/<code>false</code> ga taqqoslaganda qiymat avval mantiqiy tipga aylantiriladi.</p>
<p>Mantiqiy tipga o'tkazilganda <code>false</code> beradigan qiymatlar: <code>0</code>, <code>''</code> (bo'sh satr), <code>null</code>, <code>undefined</code>, <code>NaN</code>, <code>false</code>. Qolgan hammasi — <code>true</code>.</p>`,
    examples: [{
      title: "Falsy qiymatlar",
      js: `console.log(Boolean(0));         // false
console.log(Boolean(''));        // false
console.log(Boolean(null));      // false
console.log(Boolean(undefined)); // false
console.log(Boolean(NaN));       // false
console.log(Boolean('0'));       // true — bo'sh bo'lmagan satr`
    }],
    tasks: [
      predict(`let test = 1;
if (test == true) {
  console.log('+++');
} else {
  console.log('---');
}`, "1 — <code>true</code>. Natija <code>'+++'</code>."),
      predict(`let test = 0;
if (test == true) {
  console.log('+++');
} else {
  console.log('---');
}`, "0 — <code>false</code>. Natija <code>'---'</code>."),
      predict(`let test = 1;
if (test != true) {
  console.log('+++');
} else {
  console.log('---');
}`, "1 true ga teng, demak <code>!=</code> — false: <code>'---'</code>."),
      predict(`let test = '';
if (test == false) {
  console.log('+++');
} else {
  console.log('---');
}`, "Bo'sh satr false ga teng: <code>'+++'</code>."),
      predict(`let test;
if (test == true) {
  console.log('+++');
} else {
  console.log('---');
}`, "<code>undefined</code> — <code>'---'</code>."),
      predict(`let test = 3 * 'a';
if (test == true) {
  console.log('+++');
} else {
  console.log('---');
}`, "3 * 'a' — <code>NaN</code>, u hech narsaga teng emas: <code>'---'</code>.")
    ]
  });

  C(119, "shorthand-true-checking", "Rostlikka qisqa tekshirish", {
    theory: `<p><code>if (test === true)</code> o'rniga qisqacha <code>if (test)</code> yozish mumkin. Bu holda qiymat mantiqiy tipga aylantiriladi.</p>`,
    examples: [{
      title: "if (test)",
      js: `let test = true;
if (test) {             // test === true bilan bir xil
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "Qisqa shakldan foydalanib: <code>name</code> bo'sh bo'lmasa <code>'Salom, ' + name</code> chiqaring.",
      js: `let name = 'Ali';
if (name) {                       // bo'sh bo'lmagan satr — true
  console.log('Salom, ' + name);
} else {
  console.log('Ism kiritilmagan');
}`
    }]
  });

  C(120, "shorthand-false-checking", "Yolg'onlikka qisqa tekshirish", {
    theory: `<p><code>if (test === false)</code> ning qisqa shakli — <code>if (!test)</code>.</p>`,
    examples: [{
      title: "if (!test)",
      js: `let test = false;
if (!test) {            // test yolg'on bo'lsa
  console.log('+++');
} else {
  console.log('---');
}`
    }],
    tasks: [{
      q: "<code>count</code> nolga teng bo'lsa (qisqa shakl bilan) <code>&quot;Bo'sh&quot;</code> chiqaring.",
      js: `let count = 0;
if (!count) {               // 0 — falsy
  console.log("Bo'sh");
} else {
  console.log('Elementlar bor');
}`
    }]
  });

  C(121, "shorthand-checking", "Umumiy qisqa tekshirish", {
    theory: `<p><code>if (test)</code> faqat <code>true</code> uchun emas: <b>har qanday</b> truthy qiymat (noldan farqli son, bo'sh bo'lmagan satr, massiv, obyekt) shartni bajaradi.</p>`,
    examples: [{
      title: "Turli qiymatlar",
      js: `let values = [3, 0, 'abc', '', null];
for (let v of values) {
  if (v) {
    console.log(v, '— truthy');
  } else {
    console.log(v, '— falsy');
  }
}`
    }],
    tasks: [{
      q: "Kod nima chiqarishini aniqlang.",
      js: `let test = '0';
if (test) {
  console.log('+++');   // '0' — bo'sh bo'lmagan satr, truthy
} else {
  console.log('---');
}`
    }]
  });

  C(122, "shorthand-compound-statements", "Murakkab shartlar qisqa shaklda", {
    theory: `<p>Qisqa tekshiruvlarni <code>&amp;&amp;</code>, <code>||</code> bilan birlashtirish mumkin: <code>if (a &amp;&amp; !b)</code>.</p>`,
    examples: [{
      title: "Birlashgan shart",
      js: `let login = 'admin';
let blocked = false;
if (login && !blocked) {
  console.log('Kirish mumkin');
} else {
  console.log('Kirish mumkin emas');
}`
    }],
    tasks: [{
      q: "<code>test1</code> va <code>test2</code> ikkalasi ham truthy bo'lsa <code>'+++'</code> chiqaring.",
      js: `let test1 = 5;
let test2 = 'x';
if (test1 && test2) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(123, "else-optionality", "else ning ixtiyoriyligi", {
    theory: `<p><code>else</code> bloki <b>majburiy emas</b>. Agar shart bajarilmaganda hech narsa qilish kerak bo'lmasa, uni tashlab ketish mumkin.</p>`,
    examples: [{
      title: "Faqat if",
      js: `let test = 3;
if (test > 0) {
  console.log('+++');
}
console.log('kod davom etadi');`
    }],
    tasks: [{
      q: "<code>num</code> manfiy bo'lsa uni musbatga aylantiring (<code>else</code>siz), so'ng chiqaring.",
      js: `let num = -5;
if (num < 0) {
  num = -num;     // ishorasini almashtiramiz
}
console.log(num); // 5`
    }]
  });

  C(124, "braces-optionality", "Figurali qavslarning ixtiyoriyligi", {
    theory: `<p>Blokda <b>bitta</b> buyruq bo'lsa, <code>{}</code> qavslarni tushirib qoldirish mumkin. Lekin bu kodni xatoga moyil qiladi.</p>`,
    examples: [{
      title: "Qavslarsiz",
      js: `let test = 3;
if (test > 0) console.log('+++');
else console.log('---');`
    }],
    tasks: [{
      q: "Quyidagi kodni figurali qavslar bilan qayta yozing.",
      given: { js: `let a = 5;
if (a == 5) console.log('ha');
else console.log("yo'q");` },
      js: `let a = 5;
if (a == 5) {
  console.log('ha');
} else {
  console.log("yo'q");
}`
    }]
  });

  C(125, "braces-optionality-problem", "Qavslarsiz yozish muammosi", {
    theory: `<p>Qavslarsiz yozilganda shartga <b>faqat birinchi</b> buyruq tegishli bo'ladi. Keyingi qatorlar shartdan qat'i nazar bajariladi — bu ko'p uchraydigan xato.</p>`,
    examples: [{
      title: "Kutilmagan natija",
      js: `let test = -3;
if (test > 0)
  console.log('birinchi');
  console.log('ikkinchi');  // shartga tegishli EMAS — baribir chiqadi`
    }],
    tasks: [{
      q: "Muallif son musbat bo'lsagina ikkala xabar chiqishini xohlagan. Xatoni tuzating.",
      given: { js: `let num = -1;
if (num > 0)
  console.log('son musbat');
  console.log('tekshiruv tugadi');` },
      js: `let num = -1;
if (num > 0) {           // ikkala qatorni blokka olamiz
  console.log('son musbat');
  console.log('tekshiruv tugadi');
}`
    }]
  });

  C(126, "else-if", "else if konstruksiyasi", {
    theory: `<p><code>else if</code> bir nechta shartni <b>ketma-ket</b> tekshiradi. Birinchi to'g'ri kelgan blok bajariladi, qolganlari o'tkazib yuboriladi.</p>`,
    examples: [{
      title: "Bir nechta variant",
      js: `let num = 2;
if (num == 1) {
  console.log('bir');
} else if (num == 2) {
  console.log('ikki');    // shu ishlaydi
} else if (num == 3) {
  console.log('uch');
} else {
  console.log("noma'lum");
}`
    }],
    tasks: [{
      q: "<code>min</code> o'zgaruvchisida 0–59 oraliqdagi son. U soatning qaysi choragiga tushishini aniqlang.",
      js: `let min = 37;
if (min >= 0 && min <= 14) {
  console.log('1-chorak');
} else if (min >= 15 && min <= 29) {
  console.log('2-chorak');
} else if (min >= 30 && min <= 44) {
  console.log('3-chorak');   // 37 shu yerga tushadi
} else {
  console.log('4-chorak');
}`
    }]
  });

  C(127, "nested-if-else", "Ichma-ich if-else", {
    theory: `<p>Bir <code>if</code> ichida yana <code>if</code> yozish mumkin — avval tashqi shart, keyin ichki shart tekshiriladi.</p>`,
    examples: [{
      title: "Ichki shart",
      js: `let num = 3;
if (num >= 0) {
  if (num <= 5) {
    console.log('0 dan 5 gacha');
  } else {
    console.log('5 dan katta');
  }
} else {
  console.log('manfiy');
}`
    }],
    tasks: [{
      q: "<code>num</code> 10 dan 99 gacha bo'lsa, raqamlari yig'indisini toping. Yig'indi 9 dan kichik yoki teng bo'lsa <code>'bir xonali'</code>, aks holda <code>'ikki xonali'</code> chiqaring.",
      js: `let num = 58;
if (num >= 10 && num <= 99) {
  let str = String(num);              // '58'
  let sum = Number(str[0]) + Number(str[1]); // 5 + 8 = 13
  if (sum <= 9) {
    console.log('yig\\'indi bir xonali');
  } else {
    console.log('yig\\'indi ikki xonali');  // 13
  }
}`
    }]
  });

  C(128, "switch-case", "switch-case konstruksiyasi", {
    theory: `
<p><code>switch</code> bitta qiymatni bir nechta variant bilan solishtirishda <code>else if</code> zanjiridan qulayroq.</p>
<p>Har bir <code>case</code> oxirida <code>break</code> qo'yiladi; hech biri mos kelmasa <code>default</code> ishlaydi. Taqqoslash <b>qat'iy</b> (<code>===</code>).</p>`,
    examples: [{
      title: "Til bo'yicha salom",
      js: `let lang = 'ru';
switch (lang) {
  case 'uz':
    console.log('Salom');
    break;               // switch dan chiqish
  case 'ru':
    console.log('Привет');
    break;
  default:
    console.log('Hello');
}`
    }],
    tasks: [{
      q: "<code>num</code> 1, 2 yoki 3 bo'lishi mumkin. <code>switch</code> yordamida uning so'zdagi nomini chiqaring.",
      js: `let num = 2;
switch (num) {
  case 1:
    console.log('bir');
    break;
  case 2:
    console.log('ikki');
    break;
  case 3:
    console.log('uch');
    break;
  default:
    console.log("noto'g'ri qiymat");
}`
    }]
  });

  C(129, "break-optionality", "break ning ixtiyoriyligi", {
    theory: `<p><code>break</code> qo'yilmasa, mos <code>case</code> dan keyingi barcha <code>case</code>lar ham bajariladi ("tushib ketish"). Bundan bir nechta qiymatni bitta blokka birlashtirishda foydalaniladi.</p>`,
    examples: [{
      title: "Bir nechta case bitta blokka",
      js: `let num = 2;
switch (num) {
  case 1:
  case 2:            // 1 yoki 2 bo'lsa
    console.log('kichik');
    break;
  case 3:
    console.log('katta');
    break;
}`
    }],
    tasks: [{
      q: "<code>month</code> — oy raqami (1–12). <code>switch</code> yordamida fasl nomini chiqaring.",
      js: `let month = 4;
switch (month) {
  case 12: case 1: case 2:
    console.log('qish');
    break;
  case 3: case 4: case 5:
    console.log('bahor');   // 4 — bahor
    break;
  case 6: case 7: case 8:
    console.log('yoz');
    break;
  default:
    console.log('kuz');
}`
    }]
  });

  C(130, "ternary-operator", "Ternar operator", {
    theory: `<p>Ternar operator — <code>if-else</code> ning qisqa shakli: <code>shart ? qiymat1 : qiymat2</code>. U qiymat qaytaradi, shuning uchun natijani o'zgaruvchiga yozish mumkin.</p>`,
    examples: [{
      title: "Yoshni tekshirish",
      js: `let age = 17;
let adult = age >= 18 ? true : false;
console.log(adult);   // false

let text = age >= 18 ? 'katta' : 'kichik';
console.log(text);    // 'kichik'`
    }],
    tasks: [{
      q: "Ternar operator bilan <code>num</code> juft yoki toq ekanini aniqlab, natijani <code>res</code> ga yozing.",
      js: `let num = 7;
let res = num % 2 == 0 ? 'juft' : 'toq';
console.log(res);  // 'toq'`
    }]
  });

  C(131, "logical-operations", "Mantiqiy amallar", {
    theory: `<p>Taqqoslash natijasi — mantiqiy qiymat, uni shartsiz to'g'ridan-to'g'ri o'zgaruvchiga yozish mumkin: <code>let res = a &gt; b;</code>. Bu <code>if</code> bilan yozishdan qisqaroq.</p>`,
    examples: [{
      title: "if siz natija",
      js: `let a = 5;
let b = 3;
let res = a > b;        // true — if kerak emas
console.log(res);
console.log(a == b);    // false`
    }],
    tasks: [{
      q: "Quyidagi kodni <code>if</code>siz, bitta qatorda yozing.",
      given: { js: `let num = 5;
let res;
if (num > 0) {
  res = true;
} else {
  res = false;
}` },
      js: `let num = 5;
let res = num > 0;   // taqqoslashning o'zi true/false beradi
console.log(res);`
    }]
  });

  C(132, "confirm", "confirm funksiyasi", {
    theory: `<p><code>confirm('savol')</code> "OK" va "Bekor qilish" tugmali oyna ko'rsatadi. OK bosilsa <code>true</code>, aks holda <code>false</code> qaytaradi.</p>`,
    examples: [{
      title: "Tasdiqlash",
      run: false,
      js: `let ok = confirm("Davom etasizmi?");
if (ok) {
  alert('Davom etamiz');
} else {
  alert('Bekor qilindi');
}`
    }],
    tasks: [{
      q: "Foydalanuvchidan 18 yoshga to'lganmi deb so'rang. Ha bo'lsa kattalar uchun matn, aks holda kirish taqiqlanganini <code>alert</code> bilan chiqaring.",
      run: false,
      js: `let isAdult = confirm("Sizga 18 yosh to'lganmi?");
if (isAdult) {
  alert('Kattalar uchun sahifaga xush kelibsiz!');
} else {
  alert('Kirish taqiqlangan');
}`
    }]
  });

  C(133, "scope", "if-else dagi ko'rinish sohasi", {
    theory: `
<p><code>let</code> va <code>const</code> bilan e'lon qilingan o'zgaruvchi faqat <b>o'z bloki</b> <code>{ }</code> ichida ko'rinadi. Blokdan tashqarida u mavjud emas.</p>
<p>To'g'ri usul: o'zgaruvchini <b>blokdan oldin</b> e'lon qilib, blok ichida faqat qiymat berish.</p>
<p class="warn"><code>var</code> blok ko'rinish sohasiga bo'ysunmaydi — u blokdan tashqarida ham ko'rinadi. Shu sababli zamonaviy kodda <code>var</code> ishlatilmaydi.</p>`,
    examples: [{
      title: "To'g'ri usul",
      js: `let age = 17;
let adult;              // blokdan oldin e'lon qilamiz
if (age >= 18) {
  adult = true;         // faqat qiymat beramiz (let yo'q!)
} else {
  adult = false;
}
console.log(adult);     // false`
    }],
    tasks: [
      { q: "Kod ishlamaydi. Xatoni tuzating.", given: { js: `let age = 17;
if (age >= 18) {
  let adult = true;
} else {
  let adult = false;
}
console.log(adult);` }, js: `let age = 17;
let adult;           // tashqarida e'lon qilamiz
if (age >= 18) {
  adult = true;
} else {
  adult = false;
}
console.log(adult);` },
      { q: "Kod har doim <code>undefined</code> chiqaradi. Xatoni tuzating.", given: { js: `let age = 17;
let adult;
if (age >= 18) {
  let adult = true;
} else {
  let adult = false;
}
console.log(adult);` }, js: `let age = 17;
let adult;
if (age >= 18) {
  adult = true;      // ichkaridagi let yangi o'zgaruvchi yaratardi
} else {
  adult = false;
}
console.log(adult);` },
      { q: "18 dan kichik yoshda <code>undefined</code> chiqadi. Xatoni tuzating.", given: { js: `let age = 17;
let adult;
if (age >= 18) {
  adult = true;
} else {
  let adult = false;
}
console.log(adult);` }, js: `let age = 17;
let adult;
if (age >= 18) {
  adult = true;
} else {
  adult = false;     // let olib tashlandi
}
console.log(adult);` },
      { q: "Kod har doim <code>undefined</code> chiqaradi. Xatoni tuzating.", given: { js: `let age = 17;
let res;
if (age >= 18) {
  if (age <= 23) {
    let res = '18 dan 23 gacha';
  } else {
    let res = '23 dan katta';
  }
} else {
  let res = '18 dan kichik';
}
console.log(res);` }, js: `let age = 17;
let res;
if (age >= 18) {
  if (age <= 23) {
    res = '18 dan 23 gacha';
  } else {
    res = '23 dan katta';
  }
} else {
  res = '18 dan kichik';
}
console.log(res);` },
      { q: "18 dan katta yoshda <code>undefined</code> chiqadi. Xatoni tuzating.", given: { js: `let age = 19;
let res;
if (age >= 18) {
  let res;
  if (age <= 23) {
    res = '18 dan 23 gacha';
  } else {
    res = '23 dan katta';
  }
} else {
  res = '18 dan kichik';
}
console.log(res);` }, js: `let age = 19;
let res;
if (age >= 18) {
  // ichki "let res;" qatori olib tashlandi
  if (age <= 23) {
    res = '18 dan 23 gacha';
  } else {
    res = '23 dan katta';
  }
} else {
  res = '18 dan kichik';
}
console.log(res);` },
      predict(`let num = 1;
if (num == 1) {
  var res = "to'g'ri";
} else {
  var res = "noto'g'ri";
}
console.log(res);`, "<code>var</code> blokdan tashqarida ham ko'rinadi: <code>\"to'g'ri\"</code>.")
    ]
  });

  C(134, "scope-nuances", "Ko'rinish sohasining nozik tomonlari", {
    theory: `
<p>Ichki blok tashqi o'zgaruvchilarni <b>ko'radi</b> va o'zgartira oladi. Lekin ichkarida xuddi shu nomli yangi <code>let</code> e'lon qilinsa, u tashqisini <b>yashiradi</b> (soyalaydi).</p>`,
    examples: [{
      title: "Soyalash",
      js: `let x = 1;
if (true) {
  let x = 2;          // yangi, ichki x
  console.log(x);     // 2
}
console.log(x);       // 1 — tashqi x o'zgarmadi

let y = 1;
if (true) {
  y = 2;              // tashqi y o'zgaradi
}
console.log(y);       // 2`
    }],
    tasks: [predict(`let a = 5;
if (a > 0) {
  let a = 10;
  a++;
}
console.log(a);`, "Ichki <code>a</code> alohida o'zgaruvchi: natija <code>5</code>.")]
  });

  C(135, "examples/hours-parts", "Misol: soat qismlarini tekshirish", {
    theory: `<p>Amaliy misol: daqiqaning soatning qaysi qismiga tushishini <code>if-else if</code> bilan aniqlash.</p>`,
    examples: [{
      title: "Soatning yarmi",
      js: `let min = 40;
if (min >= 0 && min < 30) {
  console.log('birinchi yarim');
} else if (min >= 30 && min < 60) {
  console.log('ikkinchi yarim');   // 40
} else {
  console.log("noto'g'ri daqiqa");
}`
    }],
    tasks: [{
      q: "<code>min</code> (0–59) soatning qaysi uchdan biriga tushishini aniqlang (0–19, 20–39, 40–59).",
      js: `let min = 25;
if (min >= 0 && min <= 19) {
  console.log('1-qism');
} else if (min <= 39) {
  console.log('2-qism');   // 25
} else if (min <= 59) {
  console.log('3-qism');
}`
    }]
  });

  C(136, "examples/strings-arrays-length", "Misol: satr va massiv uzunligini tekshirish", {
    theory: `<p><code>length</code> xususiyatini shartda ishlatish: satr yoki massiv bo'shmi, uzunligi yetarlimi va hokazo.</p>`,
    examples: [{
      title: "Parol uzunligi",
      js: `let password = 'abc12';
if (password.length >= 8) {
  console.log('parol yaxshi');
} else {
  console.log('parol juda qisqa');
}`
    }],
    tasks: [
      { q: "Massiv bo'sh bo'lmasa birinchi elementini, bo'sh bo'lsa <code>&quot;bo'sh&quot;</code> chiqaring.", js: `let arr = [3, 5, 7];
if (arr.length > 0) {
  console.log(arr[0]);
} else {
  console.log("bo'sh");
}` },
      { q: "Satr uzunligi 3 dan 10 gacha bo'lsa <code>'+++'</code> chiqaring.", js: `let str = 'salom';
if (str.length >= 3 && str.length <= 10) {
  console.log('+++');
} else {
  console.log('---');
}` }
    ]
  });

  C(137, "examples/strings-characters", "Misol: satr belgilarini tekshirish", {
    theory: `<p>Satrning alohida belgisini <code>str[i]</code> orqali olib, shartda tekshirish mumkin.</p>`,
    examples: [{
      title: "Birinchi harf",
      js: `let str = 'abcde';
if (str[0] == 'a') {
  console.log("'a' bilan boshlanadi");
} else {
  console.log("'a' bilan boshlanmaydi");
}`
    }],
    tasks: [{
      q: "Satrning oxirgi belgisi <code>'!'</code> bo'lsa <code>'undov'</code> deb chiqaring.",
      js: `let str = 'Salom!';
if (str[str.length - 1] == '!') {   // oxirgi belgi
  console.log('undov');
} else {
  console.log('oddiy');
}`
    }]
  });

  C(138, "examples/numbers-digits", "Misol: son raqamlarini tekshirish", {
    theory: `<p>Son raqamlarini tekshirish uchun uni <code>String()</code> bilan satrga aylantirib, belgilarini olamiz.</p>`,
    examples: [{
      title: "Birinchi raqam",
      js: `let num = 12345;
let str = String(num);
if (str[0] == '1') {
  console.log('1 bilan boshlanadi');
}`
    }],
    tasks: [{
      q: "Uch xonali sonning birinchi va oxirgi raqamlari tengmi — tekshiring.",
      js: `let num = 353;
let str = String(num);
if (str[0] == str[str.length - 1]) {
  console.log('teng');       // 3 va 3
} else {
  console.log('teng emas');
}`
    }]
  });

  C(139, "examples/division-remainders", "Misol: bo'linish qoldig'ini tekshirish", {
    theory: `<p><code>%</code> qoldiqni beradi. <code>num % 2 == 0</code> — juft, <code>num % 3 == 0</code> — 3 ga bo'linadi.</p>`,
    examples: [{
      title: "Juft/toq",
      js: `let num = 10;
if (num % 2 == 0) {
  console.log('juft');
} else {
  console.log('toq');
}`
    }],
    tasks: [{
      q: "<code>num</code> 3 ga ham, 5 ga ham bo'linsa <code>'+++'</code> chiqaring.",
      js: `let num = 30;
if (num % 3 == 0 && num % 5 == 0) {
  console.log('+++');
} else {
  console.log('---');
}`
    }]
  });

  C(140, "mistakes", "Amaliyot: xatolarni topish", {
    theory: `<p>Shartlardagi tipik xatolar: <code>=</code> va <code>==</code> ni adashtirish, blok ichida <code>let</code> qayta e'lon qilish, qavslarni unutish, satr va sonni qat'iy taqqoslash.</p>`,
    examples: [{
      title: "= o'rniga ==",
      js: `let num = 5;
// xato: if (num = 3) — bu qiymat berish, har doim true!
if (num == 3) {
  console.log('uch');
} else {
  console.log('uch emas');
}`
    }],
    tasks: [
      { q: "Kod har doim <code>'+++'</code> chiqaradi. Xatoni tuzating.", given: { js: `let test = 0;
if (test = 1) {
  console.log('+++');
} else {
  console.log('---');
}` }, js: `let test = 0;
if (test == 1) {        // = emas, == bo'lishi kerak
  console.log('+++');
} else {
  console.log('---');
}` },
      { q: "<code>prompt</code> dan '5' kelgan deb faraz qiling. Kod <code>'---'</code> chiqaradi. Tuzating.", given: { js: `let num = '5';
if (num === 5) {
  console.log('+++');
} else {
  console.log('---');
}` }, js: `let num = Number('5');   // satrni songa aylantiramiz
if (num === 5) {
  console.log('+++');
} else {
  console.log('---');
}` }
    ]
  });

  C(141, "practicum", "Amaliyot", {
    theory: `<p>Shartlar bo'yicha yakuniy amaliy masalalar.</p>`,
    examples: [{
      title: "Kabisa yili",
      js: `let year = 2024;
if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0) {
  console.log('kabisa yili');
} else {
  console.log('oddiy yil');
}`
    }],
    tasks: [
      { q: "<code>day</code> o'zgaruvchisida 1–31 oraliqdagi son. U oyning qaysi o'n kunligiga tushishini aniqlang.", js: `let day = 17;
if (day >= 1 && day <= 10) {
  console.log('1-o\\'n kunlik');
} else if (day <= 20) {
  console.log('2-o\\'n kunlik');   // 17
} else if (day <= 31) {
  console.log('3-o\\'n kunlik');
}` },
      { q: "Olti xonali son satr ko'rinishida berilgan. Birinchi uch raqam yig'indisi oxirgi uchtasinikiga teng bo'lsa — <code>'baxtli chipta'</code>.", js: `let str = '123006';
let sum1 = Number(str[0]) + Number(str[1]) + Number(str[2]); // 6
let sum2 = Number(str[3]) + Number(str[4]) + Number(str[5]); // 6
if (sum1 == sum2) {
  console.log('baxtli chipta');
} else {
  console.log('oddiy chipta');
}` },
      { q: "<code>a</code>, <code>b</code>, <code>c</code> sonlarning eng kattasini toping.", js: `let a = 4, b = 9, c = 2;
let max;
if (a >= b && a >= c) {
  max = a;
} else if (b >= c) {
  max = b;
} else {
  max = c;
}
console.log(max);  // 9` }
    ]
  });
})();
