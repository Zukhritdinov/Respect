/* Darslar 280–312: massiv metodlari (map, filter...), spread, rest, destrukturizatsiya */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/";
  const E = add("Massivni aylanish metodlari", U + "enumeration/");
  const S = add("Spread operatori", U + "spread/");
  const R = add("Rest operatori", U + "rest/");
  const D = add("Destrukturizatsiya", U + "destructuring/");

  E(280, "map", "map metodi", {
    theory: `
<p><code>arr.map(callback)</code> har bir elementga callback'ni qo'llab, natijalardan <b>yangi massiv</b> qaytaradi. Asl massiv o'zgarmaydi.</p>
<p>Callback'ga uchta argument beriladi: <code>(elem, index, arr)</code>.</p>`,
    examples: [{
      title: "Elementlarni ikki baravar",
      js: `let arr = [1, 2, 3, 4];
let res = arr.map(function(elem) {
  return elem * 2;
});
console.log(res);   // [2, 4, 6, 8]
console.log(arr);   // [1, 2, 3, 4] — o'zgarmadi

let res2 = arr.map((elem, i) => elem * i);   // indeks bilan
console.log(res2);  // [0, 2, 6, 12]`
    }],
    tasks: [
      { q: "Sonlar massivi elementlarining kvadrat ildizlaridan yangi massiv yasang.", js: `let arr = [4, 9, 16, 25];
let res = arr.map(elem => Math.sqrt(elem));
console.log(res);   // [2, 3, 4, 5]` },
      { q: "Satrlar massivining har bir elementi oxiriga <code>'!'</code> qo'shing.", js: `let arr = ['a', 'b', 'c'];
console.log(arr.map(str => str + '!'));` },
      { q: "Har bir satrning belgilarini teskari tartibga keltiring.", js: `let arr = ['abc', 'def'];
console.log(arr.map(str => str.split('').reverse().join('')));  // ['cba', 'fed']` },
      { q: "<code>['123', '456', '789']</code> → <code>[[1,2,3],[4,5,6],[7,8,9]]</code>.", js: `let arr = ['123', '456', '789'];
let res = arr.map(str => str.split('').map(Number));
console.log(res);` },
      { q: "Har bir elementni uning indeksiga ko'paytiring.", js: `let arr = [5, 5, 5, 5];
console.log(arr.map((elem, i) => elem * i));  // [0, 5, 10, 15]` }
    ]
  });

  E(281, "forEach", "forEach metodi", {
    theory: `<p><code>arr.forEach(callback)</code> har bir element uchun callback'ni chaqiradi, lekin <b>hech narsa qaytarmaydi</b>. Bu <code>for-of</code> siklining metod ko'rinishi.</p>`,
    examples: [{
      title: "Elementlarni chiqarish",
      js: `let arr = ['a', 'b', 'c'];
arr.forEach(function(elem, i) {
  console.log(i, elem);
});`
    }],
    tasks: [{
      q: "<code>forEach</code> bilan massiv elementlari kvadratlari yig'indisini toping.",
      js: `let arr = [1, 2, 3, 4];
let sum = 0;
arr.forEach(elem => {
  sum += elem ** 2;
});
console.log(sum);   // 30`
    }]
  });

  E(282, "filter", "filter metodi", {
    theory: `<p><code>arr.filter(callback)</code> callback <code>true</code> qaytargan elementlardan <b>yangi massiv</b> yasaydi.</p>`,
    examples: [{
      title: "Juft sonlar",
      js: `let arr = [1, 2, 3, 4, 5, 6];
let res = arr.filter(elem => elem % 2 === 0);
console.log(res);   // [2, 4, 6]`
    }],
    tasks: [
      { q: "Massivda faqat musbat sonlarni qoldiring.", js: `let arr = [3, -1, 5, -7, 0, 2];
console.log(arr.filter(n => n > 0));` },
      { q: "Faqat manfiy sonlarni qoldiring.", js: `let arr = [3, -1, 5, -7, 0, 2];
console.log(arr.filter(n => n < 0));` },
      { q: "0 dan katta va 10 dan kichik sonlarni qoldiring.", js: `let arr = [-5, 3, 12, 7, 0, 9];
console.log(arr.filter(n => n > 0 && n < 10));` },
      { q: "Uzunligi 5 dan katta satrlarni qoldiring.", js: `let arr = ['salom', 'dunyo!', 'JavaScript', 'css'];
console.log(arr.filter(s => s.length > 5));` },
      { q: "Indeksiga ko'paytmasi 30 dan kichik sonlarni qoldiring.", js: `let arr = [10, 10, 10, 10, 10];
console.log(arr.filter((n, i) => n * i < 30));  // [10, 10, 10]` },
      { q: "<code>[1, 2, [3, 4], 5, [6, 7]]</code> dan faqat oddiy elementlarni qoldiring.", js: `let arr = [1, 2, [3, 4], 5, [6, 7]];
console.log(arr.filter(elem => !Array.isArray(elem)));  // [1, 2, 5]` },
      { q: "Massivdagi manfiy sonlar sonini hisoblang.", js: `let arr = [3, -1, 5, -7, -2];
console.log(arr.filter(n => n < 0).length);  // 3` }
    ]
  });

  E(283, "every", "every metodi", {
    theory: `<p><code>arr.every(callback)</code> — <b>barcha</b> elementlar uchun callback <code>true</code> qaytarsa <code>true</code>.</p>`,
    examples: [{
      title: "Hammasi musbatmi?",
      js: `console.log([1, 2, 3].every(n => n > 0));    // true
console.log([1, -2, 3].every(n => n > 0));   // false`
    }],
    tasks: [
      { q: "Massivdagi barcha elementlar noldan kattaligini tekshiring.", js: `let arr = [5, 3, 8];
console.log(arr.every(n => n > 0));` },
      { q: "Barcha elementlar uchun qiymat × indeks 30 dan kichikligini tekshiring.", js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.every((n, i) => n * i < 30));  // true (eng kattasi 5*4=20)` }
    ]
  });

  E(284, "some", "some metodi", {
    theory: `<p><code>arr.some(callback)</code> — <b>kamida bitta</b> element uchun callback <code>true</code> qaytarsa <code>true</code>.</p>`,
    examples: [{
      title: "Manfiy bormi?",
      js: `console.log([1, -2, 3].some(n => n < 0));   // true
console.log([1, 2, 3].some(n => n < 0));    // false`
    }],
    tasks: [
      { q: "Massivda noldan katta kamida bitta son borligini tekshiring.", js: `let arr = [-3, -1, 0, 2];
console.log(arr.some(n => n > 0));  // true` },
      { q: "Kamida bitta element uchun qiymat × indeks 30 dan kattaligini tekshiring.", js: `let arr = [1, 2, 3, 20];
console.log(arr.some((n, i) => n * i > 30));  // 20*3=60 → true` }
    ]
  });

  E(285, "find", "find metodi", {
    theory: `<p><code>arr.find(callback)</code> shartga mos <b>birinchi</b> elementni qaytaradi (topilmasa <code>undefined</code>). <code>findIndex</code> — uning indeksini (topilmasa <code>-1</code>).</p>`,
    examples: [{
      title: "Birinchi juft son",
      js: `let arr = [1, 3, 4, 6, 7];
console.log(arr.find(n => n % 2 === 0));       // 4
console.log(arr.findIndex(n => n % 2 === 0));  // 2`
    }],
    tasks: [{
      q: "Foydalanuvchilar massividan yoshi 18 dan katta birinchi foydalanuvchini toping.",
      js: `let users = [
  {name: 'Ali', age: 15},
  {name: 'Vali', age: 22},
  {name: 'Gani', age: 30},
];
console.log(users.find(u => u.age > 18).name);  // 'Vali'`
    }]
  });

  E(286, "reduce", "reduce metodi", {
    theory: `
<p><code>arr.reduce((acc, elem) =&gt; ..., boshlang'ich)</code> massivni <b>bitta qiymatga</b> "yig'adi". <code>acc</code> (akkumulyator) — oldingi qadam natijasi; callback qaytargan qiymat keyingi qadamda <code>acc</code> bo'ladi.</p>`,
    examples: [{
      title: "Yig'indi",
      js: `let arr = [1, 2, 3, 4];
let sum = arr.reduce((acc, elem) => acc + elem, 0);
console.log(sum);   // 10
// qadamlar: 0+1=1, 1+2=3, 3+3=6, 6+4=10`
    }],
    tasks: [
      { q: "<code>reduce</code> bilan massiv elementlari ko'paytmasini toping.", js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.reduce((acc, n) => acc * n, 1));  // 120` },
      { q: "<code>reduce</code> bilan massivning eng katta elementini toping.", js: `let arr = [3, 9, 2, 7];
console.log(arr.reduce((max, n) => n > max ? n : max, arr[0]));  // 9` }
    ]
  });

  /* ---------- Spread ---------- */

  S(287, "intro", "Spread operatoriga kirish", {
    theory: `<p><b>Spread</b> operatori <code>...arr</code> massivni alohida qiymatlarga "yoyadi". Masalan, massivni funksiyaga alohida argumentlar sifatida berish: <code>func(...arr)</code>.</p>`,
    examples: [{
      title: "Massivni argumentlarga yoyish",
      js: `function sum(a, b, c) {
  return a + b + c;
}
let arr = [1, 2, 3];
console.log(sum(...arr));   // sum(1, 2, 3) — 6`
    }],
    tasks: [{
      q: "<code>[2, 5]</code> massivini spread orqali <code>Math.pow</code> ga bering.",
      js: `let arr = [2, 5];
console.log(Math.pow(...arr));   // 32`
    }]
  });

  S(288, "advanced-examples", "Murakkabroq misollar", {
    theory: `<p>Spread'ni oddiy argumentlar bilan aralashtirish va bir nechta massivni birdan yoyish mumkin: <code>func(1, ...arr1, 5, ...arr2)</code>.</p>`,
    examples: [{
      title: "Aralash argumentlar",
      js: `function sum(a, b, c, d, e) {
  return a + b + c + d + e;
}
let arr1 = [2, 3];
let arr2 = [4, 5];
console.log(sum(1, ...arr1, ...arr2));   // 15`
    }],
    tasks: [{
      q: "Kod nima chiqarishini aniqlang.",
      js: `function func(a, b, c) {
  return a * b * c;
}
let arr = [2, 3];
console.log(func(...arr, 4));   // 2*3*4 = 24`
    }]
  });

  S(289, "extreme-array-values", "Massivning ekstremal qiymatlari", {
    theory: `<p><code>Math.max</code> va <code>Math.min</code> massiv qabul qilmaydi, lekin spread bilan ishlaydi: <code>Math.max(...arr)</code>.</p>`,
    examples: [{
      title: "Max va min",
      js: `let arr = [3, 8, -2, 10, 5];
console.log(Math.max(...arr));   // 10
console.log(Math.min(...arr));   // -2`
    }],
    tasks: [{
      q: "Massivning eng katta va eng kichik elementlari ayirmasini toping.",
      js: `let arr = [12, 4, 30, 7];
console.log(Math.max(...arr) - Math.min(...arr));  // 26`
    }]
  });

  S(290, "array-merging", "Massivlarni birlashtirish", {
    theory: `<p>Spread bilan massivlarni birlashtirish yoki nusxalash: <code>[...arr1, ...arr2]</code>, <code>[...arr]</code>.</p>`,
    examples: [{
      title: "Birlashtirish va nusxa",
      js: `let arr1 = [1, 2];
let arr2 = [3, 4];
let all = [...arr1, 'x', ...arr2];
console.log(all);          // [1, 2, 'x', 3, 4]
let copy = [...arr1];      // mustaqil nusxa
copy.push(99);
console.log(arr1, copy);`
    }],
    tasks: [{
      q: "Uchta massivni spread bilan birlashtiring.",
      js: `let a = [1, 2], b = [3], c = [4, 5];
console.log([...a, ...b, ...c]);`
    }]
  });

  S(291, "strings-splitting", "Satrlarni bo'lish", {
    theory: `<p>Spread satrni <b>belgilarga</b> ajratadi: <code>[...'abc']</code> → <code>['a', 'b', 'c']</code>.</p>`,
    examples: [{
      title: "Satr belgilari",
      js: `let str = 'salom';
let arr = [...str];
console.log(arr);              // ['s', 'a', 'l', 'o', 'm']
console.log([...str].reverse().join(''));   // 'molas'`
    }],
    tasks: [{
      q: "Spread yordamida satrdagi eng katta raqamni toping: <code>'38591'</code>.",
      js: `let str = '38591';
console.log(Math.max(...str));   // 9 — satr belgilari songa aylanadi`
    }]
  });

  S(292, "numbers-splitting", "Sonlarni bo'lish", {
    theory: `<p>Sonni raqamlarga ajratish: avval satrga aylantirib, keyin spread: <code>[...String(num)]</code>.</p>`,
    examples: [{
      title: "Raqamlar massivi",
      js: `let num = 12345;
let digits = [...String(num)].map(Number);
console.log(digits);   // [1, 2, 3, 4, 5]`
    }],
    tasks: [{
      q: "Sonning raqamlari yig'indisini spread va <code>reduce</code> bilan toping.",
      js: `let num = 9876;
let sum = [...String(num)].reduce((acc, d) => acc + Number(d), 0);
console.log(sum);   // 30`
    }]
  });

  S(293, "multi", "Spread va ko'p o'lchovlilik", {
    theory: `<p>Spread faqat <b>birinchi darajani</b> yoyadi. Ichki massivlar havola bo'lib qoladi — nusxa "sayoz" (shallow) bo'ladi.</p>`,
    examples: [{
      title: "Sayoz nusxa",
      js: `let arr = [[1, 2], [3, 4]];
let copy = [...arr];
copy[0].push(99);              // ichki massiv umumiy!
console.log(JSON.stringify(arr));   // [[1,2,99],[3,4]]`
    }],
    tasks: [{
      q: "Ikki o'lchovli massivni spread yordamida bir o'lchovliga aylantiring: <code>[[1, 2], [3, 4], [5]]</code>.",
      js: `let arr = [[1, 2], [3, 4], [5]];
let res = [];
for (let sub of arr) {
  res = [...res, ...sub];
}
console.log(res);   // [1, 2, 3, 4, 5]`
    }]
  });

  /* ---------- Rest ---------- */

  R(294, "intro", "Rest operatori", {
    theory: `<p><b>Rest</b> — spread'ning teskarisi: funksiya parametrlarida <code>...args</code> qolgan barcha argumentlarni <b>massivga yig'adi</b>. U faqat oxirgi parametr bo'lishi mumkin.</p>`,
    examples: [{
      title: "Istalgancha argument",
      js: `function func(a, ...rest) {
  console.log(a);      // birinchi argument
  console.log(rest);   // qolganlari massivda
}
func(1, 2, 3, 4);`
    }],
    tasks: [{
      q: "Istalgan sondagi argumentlar yig'indisini qaytaradigan funksiya yozing.",
      js: `function sum(...nums) {
  return nums.reduce((acc, n) => acc + n, 0);
}
console.log(sum(1, 2, 3), sum(10, 20, 30, 40));`
    }]
  });

  R(295, "digits-sum", "Raqamlar yig'indisi", {
    theory: `<p>Rest va spread birgalikda: sonni raqamlarga yoyib (<code>...</code> spread), funksiyada ularni yig'ib olish (<code>...</code> rest).</p>`,
    examples: [{
      title: "Raqamlar yig'indisi",
      js: `function sum(...digits) {
  let res = 0;
  for (let d of digits) res += Number(d);
  return res;
}
console.log(sum(...String(12345)));   // 15`
    }],
    tasks: [{
      q: "Istalgan sondagi argumentlardan eng uzun satrni qaytaradigan funksiya yozing.",
      js: `function longest(...strs) {
  let res = '';
  for (let s of strs) {
    if (s.length > res.length) res = s;
  }
  return res;
}
console.log(longest('a', 'salom', 'ab'));  // 'salom'`
    }]
  });

  R(296, "arrays-two-dimensional", "Massivlardan ikki o'lchovli massiv", {
    theory: `<p>Rest bilan istalgan sondagi massivlarni qabul qilib, ularni bitta ikki o'lchovli massivga yig'ish mumkin.</p>`,
    examples: [{
      title: "Massivlarni yig'ish",
      js: `function merge(...arrs) {
  return arrs;          // arrs — massivlar massivi
}
console.log(JSON.stringify(merge([1, 2], [3], [4, 5])));   // [[1,2],[3],[4,5]]`
    }],
    tasks: [{
      q: "Funksiya istalgan sondagi massivlarni olib, har birining uzunligidan iborat massiv qaytarsin.",
      js: `function lengths(...arrs) {
  return arrs.map(a => a.length);
}
console.log(lengths([1, 2], [3], [4, 5, 6]));  // [2, 1, 3]`
    }]
  });

  R(297, "arrays-into-one", "Massivlarni bittaga birlashtirish", {
    theory: `<p>Rest bilan qabul qilingan massivlarni spread yordamida bitta tekis massivga birlashtiramiz.</p>`,
    examples: [{
      title: "Tekis birlashtirish",
      js: `function merge(...arrs) {
  let res = [];
  for (let a of arrs) {
    res.push(...a);      // spread bilan qo'shamiz
  }
  return res;
}
console.log(merge([1, 2], [3], [4, 5]));   // [1, 2, 3, 4, 5]`
    }],
    tasks: [{
      q: "Istalgan sondagi massivlarni birlashtirib, natijani tartiblab qaytaradigan funksiya yozing.",
      js: `function mergeSorted(...arrs) {
  let res = [];
  for (let a of arrs) res.push(...a);
  return res.sort((x, y) => x - y);
}
console.log(mergeSorted([5, 1], [4], [3, 2]));  // [1, 2, 3, 4, 5]`
    }]
  });

  /* ---------- Destrukturizatsiya ---------- */

  D(298, "arrays/intro", "Massivlarni destrukturizatsiya qilish", {
    theory: `<p><b>Destrukturizatsiya</b> — massiv elementlarini bir qatorda alohida o'zgaruvchilarga yozish: <code>let [a, b, c] = arr;</code>. Elementlar tartib bo'yicha taqsimlanadi.</p>`,
    examples: [{
      title: "Sana qismlari",
      js: `let arr = [2025, 12, 31];
let [year, month, day] = arr;
console.log(year);    // 2025
console.log(month);   // 12
console.log(day);     // 31`
    }],
    tasks: [{
      q: "Quyidagi kodni destrukturizatsiya bilan qayta yozing.",
      given: { js: `let arr = ['Ali', 'Valiyev', 25];
let name = arr[0];
let surname = arr[1];
let age = arr[2];` },
      js: `let arr = ['Ali', 'Valiyev', 25];
let [name, surname, age] = arr;
console.log(name, surname, age);`
    }]
  });

  D(299, "arrays/function-result", "Funksiyadan qaytgan massiv", {
    theory: `<p>Funksiya massiv qaytarsa, uni darhol destrukturizatsiya qilish mumkin: <code>let [a, b] = func();</code>.</p>`,
    examples: [{
      title: "Bir nechta natija",
      js: `function getMinMax(arr) {
  return [Math.min(...arr), Math.max(...arr)];
}
let [min, max] = getMinMax([3, 9, 1, 7]);
console.log(min, max);   // 1 9`
    }],
    tasks: [{
      q: "<code>'2025-12-31'</code> sanasini <code>split</code> va destrukturizatsiya bilan uchta o'zgaruvchiga ajrating.",
      js: `let [year, month, day] = '2025-12-31'.split('-');
console.log(day + '.' + month + '.' + year);`
    }]
  });

  D(300, "arrays/skip-elements", "Elementlarni tashlab o'tish", {
    theory: `<p>Keraksiz elementni tashlab o'tish uchun vergul qoldiriladi: <code>let [, b, , d] = arr;</code>.</p>`,
    examples: [{
      title: "Faqat kerakli elementlar",
      js: `let arr = [2025, 12, 31];
let [, month, day] = arr;   // yilni tashlaymiz
console.log(month, day);`
    }],
    tasks: [{
      q: "<code>['a', 'b', 'c', 'd']</code> massividan faqat ikkinchi va to'rtinchi elementlarni oling.",
      js: `let [, second, , fourth] = ['a', 'b', 'c', 'd'];
console.log(second, fourth);  // 'b' 'd'`
    }]
  });

  D(301, "arrays/excess-values", "Ortiqcha qiymatlar", {
    theory: `<p>Massivda o'zgaruvchilardan ko'p element bo'lsa, ortiqchalari e'tiborsiz qoldiriladi. Kam bo'lsa, ortiqcha o'zgaruvchilar <code>undefined</code> bo'ladi.</p>`,
    examples: [{
      title: "Ko'p va kam",
      js: `let [a, b] = [1, 2, 3, 4];
console.log(a, b);        // 1 2 — 3 va 4 tashlab ketildi
let [x, y, z] = [1, 2];
console.log(x, y, z);     // 1 2 undefined`
    }],
    tasks: [{
      q: "Kod nima chiqarishini aniqlang.",
      js: `let [a, b, c] = ['x'];
console.log(a, b, c);   // 'x' undefined undefined`
    }]
  });

  D(302, "arrays/rest", "Massiv qoldig'i", {
    theory: `<p>Qolgan elementlarni bitta massivga yig'ish uchun rest ishlatiladi: <code>let [a, ...rest] = arr;</code>.</p>`,
    examples: [{
      title: "Bosh va qolgani",
      js: `let [first, ...rest] = [1, 2, 3, 4];
console.log(first);   // 1
console.log(rest);    // [2, 3, 4]`
    }],
    tasks: [{
      q: "Quyidagi kodni destrukturizatsiya bilan qayta yozing.",
      given: { js: `let arr = ['John', 'Smit', 'development', 'programmer', 2000];
let name    = arr[0];
let surname = arr[1];
let info = arr.slice(2);` },
      js: `let arr = ['John', 'Smit', 'development', 'programmer', 2000];
let [name, surname, ...info] = arr;
console.log(name, surname, info);`
    }]
  });

  D(303, "arrays/default-values", "Massivlar uchun standart qiymatlar", {
    theory: `<p>Element bo'lmasa (<code>undefined</code>), o'zgaruvchiga <b>standart qiymat</b> berish mumkin: <code>let [a, b = 0] = arr;</code>.</p>`,
    examples: [{
      title: "Standart qiymat",
      js: `let [year, month = 1, day = 1] = [2025];
console.log(year, month, day);   // 2025 1 1`
    }],
    tasks: [{
      q: "<code>['Ali']</code> massividan ism va familiyani oling; familiya bo'lmasa <code>&quot;Noma'lum&quot;</code> bo'lsin.",
      js: `let [name, surname = "Noma'lum"] = ['Ali'];
console.log(name, surname);`
    }]
  });

  D(304, "arrays/functions-default-values", "Standart qiymat sifatida funksiyalar", {
    theory: `<p>Standart qiymat sifatida funksiya chaqiruvi ham yozilishi mumkin. U faqat element <b>bo'lmagan</b> taqdirdagina chaqiriladi.</p>`,
    examples: [{
      title: "Faqat kerak bo'lganda chaqiriladi",
      js: `function getYear() {
  console.log('getYear chaqirildi');
  return 2025;
}
let [year = getYear(), month] = [2000, 5];   // chaqirilmaydi
console.log(year, month);
let [y2 = getYear()] = [];                   // chaqiriladi
console.log(y2);`
    }],
    tasks: [{
      q: "Sana massivida yil bo'lmasa, joriy yilni (<code>new Date().getFullYear()</code>) standart qiymat qiling.",
      js: `let [year = new Date().getFullYear(), month = 1] = [];
console.log(year, month);`
    }]
  });

  D(305, "arrays/variables-declaration", "O'zgaruvchilarni oldindan e'lon qilish", {
    theory: `<p>O'zgaruvchilar oldin e'lon qilingan bo'lsa, destrukturizatsiyani <code>let</code>siz yozish mumkin: <code>[a, b] = arr;</code>. Bu bilan ikki o'zgaruvchi qiymatini almashtirish ham oson: <code>[a, b] = [b, a];</code>.</p>`,
    examples: [{
      title: "Qiymatlarni almashtirish",
      js: `let a = 1;
let b = 2;
[a, b] = [b, a];       // almashtirish
console.log(a, b);     // 2 1`
    }],
    tasks: [{
      q: "Uchta o'zgaruvchi qiymatlarini aylana bo'yicha almashtiring: a←b, b←c, c←a.",
      js: `let a = 1, b = 2, c = 3;
[a, b, c] = [b, c, a];
console.log(a, b, c);  // 2 3 1`
    }]
  });

  const opts = `let options = {
  color: 'red',
  width:  400,
  height: 500,
};`;

  D(306, "objects/intro", "Obyektlarni destrukturizatsiya qilish", {
    theory: `<p>Obyekt xususiyatlarini o'zgaruvchilarga yozish: <code>let {color, width} = obj;</code>. O'zgaruvchi nomi <b>kalit nomi</b> bilan bir xil bo'ladi, tartib ahamiyatsiz.</p>`,
    examples: [{
      title: "Kalitlar bo'yicha",
      js: `let user = {name: 'Ali', age: 20};
let {age, name} = user;     // tartib muhim emas
console.log(name, age);`
    }],
    tasks: [{
      q: "Quyidagi kodni destrukturizatsiya bilan qayta yozing.",
      given: { js: opts + `
let color  = options.color;
let width  = options.width;
let height = options.height;` },
      js: opts + `
let {color, width, height} = options;
console.log(color, width, height);`
    }]
  });

  D(307, "objects/variables-names", "Obyektlar uchun o'zgaruvchi nomlari", {
    theory: `<p>O'zgaruvchiga boshqa nom berish: <code>let {color: c} = obj;</code> — <code>color</code> qiymati <code>c</code> ga yoziladi.</p>`,
    examples: [{
      title: "Qayta nomlash",
      js: `let user = {name: 'Ali', age: 20};
let {name: userName, age: userAge} = user;
console.log(userName, userAge);`
    }],
    tasks: [{
      q: "Quyidagi kodni destrukturizatsiya bilan qayta yozing.",
      given: { js: opts + `
let c = options.color;
let w = options.width;
let h = options.height;` },
      js: opts + `
let {color: c, width: w, height: h} = options;
console.log(c, w, h);`
    }]
  });

  D(308, "objects/default-values", "Obyektlar uchun standart qiymatlar", {
    theory: `<p>Xususiyat bo'lmasa standart qiymat: <code>let {color = 'black'} = obj;</code>.</p>`,
    examples: [{
      title: "Standart qiymat",
      js: `let options = {width: 400};
let {width, color = 'black'} = options;
console.log(width, color);    // 400 'black'`
    }],
    tasks: [{
      q: "<code>{width: 400, height: 500}</code> obyektidan <code>color</code> ni ham oling; bo'lmasa <code>'red'</code> bo'lsin.",
      js: `let options = {width: 400, height: 500};
let {width, height, color = 'red'} = options;
console.log(width, height, color);`
    }]
  });

  D(309, "objects/variables-default-values", "Nom va standart qiymat birga", {
    theory: `<p>Qayta nomlash va standart qiymatni birga yozish: <code>let {color: c = 'black'} = obj;</code>.</p>`,
    examples: [{
      title: "Ikkalasi birga",
      js: `let options = {width: 400};
let {width: w, color: c = 'black'} = options;
console.log(w, c);   // 400 'black'`
    }],
    tasks: [{
      q: "<code>{width: 400}</code> dan <code>w</code>, <code>h</code> (standart 300), <code>c</code> (standart 'red') o'zgaruvchilarini oling.",
      js: `let options = {width: 400};
let {width: w, height: h = 300, color: c = 'red'} = options;
console.log(w, h, c);`
    }]
  });

  D(310, "objects/variables-declaration", "Obyekt uchun oldindan e'lon qilish", {
    theory: `<p>O'zgaruvchilar oldin e'lon qilingan bo'lsa, butun ifoda <b>qavsga</b> olinadi: <code>({a, b} = obj);</code> — aks holda <code>{</code> blok deb o'qiladi.</p>`,
    examples: [{
      title: "Qavs ichida",
      js: `let color, width;
({color, width} = {color: 'red', width: 400});
console.log(color, width);`
    }],
    tasks: [{
      q: "Oldindan e'lon qilingan <code>name</code> va <code>age</code> ga obyektdan qiymat yozing.",
      js: `let name, age;
({name, age} = {name: 'Ali', age: 20});
console.log(name, age);`
    }]
  });

  D(311, "function-parameters", "Funksiya parametrlarida destrukturizatsiya", {
    theory: `<p>Funksiya massiv qabul qilsa, uni parametrlar ro'yxatidayoq ajratish mumkin: <code>function func([a, b]) {...}</code>.</p>`,
    examples: [{
      title: "Massiv parametr",
      js: `function showDate([year, month, day]) {
  console.log(day + '.' + month + '.' + year);
}
showDate([2025, 12, 31]);`
    }],
    tasks: [{
      q: "Nuqta koordinatalari massivini (<code>[x, y]</code>) qabul qilib, koordinata boshigacha masofani qaytaradigan funksiya yozing.",
      js: `function dist([x, y]) {
  return Math.sqrt(x ** 2 + y ** 2);
}
console.log(dist([3, 4]));  // 5`
    }]
  });

  D(312, "function-parameters-objects", "Parametr-obyektlarni destrukturizatsiya qilish", {
    theory: `<p>Ko'p parametrli funksiyaga obyekt berish qulay — argumentlar tartibini eslab qolish shart emas: <code>function func({color, width = 100}) {...}</code>.</p>`,
    examples: [{
      title: "Sozlamalar obyekti",
      js: `function draw({color = 'black', width = 100, height = 50}) {
  console.log(color, width, height);
}
draw({width: 400, color: 'red'});   // red 400 50
draw({});                           // black 100 50`
    }],
    tasks: [{
      q: "Foydalanuvchi obyektidan <code>name</code> va <code>age</code> ni parametrda ajratib, <code>'Ali, 20 yosh'</code> satrini qaytaradigan funksiya yozing.",
      js: `function info({name, age}) {
  return name + ', ' + age + ' yosh';
}
console.log(info({name: 'Ali', age: 20, city: 'Toshkent'}));`
    }]
  });
})();
