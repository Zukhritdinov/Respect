/* Darslar 34–66: JavaScript asoslari (maxsus qiymatlar, konsol, tiplarni o'zgartirish, satr belgilari, amallar, prompt) */
(function () {
  const S = "JS asoslari";
  const U = "https://code.mu/ru/javascript/book/prime/basis/";
  const add = (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));

  add(34, "null", "null qiymati", {
    theory: `
<p><code>null</code> — "hech narsa", "bo'sh" degan ma'noni bildiradi. <code>undefined</code> dan farqi: <code>null</code> ni dasturchi <b>ataylab</b> yozadi ("bu yerda hozircha qiymat yo'q"). <code>undefined</code> esa qiymat umuman berilmaganini bildiradi.</p>`,
    examples: [{
      title: "null ni yozish",
      js: `let a = null;   // ataylab "bo'sh" qiymat
alert(a);       // null`
    }]
  });

  add(35, "boolean", "true va false qiymatlari", {
    theory: `
<p><b>Mantiqiy</b> (boolean) tipda faqat ikki qiymat bor: <code>true</code> (rost, ha) va <code>false</code> (yolg'on, yo'q). Ular qo'shtirnoqsiz yoziladi. Shartlarda juda ko'p ishlatiladi.</p>`,
    examples: [{
      title: "Mantiqiy qiymatlar",
      js: `let a = true;    // rost
let b = false;   // yolg'on
alert(a);        // true
alert(b);        // false
alert('true');   // bu esa oddiy satr!`
    }]
  });

  add(36, "NaN", "NaN qiymati", {
    theory: `
<p><code>NaN</code> (Not a Number, "son emas") — matematik amal noto'g'ri bajarilganda chiqadigan natija. Masalan, songa aylanmaydigan satrni ko'paytirsangiz, natija <code>NaN</code> bo'ladi.</p>
<p><code>NaN</code> bilan qilingan har qanday amalning natijasi ham <code>NaN</code> bo'ladi.</p>`,
    examples: [{
      title: "NaN qachon chiqadi",
      js: `alert('abc' * 3);     // NaN — 'abc' son emas
let a = NaN;
alert(a + 1);         // NaN — NaN "yuqumli"`
    }]
  });

  add(37, "infinity", "Infinity va -Infinity", {
    theory: `
<p><code>Infinity</code> — cheksizlik. Masalan, sonni nolga bo'lganda chiqadi. Manfiy son nolga bo'linsa, <code>-Infinity</code> chiqadi.</p>`,
    examples: [{
      title: "Nolga bo'lish",
      js: `alert(1 / 0);     // Infinity
alert(-1 / 0);    // -Infinity
alert(Infinity + 1); // Infinity — cheksizlikka qo'shsang ham cheksiz`
    }]
  });

  add(38, "console", "Konsol (console.log)", {
    theory: `
<p><code>alert</code> har safar oynani yopishni talab qiladi, bu noqulay. Dasturchilar natijani <b>konsolga</b> chiqaradi: <code>console.log(qiymat)</code>.</p>
<p>Haqiqiy brauzerda konsol <b>F12</b> (dasturchi asboblari) → <b>Console</b> yorlig'ida ko'rinadi. Bu darslikda konsol har bir misolning o'ng tomonida turadi.</p>
<div class="tip">Bundan buyon misollarda asosan <code>console.log</code> ishlatiladi.</div>`,
    examples: [{
      title: "console.log",
      js: `let a = 5;
console.log(a);          // 5
console.log('salom');    // salom
console.log(a, 'va', 10);// bir nechta qiymatni vergul bilan chiqarish mumkin`
    }],
    tasks: [
      { q: "O'zgaruvchi berilgan. Uning qiymatini konsolga chiqaring.", js: `let a = 123;
console.log(a);   // 123` },
      { q: "Uchta o'zgaruvchi berilgan. Ularning qiymatlarini konsolga chiqaring.", js: `let a = 1, b = 2, c = 3;
console.log(a);   // har birini alohida
console.log(b);
console.log(c);
console.log(a, b, c);  // yoki bitta qatorda` },
      { q: "Siz bilgan barcha ma'lumot tiplarini konsolga chiqaring.", js: `console.log(123);        // son
console.log('abc');      // satr
console.log(true);       // mantiqiy
console.log(undefined);  // undefined
console.log(null);       // null
console.log(NaN);        // NaN` },
      { q: "Kodda ataylab xato qiling va xato konsolda chiqqanini tekshiring.", js: `console.log('bu ishlaydi');
console.log(abc);         // XATO: abc o'zgaruvchisi yo'q — konsolda qizil xabar
console.log('bu qator bajarilmaydi'); // xatodan keyin kod to'xtaydi` }
    ]
  });

  add(39, "console-data", "Konsolda ma'lumot tipi", {
    theory: `
<p>Haqiqiy brauzer konsolida tiplar har xil rangda ko'rinadi: sonlar ko'k, satrlar qora (yoki qo'shtirnoq bilan). Shunga qarab <code>5</code> son ekanini, <code>'5'</code> esa satr ekanini ajratish mumkin.</p>
<p>Tipni aniq bilish uchun <code>typeof</code> operatori bor: u tip nomini satr ko'rinishida qaytaradi.</p>`,
    examples: [{
      title: "typeof",
      js: `console.log(typeof 5);         // 'number'  — son
console.log(typeof '5');       // 'string'  — satr
console.log(typeof true);      // 'boolean' — mantiqiy
console.log(typeof undefined); // 'undefined'`
    }]
  });

  add(40, "console-error", "Konsoldagi xatolar", {
    theory: `
<p>Kodda xato bo'lsa, brauzer uni konsolga <b>qizil</b> rangda chiqaradi: xato matni va <b>qator raqami</b> ko'rsatiladi. Xatodan keyingi kod bajarilmaydi.</p>
<div class="rule">Kod ishlamasa, birinchi navbatda konsolni oching va xato xabarini o'qing!</div>`,
    examples: [{
      title: "Xato xabari",
      js: `console.log(1);
alertt('salom');  // XATO: alertt degan funksiya yo'q (imlo xatosi)
console.log(2);   // bu chiqmaydi`
    }]
  });

  add(41, "constants", "Konstantalar (const)", {
    theory: `
<p><code>const</code> bilan e'lon qilingan o'zgaruvchi <b>konstanta</b> deyiladi. Uning qiymatini keyin <b>o'zgartirib bo'lmaydi</b>.</p>
<p>Qiymati o'zgarmaydigan narsalar uchun ishlatiladi. Ko'pincha ularning nomi KATTA harflarda yoziladi: <code>const PI = 3.14;</code></p>`,
    examples: [{
      title: "const ni o'zgartirib bo'lmaydi",
      js: `const PI = 3.14;      // konstanta
console.log(PI);      // 3.14
PI = 3;               // XATO: konstantaga qayta yozib bo'lmaydi`
    }],
    tasks: [{
      q: "Aylana yuzini hisoblang: radius <code>r = 5</code>, <code>PI</code> ni konstanta qiling.",
      js: `const PI = 3.14;        // o'zgarmas son
let r = 5;              // radius o'zgarishi mumkin
console.log(PI * r ** 2); // 78.5`
    }]
  });

  add(42, "automatic-types-conversion", "Tiplarning avtomatik o'zgarishi", {
    theory: `
<p>JavaScript amal bajarishda tiplarni <b>o'zi</b> o'zgartiradi:</p>
<ul>
  <li><code>+</code> da bitta qismi satr bo'lsa, ikkalasi ham satr bo'lib <b>yopishadi</b>: <code>'5' + 2</code> → <code>'52'</code>;</li>
  <li><code>-</code>, <code>*</code>, <code>/</code>, <code>%</code> da satrlar <b>songa</b> aylantiriladi: <code>'5' * '2'</code> → <code>10</code>;</li>
  <li>songa aylanmaydigan satr <code>NaN</code> beradi: <code>'5s' * 2</code> → <code>NaN</code>.</li>
</ul>`,
    examples: [{
      title: "+ va boshqa amallar farqi",
      js: `console.log('5' + 2);    // '52' — yopishdi
console.log('5' - 2);    // 3    — songa aylandi
console.log('5' * '2');  // 10`
    }],
    tasks: [{
      q: "Kodni ishga tushirmasdan, har bir qatorda nima chiqishini aniqlang.",
      js: `console.log('5' + '2');            // '52'  — satr + satr
console.log('5' + 2);              // '52'  — satr + son = satr
console.log(5 + '2');              // '52'
console.log(5 + 2);                // 7
console.log('5' * '2');            // 10    — * songa aylantiradi
console.log('5' - '2');            // 3
console.log('5' / '2');            // 2.5
console.log('5' % '2');            // 1
console.log('5s' * '2');           // NaN   — '5s' son emas
console.log('5s' + '2');           // '5s2' — + yopishtiradi
console.log((-'5') + (-'2'));      // -7    — unary minus songa aylantiradi
console.log('5' * 1 + '2' * 1);    // 7
console.log('5' * '1' + '2' * '1');// 7
console.log('' + 3 + 1);           // '31'  — boshida satr, hammasi yopishadi`
    }]
  });

  add(43, "conversion-to-number", "Songa aylantirish (Number)", {
    theory: `
<p>Satrni songa aniq aylantirish uchun <code>Number(qiymat)</code> funksiyasi ishlatiladi: <code>Number('10')</code> → <code>10</code>.</p>`,
    examples: [{
      title: "Number()",
      js: `let a = '10';
let b = '20';
console.log(a + b);                  // '1020' — satrlar yopishdi
console.log(Number(a) + Number(b));  // 30     — sonlar qo'shildi`
    }],
    tasks: [
      { q: "<code>a = '10'</code> va <code>b = '20'</code> berilgan. Ularni son sifatida qo'shing.", js: `let a = '10';
let b = '20';
console.log(Number(a) + Number(b));  // 30` },
      { q: "Ishga tushirmasdan aniqlang: <code>Number('2') + Number('3')</code>, <code>2 + Number('3')</code>, <code>'2' + Number('3')</code>.", js: `console.log(Number('2') + Number('3'));  // 5
console.log(2 + Number('3'));            // 5
console.log('2' + Number('3'));          // '23' — '2' satr bo'lib qoldi` }
    ]
  });

  add(44, "short-number-conversion", "Songa qisqa aylantirish (+)", {
    theory: `
<p>Satr oldiga <code>+</code> qo'yish uni songa aylantiradi. Bu <code>Number()</code> ning qisqa yozuvi: <code>+'5'</code> → <code>5</code>.</p>`,
    examples: [{
      title: "Unary plyus",
      js: `let a = '2';
let b = '3';
console.log(a + b);     // '23'
console.log(+a + +b);   // 5 — har birining oldida +`
    }],
    tasks: [{
      q: "Quyidagi kodni plyus usuli bilan shunday tuzatingki, o'zgaruvchilarga satr emas son yozilsin va natija '23' emas, 5 bo'lsin: <code>let a = '2'; let b = '3'; alert(a + b);</code>",
      js: `let a = +'2';    // + satrni darhol songa aylantiradi
let b = +'3';
console.log(a + b); // 5`
    }]
  });

  add(45, "incorrect-numbers-conversion", "Noto'g'ri sonlarni aylantirish", {
    theory: `
<p>Satr to'g'ri son bo'lmasa (masalan <code>'12px'</code>), <code>Number</code> va <code>+</code> <code>NaN</code> qaytaradi. Bo'sh satr va bo'sh joylar esa <code>0</code> ga aylanadi.</p>`,
    examples: [{
      title: "Number ning cheklovi",
      js: `console.log(Number('12px'));  // NaN
console.log(Number(''));      // 0
console.log(Number(' 12 '));  // 12 — chetdagi bo'sh joylar e'tiborsiz`
    }]
  });

  add(46, "numbers-extraction", "Sonni ajratib olish (parseInt, parseFloat)", {
    theory: `
<p><code>parseInt</code> satr <b>boshidagi</b> butun sonni ajratib oladi: <code>parseInt('12px')</code> → <code>12</code>. <code>parseFloat</code> esa kasr sonni ham oladi: <code>parseFloat('2.5em')</code> → <code>2.5</code>.</p>
<p>Satr raqam bilan boshlanmasa, natija <code>NaN</code> bo'ladi.</p>`,
    examples: [{
      title: "parseInt va parseFloat",
      js: `console.log(parseInt('12px'));      // 12
console.log(parseInt('12.5px'));    // 12  — butun qismi
console.log(parseFloat('12.5px'));  // 12.5
console.log(parseInt('px12'));      // NaN — harf bilan boshlanadi`
    }],
    tasks: [{
      q: "<code>'100px'</code> va <code>'50px'</code> satrlaridagi sonlarni qo'shing.",
      js: `let a = '100px';
let b = '50px';
console.log(parseInt(a) + parseInt(b));  // 150`
    }]
  });

  add(47, "conversion-to-string", "Satrga aylantirish (String)", {
    theory: `
<p><code>String(qiymat)</code> istalgan qiymatni satrga aylantiradi: <code>String(5)</code> → <code>'5'</code>. Qisqa usuli: bo'sh satr qo'shish, <code>5 + ''</code>.</p>`,
    examples: [{
      title: "String()",
      js: `let a = 5;
let b = 3;
console.log(a + b);                  // 8
console.log(String(a) + String(b));  // '53'
console.log(a + '' + b);             // '53' — qisqa usul`
    }]
  });

  add(48, "string-conversion-applying", "Satrga aylantirishni qo'llash", {
    theory: `
<p>Satrga aylantirish sonlarni <b>yonma-yon</b> yozish kerak bo'lganda qo'l keladi. Masalan, ikki raqamdan son tuzish yoki sonning raqamlarini sanash.</p>`,
    examples: [{
      title: "Sonning uzunligi",
      js: `let num = 12345;
console.log(String(num).length);   // 5 — raqamlar soni (son uchun length yo'q)`
    }],
    tasks: [{
      q: "<code>a = 1</code>, <code>b = 2</code>, <code>c = 3</code> sonlaridan <code>'123'</code> satrini tuzing.",
      js: `let a = 1, b = 2, c = 3;
console.log(String(a) + String(b) + String(c));  // '123'`
    }]
  });

  add(49, "logical-type-conversion", "Mantiqiy tipni aylantirish", {
    theory: `
<p>Matematik amallarda <code>true</code> <b>1</b> ga, <code>false</code> esa <b>0</b> ga aylanadi. Satr bilan <code>+</code> qilinganda ular <code>'true'</code>/<code>'false'</code> satrlariga aylanadi.</p>`,
    tasks: [{
      q: "Ishga tushirmasdan, har bir qatorda nima chiqishini aniqlang.",
      js: `console.log(true + 3);                    // 4    — true = 1
console.log(true + true);                 // 2
console.log(true - true);                 // 0
console.log(true + false);                // 1
console.log('1' + true);                  // '1true' — satr bilan yopishadi
console.log(String(true) + 1);            // 'true1'
console.log(String(true) + Number(true)); // 'true1'`
    }]
  });

  add(50, "conversion-to-logical-type", "Mantiqiy tipga aylantirish (Boolean)", {
    theory: `
<p><code>Boolean(qiymat)</code> qiymatni <code>true</code> yoki <code>false</code> ga aylantiradi.</p>
<div class="rule"><b>false</b> ga aylanadiganlar ("yolg'onsimon"): <code>0</code>, <code>-0</code>, <code>''</code> (bo'sh satr), <code>null</code>, <code>undefined</code>, <code>NaN</code>, <code>false</code>. Qolgan <b>hamma narsa</b> <code>true</code>, hatto <code>'0'</code> va <code>'false'</code> satrlari ham.</div>`,
    tasks: [{
      q: "Ishga tushirmasdan, har bir qatorda nima chiqishini aniqlang.",
      js: `console.log(Boolean(3));          // true
console.log(Boolean(0));          // false
console.log(Boolean(-1));         // true  — noldan farqli son
console.log(Boolean(-0));         // false
console.log(Boolean(+0));         // false
console.log(Boolean('abc'));      // true
console.log(Boolean(''));         // false — bo'sh satr
console.log(Boolean('0'));        // true  — bo'sh emas satr!
console.log(Boolean(true));       // true
console.log(Boolean(false));      // false
console.log(Boolean('true'));     // true
console.log(Boolean('false'));    // true  — bo'sh emas satr!
console.log(Boolean(null));       // false
console.log(Boolean('null'));     // true
console.log(Boolean(undefined));  // false
console.log(Boolean(NaN));        // false`
    }]
  });

  add(51, "string-characters", "Satr belgilari", {
    theory: `
<p>Satrning har bir belgisiga <b>kvadrat qavs</b> va <b>tartib raqami</b> (indeks) bilan murojaat qilinadi: <code>str[0]</code>. Indeks <b>0 dan</b> boshlanadi!</p>`,
    examples: [{
      title: "Indeks bo'yicha belgi",
      js: `let str = 'abcde';
console.log(str[0]);  // 'a' — birinchi belgi
console.log(str[1]);  // 'b'
console.log(str[4]);  // 'e' — beshinchi belgi
let i = 2;
console.log(str[i]);  // 'c' — indeks o'zgaruvchida bo'lishi ham mumkin`
    }],
    tasks: [{
      q: "<code>str = 'abcde'</code> berilgan. Uning birinchi, ikkinchi va uchinchi belgilarini chiqaring.",
      js: `let str = 'abcde';
console.log(str[0]);  // 'a'
console.log(str[1]);  // 'b'
console.log(str[2]);  // 'c'`
    }]
  });

  add(52, "string-immutability", "Satrlarning o'zgarmasligi", {
    theory: `
<p>Satr ichidagi belgini <b>o'zgartirib bo'lmaydi</b>: <code>str[0] = 'x'</code> hech narsa qilmaydi (qat'iy rejimda xato beradi). Satrni o'zgartirish uchun <b>yangi satr</b> tuzib, o'zgaruvchiga qayta yozish kerak.</p>`,
    examples: [{
      title: "Belgi o'zgarmaydi",
      js: `let str = 'abc';
str[0] = 'x';         // ishlamaydi
console.log(str);     // 'abc'
str = 'x' + str[1] + str[2];  // yangi satr tuzamiz
console.log(str);     // 'xbc'`
    }]
  });

  add(53, "last-string-character", "Satrning oxirgi belgisi", {
    theory: `
<p>Oxirgi belgining indeksi <b>uzunlikdan bitta kam</b>: <code>str[str.length - 1]</code>. Chunki indekslar 0 dan boshlanadi.</p>`,
    examples: [{
      title: "Oxirgi belgi",
      js: `let str = 'abcde';
console.log(str[str.length - 1]);  // 'e'  (length = 5, indeks 4)
console.log(str[str.length - 2]);  // 'd'  — oxiridan ikkinchisi`
    }],
    tasks: [{
      q: "Satr berilgan. Uning oxirgi belgisini chiqaring.",
      js: `let str = 'JavaScript';
let last = str[str.length - 1];  // uzunlik - 1
console.log(last);               // 't'`
    }]
  });

  add(54, "digits-strings", "Raqamli satrlar", {
    theory: `
<p>Raqamlardan iborat satrning belgilari ham <b>satr</b> bo'ladi: <code>'123'[0]</code> → <code>'1'</code>. Ularni qo'shishdan oldin songa aylantirish kerak.</p>`,
    examples: [{
      title: "Raqamlar yig'indisi",
      js: `let str = '123';
console.log(str[0] + str[1]);          // '12' — satrlar yopishdi
console.log(+str[0] + +str[1] + +str[2]); // 6 — songa aylantirib qo'shdik`
    }],
    tasks: [{
      q: "<code>'12345'</code> satri berilgan. Uning raqamlari yig'indisini toping.",
      js: `let str = '12345';
let sum = +str[0] + +str[1] + +str[2] + +str[3] + +str[4];  // har birini songa
console.log(sum);  // 15`
    }]
  });

  add(55, "strings-accessing", "Son raqamlariga murojaat", {
    theory: `
<p>Son uchun <code>num[0]</code> ishlamaydi (<code>undefined</code> qaytaradi). Avval sonni satrga aylantirish kerak: <code>String(num)[0]</code>.</p>`,
    examples: [{
      title: "Sondan raqam olish",
      js: `let num = 12345;
console.log(num[0]);          // undefined — sonda indeks yo'q
let str = String(num);        // '12345'
console.log(str[0]);          // '1'
console.log(+str[str.length - 1]); // 5 — oxirgi raqam, son ko'rinishida`
    }],
    tasks: [{
      q: "<code>num = 12345</code> soni berilgan. Uning birinchi va oxirgi raqamlari yig'indisini toping.",
      js: `let num = 12345;
let str = String(num);                     // satrga aylantiramiz
console.log(+str[0] + +str[str.length - 1]); // 1 + 5 = 6`
    }]
  });

  add(56, "operations-variable-changing", "O'zgaruvchini o'zgartiruvchi amallar", {
    theory: `
<p>O'zgaruvchining joriy qiymatiga biror amal qilib, natijani <b>o'ziga qayta yozish</b> mumkin: <code>a = a + 2</code>. Avval o'ng tomon hisoblanadi, keyin natija chap tomondagi o'zgaruvchiga yoziladi.</p>`,
    examples: [{
      title: "a = a + 2",
      js: `let a = 1;
a = a + 2;        // 1 + 2 = 3, natija yana a ga
console.log(a);   // 3
a = a * 10;       // 3 * 10
console.log(a);   // 30`
    }],
    tasks: [{
      q: "<code>num = 47</code>. Unga 7 qo'shing, keyin 18 ayiring, keyin 10 ga ko'paytiring, keyin 15 ga bo'ling. Har bir qadamni <code>num = num ...</code> ko'rinishida yozing.",
      js: `let num = 47;
num = num + 7;    // 54
num = num - 18;   // 36
num = num * 10;   // 360
num = num / 15;   // 24
console.log(num); // 24`
    }]
  });

  add(57, "operations-variable-shorthand", "Qisqartirilgan amallar (+=, -=, ...)", {
    theory: `
<p><code>a = a + 2</code> ni qisqa yozish mumkin: <code>a += 2</code>. Boshqa amallar ham shunday: <code>-=</code>, <code>*=</code>, <code>/=</code>, <code>%=</code>, <code>**=</code>.</p>`,
    examples: [{
      title: "Qisqa yozuv",
      js: `let a = 10;
a += 5;    // a = a + 5  -> 15
a -= 3;    // a = a - 3  -> 12
a *= 2;    // a = a * 2  -> 24
a /= 4;    // a = a / 4  -> 6
console.log(a);  // 6`
    }],
    tasks: [{
      q: "Oldingi darsdagi masalani (47 → +7 → −18 → ×10 → ÷15) qisqa amallar bilan yeching.",
      js: `let num = 47;
num += 7;
num -= 18;
num *= 10;
num /= 15;
console.log(num); // 24`
    }]
  });

  add(58, "incrementation", "Inkrement va dekrement (++, --)", {
    theory: `
<p>Qiymatni <b>1 ga oshirish</b> juda ko'p kerak bo'ladi, shuning uchun uning maxsus yozuvi bor: <code>a++</code> (bu <code>a += 1</code> bilan bir xil). <b>1 ga kamaytirish</b>: <code>a--</code>.</p>`,
    examples: [{
      title: "++ va --",
      js: `let a = 5;
a++;              // 6
a++;              // 7
console.log(a);   // 7
a--;              // 6
console.log(a);   // 6`
    }],
    tasks: [{
      q: "<code>num = 10</code>. Unga ikki marta inkrement va bir marta dekrement qo'llab, natijani chiqaring.",
      js: `let num = 10;
num++;            // 11
num++;            // 12
num--;            // 11
console.log(num); // 11`
    }]
  });

  add(59, "prefix-postfix-type", "Prefiks va postfiks shakllar", {
    theory: `
<p><code>++</code> o'zgaruvchidan oldin ham (<code>++a</code>, prefiks), keyin ham (<code>a++</code>, postfiks) yozilishi mumkin. Alohida qatorda ikkalasi bir xil ishlaydi.</p>
<p>Farq ifoda ichida ko'rinadi: <code>++a</code> avval oshiradi, keyin <b>yangi</b> qiymatni qaytaradi. <code>a++</code> esa avval <b>eski</b> qiymatni qaytaradi, keyin oshiradi.</p>`,
    examples: [{
      title: "Farqi",
      js: `let a = 1;
console.log(a++);  // 1 — eski qiymat chiqdi, keyin a = 2 bo'ldi
console.log(a);    // 2

let b = 1;
console.log(++b);  // 2 — avval oshdi, keyin chiqdi`
    }],
    tasks: [{
      q: "Ishga tushirmasdan aniqlang: <code>let num = 1; let res = num++ + ++num;</code>",
      js: `let num = 1;
let res = num++ + ++num;  // num++ -> 1 (num=2), ++num -> 3 (num=3); 1 + 3
console.log(res);         // 4
console.log(num);         // 3`
    }]
  });

  add(60, "inaccurate-calculations", "Noaniq hisoblashlar", {
    theory: `
<p>Kompyuter kasr sonlarni ikkilik sanoq tizimida saqlaydi. Shuning uchun ba'zan kichik xato chiqadi: <code>0.1 + 0.2</code> → <code>0.30000000000000004</code>.</p>
<p>Yechim: natijani yaxlitlash. Masalan, <code>(0.1 + 0.2).toFixed(2)</code> yoki <code>Math.round</code>.</p>`,
    examples: [{
      title: "0.1 + 0.2",
      js: `console.log(0.1 + 0.2);              // 0.30000000000000004
console.log((0.1 + 0.2).toFixed(2));  // '0.30' — 2 xonagacha yaxlitlangan satr
console.log(+(0.1 + 0.2).toFixed(2)); // 0.3   — yana songa aylantirildi`
    }]
  });

  add(61, "prompt", "prompt funksiyasi", {
    theory: `
<p><code>prompt('savol')</code> foydalanuvchiga matn kiritish oynasini ko'rsatadi va u yozgan matnni <b>qaytaradi</b>. Natijani o'zgaruvchiga yozib olish mumkin.</p>
<p>Foydalanuvchi "Bekor qilish" ni bossa, <code>null</code> qaytadi.</p>`,
    examples: [{
      title: "Ismni so'rash",
      js: `let name = prompt('Ismingiz nima?');   // oynada savol chiqadi
console.log('Salom, ' + name);          // kiritilgan ism bilan salomlashamiz`,
      note: "\"▶ Ishga tushirish\" bosilganda haqiqiy prompt oynasi chiqadi."
    }],
    tasks: [{
      q: "Foydalanuvchidan yoshini so'rang va javobni konsolga chiqaring.",
      js: `let age = prompt('Yoshingiz nechada?');
console.log('Sizning yoshingiz: ' + age);`
    }]
  });

  add(62, "prompt-types-problem", "prompt dagi tiplar muammosi", {
    theory: `
<p><code>prompt</code> doim <b>satr</b> qaytaradi, foydalanuvchi son kiritgan bo'lsa ham. Shuning uchun natijani qo'shishdan oldin <code>Number()</code> yoki <code>+</code> bilan songa aylantirish kerak.</p>`,
    examples: [{
      title: "Xato va to'g'ri",
      js: `let a = prompt('1-son');   // masalan 2
let b = prompt('2-son');   // masalan 3
console.log(a + b);        // '23' — satrlar yopishdi!
console.log(+a + +b);      // 5   — to'g'ri`
    }],
    tasks: [{
      q: "Foydalanuvchidan ikkita son so'rang va ularning yig'indisini chiqaring.",
      js: `let a = Number(prompt('Birinchi son'));  // darhol songa aylantiramiz
let b = Number(prompt('Ikkinchi son'));
console.log(a + b);`
    }]
  });

  add(63, "document-write", "Hujjatga chiqarish (document.write)", {
    theory: `
<p><code>document.write(matn)</code> matnni to'g'ridan-to'g'ri <b>sahifaga</b> yozadi. Matn ichida HTML teglar bo'lsa, ular ishlaydi.</p>
<div class="warn">Bu usul faqat o'rganish uchun qulay. Haqiqiy loyihalarda ishlatilmaydi: sahifa yuklanib bo'lgach chaqirilsa, butun sahifani o'chirib yuboradi. Sahifaga yozishning to'g'ri usuli DOM (339-darsdan boshlab).</div>`,
    examples: [{
      title: "Sahifaga yozish",
      js: `document.write('Salom!');            // natija oynasida chiqadi
document.write('<br>');              // yangi qator (HTML teg)
document.write('<b>Qalin matn</b>');`
    }],
    tasks: [{
      q: "<code>a = 3</code>, <code>b = 4</code>. Ularning yig'indisini sahifaga <code>3 + 4 = 7</code> ko'rinishida chiqaring.",
      js: `let a = 3;
let b = 4;
document.write(a + ' + ' + b + ' = ' + (a + b));  // qavs — avval son qo'shilsin`
    }]
  });

  add(64, "mistakes", "Xatolarni topish amaliyoti", {
    theory: `<p>Quyidagi kodlarda xatolar bor. Har birini ishga tushiring, xatoni toping va tuzating.</p>`,
    tasks: [
      { q: "Kod 3 ni chiqarishi kerak.", given: { js: `let a = 1;
let b = 2;
alert(a + c);` }, givenTitle: "Xatoli kod", js: `let a = 1;
let b = 2;
console.log(a + b);   // XATO edi: c o'zgaruvchisi yo'q — b bo'lishi kerak` },
      { q: "Kod 'Salom, Aziz' ni chiqarishi kerak.", given: { js: `let name = 'Aziz';
alert('Salom, name');` }, givenTitle: "Xatoli kod", js: `let name = 'Aziz';
console.log('Salom, ' + name);   // XATO edi: name qo'shtirnoq ichida — oddiy matn bo'lib qolgan` },
      { q: "Kod o'zgaruvchi qiymatini 5 dan 10 ga o'zgartirishi kerak.", given: { js: `let a = 5;
let a = 10;
alert(a);` }, givenTitle: "Xatoli kod", js: `let a = 5;
a = 10;              // XATO edi: let ikkinchi marta yozilgan
console.log(a);` },
      { q: "Kod satr uzunligini chiqarishi kerak.", given: { js: `let str = 'abc';
alert(str.lenght);` }, givenTitle: "Xatoli kod", js: `let str = 'abc';
console.log(str.length);  // XATO edi: lenght — imlo xatosi (to'g'risi length)` },
      { q: "Kod satrning oxirgi belgisini chiqarishi kerak.", given: { js: `let str = 'abcde';
alert(str[str.length]);` }, givenTitle: "Xatoli kod", js: `let str = 'abcde';
console.log(str[str.length - 1]);  // XATO edi: indeks length emas, length - 1` },
      { q: "Kod ikki kiritilgan son yig'indisini chiqarishi kerak.", given: { js: `let a = prompt('a');
let b = prompt('b');
alert(a + b);` }, givenTitle: "Xatoli kod", js: `let a = +prompt('a');   // XATO edi: prompt satr qaytaradi
let b = +prompt('b');   // + bilan songa aylantiramiz
console.log(a + b);` }
    ]
  });

  add(65, "practicum/operations", "Amallar amaliyoti", {
    theory: `<p>O'tilgan amallarni mustahkamlash uchun masalalar.</p>`,
    tasks: [
      { q: "Kvadrat tomoni <code>a = 5</code>. Uning yuzi va perimetrini toping.", js: `let a = 5;
console.log(a * a);   // yuza: 25
console.log(4 * a);   // perimetr: 20` },
      { q: "To'g'ri to'rtburchak tomonlari <code>a = 3</code>, <code>b = 4</code>. Yuzi va perimetrini toping.", js: `let a = 3, b = 4;
console.log(a * b);         // yuza: 12
console.log(2 * (a + b));   // perimetr: 14` },
      { q: "<code>num = 123</code>. Uning raqamlari yig'indisini toping.", js: `let num = 123;
let str = String(num);            // '123'
console.log(+str[0] + +str[1] + +str[2]);  // 6` },
      { q: "Daqiqalar soni <code>min = 135</code>. Uni soat va daqiqaga aylantiring.", js: `let min = 135;
let hours = Math.floor(min / 60);  // butun soatlar: 2 (Math.floor — pastga yaxlitlash)
let rest = min % 60;               // qolgan daqiqalar: 15
console.log(hours + ' soat ' + rest + ' daqiqa');` },
      { q: "<code>a = 3</code>, <code>b = 5</code> o'zgaruvchilarining qiymatlarini almashtiring.", js: `let a = 3, b = 5;
let temp = a;   // vaqtincha saqlaymiz
a = b;          // a = 5
b = temp;       // b = 3
console.log(a, b);` }
    ]
  });

  add(66, "practicum/formulas", "Formulalar amaliyoti", {
    theory: `<p>Matematik formulalarni JavaScript da yozish. Formuladagi har bir harf o'zgaruvchi bo'ladi.</p>`,
    tasks: [
      { q: "Aylana yuzi: <code>S = π·r²</code>. <code>r = 3</code> uchun hisoblang.", js: `const PI = 3.14;
let r = 3;
console.log(PI * r ** 2);  // 28.26` },
      { q: "Kub hajmi: <code>V = a³</code>. <code>a = 4</code> uchun hisoblang.", js: `let a = 4;
console.log(a ** 3);  // 64` },
      { q: "Selsiydan Farengeytga: <code>F = C·9/5 + 32</code>. <code>C = 25</code> uchun hisoblang.", js: `let C = 25;
let F = C * 9 / 5 + 32;
console.log(F);  // 77` },
      { q: "Tezlik: <code>v = s / t</code>. <code>s = 120</code> km, <code>t = 2</code> soat.", js: `let s = 120, t = 2;
console.log(s / t + ' km/soat');  // 60 km/soat` },
      { q: "Pifagor teoremasi: <code>c = √(a² + b²)</code>. <code>a = 3</code>, <code>b = 4</code>.", js: `let a = 3, b = 4;
let c = Math.sqrt(a ** 2 + b ** 2);  // Math.sqrt — kvadrat ildiz
console.log(c);  // 5` }
    ]
  });
})();
