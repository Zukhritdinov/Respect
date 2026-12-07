/* Darslar 142–168: sikllar (for-of, for-in, while, for) */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const L = add("Sikllar", "https://code.mu/ru/javascript/book/prime/loops/");
  const fix = (q, bad, good) => ({ q, given: { js: bad }, givenTitle: "Xatoli kod", js: good });

  L(142, "intro", "Sikllarga kirish", {
    theory: `
<p><b>Sikl</b> — bir xil kod qismini <b>bir necha marta</b> takrorlash uchun konstruksiya. Masalan, massivning har bir elementini chiqarish yoki 1 dan 100 gacha sonlarni qo'shish.</p>
<p>Siklning har bir takrori <b>iteratsiya</b> deyiladi. JavaScript'da asosiy sikllar: <code>for-of</code>, <code>for-in</code>, <code>while</code>, <code>for</code>.</p>`,
    examples: [{
      title: "Siklsiz va sikl bilan",
      js: `let arr = [1, 2, 3];
// siklsiz — har bir qatorni qo'lda yozamiz:
console.log(arr[0]);
console.log(arr[1]);
console.log(arr[2]);

// sikl bilan — bitta qator yetadi:
for (let elem of arr) {
  console.log(elem);
}`
    }],
    tasks: [{
      q: "Sikl nima uchun kerakligini o'z so'zlaringiz bilan tushuntiring va 3 ta misol keltiring.",
      js: `// 1) massivning hamma elementlarini chiqarish
// 2) 1 dan N gacha sonlar yig'indisini topish
// 3) satrdagi har bir belgini tekshirish
for (let ch of 'abc') {
  console.log(ch);
}`
    }]
  });

  L(143, "for-of", "for-of sikli", {
    theory: `<p><code>for (let elem of arr) { ... }</code> massiv (yoki satr) elementlarini <b>birma-bir</b> aylanib chiqadi. Har iteratsiyada <code>elem</code> ga navbatdagi element yoziladi.</p>`,
    examples: [{
      title: "Massiv elementlari",
      js: `let arr = ['a', 'b', 'c'];
for (let elem of arr) {   // elem: 'a', keyin 'b', keyin 'c'
  console.log(elem);
}`
    }],
    tasks: [
      { q: "<code>['a', 'b', 'c', 'd', 'e']</code> massivi elementlarini ustun qilib chiqaring.", js: `let arr = ['a', 'b', 'c', 'd', 'e'];
for (let elem of arr) {
  console.log(elem);
}` },
      { q: "<code>'salom'</code> satrining har bir harfini alohida chiqaring.", js: `for (let ch of 'salom') {   // satr ham aylanadi
  console.log(ch);
}` }
    ]
  });

  L(144, "for-in", "for-in sikli", {
    theory: `<p><code>for (let key in obj)</code> obyektning <b>kalitlarini</b> aylanib chiqadi. Qiymatni olish uchun <code>obj[key]</code> yoziladi.</p>`,
    examples: [{
      title: "Obyekt kalitlari va qiymatlari",
      js: `let obj = {x: 1, y: 2, z: 3};
for (let key in obj) {
  console.log(key);        // 'x', 'y', 'z'
  console.log(obj[key]);   // 1, 2, 3
}`
    }],
    tasks: [{
      q: "<code>{x: 1, y: 2, z: 3}</code> obyektining kalitlarini, keyin qiymatlarini chiqaring.",
      js: `let obj = {x: 1, y: 2, z: 3};
for (let key in obj) {
  console.log(key);        // kalitlar
}
for (let key in obj) {
  console.log(obj[key]);   // qiymatlar
}`
    }]
  });

  L(145, "while", "while sikli", {
    theory: `
<p><code>while (shart) { ... }</code> shart <b>to'g'ri</b> bo'lgan vaqtgacha takrorlanadi. Sikl ichida shartga ta'sir qiluvchi o'zgaruvchini o'zgartirishni unutmang — aks holda <b>cheksiz sikl</b> bo'ladi.</p>`,
    examples: [{
      title: "1 dan 5 gacha",
      js: `let i = 1;
while (i <= 5) {      // i 5 dan oshguncha
  console.log(i);
  i++;                // muhim: hisoblagichni oshiramiz
}`
    }],
    tasks: [
      { q: "<code>while</code> bilan 1 dan 10 gacha sonlarni chiqaring.", js: `let i = 1;
while (i <= 10) {
  console.log(i);
  i++;
}` },
      { q: "<code>while</code> bilan 10 dan 1 gacha sonlarni chiqaring.", js: `let i = 10;
while (i >= 1) {
  console.log(i);
  i--;              // kamaytiramiz
}` },
      { q: "1000 sonini 2 ga necha marta bo'lish kerakki, natija 50 dan kichik bo'lsin?", js: `let num = 1000;
let count = 0;
while (num >= 50) {
  num = num / 2;
  count++;
}
console.log(count);  // 5 (1000→500→250→125→62.5→31.25)` }
    ]
  });

  L(146, "for", "for sikli", {
    theory: `
<p><code>for (boshlanish; shart; qadam) { ... }</code> — hisoblagichli sikl. Uchta qism:</p>
<ul><li><b>boshlanish</b> — bir marta, sikl boshida bajariladi (<code>let i = 0</code>);</li>
<li><b>shart</b> — har iteratsiyadan oldin tekshiriladi;</li>
<li><b>qadam</b> — har iteratsiyadan keyin bajariladi (<code>i++</code>).</li></ul>`,
    examples: [{
      title: "1 dan 5 gacha",
      js: `for (let i = 1; i <= 5; i++) {
  console.log(i);
}`
    }],
    tasks: [
      { q: "1 dan 100 gacha sonlarni chiqaring.", js: `for (let i = 1; i <= 100; i++) {
  console.log(i);
}` },
      { q: "11 dan 33 gacha sonlarni chiqaring.", js: `for (let i = 11; i <= 33; i++) {
  console.log(i);
}` },
      { q: "0 dan 100 gacha juft sonlarni chiqaring (qadam 2).", js: `for (let i = 0; i <= 100; i += 2) {   // qadam: 2 ga oshirish
  console.log(i);
}` }
    ]
  });

  L(147, "array-for", "Massivlar uchun for sikli", {
    theory: `<p>Massivni <code>for</code> bilan indeks orqali aylanish: <code>i</code> 0 dan <code>arr.length - 1</code> gacha. Bu usul indeks kerak bo'lganda yoki massivning bir qismini olishda qulay.</p>`,
    examples: [{
      title: "Indeks va element",
      js: `let arr = ['a', 'b', 'c'];
for (let i = 0; i < arr.length; i++) {   // < length — oxirgi indeks length-1
  console.log(i, arr[i]);
}`
    }],
    tasks: [
      { q: "Massivning birinchi va oxirgisidan tashqari elementlarini chiqaring.", js: `let arr = [1, 2, 3, 4, 5];
for (let i = 1; i < arr.length - 1; i++) {
  console.log(arr[i]);    // 2, 3, 4
}` },
      { q: "Massiv elementlarini teskari tartibda chiqaring.", js: `let arr = [1, 2, 3, 4, 5];
for (let i = arr.length - 1; i >= 0; i--) {
  console.log(arr[i]);
}` }
    ]
  });

  L(148, "conditions", "Sikllar ichida shartlar", {
    theory: `<p>Sikl ichida <code>if</code> yozib, faqat ma'lum elementlarni qayta ishlash mumkin.</p>`,
    examples: [{
      title: "Faqat juft elementlar",
      js: `let arr = [1, 2, 3, 4, 5, 6];
for (let elem of arr) {
  if (elem % 2 == 0) {
    console.log(elem);   // 2, 4, 6
  }
}`
    }],
    tasks: [
      { q: "Massivdan faqat 0 dan katta va 10 dan kichik elementlarni chiqaring.", js: `let arr = [2, 5, 9, 15, 0, 4, -3];
for (let elem of arr) {
  if (elem > 0 && elem < 10) {
    console.log(elem);
  }
}` },
      { q: "<code>{a: 1, b: 2, c: 3, d: 4}</code> obyektidan faqat toq qiymatlarni chiqaring.", js: `let obj = {a: 1, b: 2, c: 3, d: 4};
for (let key in obj) {
  if (obj[key] % 2 != 0) {
    console.log(obj[key]);   // 1, 3
  }
}` }
    ]
  });

  L(149, "numbers-accumulation", "Sonlar yig'indisini to'plash", {
    theory: `<p>Yig'indini topish uchun sikldan <b>oldin</b> <code>let res = 0</code> e'lon qilinadi va har iteratsiyada unga son qo'shiladi: <code>res += i</code>.</p>`,
    examples: [{
      title: "1 dan 100 gacha yig'indi",
      js: `let res = 0;                  // boshlang'ich qiymat — 0
for (let i = 1; i <= 100; i++) {
  res += i;                   // har safar qo'shamiz
}
console.log(res);             // 5050`
    }],
    tasks: [
      { q: "2 dan 100 gacha juft sonlar yig'indisini toping.", js: `let res = 0;
for (let i = 2; i <= 100; i += 2) {
  res += i;
}
console.log(res);   // 2550` },
      { q: "1 dan 10 gacha sonlar ko'paytmasini toping (10!).", js: `let res = 1;                  // ko'paytma uchun boshlang'ich — 1!
for (let i = 1; i <= 10; i++) {
  res *= i;
}
console.log(res);   // 3628800` }
    ]
  });

  L(150, "array-elements-accumulation", "Massiv elementlari yig'indisi", {
    theory: `<p>Xuddi shu usulda massiv elementlarini ham qo'shish mumkin.</p>`,
    examples: [{
      title: "Elementlar yig'indisi",
      js: `let arr = [1, 2, 3, 4, 5];
let sum = 0;
for (let elem of arr) {
  sum += elem;
}
console.log(sum);  // 15`
    }],
    tasks: [
      { q: "Massiv elementlari kvadratlari yig'indisini toping.", js: `let arr = [1, 2, 3];
let sum = 0;
for (let elem of arr) {
  sum += elem ** 2;     // 1 + 4 + 9
}
console.log(sum);       // 14` },
      { q: "Massiv elementlarining o'rta arifmetigini toping.", js: `let arr = [2, 4, 6, 8];
let sum = 0;
for (let elem of arr) {
  sum += elem;
}
console.log(sum / arr.length);   // 5` }
    ]
  });

  L(151, "string-forming", "Sikl bilan satr hosil qilish", {
    theory: `<p>Satr ham xuddi yig'indi kabi to'planadi: avval <code>let str = ''</code>, keyin har iteratsiyada <code>str += ...</code>.</p>`,
    examples: [{
      title: "'12345' satri",
      js: `let str = '';               // bo'sh satrdan boshlaymiz
for (let i = 1; i <= 5; i++) {
  str += i;                 // son satrga ulanadi
}
console.log(str);           // '12345'`
    }],
    tasks: [
      { q: "Sikl yordamida 5 ta noldan iborat satr hosil qiling.", js: `let str = '';
for (let i = 1; i <= 5; i++) {
  str += '0';
}
console.log(str);  // '00000'` },
      { q: "Sikl bilan <code>'123456789'</code> satrini hosil qilib, <code>str</code> ga yozing va chiqaring.", js: `let str = '';
for (let i = 1; i <= 9; i++) {
  str += i;
}
console.log(str);` },
      { q: "Sikl bilan <code>'987654321'</code> satrini hosil qiling.", js: `let str = '';
for (let i = 9; i >= 1; i--) {
  str += i;
}
console.log(str);` },
      { q: "Sikl bilan <code>'-1-2-3-4-5-6-7-8-9-'</code> satrini hosil qiling.", js: `let str = '-';                // boshidagi tire
for (let i = 1; i <= 9; i++) {
  str += i + '-';             // son va undan keyin tire
}
console.log(str);` }
    ]
  });

  L(152, "numbers-digits", "Son raqamlari", {
    theory: `<p>Sonni satrga aylantirib, <code>for-of</code> bilan uning raqamlarini aylanib chiqish mumkin.</p>`,
    examples: [{
      title: "Raqamlar yig'indisi",
      js: `let num = 12345;
let sum = 0;
for (let digit of String(num)) {   // '1', '2', ...
  sum += Number(digit);
}
console.log(sum);  // 15`
    }],
    tasks: [{
      q: "Sondagi juft raqamlar sonini toping.",
      js: `let num = 2468135;
let count = 0;
for (let d of String(num)) {
  if (Number(d) % 2 == 0) {
    count++;
  }
}
console.log(count);  // 4`
    }]
  });

  L(153, "braces-optionality", "Figurali qavslarning ixtiyoriyligi", {
    theory: `<p>Shartlardagi kabi, sikl tanasi bitta buyruqdan iborat bo'lsa <code>{}</code> ni tushirish mumkin.</p>`,
    examples: [{
      title: "Qavslarsiz sikl",
      js: `for (let i = 1; i <= 3; i++) console.log(i);`
    }],
    tasks: [{
      q: "Qavslarsiz yozilgan siklni qavslar bilan qayta yozing.",
      given: { js: `let arr = [1, 2, 3];
for (let elem of arr) console.log(elem * 2);` },
      js: `let arr = [1, 2, 3];
for (let elem of arr) {
  console.log(elem * 2);
}`
    }]
  });

  L(154, "braces-optionality-problem", "Qavslarsiz yozish muammosi", {
    theory: `<p>Qavslarsiz siklga <b>faqat birinchi</b> buyruq tegishli. Ikkinchi qator sikldan keyin bir marta bajariladi.</p>`,
    examples: [{
      title: "Kutilmagan natija",
      js: `let sum = 0;
for (let i = 1; i <= 3; i++)
  sum += i;
  console.log(sum);    // sikl ichida emas! bir marta: 6`
    }],
    tasks: [fix("Muallif har iteratsiyada <code>i</code> va uning kvadratini chiqarmoqchi edi. Tuzating.", `for (let i = 1; i <= 3; i++)
  console.log(i);
  console.log(i * i);`, `for (let i = 1; i <= 3; i++) {
  console.log(i);
  console.log(i * i);
}`)]
  });

  L(155, "break", "break buyrug'i", {
    theory: `<p><code>break</code> siklni <b>darhol to'xtatadi</b>. Kerakli element topilgandan keyin qolganlarini tekshirish shart bo'lmaganda ishlatiladi.</p>`,
    examples: [{
      title: "Birinchi manfiy son",
      js: `let arr = [3, 5, -2, 7, -1];
for (let elem of arr) {
  if (elem < 0) {
    console.log('topildi:', elem);  // -2
    break;                          // sikldan chiqamiz
  }
}`
    }],
    tasks: [
      { q: "Massiv elementlarini 0 uchraguncha birma-bir chiqaring, 0 da to'xtang.", js: `let arr = [1, 2, 3, 0, 4, 5];
for (let elem of arr) {
  if (elem === 0) {
    break;
  }
  console.log(elem);   // 1, 2, 3
}` },
      { q: "Massiv boshidan birinchi manfiy songacha bo'lgan elementlar yig'indisini toping.", js: `let arr = [2, 4, 1, -5, 3];
let sum = 0;
for (let elem of arr) {
  if (elem < 0) {
    break;
  }
  sum += elem;
}
console.log(sum);  // 7` },
      { q: "Massivdagi birinchi 3 sonining o'rnini (indeksini) toping.", js: `let arr = [5, 8, 3, 9, 3];
for (let i = 0; i < arr.length; i++) {
  if (arr[i] === 3) {
    console.log(i);   // 2
    break;
  }
}` },
      { q: "1 dan boshlab nechta butun sonni qo'shganda yig'indi 100 dan oshadi?", js: `let sum = 0;
let i = 0;
while (true) {          // cheksiz sikl, break bilan chiqamiz
  i++;
  sum += i;
  if (sum > 100) {
    break;
  }
}
console.log(i);         // 14` }
    ]
  });

  L(156, "continue", "continue buyrug'i", {
    theory: `<p><code>continue</code> joriy iteratsiyani <b>tashlab</b>, siklning keyingi iteratsiyasiga o'tadi.</p>`,
    examples: [{
      title: "Toq sonlarni o'tkazib yuborish",
      js: `for (let i = 1; i <= 6; i++) {
  if (i % 2 != 0) {
    continue;           // toq bo'lsa — qolgan qismni o'tkazamiz
  }
  console.log(i);       // 2, 4, 6
}`
    }],
    tasks: [{
      q: "Massivdan manfiy sonlarni <code>continue</code> bilan o'tkazib, qolganlarining kvadratini chiqaring.",
      js: `let arr = [2, -3, 4, -1, 5];
for (let elem of arr) {
  if (elem < 0) {
    continue;
  }
  console.log(elem ** 2);  // 4, 16, 25
}`
    }]
  });

  L(157, "nested", "Ichma-ich sikllar", {
    theory: `<p>Sikl ichida boshqa sikl bo'lishi mumkin. Tashqi siklning <b>har bir</b> iteratsiyasida ichki sikl to'liq bajariladi.</p>`,
    examples: [{
      title: "Ko'paytirish jadvali (qismi)",
      js: `for (let i = 1; i <= 3; i++) {
  for (let j = 1; j <= 3; j++) {
    console.log(i + ' x ' + j + ' = ' + i * j);
  }
}`
    }],
    tasks: [{
      q: "Ichma-ich sikl bilan <code>'11 12 13 21 22 23 31 32 33'</code> kombinatsiyalarini chiqaring.",
      js: `let str = '';
for (let i = 1; i <= 3; i++) {
  for (let j = 1; j <= 3; j++) {
    str += '' + i + j + ' ';
  }
}
console.log(str);`
    }]
  });

  L(158, "scope", "Sikllardagi ko'rinish sohasi", {
    theory: `<p>Sikl tanasida <code>let</code> bilan e'lon qilingan o'zgaruvchi faqat sikl ichida ko'rinadi. <code>for (let i ...)</code> dagi <code>i</code> ham sikldan tashqarida mavjud emas. Natija kerak bo'lsa, o'zgaruvchi sikldan oldin e'lon qilinadi.</p>`,
    examples: [{
      title: "Natijani tashqarida e'lon qilish",
      js: `let sum = 0;               // tashqarida
for (let i = 1; i <= 5; i++) {
  sum += i;
}
console.log(sum);          // 15
// console.log(i);         // xato: i bu yerda mavjud emas`
    }],
    tasks: [fix("Kod xatolik beradi. Tuzating.", `for (let i = 1; i <= 5; i++) {
  let sum = 0;
  sum += i;
}
console.log(sum);`, `let sum = 0;               // sikldan tashqariga chiqardik
for (let i = 1; i <= 5; i++) {
  sum += i;
}
console.log(sum);          // 15`)]
  });

  L(159, "nested-loops-and-scope", "Ichma-ich sikllar va ko'rinish sohasi", {
    theory: `<p>Ichki sikl tashqi siklning o'zgaruvchilarini ko'radi. Har bir tashqi iteratsiyada qaytadan boshlanishi kerak bo'lgan o'zgaruvchilarni tashqi sikl <b>ichida</b> e'lon qilish kerak.</p>`,
    examples: [{
      title: "Har bir qator yig'indisi",
      js: `for (let i = 1; i <= 3; i++) {
  let sum = 0;               // har qator uchun yangidan
  for (let j = 1; j <= 3; j++) {
    sum += i * j;
  }
  console.log(i, sum);
}`
    }],
    tasks: [fix("Har qatorga 3 tadan yulduzcha chiqishi kerak edi, lekin satr uzayib ketyapti. Tuzating.", `let str = '';
for (let i = 1; i <= 3; i++) {
  for (let j = 1; j <= 3; j++) {
    str += '*';
  }
  console.log(str);
}`, `for (let i = 1; i <= 3; i++) {
  let str = '';              // har qatorda bo'sh satrdan boshlaymiz
  for (let j = 1; j <= 3; j++) {
    str += '*';
  }
  console.log(str);          // '***'
}`)]
  });

  L(160, "arrays-filling", "Massivlarni to'ldirish", {
    theory: `<p>Bo'sh massiv yaratib, siklda <code>arr.push(qiymat)</code> bilan oxiriga element qo'shib boriladi.</p>`,
    examples: [{
      title: "1 dan 5 gacha",
      js: `let arr = [];
for (let i = 1; i <= 5; i++) {
  arr.push(i);       // oxiriga qo'shamiz
}
console.log(arr);    // [1, 2, 3, 4, 5]`
    }],
    tasks: [
      { q: "Massivni 10 ta <code>'x'</code> bilan to'ldiring.", js: `let arr = [];
for (let i = 0; i < 10; i++) {
  arr.push('x');
}
console.log(arr);` },
      { q: "Massivni 10 dan 1 gacha sonlar bilan to'ldiring.", js: `let arr = [];
for (let i = 10; i >= 1; i--) {
  arr.push(i);
}
console.log(arr);` }
    ]
  });

  L(161, "arrays-changing", "Massivlarni o'zgartirish", {
    theory: `<p>Massiv elementlarini o'zgartirish uchun <code>for</code> sikli va <b>indeks</b> kerak: <code>arr[i] = ...</code>. <code>for-of</code> dagi <code>elem</code> faqat nusxa — uni o'zgartirish massivga ta'sir qilmaydi.</p>`,
    examples: [{
      title: "Har bir elementni 2 ga ko'paytirish",
      js: `let arr = [1, 2, 3];
for (let i = 0; i < arr.length; i++) {
  arr[i] = arr[i] * 2;
}
console.log(arr);   // [2, 4, 6]`
    }],
    tasks: [{
      q: "Massivning har bir elementini kvadratga ko'taring.",
      js: `let arr = [1, 2, 3, 4, 5];
for (let i = 0; i < arr.length; i++) {
  arr[i] = arr[i] ** 2;
}
console.log(arr);  // [1, 4, 9, 16, 25]`
    }]
  });

  L(162, "objects-filling", "Obyektlarni to'ldirish", {
    theory: `<p>Bo'sh obyektga siklda <code>obj[kalit] = qiymat</code> yozib, uni to'ldirish mumkin.</p>`,
    examples: [{
      title: "Kalit — son, qiymat — kvadrat",
      js: `let obj = {};
for (let i = 1; i <= 5; i++) {
  obj[i] = i * i;
}
console.log(obj);   // {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}`
    }],
    tasks: [{
      q: "<code>['a', 'b', 'c', 'd', 'e']</code> massividan <code>{1: 'a', 2: 'b', ...}</code> obyektini yasang.",
      js: `let arr = ['a', 'b', 'c', 'd', 'e'];
let obj = {};
for (let i = 0; i < arr.length; i++) {
  obj[i + 1] = arr[i];     // kalit 1 dan boshlanadi
}
console.log(obj);`
    }]
  });

  L(163, "objects-changing", "Obyektlarni o'zgartirish", {
    theory: `<p><code>for-in</code> bilan har bir kalitni olib, <code>obj[key]</code> ga yangi qiymat yozish mumkin.</p>`,
    examples: [{
      title: "Qiymatlarni ikki baravar oshirish",
      js: `let obj = {a: 1, b: 2, c: 3};
for (let key in obj) {
  obj[key] = obj[key] * 2;
}
console.log(obj);   // {a: 2, b: 4, c: 6}`
    }],
    tasks: [{
      q: "Xodimlar maoshi obyektda. Har birining maoshini 10% ga oshiring.",
      js: `let obj = {emp1: 100, emp2: 200, emp3: 300};
for (let key in obj) {
  obj[key] = obj[key] * 1.1;    // +10%
}
console.log(obj);`
    }]
  });

  L(164, "flags", "Bayroqlar bilan ishlash", {
    theory: `
<p><b>Bayroq</b> (flag) — <code>true</code>/<code>false</code> qiymatli o'zgaruvchi. U sikl davomida biror hodisa yuz berganmi-yo'qmi, shuni eslab qoladi.</p>
<p>Odatda sikldan oldin <code>let flag = false</code>, sikl ichida kerakli holat topilsa <code>flag = true</code>, sikldan keyin bayroq tekshiriladi.</p>`,
    examples: [{
      title: "Elementni qidirish",
      js: `let arr = [1, 2, 3, 4, 5];
let flag = false;             // hali topilmadi
for (let elem of arr) {
  if (elem === 3) {
    flag = true;              // topildi!
    break;
  }
}
console.log(flag ? 'bor' : "yo'q");`
    }],
    tasks: [
      { q: "<code>['a', 'b', 'c', 'd', 'e']</code> massivida <code>'c'</code> borligini tekshiring: <code>'ha'</code> yoki <code>&quot;yo'q&quot;</code>.", js: `let arr = ['a', 'b', 'c', 'd', 'e'];
let flag = false;
for (let elem of arr) {
  if (elem === 'c') {
    flag = true;
    break;
  }
}
if (flag) {
  console.log('ha');
} else {
  console.log("yo'q");
}` },
      { q: "Son tub ekanligini tekshiring (faqat 1 ga va o'ziga bo'linadi).", js: `let num = 17;
let isPrime = true;                // tub deb faraz qilamiz
for (let i = 2; i < num; i++) {
  if (num % i === 0) {
    isPrime = false;               // bo'luvchi topildi
    break;
  }
}
console.log(isPrime);              // true` }
    ]
  });

  L(165, "coding", "Sikl kodini yozish bo'yicha maslahatlar", {
    theory: `
<p>Murakkab masalani bosqichma-bosqich yeching: avval elementlarni shunchaki chiqaring, keyin shart qo'shing, keyin hisoblashni qo'shing. Har qadamdan keyin natijani tekshiring.</p>`,
    examples: [{
      title: "Bosqichma-bosqich",
      js: `let arr = [10, 20, 30];
// 1-qadam: elementlarni ko'ramiz
for (let elem of arr) {
  console.log(elem);
}
// 2-qadam: birinchi raqamini olamiz
for (let elem of arr) {
  console.log(String(elem)[0]);
}`
    }],
    tasks: [{
      q: "<code>[10, 20, 30, 40, 21, 32, 51]</code> massividan birinchi raqami 1 yoki 2 bo'lgan elementlar yig'indisini toping.",
      js: `let arr = [10, 20, 30, 40, 21, 32, 51];
let sum = 0;
for (let elem of arr) {
  let first = String(elem)[0];      // birinchi raqam
  if (first === '1' || first === '2') {
    sum += elem;
  }
}
console.log(sum);  // 10 + 20 + 21 = 51`
    }]
  });

  L(166, "debugging", "Kodni sozlash bo'yicha maslahatlar", {
    theory: `<p>Sikl kutilganday ishlamasa — ichiga <code>console.log</code> qo'yib, har iteratsiyada o'zgaruvchilar qiymatini kuzating. Ko'pincha xato shu zahoti ko'rinadi.</p>`,
    examples: [{
      title: "Oraliq qiymatlarni chiqarish",
      js: `let sum = 0;
for (let i = 1; i <= 4; i++) {
  sum += i;
  console.log('i =', i, ' sum =', sum);   // kuzatish
}`
    }],
    tasks: [fix("Kod 1 dan 5 gacha yig'indini topishi kerak, lekin 10 chiqaradi. <code>console.log</code> bilan sababini toping va tuzating.", `let sum = 0;
for (let i = 1; i < 5; i++) {
  sum += i;
}
console.log(sum);`, `let sum = 0;
for (let i = 1; i <= 5; i++) {   // < emas, <= bo'lishi kerak
  sum += i;
}
console.log(sum);  // 15`)]
  });

  L(167, "mistakes", "Amaliyot: xatolarni topish", {
    theory: `<p>Sikllardagi tipik xatolar: noto'g'ri shart, noto'g'ri qadam, boshlang'ich qiymat berilmagan yig'indi, satrlarni son o'rniga qo'shish, <code>&lt;=</code> o'rniga <code>&lt;</code>.</p>`,
    examples: [{
      title: "Boshlang'ich qiymat",
      js: `let res;                // undefined!
res += 5;
console.log(res);       // NaN — shuning uchun let res = 0 kerak`
    }],
    tasks: [
      fix("Kod 0 dan 10 gacha sonlarni chiqarishi kerak.", `for (let i = 0; i > 10; i++) {
  console.log(i);
}`, `for (let i = 0; i <= 10; i++) {   // shart: i <= 10
  console.log(i);
}`),
      fix("Kod 10 dan 0 gacha sonlarni chiqarishi kerak.", `for (let i = 10; i > 0; i++) {
  console.log(i);
}`, `for (let i = 10; i >= 0; i--) {   // kamaytirish va >= 0
  console.log(i);
}`),
      fix("Kod 10 dan 0 gacha sonlarni chiqarishi kerak.", `for (let i = 10; i == 0; i--) {
  console.log(i);
}`, `for (let i = 10; i >= 0; i--) {
  console.log(i);
}`),
      fix("Kod 0 dan 10 gacha sonlarni chiqarishi kerak.", `let i = 0;
while (i >= 10) {
  console.log(i);
  i++;
}`, `let i = 0;
while (i <= 10) {
  console.log(i);
  i++;
}`),
      fix("Kod 1 dan 10 gacha yig'indini topishi kerak.", `let res;
for (let i = 1; i <= 10; i++) {
  res += i;
}
console.log(res);`, `let res = 0;              // boshlang'ich qiymat
for (let i = 1; i <= 10; i++) {
  res += i;
}
console.log(res);   // 55`),
      fix("Kod 1 dan 10 gacha ko'paytmani topishi kerak.", `let res = 0;
for (let i = 1; i <= 10; i++) {
  res *= i;
}
console.log(res);`, `let res = 1;              // ko'paytma 1 dan boshlanadi
for (let i = 1; i <= 10; i++) {
  res *= i;
}
console.log(res);`),
      fix("Massiv yig'indisi 15 chiqishi kerak.", `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let elem of arr) {
  sum += elem;
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let elem of arr) {
  sum += +elem;            // satrni songa aylantiramiz
}
console.log(sum);  // 15`),
      fix("Massiv yig'indisi 15 chiqishi kerak.", `let arr = ['1', '2', '3', '4', '5'];
let sum = '';
for (let elem of arr) {
  sum += +elem;
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;               // '' emas, 0
for (let elem of arr) {
  sum += +elem;
}
console.log(sum);`),
      fix("Massiv yig'indisi 15 chiqishi kerak.", `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let elem of arr) {
  sum = +elem;
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let elem of arr) {
  sum += +elem;            // = emas, +=
}
console.log(sum);`),
      fix("Kod har doim <code>NaN</code> chiqaradi.", `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i <= arr.length; i++) {
  sum += +arr[i];
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i < arr.length; i++) {   // arr[5] — undefined edi
  sum += +arr[i];
}
console.log(sum);`),
      fix("Kod 15 chiqarmaydi.", `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i < arr.length - 1; i++) {
  sum += +arr[i];
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i < arr.length; i++) {   // -1 oxirgi elementni tashlab ketardi
  sum += +arr[i];
}
console.log(sum);`),
      fix("Kod 15 chiqarmaydi.", `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i < arr.length; i++) {
  sum += +i;
}
console.log(sum);`, `let arr = ['1', '2', '3', '4', '5'];
let sum = 0;
for (let i = 0; i < arr.length; i++) {
  sum += +arr[i];          // indeks emas, element
}
console.log(sum);`),
      fix("Kod har bir elementni kvadratga ko'tarishi kerak.", `let arr = [1, 2, 3, 4, 5];
for (let elem of arr) {
  elem = elem ** 2;
}
console.log(arr);`, `let arr = [1, 2, 3, 4, 5];
for (let i = 0; i < arr.length; i++) {
  arr[i] = arr[i] ** 2;    // elem nusxa edi, indeks orqali yozamiz
}
console.log(arr);`),
      fix("Kod massivni 1 dan 5 gacha sonlar bilan to'ldirishi kerak.", `let arr;
for (let i = 1; i <= 5; i++) {
  arr.push(i);
}
console.log(arr);`, `let arr = [];               // bo'sh massiv sifatida e'lon qilamiz
for (let i = 1; i <= 5; i++) {
  arr.push(i);
}
console.log(arr);`),
      fix("Obyekt qiymatlari yig'indisi topilishi kerak.", `let obj = {a: 1, b: 2, c: 3};
let sum = 0;
for (let elem in obj) {
  sum += elem;
}
console.log(sum);`, `let obj = {a: 1, b: 2, c: 3};
let sum = 0;
for (let key in obj) {
  sum += obj[key];         // kalit emas, qiymat
}
console.log(sum);  // 6`),
      fix("Obyekt qiymatlari yig'indisi topilishi kerak.", `let obj = {a: 1, b: 2, c: 3};
let sum = 0;
for (let key in obj) {
  sum = +obj.key;
}
console.log(sum);`, `let obj = {a: 1, b: 2, c: 3};
let sum = 0;
for (let key in obj) {
  sum += obj[key];         // obj.key — 'key' nomli xususiyat, += kerak
}
console.log(sum);`),
      fix("Kod massivda 3 bor-yo'qligini tekshirishi kerak.", `let arr = [1, 2, 3, 4, 5];
let res = '';
for (let elem of arr) {
  if (elem === 3) {
    res = '+++';
  } else {
    res = '---';
  }
}
console.log(res);`, `let arr = [1, 2, 3, 4, 5];
let res = '---';           // avval "yo'q" deb olamiz
for (let elem of arr) {
  if (elem === 3) {
    res = '+++';
    break;                 // topilgach to'xtaymiz
  }
}
console.log(res);`),
      fix("Kod massivni 1 dan 5 gacha to'ldirishi kerak.", `for (let i = 1; i <= 5; i++) {
  arr.push(i);
}
console.log(arr);`, `let arr = [];               // massiv e'lon qilinmagan edi
for (let i = 1; i <= 5; i++) {
  arr.push(i);
}
console.log(arr);`),
      fix("Kod massivda 3 borligini tekshirishi kerak.", `let arr = [1, 2, 3, 4, 5];
let res = false;
for (let elem of arr) {
  if (elem === 3) {
    let res = true;
    break;
  }
}
console.log(res);`, `let arr = [1, 2, 3, 4, 5];
let res = false;
for (let elem of arr) {
  if (elem === 3) {
    res = true;            // let yangi o'zgaruvchi yaratardi
    break;
  }
}
console.log(res);`),
      fix("Kod faqat juft elementlarni chiqarishi kerak.", `let arr = [1, 2, 3, 4, 5];
for (let elem of arr) {
  if (elem % 2 = 0) {
    console.log(elem);
  }
}`, `let arr = [1, 2, 3, 4, 5];
for (let elem of arr) {
  if (elem % 2 === 0) {    // = emas, ===
    console.log(elem);
  }
}`),
      fix("Kod toq elementlarni yangi massivga yozishi kerak.", `let arr = [1, 2, 3, 4, 5, 6, 7, 8, 9];
for (let elem of arr) {
  if (elem % 2 != 0) {
    res.push(elem);
  }
}
console.log(res);`, `let arr = [1, 2, 3, 4, 5, 6, 7, 8, 9];
let res = [];              // natija massivi e'lon qilinmagan edi
for (let elem of arr) {
  if (elem % 2 != 0) {
    res.push(elem);
  }
}
console.log(res);`)
    ]
  });

  L(168, "practicum", "Amaliyot", {
    theory: `<p>Sikllar bo'yicha yakuniy amaliy masalalar (code.mu dagi masalalar).</p>`,
    examples: [{
      title: "Faktorial",
      js: `let num = 5;
let res = 1;
for (let i = 1; i <= num; i++) {
  res *= i;
}
console.log(res);  // 120`
    }],
    tasks: [
      { q: "1 dan 100 gacha sonlarni ustun qilib chiqaring.", js: `for (let i = 1; i <= 100; i++) {
  console.log(i);
}` },
      { q: "100 dan 1 gacha sonlarni chiqaring.", js: `for (let i = 100; i >= 1; i--) {
  console.log(i);
}` },
      { q: "1 dan 100 gacha juft sonlarni chiqaring.", js: `for (let i = 2; i <= 100; i += 2) {
  console.log(i);
}` },
      { q: "Massivda 5 qiymatli element borligini tekshiring.", js: `let arr = [1, 7, 5, 9];
let flag = false;
for (let elem of arr) {
  if (elem === 5) {
    flag = true;
    break;
  }
}
console.log(flag);` },
      { q: "Massivdagi musbat elementlar yig'indisini toping.", js: `let arr = [3, -2, 5, -7, 1];
let sum = 0;
for (let elem of arr) {
  if (elem > 0) {
    sum += elem;
  }
}
console.log(sum);  // 9` },
      { q: "<code>[10, 20, 30, 50, 235, 3000]</code> dan 1, 2 yoki 5 bilan boshlanadigan sonlarni chiqaring.", js: `let arr = [10, 20, 30, 50, 235, 3000];
for (let elem of arr) {
  let first = String(elem)[0];
  if (first === '1' || first === '2' || first === '5') {
    console.log(elem);   // 10, 20, 50, 235
  }
}` },
      { q: "Qiymati o'z indeksiga teng elementlarni chiqaring.", js: `let arr = [0, 5, 2, 7, 4];
for (let i = 0; i < arr.length; i++) {
  if (arr[i] === i) {
    console.log(arr[i]);   // 0, 2, 4
  }
}` },
      { q: "<code>document.write</code> bilan massivning har bir elementini yangi qatorga (<code>&lt;br&gt;</code>) chiqaring.", js: `let arr = [1, 2, 3];
for (let i = 0; i < arr.length; i++) {
  document.write(arr[i] + '<br>');
}` },
      { q: "Hafta kunlari massivini chiqaring, dam olish kunlarini qalin qilib.", js: `let days = ['Du', 'Se', 'Chor', 'Pay', 'Ju', 'Shan', 'Yak'];
for (let i = 0; i < days.length; i++) {
  if (i >= 5) {                         // shanba va yakshanba
    document.write('<b>' + days[i] + '</b><br>');
  } else {
    document.write(days[i] + '<br>');
  }
}` },
      { q: "Hafta kunlarini chiqaring, joriy kunni (<code>day</code> o'zgaruvchisidagi raqam) kursiv qilib.", js: `let days = ['Du', 'Se', 'Chor', 'Pay', 'Ju', 'Shan', 'Yak'];
let day = 3;                            // 3-kun — chorshanba
for (let i = 0; i < days.length; i++) {
  if (i + 1 === day) {
    document.write('<i>' + days[i] + '</i><br>');
  } else {
    document.write(days[i] + '<br>');
  }
}` },
      { q: "Maoshi 400 dan kichik yoki teng xodimlarning maoshini 10% ga oshiring.", js: `let obj = {emp1: 100, emp2: 200, emp3: 300, emp4: 400, emp5: 500, emp6: 600, emp7: 700};
for (let key in obj) {
  if (obj[key] <= 400) {
    obj[key] = obj[key] * 1.1;
  }
}
console.log(obj);` },
      { q: "<code>[1..5]</code> va <code>[6..10]</code> massivlaridan kalitlari birinchisidan, qiymatlari ikkinchisidan olingan obyekt yasang.", js: `let arr1 = [1, 2, 3, 4, 5];
let arr2 = [6, 7, 8, 9, 10];
let obj = {};
for (let i = 0; i < arr1.length; i++) {
  obj[arr1[i]] = arr2[i];
}
console.log(obj);   // {1: 6, 2: 7, ...}` },
      { q: "<code>{1: 6, 2: 7, 3: 8, 4: 9, 5: 10}</code> kalitlari yig'indisini qiymatlari yig'indisiga bo'ling.", js: `let obj = {1: 6, 2: 7, 3: 8, 4: 9, 5: 10};
let keys = 0;
let values = 0;
for (let key in obj) {
  keys += Number(key);       // kalitlar har doim satr!
  values += obj[key];
}
console.log(keys / values);  // 15 / 40 = 0.375` },
      { q: "Obyekt kalitlarini bir massivga, qiymatlarini boshqasiga yozing.", js: `let obj = {a: 1, b: 2, c: 3, d: 4, e: 5};
let keys = [];
let values = [];
for (let key in obj) {
  keys.push(key);
  values.push(obj[key]);
}
console.log(keys, values);` },
      { q: "<code>['a', 'b', 'c', 'd', 'e']</code> dan <code>{a: 1, b: 2, ...}</code> obyektini yasang.", js: `let arr = ['a', 'b', 'c', 'd', 'e'];
let obj = {};
for (let i = 0; i < arr.length; i++) {
  obj[arr[i]] = i + 1;
}
console.log(obj);` }
    ]
  });
})();
