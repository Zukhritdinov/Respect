/* Darslar 201–240: funksiyalar asoslari, o'zgaruvchilar, funksiya turlari */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/functions/";
  const B = add("Funksiyalar: asoslar", U + "basis/");
  const V = add("Funksiyalar: o'zgaruvchilar", U + "variables/");
  const T = add("Funksiyalar: turlari", U + "types/");
  const fix = (q, bad, good) => ({ q, given: { js: bad }, givenTitle: "Xatoli kod", js: good });
  const predict = (code, why) => ({ q: "Kodni ishga tushirmasdan nima chiqishini aniqlang va sababini tushuntiring.", js: code, note: why });

  B(201, "intro", "Funksiyalarga kirish", {
    theory: `
<p><b>Funksiya</b> — nom berilgan kod bo'lagi. Uni bir marta yozib, keyin istalgancha <b>chaqirish</b> mumkin.</p>
<p>E'lon qilish: <code>function nom() { ... }</code>. Chaqirish: <code>nom()</code> — qavslar majburiy.</p>`,
    examples: [{
      title: "Oddiy funksiya",
      js: `function func() {          // e'lon qilish
  console.log('!');
}

func();   // chaqirish — '!'
func();   // yana — '!'`
    }],
    tasks: [
      { q: "Konsolga <code>'Salom'</code> chiqaradigan funksiya yozing va uni 3 marta chaqiring.", js: `function hello() {
  console.log('Salom');
}
hello();
hello();
hello();` },
      { q: "1 dan 5 gacha sonlar yig'indisini chiqaradigan funksiya yozing.", js: `function sum() {
  let res = 0;
  for (let i = 1; i <= 5; i++) {
    res += i;
  }
  console.log(res);
}
sum();  // 15` }
    ]
  });

  B(202, "parameters", "Funksiya parametrlari", {
    theory: `<p>Funksiyaga qiymat uzatish uchun <b>parametr</b> ishlatiladi: <code>function func(num) {...}</code>. Chaqirishda berilgan qiymat (<b>argument</b>) parametrga yoziladi: <code>func(5)</code>.</p>`,
    examples: [{
      title: "Kvadrat",
      js: `function square(num) {     // num — parametr
  console.log(num ** 2);
}
square(3);   // 9  — 3 argument
square(5);   // 25`
    }],
    tasks: [{
      q: "Son qabul qilib, uning kubini konsolga chiqaradigan funksiya yozing.",
      js: `function cube(num) {
  console.log(num ** 3);
}
cube(2);   // 8
cube(3);   // 27`
    }]
  });

  B(203, "several-parameters", "Bir nechta parametr", {
    theory: `<p>Parametrlar vergul bilan ajratiladi: <code>function func(a, b, c)</code>. Argumentlar <b>tartib bo'yicha</b> mos keladi.</p>`,
    examples: [{
      title: "Ikki sonning yig'indisi",
      js: `function sum(a, b) {
  console.log(a + b);
}
sum(2, 3);    // 5`
    }],
    tasks: [{
      q: "Uchta son qabul qilib, ularning ko'paytmasini chiqaradigan funksiya yozing.",
      js: `function mult(a, b, c) {
  console.log(a * b * c);
}
mult(2, 3, 4);  // 24`
    }]
  });

  B(204, "parameters-variables", "Parametr-o'zgaruvchilar", {
    theory: `<p>Argument sifatida faqat son emas, <b>o'zgaruvchi</b> ham berilishi mumkin — funksiyaga uning qiymati uzatiladi.</p>`,
    examples: [{
      title: "O'zgaruvchi uzatish",
      js: `function square(num) {
  console.log(num * num);
}
let x = 4;
square(x);       // 16
square(x + 1);   // 25 — ifoda ham bo'ladi`
    }],
    tasks: [{
      q: "<code>a</code> va <code>b</code> o'zgaruvchilarini sum funksiyasiga uzating.",
      js: `function sum(a, b) {
  console.log(a + b);
}
let num1 = 10;
let num2 = 20;
sum(num1, num2);  // 30`
    }]
  });

  B(205, "optional-parameters", "Ixtiyoriy parametrlar", {
    theory: `<p>Argument berilmasa, parametr <code>undefined</code> bo'ladi. <b>Standart qiymat</b> berish mumkin: <code>function func(num = 5)</code>.</p>`,
    examples: [{
      title: "Standart qiymat",
      js: `function hello(name = 'mehmon') {
  console.log('Salom, ' + name);
}
hello('Ali');   // 'Salom, Ali'
hello();        // 'Salom, mehmon'`
    }],
    tasks: [{
      q: "Sonni darajaga ko'taradigan funksiya yozing; daraja berilmasa 2 deb olinsin.",
      js: `function pow(num, n = 2) {
  console.log(num ** n);
}
pow(3);     // 9
pow(2, 5);  // 32`
    }]
  });

  B(206, "return", "return buyrug'i", {
    theory: `
<p><code>return</code> funksiya natijasini <b>qaytaradi</b>. Qaytgan qiymatni o'zgaruvchiga yozish yoki boshqa ifodada ishlatish mumkin.</p>
<p class="tip">Funksiya ichida <code>console.log</code> qilish o'rniga natijani <code>return</code> qilish — yaxshi amaliyot: natija bilan nima qilishni chaqiruvchi o'zi hal qiladi.</p>`,
    examples: [{
      title: "Natija qaytarish",
      js: `function square(num) {
  return num ** 2;
}
let res = square(3);          // 9
console.log(res);
console.log(square(4) + 1);   // 17`
    }],
    tasks: [
      { q: "Son qabul qilib, uning kvadrat ildizini qaytaradigan funksiya yozing.", js: `function root(num) {
  return Math.sqrt(num);
}
console.log(root(81));  // 9` },
      { q: "Ikki sonning yig'indisini qaytaradigan funksiya yozib, <code>sum(2, 3) + sum(4, 5)</code> ni hisoblang.", js: `function sum(a, b) {
  return a + b;
}
console.log(sum(2, 3) + sum(4, 5));  // 14` }
    ]
  });

  B(207, "sequential-calling", "Funksiyalarni ketma-ket chaqirish", {
    theory: `<p>Bir funksiya natijasini boshqasiga argument qilib berish mumkin: <code>f(g(x))</code>. Avval ichkisi hisoblanadi.</p>`,
    examples: [{
      title: "Ichma-ich chaqiruv",
      js: `function square(num) { return num ** 2; }
function cube(num)   { return num ** 3; }

console.log(square(cube(2)));   // cube(2)=8, square(8)=64
console.log(cube(square(2)));   // square(2)=4, cube(4)=64`
    }],
    tasks: [{
      q: "<code>double</code> (2 ga ko'paytiradi) va <code>inc</code> (1 qo'shadi) funksiyalarini yozib, <code>double(inc(5))</code> ni hisoblang.",
      js: `function double(n) { return n * 2; }
function inc(n)    { return n + 1; }
console.log(double(inc(5)));   // 12`
    }]
  });

  B(208, "return-nuance", "return ning nozik joyi", {
    theory: `<p><code>return</code> bajarilgach funksiya <b>darhol tugaydi</b> — undan keyingi kod ishlamaydi. Shu sababli bir funksiyada bir nechta <code>return</code> bo'lishi mumkin (masalan, <code>if</code> tarmoqlarida).</p>`,
    examples: [{
      title: "return dan keyingi kod",
      js: `function func() {
  console.log('1');
  return 'natija';
  console.log('2');     // hech qachon bajarilmaydi
}
console.log(func());`
    }],
    tasks: [
      predict(`function func(num) {
  return num;
  let res = num ** 2;
  return res;
}
console.log(func(3));`, "Birinchi <code>return</code> funksiyani tugatadi: <code>3</code>."),
      predict(`function func(num) {
  if (num <= 0) {
    return Math.abs(num);
  } else {
    return num ** 2;
  }
}
console.log(func(10));
console.log(func(-5));`, "<code>100</code> va <code>5</code>."),
      predict(`function func(num) {
  if (num <= 0) {
    return Math.abs(num);
  }
  return num ** 2;
}
console.log(func(10));
console.log(func(-5));`, "Natija xuddi oldingidek: <code>100</code> va <code>5</code> — <code>else</code> kerak emas, chunki return funksiyani to'xtatadi.")
    ]
  });

  B(209, "return-loop", "Sikl va return", {
    theory: `<p>Sikl ichidagi <code>return</code> nafaqat siklni, balki <b>butun funksiyani</b> to'xtatadi.</p>`,
    examples: [{
      title: "Sikl ichida return",
      js: `function func() {
  for (let i = 1; i <= 10; i++) {
    if (i == 3) {
      return i;        // sikl ham, funksiya ham tugaydi
    }
  }
  console.log('bu qator ishlamaydi');
}
console.log(func());   // 3`
    }],
    tasks: [predict(`function func() {
  let sum = 0;
  for (let i = 1; i <= 5; i++) {
    sum += i;
    return sum;
  }
}
console.log(func());`, "Birinchi iteratsiyadayoq return: <code>1</code>.")]
  });

  B(210, "return-loop-applying", "Sikllarda return ni qo'llash", {
    theory: `<p><code>return</code> ni <code>break</code> o'rnida ishlatish qulay: kerakli natija topilishi bilan uni qaytaramiz.</p>`,
    examples: [{
      title: "Birinchi manfiy element",
      js: `function firstNegative(arr) {
  for (let elem of arr) {
    if (elem < 0) {
      return elem;
    }
  }
  return null;          // topilmasa
}
console.log(firstNegative([3, 5, -2, -7]));  // -2`
    }],
    tasks: [{
      q: "Son qabul qilib, 1 dan boshlab nechta son qo'shilganda yig'indi shu sondan oshishini qaytaradigan funksiya yozing.",
      js: `function count(limit) {
  let sum = 0;
  for (let i = 1; ; i++) {      // shartsiz sikl
    sum += i;
    if (sum > limit) {
      return i;
    }
  }
}
console.log(count(100));  // 14`
    }]
  });

  B(211, "return-trick", "return bilan ishlash usuli", {
    theory: `<p>Usul: avval istisno holatlarni tekshirib, darhol <code>return</code> qilish. Shunda asosiy kod <code>else</code> ichiga kirmay, tekis yoziladi.</p>`,
    examples: [{
      title: "Erta qaytish",
      js: `function div(a, b) {
  if (b === 0) {
    return 'nolga bo\\'lib bo\\'lmaydi';   // istisno — darhol chiqamiz
  }
  return a / b;                          // asosiy holat
}
console.log(div(10, 2));
console.log(div(1, 0));`
    }],
    tasks: [{
      q: "Son juft bo'lsa <code>true</code>, aks holda <code>false</code> qaytaradigan funksiyani <code>else</code>siz yozing.",
      js: `function isEven(num) {
  if (num % 2 === 0) {
    return true;
  }
  return false;
}
console.log(isEven(4), isEven(7));`
    }]
  });

  B(212, "flags", "Funksiyalarda bayroqlar", {
    theory: `<p>Funksiya ichida bayroq o'rniga <code>return</code> ishlatish mumkin: kerakli holat topilsa <code>return true</code>, sikl tugasa <code>return false</code>.</p>`,
    examples: [{
      title: "Element borligini tekshirish",
      js: `function hasElem(arr, val) {
  for (let elem of arr) {
    if (elem === val) {
      return true;      // topildi
    }
  }
  return false;         // sikl tugadi, topilmadi
}
console.log(hasElem([1, 2, 3], 2));  // true
console.log(hasElem([1, 2, 3], 5));  // false`
    }],
    tasks: [{
      q: "Son tub ekanligini tekshiradigan <code>isPrime</code> funksiyasini yozing.",
      js: `function isPrime(num) {
  if (num < 2) return false;
  for (let i = 2; i < num; i++) {
    if (num % i === 0) {
      return false;
    }
  }
  return true;
}
console.log(isPrime(7), isPrime(8));  // true false`
    }]
  });

  B(213, "logical-operators", "Funksiyalarda mantiqiy operatorlar", {
    theory: `<p>Shart natijasi o'zi <code>true</code>/<code>false</code> bo'lgani uchun, uni <code>if</code>siz to'g'ridan-to'g'ri qaytarish mumkin: <code>return num &gt; 0;</code>.</p>`,
    examples: [{
      title: "if siz qaytarish",
      js: `function isPositive(num) {
  return num > 0;            // if (num > 0) return true; ... o'rniga
}
function inRange(num) {
  return num >= 1 && num <= 10;
}
console.log(isPositive(5), inRange(15));`
    }],
    tasks: [{
      q: "Ikki son yig'indisi 10 dan katta bo'lsa <code>true</code> qaytaradigan funksiyani bitta qatorda yozing.",
      js: `function func(a, b) {
  return a + b > 10;
}
console.log(func(5, 7));  // true`
    }]
  });

  B(214, "advices", "Funksiyalar bo'yicha maslahatlar", {
    theory: `
<ul><li>Funksiya <b>bitta ishni</b> bajarsin.</li>
<li>Nomi nima qilishini aytsin: <code>getSum</code>, <code>isEven</code>, <code>showMessage</code>.</li>
<li>Natijani chiqarish o'rniga <code>return</code> qilsin.</li>
<li>Tashqi o'zgaruvchilarga emas, parametrlarga tayansin.</li></ul>`,
    examples: [{
      title: "Kichik funksiyalar",
      js: `function getDigitsSum(num) {
  let sum = 0;
  for (let d of String(num)) sum += Number(d);
  return sum;
}
function isLucky(num) {
  return getDigitsSum(num) % 7 === 0;
}
console.log(isLucky(25));   // 2+5=7 → true`
    }],
    tasks: [{
      q: "Massivdagi elementlar o'rta arifmetigini qaytaradigan funksiyani, yig'indi funksiyasidan foydalanib yozing.",
      js: `function getSum(arr) {
  let sum = 0;
  for (let elem of arr) sum += elem;
  return sum;
}
function getAvg(arr) {
  return getSum(arr) / arr.length;
}
console.log(getAvg([2, 4, 6]));  // 4`
    }]
  });

  B(215, "mistakes", "Amaliyot: xatolarni topish", {
    theory: `<p>Funksiyalardagi tipik xatolar: qavssiz chaqirish, <code>return</code> ni unutish, natijani chiqarish va qaytarishni adashtirish, parametrlar tartibi.</p>`,
    examples: [{
      title: "return unutilgan",
      js: `function square(num) {
  num ** 2;              // return yo'q
}
console.log(square(3));  // undefined`
    }],
    tasks: [
      fix("Kod 9 chiqarishi kerak.", `function square(num) {
  num * num;
}
console.log(square(3));`, `function square(num) {
  return num * num;
}
console.log(square(3));`),
      fix("Funksiya chaqirilmayapti.", `function hello() {
  console.log('Salom');
}
hello;`, `function hello() {
  console.log('Salom');
}
hello();          // qavslar bilan chaqiramiz`),
      fix("Kod 5 chiqarishi kerak.", `function sum(a, b) {
  console.log(a + b);
}
let res = sum(2, 3);
console.log(res);`, `function sum(a, b) {
  return a + b;   // chiqarish emas, qaytarish
}
let res = sum(2, 3);
console.log(res);`)
    ]
  });

  B(216, "practicum", "Funksiyalar bo'yicha amaliyot", {
    theory: `<p>Funksiyalar bo'yicha amaliy masalalar.</p>`,
    examples: [{
      title: "Raqamlar yig'indisi",
      js: `function digitsSum(num) {
  let sum = 0;
  for (let d of String(num)) {
    sum += Number(d);
  }
  return sum;
}
console.log(digitsSum(12345));  // 15`
    }],
    tasks: [
      { q: "Son qabul qilib, uning barcha bo'luvchilari massivini qaytaradigan funksiya yozing.", js: `function getDivisors(num) {
  let res = [];
  for (let i = 1; i <= num; i++) {
    if (num % i === 0) res.push(i);
  }
  return res;
}
console.log(getDivisors(12));  // [1, 2, 3, 4, 6, 12]` },
      { q: "Satr qabul qilib, uning birinchi harfini katta qilib qaytaradigan funksiya yozing.", js: `function ucfirst(str) {
  return str[0].toUpperCase() + str.slice(1);
}
console.log(ucfirst('salom'));  // 'Salom'` },
      { q: "Massiv va son qabul qilib, massivda shu son necha marta uchrashini qaytaradigan funksiya yozing.", js: `function countOf(arr, val) {
  let count = 0;
  for (let elem of arr) {
    if (elem === val) count++;
  }
  return count;
}
console.log(countOf([1, 2, 1, 3, 1], 1));  // 3` }
    ]
  });

  /* ---------- O'zgaruvchilar ---------- */

  V(217, "global", "Global o'zgaruvchilar", {
    theory: `<p>Funksiyadan <b>tashqarida</b> e'lon qilingan o'zgaruvchi — <b>global</b>. U funksiya ichida ham ko'rinadi.</p>`,
    examples: [{
      title: "Global o'zgaruvchi",
      js: `let num = 1;            // global
function func() {
  console.log(num);     // 1 — ichkaridan ko'rinadi
}
func();`
    }],
    tasks: [predict(`let num = 5;
function func() {
  console.log(num * 2);
}
func();`, "<code>10</code> — global o'zgaruvchi funksiyada ko'rinadi.")]
  });

  V(218, "local", "Lokal o'zgaruvchilar", {
    theory: `<p>Funksiya <b>ichida</b> e'lon qilingan o'zgaruvchi — <b>lokal</b>. U faqat shu funksiya ichida mavjud, tashqarida ko'rinmaydi.</p>`,
    examples: [{
      title: "Lokal o'zgaruvchi",
      js: `function func() {
  let num = 1;          // lokal
  console.log(num);
}
func();
// console.log(num);    // xato: num tashqarida mavjud emas`
    }],
    tasks: [fix("Kod xatolik beradi. Funksiya natijasini tashqarida ishlatishni to'g'rilang.", `function func() {
  let res = 2 + 3;
}
func();
console.log(res);`, `function func() {
  let res = 2 + 3;
  return res;           // natijani qaytaramiz
}
let res = func();
console.log(res);`)]
  });

  V(219, "names-coincidence", "O'zgaruvchi nomlarining mos kelishi", {
    theory: `<p>Funksiya ichida global bilan bir xil nomli lokal o'zgaruvchi e'lon qilinsa, ichkarida <b>lokal</b> ishlatiladi; global o'zgarmaydi.</p>`,
    examples: [{
      title: "Bir xil nom",
      js: `let num = 1;
function func() {
  let num = 2;          // lokal — globalni yashiradi
  console.log(num);     // 2
}
func();
console.log(num);       // 1`
    }],
    tasks: [predict(`let num = 1;
function func() {
  let num = 2;
}
func();
console.log(num);`, "<code>1</code> — ichkaridagi num alohida o'zgaruvchi.")]
  });

  V(220, "global-variables-changing", "Global o'zgaruvchilarni o'zgartirish", {
    theory: `<p>Funksiya ichida <code>let</code>siz yozilsa (<code>num = 2</code>), <b>global</b> o'zgaruvchi o'zgaradi.</p>`,
    examples: [{
      title: "Globalni o'zgartirish",
      js: `let num = 1;
function func() {
  num = 2;              // let yo'q — global o'zgaradi
}
func();
console.log(num);       // 2`
    }],
    tasks: [predict(`let num = 1;
function func() {
  num++;
}
func();
func();
console.log(num);`, "Har chaqiruvda global oshadi: <code>3</code>.")]
  });

  V(221, "global-variables-and-parameters", "Global o'zgaruvchilar va parametrlar", {
    theory: `<p>Parametr — funksiyaning lokal o'zgaruvchisi. Global o'zgaruvchini argument qilib bersak, funksiyaga uning <b>nusxasi</b> (qiymati) tushadi — parametrni o'zgartirish globalga ta'sir qilmaydi.</p>`,
    examples: [{
      title: "Qiymat nusxalanadi",
      js: `let num = 1;
function func(n) {
  n = 2;                // faqat lokal n o'zgaradi
}
func(num);
console.log(num);       // 1`
    }],
    tasks: [predict(`let num = 5;
function func(num) {
  num = num * 10;
  return num;
}
console.log(func(num));
console.log(num);`, "<code>50</code>, keyin <code>5</code>.")]
  });

  V(222, "parameters-names-coincidence", "Parametr nomlarining mos kelishi", {
    theory: `<p>Parametr global o'zgaruvchi bilan bir xil nomda bo'lsa, funksiya ichida <b>parametr</b> ishlatiladi.</p>`,
    examples: [{
      title: "Parametr globalni yashiradi",
      js: `let num = 1;
function func(num) {
  console.log(num);     // parametr qiymati
}
func(5);                // 5
console.log(num);       // 1`
    }],
    tasks: [predict(`let num = 1;
function func(num) {
  num = 3;
}
func(num);
console.log(num);`, "<code>1</code> — o'zgargani parametr edi.")]
  });

  V(223, "parameters-objects", "Parametr-obyektlar", {
    theory: `<p>Massiv va obyektlar <b>havola</b> orqali uzatiladi: funksiya ichida ularning elementlarini o'zgartirsak, <b>asl</b> massiv/obyekt ham o'zgaradi.</p>`,
    examples: [{
      title: "Massiv havola orqali",
      js: `let arr = [1, 2, 3];
function func(a) {
  a[0] = '!';           // asl massiv o'zgaradi
}
func(arr);
console.log(arr);       // ['!', 2, 3]`
    }],
    tasks: [predict(`let obj = {a: 1};
function func(o) {
  o.a = 2;
  o.b = 3;
}
func(obj);
console.log(obj);`, "<code>{a: 2, b: 3}</code> — obyekt havola orqali uzatildi.")]
  });

  /* ---------- Funksiya turlari ---------- */

  T(224, "function-code-result", "Funksiya kodi va natijasi", {
    theory: `<p><code>func</code> — funksiyaning o'zi (kodi), <code>func()</code> — uning <b>chaqiruvi</b> natijasi. Qavssiz yozilsa, funksiya chaqirilmaydi.</p>`,
    examples: [{
      title: "func va func()",
      js: `function func() {
  return '!';
}
console.log(func());   // '!' — natija
console.log(func);     // funksiyaning o'zi`
    }],
    tasks: [predict(`function func() {
  return 5;
}
console.log(typeof func);
console.log(typeof func());`, "<code>'function'</code> va <code>'number'</code>.")]
  });

  T(225, "function-as-variable", "Funksiya o'zgaruvchi sifatida", {
    theory: `<p>JavaScript'da funksiya ham <b>qiymat</b>: uning nomi aslida o'zgaruvchi bo'lib, unda funksiya saqlanadi. Shuning uchun uni boshqa qiymat bilan qayta yozish ham mumkin.</p>`,
    examples: [{
      title: "Funksiyani qayta yozish",
      js: `function func() {
  console.log('!');
}
func();          // '!'
func = 123;      // endi func — son
console.log(func);`
    }],
    tasks: [predict(`function func() {
  return 1;
}
func = function() {
  return 2;
};
console.log(func());`, "<code>2</code> — func ga yangi funksiya yozildi.")]
  });

  T(226, "function-to-variable", "Funksiyani boshqa o'zgaruvchiga yozish", {
    theory: `<p>Funksiyani qavssiz boshqa o'zgaruvchiga yozsak (<code>let f = func</code>), ikkala nom ham <b>bitta</b> funksiyani bildiradi.</p>`,
    examples: [{
      title: "Ikki nom — bitta funksiya",
      js: `function func() {
  console.log('!');
}
let test = func;    // qavssiz — funksiyaning o'zi
test();             // '!'`
    }],
    tasks: [predict(`function func() {
  return '!';
}
let a = func;
let b = func();
console.log(typeof a, typeof b);`, "<code>'function' 'string'</code>.")]
  });

  T(227, "function-variable-assigning", "Funksiyani o'zgaruvchiga tayinlash", {
    theory: `<p>Funksiyani to'g'ridan-to'g'ri o'zgaruvchiga yozish mumkin: <code>let func = function() { ... };</code>. Bunday funksiya nomsiz (<b>anonim</b>) bo'ladi.</p>`,
    examples: [{
      title: "Anonim funksiya",
      js: `let func = function() {
  console.log('!');
};          // oxirida nuqtali vergul
func();`
    }],
    tasks: [{
      q: "Ikki sonning yig'indisini qaytaradigan funksiyani <code>sum</code> o'zgaruvchisiga yozing.",
      js: `let sum = function(a, b) {
  return a + b;
};
console.log(sum(2, 3));  // 5`
    }]
  });

  T(228, "function-variable-same-name", "Funksiya va o'zgaruvchi nomi mos kelishi", {
    theory: `<p>Funksiya nomi o'zgaruvchi bo'lgani uchun, xuddi shu nomda <code>let</code> e'lon qilib bo'lmaydi — xatolik beradi. Nomlar har xil bo'lishi kerak.</p>`,
    examples: [{
      title: "Nomlar to'qnashuvi",
      js: `function func() { return 1; }
// let func = 2;   // SyntaxError: allaqachon e'lon qilingan
let res = func();  // boshqa nom ishlatamiz
console.log(res);`
    }],
    tasks: [fix("Kod xatolik beradi. Tuzating.", `function sum(a, b) {
  return a + b;
}
let sum = sum(1, 2);
console.log(sum);`, `function sum(a, b) {
  return a + b;
}
let res = sum(1, 2);    // boshqa nom
console.log(res);`)]
  });

  T(229, "declaration-types", "E'lon qilish turlari", {
    theory: `
<p>Ikki asosiy usul:</p>
<ul><li><b>Function Declaration</b>: <code>function func() {}</code> — alohida buyruq sifatida;</li>
<li><b>Function Expression</b>: <code>let func = function() {};</code> — ifoda ichida.</li></ul>`,
    examples: [{
      title: "Ikki usul",
      js: `function func1() {              // Function Declaration
  return 1;
}
let func2 = function() {         // Function Expression
  return 2;
};
console.log(func1(), func2());`
    }],
    tasks: [{
      q: "Kvadratni hisoblovchi funksiyani ikkala usulda yozing.",
      js: `function square1(n) {
  return n * n;
}
let square2 = function(n) {
  return n * n;
};
console.log(square1(3), square2(3));`
    }]
  });

  T(230, "declaration-types-difference", "E'lon qilish turlari farqi", {
    theory: `<p>Function Declaration'ni <b>e'lon qilinishidan oldin</b> chaqirish mumkin (u oldindan yaratiladi — "ko'tarilish", hoisting). Function Expression esa faqat e'lon qilingandan keyin ishlaydi.</p>`,
    examples: [{
      title: "Oldin chaqirish",
      js: `console.log(func1());    // ishlaydi — Declaration
function func1() {
  return 'Declaration';
}

let func2 = function() { return 'Expression'; };
console.log(func2());    // faqat e'londan keyin`
    }],
    tasks: [fix("Kod xatolik beradi. Tuzating.", `console.log(sum(1, 2));
let sum = function(a, b) {
  return a + b;
};`, `let sum = function(a, b) {
  return a + b;
};
console.log(sum(1, 2));   // Expression — e'londan keyin chaqiramiz`)]
  });

  T(231, "declaration-types-semicolon", "E'lon qilishda nuqtali vergul", {
    theory: `<p>Function Declaration'dan keyin <code>;</code> qo'yilmaydi (u blok). Function Expression esa <b>tayinlash buyrug'i</b>, shuning uchun oxirida <code>;</code> qo'yiladi.</p>`,
    examples: [{
      title: "Qayerda ; kerak",
      js: `function func1() {
  return 1;
}                        // ; kerak emas

let func2 = function() {
  return 2;
};                       // ; kerak
console.log(func1() + func2());`
    }],
    tasks: [{
      q: "Quyidagi ikki e'londan qaysi biriga nuqtali vergul kerak?",
      js: `function a() { return 1; }        // Declaration — ; shart emas
let b = function() { return 2; };  // Expression — ; qo'yamiz
console.log(a(), b());`
    }]
  });

  const fdfe = (code, ans) => ({ q: "Funksiya Function Declaration'mi yoki Function Expression'mi?", js: code, note: ans, run: false });

  T(232, "expressions-nuances", "Funksional ifodalar nozikliklari", {
    theory: `<p>Funksiya biror <b>ifodaning qismi</b> bo'lsa (tayinlash, operator oldida, qavs ichida, argument sifatida) — bu Function Expression. Alohida buyruq bo'lib <code>function</code> so'zi bilan boshlansa — Function Declaration.</p>`,
    examples: [{
      title: "Operator oldida",
      js: `+function() {
  console.log('!');       // bu Expression — xatolik bermaydi
};
console.log('ishladi');`
    }],
    tasks: [
      fdfe(`function func() {
  console.log('!');
}`, "Declaration."),
      fdfe(`let func = function() {
  console.log('!');
}`, "Expression — tayinlashning o'ng tomoni."),
      fdfe(`+function() {
  console.log('!');
}`, "Expression — <code>+</code> operatori ifoda yasaydi."),
      fdfe(`!function func() {
  console.log('!');
}`, "Expression (nomi bo'lsa ham)."),
      fdfe(`-function func() {
  console.log('!');
}`, "Expression."),
      fdfe(`1 + function func() {
  console.log('!');
}`, "Expression."),
      fdfe(`(function func() {
  console.log('!');
})`, "Expression — qavslar ichida."),
      fdfe(`console.log(
  function() {
    console.log('!');
  }
);`, "Expression — argument sifatida.")
    ]
  });

  T(233, "expression-name", "Nomli, lekin Function Expression", {
    theory: `<p>Function Expression'ga ham nom berish mumkin: <code>let test = function func() {}</code>. Lekin bu nom (<code>func</code>) <b>tashqarida ko'rinmaydi</b> — funksiya <code>test</code> orqali chaqiriladi.</p>`,
    examples: [{
      title: "Nom tashqarida yo'q",
      js: `let test = function func() {
  console.log('!');
};
test();           // ishlaydi
// func();        // xato: func aniqlanmagan`
    }],
    tasks: [predict(`let test = function func() {
  return typeof func;
};
console.log(test());
console.log(typeof func);`, "Ichkarida <code>'function'</code>, tashqarida <code>'undefined'</code>.")]
  });

  T(234, "named-functional-expressions", "Nomli funksional ifodalar", {
    theory: `<p>Nomli Function Expression'ning nomi funksiya <b>ichida</b> mavjud — uni o'zini o'zi chaqirishda (rekursiya) ishlatish mumkin. Bu tashqi o'zgaruvchi qayta yozilsa ham ishonchli ishlaydi.</p>`,
    examples: [{
      title: "O'zini chaqirish",
      js: `let countdown = function go(n) {
  console.log(n);
  if (n > 1) {
    go(n - 1);          // ichki nom orqali
  }
};
countdown(3);           // 3, 2, 1`
    }],
    tasks: [{
      q: "Nomli funksional ifoda bilan 1 dan n gacha sonlarni chiqaruvchi funksiya yozing.",
      js: `let show = function loop(n, i = 1) {
  console.log(i);
  if (i < n) {
    loop(n, i + 1);
  }
};
show(5);`
    }]
  });

  T(235, "declaration-type-check", "Funksiya turini qanday tekshirish", {
    theory: `<p>Oddiy usul: funksiyani e'londan <b>oldin</b> chaqirib ko'ring. Ishlasa — Declaration, xato bersa — Expression. Yoki: nomi bilan funksiyadan tashqarida murojaat qilib ko'ring.</p>`,
    examples: [{
      title: "Tekshirish",
      js: `console.log(typeof func1);  // 'function' — Declaration oldindan bor
function func1() {}

(function func2() {});      // Expression
console.log(typeof func2);  // 'undefined' — nomi tashqarida yo'q`
    }],
    tasks: [predict(`console.log(typeof a);
console.log(typeof b);
function a() {}
!function b() {};`, "<code>'function'</code> va <code>'undefined'</code>.")]
  });

  T(236, "left-expression", "Chapdagi ifoda", {
    theory: `<p>Funksiyadan <b>chapda</b> operator turgan bo'lsa (<code>+</code>, <code>!</code>, <code>=</code>, <code>(</code>...), u Function Expression'ga aylanadi.</p>`,
    examples: [{
      title: "Chapda operator",
      js: `let res = !function() { return 1; };   // ! — chapda
console.log(typeof res);               // 'boolean' — funksiyaning inkori
!function() { console.log('chaqirildi'); }();`
    }],
    tasks: [{
      q: "Funksiyani <code>!</code> yordamida e'lon qilib, darhol chaqiring.",
      js: `!function() {
  console.log('darhol ishladi');
}();`
    }]
  });

  T(237, "right-expression", "O'ngdagi ifoda", {
    theory: `<p>Funksiyadan <b>o'ngda</b> operator tursa ham (<code>function(){} + 1</code>), u ifodaning qismi bo'ladi. Lekin satr boshida <code>function</code> bilan boshlansa, JS uni Declaration deb o'qiydi — shuning uchun amalda chapdagi operator yoki qavs ishlatiladi.</p>`,
    examples: [{
      title: "Ifoda ichida",
      js: `let res = function() { return 1; } + 1;   // tayinlash ichida — Expression
console.log(typeof res);                    // 'string' — funksiya satrga aylandi`
    }],
    tasks: [predict(`let a = function() { return 5; }() + 1;
console.log(a);`, "Funksiya darhol chaqiriladi: 5 + 1 = <code>6</code>.")]
  });

  T(238, "anonymous-functions-array", "Funksiyalar massivi", {
    theory: `<p>Funksiya qiymat bo'lgani uchun uni massivga yozish mumkin. Chaqirish: <code>arr[0]()</code>.</p>`,
    examples: [{
      title: "Massivdagi funksiyalar",
      js: `let arr = [
  function() { return 1; },
  function() { return 2; },
];
console.log(arr[0]());   // 1
console.log(arr[1]());   // 2`
    }],
    tasks: [{
      q: "Uchta funksiyali massiv yasang va sikl bilan ularning hammasini chaqirib, natijalarini chiqaring.",
      js: `let arr = [
  function() { return 'a'; },
  function() { return 'b'; },
  function() { return 'c'; },
];
for (let func of arr) {
  console.log(func());
}`
    }]
  });

  T(239, "anonymous-functions-object", "Funksiyalar obyekti", {
    theory: `<p>Funksiyalarni obyekt qiymatlari sifatida saqlash mumkin: <code>obj.func()</code> yoki <code>obj['func']()</code>.</p>`,
    examples: [{
      title: "Obyektdagi funksiyalar",
      js: `let math = {
  square: function(n) { return n * n; },
  cube: function(n) { return n * n * n; },
};
console.log(math.square(3));     // 9
console.log(math['cube'](2));    // 8`
    }],
    tasks: [{
      q: "<code>sum</code>, <code>sub</code>, <code>mul</code> funksiyalarini saqlovchi <code>calc</code> obyektini yasang.",
      js: `let calc = {
  sum: function(a, b) { return a + b; },
  sub: function(a, b) { return a - b; },
  mul: function(a, b) { return a * b; },
};
console.log(calc.sum(6, 2), calc.sub(6, 2), calc.mul(6, 2));`
    }]
  });

  T(240, "anonymous-functions-object-applying", "Funksiyalar obyektini qo'llash", {
    theory: `<p>Funksiyalar obyekti <code>switch</code> o'rnini bosishi mumkin: amal nomi kalit sifatida o'zgaruvchidan olinadi.</p>`,
    examples: [{
      title: "Kalkulyator",
      js: `let ops = {
  '+': function(a, b) { return a + b; },
  '-': function(a, b) { return a - b; },
  '*': function(a, b) { return a * b; },
  '/': function(a, b) { return a / b; },
};
let op = '*';
console.log(ops[op](3, 4));   // 12`
    }],
    tasks: [{
      q: "Shu obyektdan foydalanib, <code>'8 / 2'</code> satrini hisoblang.",
      js: `let ops = {
  '+': function(a, b) { return a + b; },
  '-': function(a, b) { return a - b; },
  '*': function(a, b) { return a * b; },
  '/': function(a, b) { return a / b; },
};
let parts = '8 / 2'.split(' ');            // ['8', '/', '2']
console.log(ops[parts[1]](Number(parts[0]), Number(parts[2])));  // 4`
    }]
  });
})();
