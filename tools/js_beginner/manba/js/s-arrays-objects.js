/* Darslar 67–102: massivlar va obyektlar */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const A = add("Massivlar", "https://code.mu/ru/javascript/book/prime/arrays/");
  const O = add("Obyektlar", "https://code.mu/ru/javascript/book/prime/objects/");

  A(67, "intro", "Massivlarga kirish", {
    theory: `
<p><b>Massiv</b> — bitta o'zgaruvchida <b>bir nechta qiymat</b>ni tartib bilan saqlash usuli. U kvadrat qavslar ichida, vergul bilan yoziladi: <code>[1, 2, 3]</code>.</p>
<p>Massiv ichidagi har bir qiymat <b>element</b> deyiladi. Elementlar har xil tipda bo'lishi mumkin: sonlar, satrlar, aralash.</p>`,
    examples: [{
      title: "Massiv yaratish",
      js: `let arr = [1, 2, 3];               // sonlar massivi
let names = ['Ali', 'Vali', 'Gani']; // satrlar massivi
let empty = [];                      // bo'sh massiv
console.log(arr);
console.log(names);`
    }],
    tasks: [{
      q: "<code>'a'</code>, <code>'b'</code>, <code>'c'</code> satrlaridan iborat massiv yarating va uni konsolga chiqaring.",
      js: `let arr = ['a', 'b', 'c'];  // 3 elementli massiv
console.log(arr);           // ['a', 'b', 'c']`
    }]
  });

  A(68, "elements-getting", "Massiv elementlarini olish", {
    theory: `
<p>Har bir elementning <b>tartib raqami</b> (indeks, kalit) bor. U <b>0 dan</b> boshlanadi. Elementga <code>arr[indeks]</code> ko'rinishida murojaat qilinadi.</p>`,
    examples: [{
      title: "Indeks bo'yicha olish",
      js: `let arr = ['a', 'b', 'c'];
console.log(arr[0]);  // 'a' — birinchi element
console.log(arr[1]);  // 'b'
console.log(arr[2]);  // 'c'
console.log(arr[5]);  // undefined — bunday element yo'q`
    }],
    tasks: [
      { q: "<code>['a', 'b', 'c']</code> massivining har bir elementini konsolga chiqaring.", js: `let arr = ['a', 'b', 'c'];
console.log(arr[0]);  // 'a'
console.log(arr[1]);  // 'b'
console.log(arr[2]);  // 'c'` },
      { q: "<code>[1, 2, 3, 4, 5]</code> massividagi elementlar yig'indisini toping.", js: `let arr = [1, 2, 3, 4, 5];
let sum = arr[0] + arr[1] + arr[2] + arr[3] + arr[4];  // indekslar 0..4
console.log(sum);  // 15` }
    ]
  });

  A(69, "length", "Massiv uzunligi", {
    theory: `
<p><code>arr.length</code> massivdagi elementlar sonini beradi. Oxirgi elementning indeksi <code>arr.length - 1</code>.</p>`,
    examples: [{
      title: "length va oxirgi element",
      js: `let arr = [1, 2, 3, 4];
console.log(arr.length);           // 4
console.log(arr[arr.length - 1]);  // 4 — oxirgi element`
    }],
    tasks: [{
      q: "Massiv berilgan. Uning uzunligini va oxirgi elementini chiqaring.",
      js: `let arr = ['x', 'y', 'z', 'w'];
console.log(arr.length);           // 4
console.log(arr[arr.length - 1]);  // 'w'`
    }]
  });

  A(70, "elements-changing", "Massiv elementlarini o'zgartirish", {
    theory: `<p>Elementga yangi qiymat yozish: <code>arr[0] = 'x'</code>. Satrlardan farqli, massivlar <b>o'zgaruvchan</b>.</p>`,
    examples: [{
      title: "Elementni almashtirish",
      js: `let arr = ['a', 'b', 'c'];
arr[0] = '!';          // 1-elementni almashtiramiz
console.log(arr);      // ['!', 'b', 'c']`
    }],
    tasks: [{
      q: "<code>['a', 'b', 'c']</code> massivining birinchi elementiga <code>'1'</code>, ikkinchisiga <code>'2'</code>, uchinchisiga <code>'3'</code> yozing.",
      js: `let arr = ['a', 'b', 'c'];
arr[0] = '1';
arr[1] = '2';
arr[2] = '3';
console.log(arr);   // ['1', '2', '3']`
    }]
  });

  A(71, "elements-rewriting", "Elementlarni qayta yozish", {
    theory: `<p>Element ustida amal bajarib, natijani <b>o'ziga qayta yozish</b> mumkin: <code>arr[0] = arr[0] + '!'</code>, qisqasi <code>arr[0] += '!'</code>.</p>`,
    examples: [{
      title: "arr[i] += ...",
      js: `let arr = ['a', 'b', 'c'];
arr[0] += '!';          // 'a' + '!'
arr[1] = arr[1] + '?';  // uzun yozuvi
console.log(arr);       // ['a!', 'b?', 'c']`
    }],
    tasks: [{
      q: "<code>[1, 2, 3]</code> massivining har bir elementini kvadratga ko'taring.",
      js: `let arr = [1, 2, 3];
arr[0] = arr[0] ** 2;
arr[1] = arr[1] ** 2;
arr[2] **= 2;         // qisqa yozuv
console.log(arr);     // [1, 4, 9]`
    }]
  });

  A(72, "elements-incrementation", "Elementlarni inkrementlash", {
    theory: `<p><code>++</code> va <code>--</code> massiv elementlariga ham qo'llanadi: <code>arr[0]++</code>.</p>`,
    examples: [{
      title: "arr[i]++",
      js: `let arr = [1, 2, 3];
arr[0]++;          // 2
arr[2]--;          // 2
console.log(arr);  // [2, 2, 2]`
    }]
  });

  A(73, "elements-keys-adding", "Kalit bo'yicha element qo'shish", {
    theory: `<p>Mavjud bo'lmagan indeksga qiymat yozilsa, massivga <b>yangi element qo'shiladi</b>. Bo'sh massivni shu yo'l bilan to'ldirish mumkin.</p>`,
    examples: [{
      title: "Bo'sh massivni to'ldirish",
      js: `let arr = [];       // bo'sh
arr[0] = 'a';       // 0-indeksga qo'shildi
arr[1] = 'b';
arr[2] = 'c';
console.log(arr);   // ['a', 'b', 'c']`
    }],
    tasks: [{
      q: "Bo'sh massiv yarating va unga indekslar orqali uchta element qo'shing.",
      js: `let arr = [];
arr[0] = 1;
arr[1] = 2;
arr[2] = 3;
console.log(arr, arr.length);  // [1, 2, 3] 3`
    }]
  });

  A(74, "sparse-arrays", "Siyrak massivlar", {
    theory: `<p>Indekslar ketma-ket bo'lmasa (masalan, faqat 0 va 5 to'ldirilgan bo'lsa), oradagi joylar <b>bo'sh</b> qoladi. Bunday massiv <b>siyrak</b> deyiladi. Uning <code>length</code> qiymati eng katta indeks + 1 ga teng bo'ladi.</p>`,
    examples: [{
      title: "Teshikli massiv",
      js: `let arr = [];
arr[0] = 'a';
arr[5] = 'b';            // 1..4 bo'sh qoldi
console.log(arr.length); // 6
console.log(arr[3]);     // undefined`
    }]
  });

  A(75, "elements-push-adding", "push bilan element qo'shish", {
    theory: `<p><code>arr.push(qiymat)</code> massiv <b>oxiriga</b> yangi element qo'shadi. Indeksni o'zingiz kuzatib borishingiz shart emas.</p>`,
    examples: [{
      title: "push",
      js: `let arr = [];
arr.push('a');      // oxiriga qo'shadi
arr.push('b');
arr.push('c', 'd'); // bir nechtasini birdaniga
console.log(arr);   // ['a', 'b', 'c', 'd']`
    }],
    tasks: [{
      q: "Bo'sh massivga <code>push</code> bilan 1, 2, 3 sonlarini qo'shing.",
      js: `let arr = [];
arr.push(1);
arr.push(2);
arr.push(3);
console.log(arr);  // [1, 2, 3]`
    }]
  });

  A(76, "vars-keys", "Kalitni o'zgaruvchidan olish", {
    theory: `<p>Indeks o'zgaruvchida saqlanishi mumkin: <code>arr[key]</code>. Bunda o'zgaruvchining <b>qiymati</b> indeks sifatida ishlatiladi.</p>`,
    examples: [{
      title: "arr[key]",
      js: `let arr = ['a', 'b', 'c'];
let key = 1;
console.log(arr[key]);      // 'b'
console.log(arr[key + 1]);  // 'c' — ifoda ham bo'ladi`
    }],
    tasks: [{
      q: "<code>arr = ['a', 'b', 'c']</code>, <code>key = 2</code>. <code>key</code> orqali elementni chiqaring.",
      js: `let arr = ['a', 'b', 'c'];
let key = 2;
console.log(arr[key]);  // 'c'`
    }]
  });

  A(77, "operator-delete", "delete operatori", {
    theory: `<p><code>delete arr[i]</code> elementni o'chiradi, lekin uning o'rnida <b>bo'sh joy</b> qoladi va <code>length</code> o'zgarmaydi. Shuning uchun massivlarda bu usul kam ishlatiladi (to'g'ri usullar keyin o'tiladi).</p>`,
    examples: [{
      title: "delete teshik qoldiradi",
      js: `let arr = ['a', 'b', 'c'];
delete arr[1];
console.log(arr[1]);      // undefined
console.log(arr.length);  // 3 — uzunlik o'zgarmadi`
    }]
  });

  A(78, "mistakes", "Massivlar bilan xatolarni topish", {
    theory: `<p>Quyidagi kodlarda xato bor. Toping va tuzating.</p>`,
    tasks: [
      { q: "Kod massivning oxirgi elementini chiqarishi kerak.", given: { js: `let arr = [1, 2, 3, 4, 5];
console.log(arr[arr.length]);` }, givenTitle: "Xatoli kod", js: `let arr = [1, 2, 3, 4, 5];
console.log(arr[arr.length - 1]);  // XATO edi: oxirgi indeks length - 1` },
      { q: "Kod massiv elementlari yig'indisini topishi kerak.", given: { js: `let arr = [1, 2, 3, 4, 5];
console.log(arr[1] + arr[2] + arr[3] + arr[4] + arr[5]);` }, givenTitle: "Xatoli kod", js: `let arr = [1, 2, 3, 4, 5];
console.log(arr[0] + arr[1] + arr[2] + arr[3] + arr[4]);  // XATO edi: indekslar 0 dan boshlanadi` },
      { q: "Kod massiv uzunligini chiqarishi kerak.", given: { js: `let arr = {1, 2, 3, 4, 5};
console.log(arr.length]);` }, givenTitle: "Xatoli kod", js: `let arr = [1, 2, 3, 4, 5];   // XATO 1: massiv [] qavsda, {} emas
console.log(arr.length);     // XATO 2: ortiqcha ] qavs` },
      { q: "Kod massiv uzunligini chiqarishi kerak.", given: { js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.lenght);` }, givenTitle: "Xatoli kod", js: `let arr = [1, 2, 3, 4, 5];
console.log(arr.length);  // XATO edi: lenght — imlo xatosi` }
    ]
  });

  O(79, "intro", "Obyektlarga kirish", {
    theory: `
<p><b>Obyekt</b> ham bir nechta qiymatni saqlaydi, lekin ularning kaliti raqam emas, <b>o'zimiz bergan nom</b> bo'ladi. Obyekt figurali qavslarda yoziladi: <code>{kalit: qiymat, …}</code>.</p>
<p>Masalan, hafta kunlari: <code>{1: 'dush', 2: 'sesh'}</code> yoki odam ma'lumoti: <code>{name: 'Ali', age: 20}</code>.</p>`,
    examples: [{
      title: "Obyekt yaratish va o'qish",
      js: `let obj = {a: 1, b: 2, c: 3};  // kalit: qiymat
console.log(obj['a']);   // 1 — kalit bo'yicha
console.log(obj['c']);   // 3`
    }],
    tasks: [{
      q: "<code>{a: 1, b: 2, c: 3}</code> obyektidagi elementlar yig'indisini toping.",
      js: `let obj = {a: 1, b: 2, c: 3};
console.log(obj['a'] + obj['b'] + obj['c']);  // 6`
    }]
  });

  O(80, "entire-object-display", "Butun obyektni chiqarish", {
    theory: `<p>Obyektni butunligicha <code>console.log(obj)</code> bilan chiqarish mumkin. <code>alert</code> esa obyektni <code>[object Object]</code> deb ko'rsatadi, shuning uchun obyektlar uchun konsol ishlatiladi.</p>`,
    examples: [{
      title: "Konsol va alert farqi",
      js: `let obj = {a: 1, b: 2};
console.log(obj);  // {"a":1,"b":2}
alert(obj);        // [object Object] — foydasiz`
    }]
  });

  O(81, "string-keys", "Satrli kalitlar", {
    theory: `<p>Kalitlar satr ham bo'lishi mumkin. Agar kalit oddiy nom bo'lsa (bo'sh joy va defissiz), qo'shtirnoq yozish shart emas: <code>{name: 'Ali'}</code>. Aks holda qo'shtirnoq kerak: <code>{'first-name': 'Ali'}</code>.</p>`,
    examples: [{
      title: "Satrli kalitlar",
      js: `let user = {name: 'Ali', age: 20, 'first-name': 'Ali'};
console.log(user['name']);        // 'Ali'
console.log(user['first-name']);  // 'Ali' — defisli kalit qo'shtirnoqda`
    }],
    tasks: [{
      q: "Hafta kunlari obyektini tuzing: kalit — kun raqami, qiymat — nomi. 3-kunni chiqaring.",
      js: `let days = {1: 'dushanba', 2: 'seshanba', 3: 'chorshanba', 4: 'payshanba', 5: 'juma', 6: 'shanba', 7: 'yakshanba'};
console.log(days[3]);  // 'chorshanba'`
    }]
  });

  O(82, "properties", "Obyekt xossalari (nuqta orqali)", {
    theory: `<p>Kalit oddiy nom bo'lsa, unga <b>nuqta</b> orqali murojaat qilish qulayroq: <code>obj.name</code> yozuvi <code>obj['name']</code> bilan bir xil. Bunday elementlar obyektning <b>xossalari</b> deyiladi.</p>`,
    examples: [{
      title: "obj.key",
      js: `let user = {name: 'Ali', age: 20};
console.log(user.name);  // 'Ali'
console.log(user.age);   // 20`
    }],
    tasks: [{
      q: "<code>{name: 'Ali', surname: 'Valiyev'}</code> obyektidan to'liq ismni chiqaring.",
      js: `let user = {name: 'Ali', surname: 'Valiyev'};
console.log(user.name + ' ' + user.surname);  // 'Ali Valiyev'`
    }]
  });

  O(83, "keys-restrictions", "Kalitlarga cheklovlar", {
    theory: `<p>Nuqta orqali faqat <b>to'g'ri nom</b> (o'zgaruvchi nomi kabi) bo'lgan kalitlarga murojaat qilinadi. Raqam bilan boshlangan yoki defisli kalitlar uchun faqat <code>obj['…']</code> ishlaydi.</p>`,
    examples: [{
      title: "Qachon nuqta ishlamaydi",
      js: `let obj = {1: 'a', 'my-key': 'b'};
console.log(obj[1]);          // 'a'  (obj.1 — xato bo'lardi)
console.log(obj['my-key']);   // 'b'  (obj.my-key — ayirish bo'lib qolardi)`
    }]
  });

  O(84, "elements-changing", "Obyekt elementlarini o'zgartirish", {
    theory: `<p>Obyekt elementiga yangi qiymat yozish: <code>obj.a = 10</code> yoki <code>obj['a'] = 10</code>.</p>`,
    examples: [{
      title: "Qiymatni almashtirish",
      js: `let obj = {a: 1, b: 2};
obj.a = 10;
obj['b'] += 5;
console.log(obj);  // {"a":10,"b":7}`
    }]
  });

  O(85, "elements-adding", "Obyektga element qo'shish", {
    theory: `<p>Mavjud bo'lmagan kalitga qiymat yozilsa, obyektga <b>yangi element qo'shiladi</b>.</p>`,
    examples: [{
      title: "Bo'sh obyektni to'ldirish",
      js: `let obj = {};
obj.name = 'Ali';    // yangi xossa
obj['age'] = 20;     // yana biri
console.log(obj);    // {"name":"Ali","age":20}`
    }],
    tasks: [{
      q: "Bo'sh obyekt yarating, so'ng uni qiymatlar bilan to'ldiring.",
      js: `let car = {};
car.brand = 'Chevrolet';
car.model = 'Cobalt';
car.year = 2023;
console.log(car);`
    }]
  });

  O(86, "disorder", "Obyektlarning tartibsizligi", {
    theory: `<p>Obyektda elementlar <b>tartibi muhim emas</b>: ularga tartib raqami bilan emas, kalit bilan murojaat qilinadi. <code>{a: 1, b: 2}</code> va <code>{b: 2, a: 1}</code> mazmunan bir xil.</p>`,
    tasks: [{
      q: "Obyekt yaratib, unda kalitlar tartibi ahamiyatsiz ekaniga ishonch hosil qiling.",
      js: `let obj1 = {a: 1, b: 2};
let obj2 = {b: 2, a: 1};
console.log(obj1.a === obj2.a);  // true
console.log(obj1.b === obj2.b);  // true — tartib boshqa, qiymatlar bir xil`
    }]
  });

  O(87, "keys-array", "Obyekt kalitlari massivi", {
    theory: `<p><code>Object.keys(obj)</code> obyektning <b>barcha kalitlarini</b> massiv ko'rinishida qaytaradi. <code>Object.values(obj)</code> esa qiymatlarini qaytaradi.</p>`,
    examples: [{
      title: "Object.keys",
      js: `let obj = {x: 1, y: 2, z: 3};
console.log(Object.keys(obj));    // ['x', 'y', 'z']
console.log(Object.values(obj));  // [1, 2, 3]`
    }]
  });

  O(88, "length", "Obyekt uzunligi", {
    theory: `<p>Obyektda <code>length</code> xossasi yo'q. Elementlar sonini bilish uchun kalitlar massivining uzunligi olinadi: <code>Object.keys(obj).length</code>.</p>`,
    tasks: [{
      q: "<code>{x: 1, y: 2, z: 3}</code> obyektidagi elementlar sonini toping.",
      js: `let obj = {x: 1, y: 2, z: 3};
console.log(obj.length);               // undefined — obyektda length yo'q
console.log(Object.keys(obj).length);  // 3`
    }]
  });

  O(89, "vars-keys", "Kalitni o'zgaruvchidan olish", {
    theory: `<p>Kalit o'zgaruvchida bo'lsa, faqat kvadrat qavs ishlaydi: <code>obj[key]</code>. <code>obj.key</code> esa aynan <code>'key'</code> nomli xossani qidiradi.</p>`,
    examples: [{
      title: "obj[key] va obj.key",
      js: `let obj = {a: 1, b: 2, key: 'kutilmagan'};
let key = 'b';
console.log(obj[key]);  // 2 — key o'zgaruvchisining qiymati ('b') ishlatildi
console.log(obj.key);   // 'kutilmagan' — aynan "key" nomli xossa`
    }],
    tasks: [{
      q: "<code>obj = {x: 1, y: 2, z: 3}</code>, <code>key = 'y'</code>. <code>key</code> orqali elementni chiqaring.",
      js: `let obj = {x: 1, y: 2, z: 3};
let key = 'y';
console.log(obj[key]);  // 2`
    }]
  });

  O(90, "element-accessing-mistake", "Elementga murojaat xatosi", {
    theory: `<p>Mavjud bo'lmagan kalitga murojaat qilinsa, xato chiqmaydi, faqat <code>undefined</code> qaytadi. Kalit nomidagi imlo xatosini topish shuning uchun qiyin bo'ladi.</p>`,
    examples: [{
      title: "Imlo xatosi",
      js: `let user = {name: 'Ali'};
console.log(user.nmae);  // undefined — xato yo'q, lekin natija noto'g'ri`
    }]
  });

  O(91, "property-accessing-mistake", "Xossaga murojaat xatosi", {
    theory: `<p>Kalit qo'shtirnoqsiz kvadrat qavsga yozilsa, u <b>o'zgaruvchi</b> deb tushuniladi: <code>obj[name]</code> ≠ <code>obj['name']</code>. Bunday o'zgaruvchi bo'lmasa, xato chiqadi.</p>`,
    examples: [{
      title: "Qo'shtirnoq esdan chiqdi",
      js: `let user = {name: 'Ali'};
console.log(user['name']);  // 'Ali'
console.log(user[name]);    // XATO yoki undefined: name o'zgaruvchisi qidiriladi`
    }]
  });

  O(92, "computed-properties", "Hisoblanadigan xossalar", {
    theory: `<p>Obyekt yaratishda kalitni o'zgaruvchidan olish uchun uni kvadrat qavsga yoziladi: <code>{[key]: qiymat}</code>.</p>`,
    examples: [{
      title: "{[key]: ...}",
      js: `let key = 'color';
let obj = {[key]: 'qizil', [key + '2']: 'ko\\'k'};  // kalit hisoblanadi
console.log(obj);  // {"color":"qizil","color2":"ko'k"}`
    }]
  });

  O(93, "operator-in", "in operatori", {
    theory: `<p><code>'kalit' in obj</code> obyektda shunday kalit borligini tekshiradi va <code>true</code> yoki <code>false</code> qaytaradi.</p>`,
    tasks: [{
      q: "Quyidagi kod konsolga nima chiqarishini ayting: <code>let obj = {x: 1, y: 2, z: 3}; console.log('x' in obj); console.log('w' in obj);</code>",
      js: `let obj = {x: 1, y: 2, z: 3};
console.log('x' in obj);  // true  — x kaliti bor
console.log('w' in obj);  // false — w kaliti yo'q`
    }]
  });

  O(94, "operator-delete", "delete operatori", {
    theory: `<p><code>delete obj.key</code> obyektdan elementni <b>butunlay</b> o'chiradi.</p>`,
    examples: [{
      title: "Elementni o'chirish",
      js: `let obj = {a: 1, b: 2, c: 3};
delete obj.b;
console.log(obj);          // {"a":1,"c":3}
console.log('b' in obj);   // false`
    }]
  });

  O(95, "typing", "Obyektlarning tipi", {
    theory: `<p><code>typeof</code> obyekt uchun <code>'object'</code> qaytaradi. E'tibor bering: massiv va <code>null</code> uchun ham <code>'object'</code> chiqadi.</p>`,
    examples: [{
      title: "typeof",
      js: `console.log(typeof {});    // 'object'
console.log(typeof []);    // 'object' — massiv ham obyekt!
console.log(typeof null);  // 'object' — JavaScript ning tarixiy xatosi`
    }]
  });

  O(96, "arrays-as-objects", "Massivlar — obyektlar", {
    theory: `<p>Massiv aslida kalitlari 0, 1, 2… bo'lgan maxsus obyekt. Shuning uchun <code>arr[0]</code> va <code>obj['a']</code> bir xil kvadrat qavs yozuvidan foydalanadi.</p>`,
    examples: [{
      title: "Massiv kalitlari",
      js: `let arr = ['a', 'b', 'c'];
console.log(Object.keys(arr));  // ['0', '1', '2'] — kalitlar satr!`
    }]
  });

  O(97, "differ-arrays-objects", "Massivni obyektdan ajratish", {
    theory: `<p><code>typeof</code> massivni obyektdan ajrata olmaydi. Buning uchun <code>Array.isArray(qiymat)</code> ishlatiladi.</p>`,
    examples: [{
      title: "Array.isArray",
      js: `console.log(Array.isArray([1, 2]));   // true
console.log(Array.isArray({a: 1}));   // false`
    }]
  });

  O(98, "objects-primitives", "Obyektlar va primitivlar", {
    theory: `<p><b>Primitivlar</b>: son, satr, mantiqiy, <code>null</code>, <code>undefined</code>. Ular <b>qiymat</b> bo'yicha nusxalanadi. Obyektlar (massivlar ham) esa <b>havola</b> (ssilka) bo'yicha nusxalanadi.</p>`,
    examples: [{
      title: "Primitiv nusxalanadi",
      js: `let a = 5;
let b = a;   // qiymat nusxalandi
b = 10;
console.log(a);  // 5 — a o'zgarmadi`
    }]
  });

  O(99, "passing-by-reference", "Havola bo'yicha uzatish", {
    theory: `<p>Obyektni boshqa o'zgaruvchiga yozganda <b>nusxa olinmaydi</b>: ikkala o'zgaruvchi <b>bitta</b> obyektga ishora qiladi. Biri orqali o'zgartirilsa, ikkinchisida ham o'zgaradi.</p>`,
    examples: [{
      title: "Bitta obyekt, ikki nom",
      js: `let arr1 = [1, 2, 3];
let arr2 = arr1;      // nusxa EMAS, havola
arr2[0] = '!';
console.log(arr1);    // ['!', 2, 3] — arr1 ham o'zgardi!`
    }]
  });

  O(100, "constants", "Obyekt konstantalari", {
    theory: `<p><code>const</code> bilan e'lon qilingan obyektga <b>boshqa obyekt</b> yozib bo'lmaydi, lekin uning <b>ichidagi</b> elementlarini o'zgartirish mumkin. Chunki <code>const</code> faqat havolani qotiradi.</p>`,
    examples: [{
      title: "const obyekt",
      js: `const arr = [1, 2, 3];
arr[0] = '!';         // mumkin — ichini o'zgartirdik
console.log(arr);     // ['!', 2, 3]
arr = [4, 5];         // XATO — yangi massiv yozib bo'lmaydi`
    }]
  });

  O(101, "constants-programming-way", "Konstantalar orqali dasturlash", {
    theory: `<p>Zamonaviy uslub: o'zgaruvchilarni <b>default holda <code>const</code></b> bilan e'lon qiling. <code>let</code> ni faqat qiymati qayta yoziladigan o'zgaruvchilar uchun ishlating. Bu kodni ishonchliroq qiladi.</p>`,
    tasks: [{
      q: "Quyidagi kodni shu yondashuv bilan qayta yozing: <code>let arr = [1, 2, 3, 4, 5]; let res = arr[1] + arr[2]; console.log(res);</code>",
      js: `const arr = [1, 2, 3, 4, 5];   // qayta yozilmaydi -> const
const res = arr[1] + arr[2];   // qayta yozilmaydi -> const
console.log(res);              // 5`
    }]
  });

  O(102, "mistakes", "Obyektlar bilan xatolarni topish", {
    theory: `<p>Xatolarni toping va tuzating.</p>`,
    tasks: [
      { q: "Kod 'Ali' ni chiqarishi kerak.", given: { js: `let user = {name: 'Ali'};
console.log(user[name]);` }, givenTitle: "Xatoli kod", js: `let user = {name: 'Ali'};
console.log(user['name']);  // XATO edi: qo'shtirnoq yo'q edi (yoki user.name)` },
      { q: "Kod obyekt elementlari sonini chiqarishi kerak.", given: { js: `let obj = {a: 1, b: 2, c: 3};
console.log(obj.length);` }, givenTitle: "Xatoli kod", js: `let obj = {a: 1, b: 2, c: 3};
console.log(Object.keys(obj).length);  // XATO edi: obyektda length yo'q` },
      { q: "Kod <code>key</code> o'zgaruvchisidagi kalit bo'yicha qiymatni chiqarishi kerak.", given: { js: `let obj = {a: 1, b: 2};
let key = 'b';
console.log(obj.key);` }, givenTitle: "Xatoli kod", js: `let obj = {a: 1, b: 2};
let key = 'b';
console.log(obj[key]);  // XATO edi: obj.key "key" nomli xossani qidiradi` },
      { q: "Kod obyekt yaratishi kerak.", given: { js: `let obj = {a = 1, b = 2};
console.log(obj);` }, givenTitle: "Xatoli kod", js: `let obj = {a: 1, b: 2};  // XATO edi: obyektda = emas, : ishlatiladi
console.log(obj);` }
    ]
  });
})();
