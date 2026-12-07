/* Darslar 241–279: ichma-ich funksiyalar, yopilmalar (closure), IIFE, rekursiya */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/functions/";
  const N = add("Funksiyalar: ichma-ich", U + "nested/");
  const C = add("Funksiyalar: yopilmalar", U + "closures/");
  const F = add("Funksiyalar: IIFE", U + "IIFE/");
  const R = add("Funksiyalar: rekursiya", U + "recursion/");
  const fix = (q, bad, good) => ({ q, given: { js: bad }, givenTitle: "Xatoli kod", js: good });
  const predict = (code, why) => ({ q: "Kodni ishga tushirmasdan nima chiqishini aniqlang va sababini tushuntiring.", js: code, note: why });

  N(241, "functions-as-parameters", "Funksiyalarni parametr sifatida uzatish", {
    theory: `<p>Funksiya qiymat bo'lgani uchun uni boshqa funksiyaga <b>argument</b> qilib berish mumkin. Qabul qilgan funksiya uni o'zi xohlagan payt chaqiradi.</p>`,
    examples: [{
      title: "Funksiyani argument qilish",
      js: `function test(func) {
  console.log(func());     // uzatilgan funksiyani chaqiramiz
}
test(function() {
  return 1;
});
test(function() {
  return 2;
});`
    }],
    tasks: [{
      q: "<code>test</code> funksiyasi ikkita funksiya qabul qilib, ular natijalari yig'indisini chiqarsin.",
      js: `function test(f1, f2) {
  console.log(f1() + f2());
}
test(function() { return 3; }, function() { return 4; });  // 7`
    }]
  });

  N(242, "named-functions-parameters", "Nomli funksiyalarni uzatish", {
    theory: `<p>Anonim funksiya o'rniga oldindan e'lon qilingan funksiyani <b>nomi bilan, qavssiz</b> uzatish mumkin: <code>test(func)</code>.</p>`,
    examples: [{
      title: "Qavssiz uzatish",
      js: `function getOne() { return 1; }
function test(func) {
  console.log(func());
}
test(getOne);      // to'g'ri: funksiyaning o'zi
// test(getOne()); // bu 1 sonini uzatadi, funksiyani emas`
    }],
    tasks: [fix("Kod xatolik beradi. Tuzating.", `function getFive() { return 5; }
function test(func) {
  console.log(func() * 2);
}
test(getFive());`, `function getFive() { return 5; }
function test(func) {
  console.log(func() * 2);
}
test(getFive);    // qavssiz — funksiyaning o'zini uzatamiz`)]
  });

  N(243, "passing-functions-parameters", "Uzatilgan funksiyalar parametrlari", {
    theory: `<p>Uzatilgan funksiyani chaqirishda unga argument ham berish mumkin: <code>func(5)</code>.</p>`,
    examples: [{
      title: "Funksiyaga son berish",
      js: `function test(func) {
  console.log(func(3));
}
test(function(num) {
  return num ** 2;     // 9
});`
    }],
    tasks: [{
      q: "<code>test(func, num)</code> — <code>num</code> ni <code>func</code> ga berib, natijani chiqarsin. Kub hisoblovchi funksiya bilan sinang.",
      js: `function test(func, num) {
  console.log(func(num));
}
test(function(n) { return n ** 3; }, 2);  // 8`
    }]
  });

  N(244, "number-as-parameter", "Sonni parametr sifatida uzatish", {
    theory: `<p>Asosiy funksiya ham son, ham funksiya qabul qilib, ularni birlashtirishi mumkin.</p>`,
    examples: [{
      title: "Son va funksiya",
      js: `function apply(num, func) {
  return func(num);
}
console.log(apply(4, function(n) { return n * 10; }));  // 40`
    }],
    tasks: [{
      q: "<code>repeat(n, func)</code> funksiyasi <code>func</code> ni <code>n</code> marta chaqirsin.",
      js: `function repeat(n, func) {
  for (let i = 0; i < n; i++) {
    func(i);
  }
}
repeat(3, function(i) {
  console.log('chaqiruv', i);
});`
    }]
  });

  N(245, "passing-functions-applying", "Qo'llash", {
    theory: `<p>Amaliy misol: massivning har bir elementiga uzatilgan funksiyani qo'llab, yangi massiv qaytaruvchi funksiya. Bu keyinroq o'rganiladigan <code>map</code> metodining soddalashtirilgan ko'rinishi.</p>`,
    examples: [{
      title: "O'zimizning map",
      js: `function each(arr, func) {
  let res = [];
  for (let elem of arr) {
    res.push(func(elem));
  }
  return res;
}
console.log(each([1, 2, 3], function(n) { return n * 2; }));  // [2, 4, 6]`
    }],
    tasks: [{
      q: "<code>each</code> funksiyasidan foydalanib, satrlar massivi elementlarini katta harfga o'tkazing.",
      js: `function each(arr, func) {
  let res = [];
  for (let elem of arr) {
    res.push(func(elem));
  }
  return res;
}
console.log(each(['a', 'b'], function(s) { return s.toUpperCase(); }));`
    }]
  });

  N(246, "inner-functions", "Ichki funksiyalar", {
    theory: `<p>Funksiya ichida boshqa funksiya e'lon qilish mumkin. Ichki funksiya faqat tashqi funksiya <b>ichida</b> mavjud.</p>`,
    examples: [{
      title: "Yordamchi ichki funksiya",
      js: `function getSquaresSum(a, b) {
  function square(n) {      // ichki funksiya
    return n * n;
  }
  return square(a) + square(b);
}
console.log(getSquaresSum(2, 3));   // 13`
    }],
    tasks: [{
      q: "Ichki yordamchi funksiya yordamida ikki son raqamlari yig'indilarini qo'shuvchi funksiya yozing.",
      js: `function func(a, b) {
  function digitsSum(num) {
    let sum = 0;
    for (let d of String(num)) sum += Number(d);
    return sum;
  }
  return digitsSum(a) + digitsSum(b);
}
console.log(func(12, 345));  // 3 + 12 = 15`
    }]
  });

  N(247, "inner-functions-scope", "Ichki funksiyalarning ko'rinish sohasi", {
    theory: `<p>Ichki funksiyani tashqi funksiyadan tashqarida chaqirib bo'lmaydi — u lokal o'zgaruvchi kabi.</p>`,
    examples: [{
      title: "Tashqarida ko'rinmaydi",
      js: `function outer() {
  function inner() {
    return '!';
  }
  return inner();
}
console.log(outer());          // '!'
console.log(typeof inner);     // 'undefined'`
    }],
    tasks: [predict(`function outer() {
  function inner() { return 1; }
}
outer();
console.log(typeof inner);`, "<code>'undefined'</code> — inner faqat outer ichida mavjud.")]
  });

  N(248, "outer-function-parameters", "Tashqi funksiya parametrlari", {
    theory: `<p>Ichki funksiya tashqi funksiyaning <b>parametrlari va o'zgaruvchilarini ko'radi</b>.</p>`,
    examples: [{
      title: "Tashqi parametrni ko'rish",
      js: `function outer(num) {
  function inner() {
    return num * 2;       // tashqi num
  }
  return inner();
}
console.log(outer(5));    // 10`
    }],
    tasks: [predict(`function outer(a) {
  let b = 10;
  function inner() {
    return a + b;
  }
  return inner();
}
console.log(outer(5));`, "<code>15</code>.")]
  });

  N(249, "outer-inner-parameters", "Tashqi va ichki funksiya parametrlari", {
    theory: `<p>Ichki funksiyaning o'z parametrlari ham bo'lishi mumkin — u ikkalasini ham ishlatadi.</p>`,
    examples: [{
      title: "Ikki daraja parametrlari",
      js: `function outer(a) {
  function inner(b) {
    return a + b;
  }
  return inner(3);
}
console.log(outer(2));   // 5`
    }],
    tasks: [predict(`function outer(a) {
  function inner(b) {
    return a * b;
  }
  return inner(a + 1);
}
console.log(outer(3));`, "3 * 4 = <code>12</code>.")]
  });

  N(250, "same-name-parameters", "Bir xil nomli parametrlar", {
    theory: `<p>Ichki funksiya parametri tashqisi bilan bir xil nomda bo'lsa, ichkarida <b>ichki</b> parametr ishlatiladi — tashqisi yashirinadi.</p>`,
    examples: [{
      title: "Yashirinish",
      js: `function outer(num) {
  function inner(num) {
    return num;          // ichki num
  }
  return inner(100);
}
console.log(outer(1));   // 100`
    }],
    tasks: [predict(`function outer(num) {
  function inner(num) {
    num = num * 2;
  }
  inner(num);
  return num;
}
console.log(outer(5));`, "<code>5</code> — ichki num alohida o'zgaruvchi.")]
  });

  N(251, "function-returning-function", "Funksiya qaytaruvchi funksiya", {
    theory: `<p>Funksiya natija sifatida <b>boshqa funksiyani</b> qaytarishi mumkin. Uni chaqirish: <code>func()()</code> yoki natijani o'zgaruvchiga yozib.</p>`,
    examples: [{
      title: "func()()",
      js: `function func() {
  return function() {
    return '!';
  };
}
let f = func();       // ichki funksiya
console.log(f());     // '!'
console.log(func()()); // '!' — qisqa yozuv`
    }],
    tasks: [{
      q: "Funksiya qaytaruvchi funksiya yozing; ichki funksiya 5 sonini qaytarsin.",
      js: `function func() {
  return function() {
    return 5;
  };
}
console.log(func()());`
    }]
  });

  N(252, "any-level-nesting", "Istalgan darajadagi ichma-ichlik", {
    theory: `<p>Qaytariladigan funksiya ham funksiya qaytarishi mumkin va hokazo: <code>func()()()</code>.</p>`,
    examples: [{
      title: "Uch daraja",
      js: `function func() {
  return function() {
    return function() {
      return '!';
    };
  };
}
console.log(func()()());   // '!'`
    }],
    tasks: [{
      q: "<code>func()()()()</code> chaqiruvi <code>'!'</code> qaytaradigan funksiya yozing.",
      js: `function func() {
  return function() {
    return function() {
      return function() {
        return '!';
      };
    };
  };
}
console.log(func()()()());`
    }]
  });

  N(253, "returning-function-parameters", "Qaytarilgan funksiya parametrlari", {
    theory: `<p>Har bir daraja o'z argumentini olishi mumkin: <code>sum(1)(2)(3)</code>. Ichki funksiyalar tashqi parametrlarni eslab qoladi.</p>`,
    examples: [{
      title: "sum(a)(b)",
      js: `function sum(a) {
  return function(b) {
    return a + b;
  };
}
console.log(sum(2)(3));   // 5`
    }],
    tasks: [{
      q: "<code>sum(1)(2)(3)</code> chaqiruvi 6 qaytaradigan funksiya yozing.",
      js: `function sum(a) {
  return function(b) {
    return function(c) {
      return a + b + c;
    };
  };
}
console.log(sum(1)(2)(3));  // 6`
    }]
  });

  N(254, "callbacks", "Callback funksiyalar", {
    theory: `<p><b>Callback</b> — boshqa funksiyaga uzatilib, keyinroq (biror ish tugaganda yoki har bir element uchun) chaqiriladigan funksiya. Masalan, massiv elementlarini filtrlash shartini callback orqali berish.</p>`,
    examples: [{
      title: "Filtr callback bilan",
      js: `function filter(arr, callback) {
  let res = [];
  for (let elem of arr) {
    if (callback(elem)) {      // shartni callback hal qiladi
      res.push(elem);
    }
  }
  return res;
}
console.log(filter([1, 2, 3, 4, 5], function(n) { return n % 2 === 0; }));`
    }],
    tasks: [{
      q: "Shu <code>filter</code> funksiyasi bilan massivdan 2 dan katta elementlarni oling.",
      js: `function filter(arr, callback) {
  let res = [];
  for (let elem of arr) {
    if (callback(elem)) res.push(elem);
  }
  return res;
}
console.log(filter([1, 2, 3, 4], function(n) { return n > 2; }));  // [3, 4]`
    }]
  });

  N(255, "callbacks-nuances", "Callback nozikliklari", {
    theory: `<p>Callback'ga bir nechta argument uzatish mumkin (masalan, element va uning indeksi). Callback ularning keragini oladi, qolganini e'tiborsiz qoldiradi.</p>`,
    examples: [{
      title: "Element va indeks",
      js: `function each(arr, callback) {
  for (let i = 0; i < arr.length; i++) {
    callback(arr[i], i);
  }
}
each(['a', 'b', 'c'], function(elem, index) {
  console.log(index + ': ' + elem);
});`
    }],
    tasks: [{
      q: "<code>each</code> bilan faqat juft indeksdagi elementlarni chiqaring.",
      js: `function each(arr, callback) {
  for (let i = 0; i < arr.length; i++) {
    callback(arr[i], i);
  }
}
each(['a', 'b', 'c', 'd'], function(elem, i) {
  if (i % 2 === 0) console.log(elem);
});`
    }]
  });

  N(256, "arrow-functions", "Strelkali funksiyalar", {
    theory: `
<p>Qisqa sintaksis: <code>(a, b) =&gt; a + b</code>. Tana bitta ifoda bo'lsa, <code>return</code> va <code>{}</code> shart emas. Parametr bitta bo'lsa qavslarni ham tushirish mumkin: <code>n =&gt; n * 2</code>.</p>`,
    examples: [{
      title: "Oddiy va strelkali",
      js: `let sum1 = function(a, b) { return a + b; };
let sum2 = (a, b) => a + b;           // xuddi shu
let double = n => n * 2;              // bitta parametr
let hello = () => 'salom';            // parametrsiz
let big = (a, b) => {                 // ko'p qatorli — return kerak
  let s = a + b;
  return s * 10;
};
console.log(sum2(1, 2), double(5), hello(), big(1, 2));`
    }],
    tasks: [{
      q: "Quyidagi funksiyalarni strelkali ko'rinishda qayta yozing.",
      given: { js: `let square = function(n) { return n * n; };
let isEven = function(n) { return n % 2 === 0; };` },
      js: `let square = n => n * n;
let isEven = n => n % 2 === 0;
console.log(square(4), isEven(3));`
    }]
  });

  N(257, "arrow-functions-applying", "Strelkali funksiyalarni qo'llash", {
    theory: `<p>Strelkali funksiyalar callback sifatida juda qulay — kod qisqa va o'qilishi oson.</p>`,
    examples: [{
      title: "Callback sifatida",
      js: `function filter(arr, cb) {
  let res = [];
  for (let e of arr) if (cb(e)) res.push(e);
  return res;
}
console.log(filter([1, -2, 3, -4], n => n > 0));   // [1, 3]`
    }],
    tasks: [{
      q: "Strelkali callback bilan massivdan 10 dan kichik elementlarni oling.",
      js: `function filter(arr, cb) {
  let res = [];
  for (let e of arr) if (cb(e)) res.push(e);
  return res;
}
console.log(filter([5, 15, 8, 20], n => n < 10));  // [5, 8]`
    }]
  });

  /* ---------- Yopilmalar ---------- */

  C(258, "outer-variables-access", "Tashqi o'zgaruvchilarga murojaat", {
    theory: `<p>Funksiya o'zi e'lon qilingan joydagi barcha tashqi o'zgaruvchilarni ko'radi. U o'zgaruvchining <b>chaqirilgan paytdagi</b> qiymatini oladi.</p>`,
    examples: [{
      title: "Joriy qiymat",
      js: `let num = 1;
function func() {
  console.log(num);
}
num = 2;
func();        // 2 — chaqiruv paytidagi qiymat`
    }],
    tasks: [predict(`let num = 1;
function func() {
  console.log(num);
}
func();
num = 5;
func();`, "<code>1</code>, keyin <code>5</code>.")]
  });

  C(259, "lexical-environment", "Funksiyalarning leksik muhiti", {
    theory: `<p>Har bir funksiya yaratilganda o'zi turgan joydagi o'zgaruvchilarga havolani — <b>leksik muhit</b>ni eslab qoladi. Funksiya qayerda chaqirilishidan qat'i nazar, o'zgaruvchilarni o'sha muhitdan oladi.</p>`,
    examples: [{
      title: "Yaratilgan joy muhim",
      js: `function outer() {
  let num = 10;
  return function() {
    console.log(num);   // outer muhitidagi num
  };
}
let num = 99;
let f = outer();
f();                    // 10, 99 emas`
    }],
    tasks: [predict(`let x = 'global';
function outer() {
  let x = 'outer';
  return function() { return x; };
}
console.log(outer()());`, "<code>'outer'</code> — funksiya yaratilgan muhit.")]
  });

  C(260, "lexical-environment-applying", "Leksik muhitni qo'llash", {
    theory: `<p>Leksik muhit tufayli qaytarilgan funksiya tashqi funksiya tugagandan keyin ham uning o'zgaruvchilaridan foydalana oladi.</p>`,
    examples: [{
      title: "Ko'paytiruvchi yasash",
      js: `function makeMul(k) {
  return n => n * k;      // k eslab qolinadi
}
let double = makeMul(2);
let triple = makeMul(3);
console.log(double(5), triple(5));   // 10 15`
    }],
    tasks: [{
      q: "<code>makeAdd(n)</code> — o'ziga berilgan songa <code>n</code> qo'shuvchi funksiya qaytarsin.",
      js: `function makeAdd(n) {
  return function(x) {
    return x + n;
  };
}
let add5 = makeAdd(5);
console.log(add5(10));  // 15`
    }]
  });

  C(261, "intro", "Yopilmalarga kirish (closure)", {
    theory: `<p><b>Yopilma</b> (closure) — funksiya va u eslab qolgan tashqi o'zgaruvchilar birgalikda. Ichki funksiya tashqi o'zgaruvchilarni nafaqat o'qiy, balki <b>o'zgartira</b> oladi va bu o'zgarish chaqiruvlar orasida saqlanadi.</p>`,
    examples: [{
      title: "Holat saqlash",
      js: `function outer() {
  let num = 1;
  return function() {
    console.log(num);
    num++;               // o'zgarish saqlanib qoladi
  };
}
let func = outer();
func();   // 1
func();   // 2
func();   // 3`
    }],
    tasks: [predict(`function outer() {
  let num = 10;
  return function() {
    num--;
    return num;
  };
}
let f = outer();
f();
console.log(f());`, "<code>8</code>.")]
  });

  C(262, "counter", "Yopilmalardagi hisoblagich", {
    theory: `<p>Klassik misol: har chaqirilganda keyingi sonni qaytaradigan hisoblagich. Har bir <code>makeCounter()</code> chaqiruvi <b>mustaqil</b> hisoblagich yaratadi.</p>`,
    examples: [{
      title: "Ikki mustaqil hisoblagich",
      js: `function makeCounter() {
  let count = 0;
  return function() {
    count++;
    return count;
  };
}
let c1 = makeCounter();
let c2 = makeCounter();
console.log(c1(), c1(), c1());   // 1 2 3
console.log(c2());               // 1 — alohida`
    }],
    tasks: [{
      q: "Har chaqiruvda 10 dan boshlab bittadan kamayadigan, 0 ga yetganda to'xtaydigan (0 qaytaraveradigan) hisoblagich yozing.",
      js: `function makeCountdown() {
  let n = 10;
  return function() {
    if (n > 0) n--;
    return n;
  };
}
let c = makeCountdown();
console.log(c(), c(), c());  // 9 8 7`
    }]
  });

  C(263, "counter-nuance-local", "Nozik joy: lokal o'zgaruvchi", {
    theory: `<p>Hisoblagich o'zgaruvchisi <b>ichki</b> funksiya ichida e'lon qilinsa, u har chaqiruvda qaytadan yaratiladi va hisoblagich ishlamaydi.</p>`,
    examples: [{
      title: "Xato joylashuv",
      js: `function makeCounter() {
  return function() {
    let count = 0;      // har chaqiruvda yangidan 0
    count++;
    return count;
  };
}
let c = makeCounter();
console.log(c(), c(), c());   // 1 1 1`
    }],
    tasks: [fix("Hisoblagich har doim 1 qaytaradi. Tuzating.", `function makeCounter() {
  return function() {
    let count = 0;
    return ++count;
  };
}
let c = makeCounter();
console.log(c(), c());`, `function makeCounter() {
  let count = 0;              // tashqi funksiyaga ko'chirdik
  return function() {
    return ++count;
  };
}
let c = makeCounter();
console.log(c(), c());        // 1 2`)]
  });

  C(264, "counter-nuance-global", "Nozik joy: global o'zgaruvchi", {
    theory: `<p>Hisoblagich o'zgaruvchisi <b>global</b> bo'lsa, barcha hisoblagichlar uni <b>bo'lishadi</b> — ular mustaqil bo'lmaydi.</p>`,
    examples: [{
      title: "Umumiy o'zgaruvchi",
      js: `let count = 0;          // global
function makeCounter() {
  return function() {
    return ++count;
  };
}
let c1 = makeCounter();
let c2 = makeCounter();
console.log(c1(), c1(), c2());   // 1 2 3 — umumiy!`
    }],
    tasks: [predict(`let count = 0;
function makeCounter() {
  return () => ++count;
}
let a = makeCounter();
let b = makeCounter();
a(); a();
console.log(b());`, "<code>3</code> — ikkalasi bitta global count'ni oshiradi.")]
  });

  /* ---------- IIFE ---------- */

  F(265, "intro", "Funksiyani joyida chaqirish (IIFE)", {
    theory: `<p><b>IIFE</b> (Immediately Invoked Function Expression) — e'lon qilinishi bilan <b>darhol</b> chaqiriladigan funksiya: <code>(function() { ... })();</code>.</p>`,
    examples: [{
      title: "Darhol chaqiruv",
      js: `(function() {
  console.log('darhol ishladi');
})();`
    }],
    tasks: [{
      q: "Joyida chaqiriladigan funksiya yozing, u 1 dan 5 gacha yig'indini chiqarsin.",
      js: `(function() {
  let sum = 0;
  for (let i = 1; i <= 5; i++) sum += i;
  console.log(sum);
})();`
    }]
  });

  F(266, "assignment-to-variable", "Natijani o'zgaruvchiga yozish", {
    theory: `<p>IIFE natijasini o'zgaruvchiga yozish mumkin: <code>let res = (function() { return 1; })();</code> — <code>res</code> ga funksiya emas, uning <b>natijasi</b> yoziladi.</p>`,
    examples: [{
      title: "Natija",
      js: `let res = (function() {
  return 2 + 3;
})();
console.log(res);   // 5`
    }],
    tasks: [predict(`let a = function() { return 1; };
let b = function() { return 1; }();
console.log(typeof a, typeof b);`, "<code>'function' 'number'</code>.")]
  });

  F(267, "applying", "Joyida chaqirishni qo'llash", {
    theory: `<p>IIFE asosiy vazifasi — o'zgaruvchilarni <b>izolyatsiya</b> qilish: ichidagi o'zgaruvchilar global sohani ifloslantirmaydi. Bu darslikning dars fayllari ham shunday yozilgan!</p>`,
    examples: [{
      title: "Izolyatsiya",
      js: `(function() {
  let secret = 'yashirin';    // faqat ichkarida
  console.log(secret);
})();
console.log(typeof secret);   // 'undefined'`
    }],
    tasks: [{
      q: "IIFE ichida hisoblagich yarating va uni tashqariga faqat funksiya orqali bering.",
      js: `let counter = (function() {
  let count = 0;
  return function() {
    return ++count;
  };
})();
console.log(counter(), counter());  // 1 2`
    }]
  });

  F(268, "round-brackets", "Dumaloq qavslar", {
    theory: `<p>Qavslar funksiyani Function Expression'ga aylantiradi. Ikki yozuv ham ishlaydi: <code>(function(){})()</code> va <code>(function(){}())</code>. Qavslar o'rniga <code>!</code>, <code>+</code> ham ishlatiladi.</p>`,
    examples: [{
      title: "Turli yozuvlar",
      js: `(function() { console.log(1); })();
(function() { console.log(2); }());
!function() { console.log(3); }();
+function() { console.log(4); }();`
    }],
    tasks: [fix("Kod SyntaxError beradi. Tuzating.", `function() {
  console.log('!');
}();`, `(function() {
  console.log('!');
})();            // qavslar Expression yasaydi`)]
  });

  F(269, "parameters", "IIFE parametrlari", {
    theory: `<p>IIFE ga argument oxiridagi qavslarda beriladi: <code>(function(a, b) {...})(1, 2);</code>.</p>`,
    examples: [{
      title: "Argument berish",
      js: `(function(name) {
  console.log('Salom, ' + name);
})('Ali');`
    }],
    tasks: [{
      q: "IIFE ga ikki son berib, ularning ko'paytmasini chiqaring.",
      js: `(function(a, b) {
  console.log(a * b);
})(6, 7);  // 42`
    }]
  });

  F(270, "multiple-calling", "Ko'p marta chaqirish", {
    theory: `<p>IIFE funksiya qaytarsa, natijani yana chaqirish mumkin: <code>(function(){ return function(){...}; })()()</code>.</p>`,
    examples: [{
      title: "Qaytgan funksiyani chaqirish",
      js: `let res = (function(a) {
  return function(b) {
    return a + b;
  };
})(2)(3);
console.log(res);   // 5`
    }],
    tasks: [predict(`console.log((function() {
  return function() {
    return '!';
  };
})()());`, "<code>'!'</code>.")]
  });

  F(271, "pitfalls", "Yashirin xavflar", {
    theory: `<p>Oldingi qator oxirida <code>;</code> qo'yilmasa, IIFE qavsi oldingi ifodaga <b>argument</b> sifatida yopishib qoladi va kutilmagan xato chiqadi.</p>`,
    examples: [{
      title: "; tushib qolgan",
      js: `let num = 1;       // shu yerda ; bo'lmasa: 1(function...)() — xato
(function() {
  console.log('!');
})();`
    }],
    tasks: [fix("Kod <code>TypeError</code> beradi. Sababini toping.", `let str = 'abc'
(function() {
  console.log('!');
})();`, `let str = 'abc';   // ; qo'yildi — aks holda 'abc'(...) chaqiruvi bo'lardi
(function() {
  console.log('!');
})();`)]
  });

  F(272, "protective-semicolon", "Himoya uchun nuqtali vergul", {
    theory: `<p>Ehtiyot chorasi sifatida IIFE oldiga <code>;</code> qo'yiladi: <code>;(function() {...})();</code>. Shunda oldingi kodda nuqtali vergul unutilgan bo'lsa ham xato chiqmaydi.</p>`,
    examples: [{
      title: ";( ... )",
      js: `let a = 5
;(function() {
  console.log('xavfsiz');
})();`
    }],
    tasks: [{
      q: "IIFE ni himoya nuqtali vergul bilan yozing.",
      js: `;(function() {
  console.log('ishladi');
})();`
    }]
  });

  F(273, "closures", "Yopilmalar va IIFE", {
    theory: `<p>IIFE va yopilma birgalikda: o'zgaruvchi IIFE ichida yashirin turadi, tashqariga faqat u bilan ishlaydigan funksiyalar chiqariladi ("modul" naqshi).</p>`,
    examples: [{
      title: "Modul",
      js: `let counter = (function() {
  let count = 0;                 // yashirin
  return {
    inc: function() { return ++count; },
    reset: function() { count = 0; },
  };
})();
console.log(counter.inc(), counter.inc());  // 1 2
counter.reset();
console.log(counter.inc());                 // 1`
    }],
    tasks: [{
      q: "IIFE bilan <code>bank</code> moduli yasang: <code>put(sum)</code> balansga qo'shadi, <code>get()</code> balansni qaytaradi.",
      js: `let bank = (function() {
  let balance = 0;
  return {
    put: function(sum) { balance += sum; },
    get: function() { return balance; },
  };
})();
bank.put(100);
bank.put(50);
console.log(bank.get());  // 150`
    }]
  });

  /* ---------- Rekursiya ---------- */

  R(274, "intro", "Rekursiyaga kirish", {
    theory: `<p><b>Rekursiya</b> — funksiyaning o'zini o'zi chaqirishi. Albatta <b>to'xtash sharti</b> bo'lishi kerak, aks holda cheksiz chaqiruv bo'ladi.</p>`,
    examples: [{
      title: "1 dan 5 gacha",
      js: `let i = 1;
function func() {
  console.log(i);
  i++;
  if (i <= 5) {       // to'xtash sharti
    func();           // o'zini chaqirish
  }
}
func();`
    }],
    tasks: [
      { q: "Rekursiya bilan dastlabki 10 ta Fibonachchi sonini chiqaring (1, 2, 3, 5, ...). Asos: <code>func(1, 2)</code>.", js: `let count = 0;
function func(prevPrev, prev) {
  console.log(prevPrev);
  count++;
  if (count < 10) {
    func(prev, prevPrev + prev);   // keyingi juftlik
  }
}
func(1, 2);` },
      { q: "Oldingi masalani o'zgartiring: funksiya sonlarni chiqarmasin, balki 10 ta Fibonachchi sonidan iborat massiv qaytarsin.", js: `function func(prevPrev, prev, res = []) {
  res.push(prevPrev);
  if (res.length < 10) {
    return func(prev, prevPrev + prev, res);
  }
  return res;
}
console.log(func(1, 2));` }
    ]
  });

  R(275, "example-parameter", "Parametrli misol", {
    theory: `<p>Global o'zgaruvchi o'rniga holatni <b>parametr</b> orqali uzatish yaxshiroq: har chaqiruvda yangilangan qiymat beriladi.</p>`,
    examples: [{
      title: "Parametr bilan",
      js: `function func(num) {
  console.log(num);
  if (num < 5) {
    func(num + 1);
  }
}
func(1);`
    }],
    tasks: [{
      q: "Rekursiya bilan <code>n</code> dan 1 gacha sonlarni chiqaring.",
      js: `function countdown(n) {
  console.log(n);
  if (n > 1) {
    countdown(n - 1);
  }
}
countdown(5);`
    }]
  });

  R(276, "array-sum", "Rekursiya bilan massiv yig'indisi", {
    theory: `<p>Massiv yig'indisi = birinchi element + qolgan elementlar yig'indisi. Bo'sh massiv yig'indisi — 0 (to'xtash sharti).</p>`,
    examples: [{
      title: "Rekursiv yig'indi",
      js: `function getSum(arr) {
  if (arr.length === 0) {
    return 0;                       // to'xtash sharti
  }
  return arr[0] + getSum(arr.slice(1));   // bosh + qolgani
}
console.log(getSum([1, 2, 3, 4, 5]));   // 15`
    }],
    tasks: [{
      q: "Rekursiya bilan sonning faktorialini hisoblang.",
      js: `function fact(n) {
  if (n <= 1) return 1;
  return n * fact(n - 1);
}
console.log(fact(5));   // 120`
    }]
  });

  R(277, "multi-structures", "Rekursiya va ko'p o'lchovli tuzilmalar", {
    theory: `<p>Ichma-ichlik darajasi noma'lum tuzilmalarni sikllar bilan aylanib bo'lmaydi — bu yerda rekursiya kerak: element obyekt/massiv bo'lsa, funksiya o'zini shu element uchun chaqiradi.</p>`,
    examples: [{
      title: "Barcha qiymatlarni chiqarish",
      js: `function show(arr) {
  for (let elem of arr) {
    if (typeof elem === 'object') {
      show(elem);            // massiv — ichkariga kiramiz
    } else {
      console.log(elem);
    }
  }
}
show([1, [2, 3], [4, [5, 6]]]);`
    }],
    tasks: [
      { q: "Ixtiyoriy chuqurlikdagi obyektning barcha oddiy (primitiv) qiymatlarini chiqaring.", js: `let obj = {a: 1, b: {c: 2, d: 3, e: 4}, f: {g: 5, j: 6, k: {l: 7, m: {n: 8, o: 9}}}};
function show(obj) {
  for (let key in obj) {
    if (typeof obj[key] === 'object') {
      show(obj[key]);
    } else {
      console.log(obj[key]);
    }
  }
}
show(obj);` },
      { q: "Ko'p o'lchovli massivni bir o'lchovliga aylantiring: <code>[1, [2, 7, 8], [3, 4, [5, [6, 7]]]]</code> → <code>[1, 2, 7, 8, 3, 4, 5, 6, 7]</code>.", js: `function flat(arr) {
  let res = [];
  for (let elem of arr) {
    if (Array.isArray(elem)) {
      res = res.concat(flat(elem));   // ichki natijani qo'shamiz
    } else {
      res.push(elem);
    }
  }
  return res;
}
console.log(flat([1, [2, 7, 8], [3, 4, [5, [6, 7]]]]));` }
    ]
  });

  R(278, "structures-sum", "Tuzilma elementlari yig'indisi", {
    theory: `<p>Rekursiv yig'indi: har bir element son bo'lsa qo'shiladi, massiv bo'lsa — uning rekursiv yig'indisi qo'shiladi.</p>`,
    examples: [{
      title: "Ichma-ich massiv yig'indisi",
      js: `function getSum(arr) {
  let sum = 0;
  for (let elem of arr) {
    if (Array.isArray(elem)) {
      sum += getSum(elem);
    } else {
      sum += elem;
    }
  }
  return sum;
}
console.log(getSum([1, [2, 3], [4, [5, 6]]]));   // 21`
    }],
    tasks: [{
      q: "Ixtiyoriy chuqurlikdagi obyekt qiymatlari yig'indisini toping.",
      js: `function getSum(obj) {
  let sum = 0;
  for (let key in obj) {
    if (typeof obj[key] === 'object') {
      sum += getSum(obj[key]);
    } else {
      sum += obj[key];
    }
  }
  return sum;
}
console.log(getSum({a: 1, b: {c: 2, d: {e: 3}}}));  // 6`
    }]
  });

  R(279, "structures-manipulations", "Tuzilmalar bilan amallar", {
    theory: `<p>Rekursiya bilan tuzilmani <b>o'zgartirish</b> ham mumkin: masalan, barcha sonlarni kvadratga ko'tarish yoki satrlarga belgi qo'shish.</p>`,
    examples: [{
      title: "Hamma sonlarni kvadratga",
      js: `function squareAll(arr) {
  for (let i = 0; i < arr.length; i++) {
    if (Array.isArray(arr[i])) {
      squareAll(arr[i]);
    } else {
      arr[i] = arr[i] ** 2;
    }
  }
}
let arr = [1, [2, 3], [4, [5]]];
squareAll(arr);
console.log(JSON.stringify(arr));   // [1,[4,9],[16,[25]]]`
    }],
    tasks: [{
      q: "Ko'p o'lchovli massivdagi har bir satr oxiriga <code>'!'</code> qo'shing.",
      js: `function addMark(arr) {
  for (let i = 0; i < arr.length; i++) {
    if (Array.isArray(arr[i])) {
      addMark(arr[i]);
    } else {
      arr[i] += '!';
    }
  }
}
let arr = ['a', ['b', 'c'], ['d', ['e']]];
addMark(arr);
console.log(JSON.stringify(arr));`
    }]
  });
})();
